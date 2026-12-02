#!/usr/bin/env python3
"""Run bench/run.py on a CircleCI resource class and fetch the result.

Triggers a pipeline of .circleci/config.yml on the current branch, waits for its workflow,
downloads result.json and adds queue and job times from the CircleCI API. A pipeline runs the
branch's latest commit: unlike Buildkite, the API takes a branch or tag, not a commit SHA.
Needs CIRCLECI_API_TOKEN (a personal API token) and RUNNER_SPEC with a "circleci" object naming
the project_slug (e.g. gh/lockyer-labs/runnersbench) and the resource_class.
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

API = "https://circleci.com/api/v2"
APP = "https://app.circleci.com/pipelines"
POLL_SECONDS = 15
# The pipeline can answer 404 for a moment after it is created, and its workflow appears a little later
# still, unless the pipeline's config is rejected.
WORKFLOW_WAIT_SECONDS = 300
REDIRECTS = (301, 302, 303, 307, 308)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def request(url, body=None):
    return urllib.request.Request(
        url if url.startswith("https://") else f"{API}/{url}",
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Circle-Token": os.environ["CIRCLECI_API_TOKEN"], "Content-Type": "application/json"},
    )


def api(path, body=None, missing_ok=False):
    req = request(path, body)
    # CircleCI's API sometimes answers 5xx or stalls. A read is retried; a create is not, or it would start a second pipeline.
    attempts = 1 if body is not None else 12
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if missing_ok and e.code == 404:
                return None
            if e.code < 500 or attempt == attempts:
                detail = e.read().decode()
                # The start of an error can echo the whole request, so keep the end, where the reason is.
                sys.exit(f"CircleCI API {req.get_method()} {req.full_url} failed: {e.code} {detail[:200]}{' ... ' + detail[-800:] if len(detail) > 200 else ''}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt == attempts:
                sys.exit(f"CircleCI API {req.get_method()} {req.full_url} failed: {e}")
        time.sleep(10)


def download(url):
    # Artifacts may redirect to a pre-signed URL, which can reject our token header.
    try:
        with urllib.request.build_opener(NoRedirect).open(request(url), timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        if e.code not in REDIRECTS:
            raise
        url = e.headers["Location"]
    with urllib.request.urlopen(url, timeout=60) as resp:
        return json.load(resp)


def seconds_between(start, end):
    if not start or not end:
        return None
    parse = lambda v: datetime.fromisoformat(v.replace("Z", "+00:00"))
    return (parse(end) - parse(start)).total_seconds()


def find_workflow(pipeline):
    deadline = time.monotonic() + WORKFLOW_WAIT_SECONDS
    while time.monotonic() < deadline:
        workflows = (api(f"pipeline/{pipeline['id']}/workflow", missing_ok=True) or {}).get("items")
        if workflows:
            return workflows[0]
        state = api(f"pipeline/{pipeline['id']}", missing_ok=True) or {}
        if state.get("errors"):
            sys.exit(f"CircleCI rejected pipeline {pipeline['number']}: {json.dumps(state['errors'])[:500]}")
        time.sleep(POLL_SECONDS)
    sys.exit(f"Pipeline {pipeline['number']} created no workflow within {WORKFLOW_WAIT_SECONDS}s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    spec = json.loads(os.environ["RUNNER_SPEC"])
    cc = spec["circleci"]
    slug = f"project/{cc['project_slug']}"
    only = [k for k in os.environ.get("BENCH_ONLY", "").split(",") if k]
    parameters = {
        "run_bench": True,
        "resource_class": cc["resource_class"],
        "bench_only": ",".join(only),
        "bench_cache": not only or "cache" in only,
        "github_repository": os.environ["GITHUB_REPOSITORY"],
        "github_run_id": os.environ["GITHUB_RUN_ID"],
        "github_run_attempt": os.environ["GITHUB_RUN_ATTEMPT"],
        "github_sha": os.environ["GITHUB_SHA"],
    }
    pipeline = api(f"{slug}/pipeline", {"branch": os.environ["GITHUB_REF_NAME"], "parameters": parameters})
    pipeline_url = f"{APP}/{cc['project_slug']}/{pipeline['number']}"
    print(f"::notice title=CircleCI pipeline::{pipeline_url}", flush=True)

    workflow = find_workflow(pipeline)
    while not workflow.get("stopped_at"):
        time.sleep(POLL_SECONDS)
        workflow = api(f"workflow/{workflow['id']}")
        print(f"Pipeline {pipeline['number']}: {workflow['status']}", flush=True)
    workflow_url = f"{pipeline_url}/workflows/{workflow['id']}"

    job = next((j for j in api(f"workflow/{workflow['id']}/job")["items"] if j.get("name") == "bench"), None)
    if not job or job.get("status") != "success":
        sys.exit(f"Benchmark job did not pass (workflow {workflow['status']}, job {job and job.get('status')}): {workflow_url}")
    job_url = f"{workflow_url}/jobs/{job['job_number']}"

    artifacts = api(f"{slug}/{job['job_number']}/artifacts")["items"]
    found = next((a for a in artifacts if os.path.basename(a["path"]) == "result.json"), None)
    if not found:
        sys.exit(f"No result.json artifact on {job_url}")
    result = download(found["url"])
    # A pipeline parameter holds 512 characters, too few for the spec, so the job runs without it.
    result["spec"] = spec

    details = api(f"{slug}/job/{job['job_number']}")
    result["timing"] = {
        "queue_seconds": seconds_between(details.get("queued_at"), details.get("started_at")),
        "job_seconds": seconds_between(details.get("started_at"), details.get("stopped_at")),
    }
    result["circleci"] = {"pipeline_url": pipeline_url, "job_url": job_url}

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, "w") as f:
        json.dump(result, f, indent=2)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
