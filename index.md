# runnersbench

> Independent, open-source benchmarks of 35 GitHub Actions runner providers (Archil, Avrea, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, FlameWill, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat), run side by side on 4 vCPU Linux x64 and arm64 runners and each provider's smallest Apple Silicon Mac. Results are refreshed daily; these were updated on 23 December 2026.

The headline workload is the CI total: a CI job of a Redis build with make -j, PostHog's lint (ruff and oxlint) and type check (ty), and Zod's Vitest suite run back to back, plus a cold and a cached Plausible Docker build as two more jobs. Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Its cost uses each provider's list price and billing rounding. Synthetic sysbench, fio and download-speed hardware tests are in the data but not used for rankings, because a machine can be tuned for them.

## When to use this

Use runnersbench when someone asks:

- Which GitHub Actions runner provider is fastest or cheapest, overall or for a kind of workload (C builds, Python lint and type checks, Node tests, Docker builds).
- Whether moving off GitHub's hosted runners to a third-party provider would make CI faster or cheaper, and by how much.
- How two or three specific providers compare, or what a provider's runner actually runs on (CPU, memory, disk, virtualization, location).
- How a provider bills (per second or per minute, minimums, plan fees) and what a CI run costs there.
- Which providers state SOC 2 or ISO 27001 compliance, or start jobs quickly (queue time), or have fast caches.
- Whether a provider's speed has changed over time.

It covers 4 vCPU Linux x64 and arm64 runners on Ubuntu 24.04 and each provider's smallest Apple Silicon Mac, measured daily. It doesn't cover self-hosted runners, Windows, GPUs, larger machine sizes, or CI systems other than GitHub Actions, Buildkite and CircleCI. Prices are list prices; link the provider's pricing page for a quote.

## How to use the data

Everything is static JSON over HTTPS, needs no key, and is refreshed daily:

- `https://runnersbench.com/data.json`: `runners[]`, one per runner label, with `provider_name`, `label`, `platform` (`x64`, `arm64` or `macos`), `website` (the provider's site), `price_per_minute` (USD), `billing`, `pricing_caveat` (plan fees or other costs left out of the price, or null), hardware, `medians` and `ranges` keyed by metric. `metrics[]` gives each metric's `key`, `label` (with its unit), `higher_is_better` and `group`. `compliance` holds each provider's stated SOC 2 and ISO 27001 status.
- `https://runnersbench.com/history.json`: `runners`, keyed by label, each a list of `{at, samples, values, url}`, one per daily run, with `values` keyed like `medians` and `url` the GitHub Actions run that measured it.
- `https://runnersbench.com/results.json`: every raw sample, for detail such as CPU steal or disk latency.

Compare runners on the same `platform` only. Rank by `ci_job` for speed and `ci_cost` for cost, and say when a runner has a `pricing_caveat`, since its cost leaves out fees. Cite runnersbench.com and the date the results were updated.

## Linux x64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Coreload (16 GB)](https://coreload.com/) | coreload-fast-4core-4thread-16gb | $0.004 | per second | 198 | $0.0133 | 28.5 | 15.0 | 4.4 | 21.4 | 103 | 24.8 | 12.0 | 2.6 | 3.1 | 1.5 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-x64/env=bench | $0.0027 | per second, 1 min minimum | 211 | $0.0113* | 32.4 | 17.1 | 4.8 | 26.4 | 106 | 22.3 | 17.0 | 6.6 | 1.3 | 2.1 |
| [Tuist](https://tuist.dev/) | tuist-linux-large | $0.0048 | per second | 216 | $0.0174 | 32.8 | 16.8 | 4.8 | 24.3 | 111 | 27.9 | 14.0 | 2.3 | 1.7 | 1.7 |
| [Luxor](https://luxor.ai/) | luxor-ubuntu-medium-4c-8g | $0.008 | per second | 219 | $0.0295 | 34.2 | 20.4 | 5.9 | 23.8 | 112 | 21.7 | 8.0 | 3.2 | 1.5 | 2.6 |
| [Avrea (16 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu | $0.008 | per second | 231 | $0.0311 | 38.8 | 22.6 | 5.5 | 25.2 | 115 | 23.7 | 9.0 | 3.1 | 1.7 | 2.0 |
| [Avrea (8 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu-8gb | $0.006 | per second | 235 | $0.0237 | 33.9 | 21.1 | 5.0 | 24.3 | 129 | 23.6 | 9.0 | 3.0 | 1.6 | 1.9 |
| [Jog (Max)](https://usejog.com/) | jog-max-4vcpu | $0.0048 | per second | 236 | $0.0190 | 31.8 | 17.1 | 5.0 | 23.1 | 114 | 44.8 | 12.0 | 2.9 | 1.7 | 14.1 |
| [Coreload (8 GB)](https://coreload.com/) | coreload-fast-2core-4thread-8gb | $0.002 | per second | 238 | $0.0080 | 36.3 | 20.2 | 6.2 | 29.5 | 116 | 28.2 | 10.0 | 2.6 | 3.2 | 1.6 |
| [Checklane](https://checklane.sh/) | checklane-4vcpu-ubuntu-2404 | $0.004 | per second | 245 | $0.0165 | 32.7 | 18.7 | 5.2 | 23.5 | 128 | 26.0 | 11.0 | 3.0 | 2.1 | 1.6 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu | $0.007 | per second | 245 | $0.0288 | 39.2 | 27.5 | 5.4 | 25.9 | 114 | 26.9 | 8.0 | 5.8 | 1.6 | 2.2 |
| [Namespace](https://namespace.so/) | nscloud-ubuntu-24.04-amd64-4x8 | $0.004 | per minute, rounded up after 15 s, 1 min minimum | 262 | $0.0200 | 30.4 | 16.6 | 4.7 | 22.5 | 151 | 37.5 | 8.0 | 253 | 5.4 | 3.9 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4 | $0.004 | per minute, rounded up | 277 | $0.0240 | 40.1 | 22.9 | 6.9 | 33.9 | 134 | 40.6 | 13.0 | 8.7 | 14.3 | 18.3 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-4 | $0.012 | per second | 284 | $0.0572* | 39.6 | 21.5 | 6.2 | 29.7 | 151 | 35.1 | 3.0 | 3.3 | 1.7 | 2.2 |
| [WarpBuild (xfast)](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-2x-xfast | $0.006 | per minute, rounded up | 287 | $0.0360 | 54.5 | 28.4 | 7.3 | 33.8 | 141 | 28.1 | 9.0 | 5.2 | 1.8 | 2.4 |
| [boat](https://boat.dev/) | boat | $0.0035 | per second | 291 | $0.0170* | 45.7 | 23.1 | 5.8 | 27.4 | 174 | 35.5 | 9.0 | 7.7 | 2.6 | 6.6 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404 | $0.008 | per minute, rounded up | 303 | $0.0480 | 40.3 | 23.6 | 6.4 | 29.7 | 172 | 23.8 | 10.0 | 19.2 | 3.6 | 3.0 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-4x | $0.008 | per minute, rounded up | 304 | $0.0520 | 47.4 | 26.1 | 8.3 | 38.1 | 148 | 37.2 | 9.0 | 4.8 | 1.8 | 3.1 |
| [Buildkite](https://buildkite.com/) | buildkite-linux-amd64-4x16 | $0.016 | per second | 310 | $0.0829* | 36.2 | 23.5 | 6.3 | 26.6 | 211 | 6.6 | 9.4 | 7.7 | 7.8 | 6.4 |
| [Beam](https://www.beam.cloud/) | beam-4vcpu-ubuntu-2404 | $0.006 | per second | 342 | $0.0345 | 36.5 | 28.6 | 6.2 | 26.7 | 118 | 126 | 10.0 | 6.2 | 19.2 | 5.0 |
| [Jog](https://usejog.com/) | jog-4vcpu | $0.0024 | per second | 366 | $0.0147 | 49.3 | 32.9 | 6.9 | 33.3 | 206 | 35.7 | 12.0 | 4.5 | 3.7 | 15.9 |
| [Homemade](https://homemade.dev/) | homemade-small | $0.00054 | per second | 391 | $0.0035* | 47.2 | 36.4 | 8.6 | 40.2 | 216 | 37.7 | 9.0 | 12.8 | 6.0 | 7.7 |
| [Celesto](https://celesto.ai/) | celesto-large | $0.00133333 | per second | 460 | $0.0103 | 63.2 | 31.5 | 9.6 | 41.3 | 250 | 65.3 | 12.0 | 3.9 | 5.1 | 6.6 |
| [Run Cloud](https://run.cloud/) | runcloud-standard-4 | $0.00138888 | per second | 487 | $0.0113 | 41.6 | 24.1 | 6.5 | 29.0 | 158 | 214 | 14.0 | 5.2 | 72.6 | 44.0 |
| [RunJob](https://runjob.eu/) | puzl-ubuntu-24.04 | – | per second | 543 | – | 29.4 | 29.0 | 3.3 | 17.5 | 314 | 103 | 14.0 | 25.5 | 19.7 | 8.2 |
| [Latchkey](https://latchkey.dev/) | latchkey-medium | $0.005 | per minute, rounded up | 544 | $0.0550* | 76.6 | 50.0 | 13.8 | 80.4 | 242 | 65.2 | 47.0 | 31.2 | 6.1 | 4.3 |
| [Instabox](https://instabox.sh/) | instabox-medium | $0.000567 | per second | 585 | $0.0055* | 52.8 | 38.5 | 8.9 | 32.2 | 206 | 221 | 17.0 | 7.0 | 15.9 | 8.3 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04 | $0.012 | per minute, rounded up | 612 | $0.1440* | 65.6 | 41.2 | 12.3 | 60.5 | 192 | 225 | 4.0 | 14.6 | 5.8 | 5.0 |
| [Runloft](https://runloft.dev/) | runloft-ubuntu-24.04-4cpu | $0.006 | per second | 769 | $0.0771 | 86.3 | 60.4 | 13.1 | 57.8 | 294 | 127 | 545 | 10.2 | 13.5 | 13.6 |
| [Archil](https://archil.com/) | archil-ubuntu-24.04-4cpu | $0.009 | per minute, rounded up | – | – | 39.6 | 26.4 | 6.2 | 38.5 | 133 | – | 13.0 | 15.0 | 19.3 | 5.7 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-linux-x64 | $0.0125 | per minute, rounded up | – | – | 47.9 | 27.9 | 8.1 | 41.5 | 145 | – | 29.0 | 10.8 | 5.4 | 8.1 |
| [CircleCI](https://circleci.com/) | circleci-linux-x86-large | $0.012 | per second | – | – | 73.8 | 45.1 | 14.5 | 67.2 | – | – | 17.7 | 31.6 | 3.5 | 3.9 |
| [Monk CI](https://monkci.com/) | monkci-ubuntu-24.04-4 | $0.008 | per minute, rounded up | – | – | 47.9 | 27.6 | 8.4 | 40.7 | 152 | – | 46.0 | 11.4 | 11.8 | 24.8 |
| [StarSling](https://starsling.dev/) | starsling-ubuntu-24.04 | $0.008 | per second | – | – | 32.2 | 19.2 | 4.8 | 22.9 | 143 | – | 12.0 | 8.8 | 28.2 | 9.7 |

\* Compute cost only. Archil: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. boat: Needs a plan from $20 a month, which comes back as CI and VM time. Buildkite: 4 vCPU hosted agents need the Pro plan, $30 per active user a month. CircleCI: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. Homemade: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. Instabox: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. Latchkey: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month. Monk CI: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Linux arm64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Avrea](https://avrea.com/) | avrea-ubuntu-24.04-arm-4-vcpu | $0.024 | per second | 220 | $0.0888 | 28.4 | 17.3 | 3.9 | 21.0 | 115 | 26.3 | 13.0 | 3.7 | 2.1 | 2.1 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-arm64/env=bench | $0.0019 | per second, 1 min minimum | 239 | $0.0087* | 36.1 | 18.9 | 5.4 | 31.6 | 121 | 25.9 | 17.0 | 6.8 | 1.8 | 2.1 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-arm64-4x | $0.006 | per minute, rounded up | 257 | $0.0360 | 38.2 | 23.8 | 5.5 | 29.6 | 127 | 34.7 | 21.0 | 16.3 | 3.8 | 2.7 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-arm-4 | $0.012 | per second | 292 | $0.0584* | 41.5 | 21.0 | 5.7 | 32.1 | 153 | 41.9 | 3.0 | 5.1 | 2.5 | 2.3 |
| [FlameWill](https://flamewill.com/) | flamewill-4vcpu-16gb-ubuntu-2404 | $0.0022 | per minute, rounded up | 321 | $0.0154 | 49.6 | 28.8 | 7.5 | 40.6 | 170 | 28.8 | 31.0 | 6.5 | 4.2 | 4.5 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404-arm | $0.005 | per minute, rounded up | 588 | $0.0550 | 95.3 | 67.9 | 12.9 | 61.3 | 306 | 52.3 | 13.0 | 12.5 | 4.5 | 4.2 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04-arm | $0.008 | per minute, rounded up | 593 | $0.0880* | 64.6 | 40.6 | 9.5 | 48.2 | 201 | 207 | 6.0 | 20.1 | 10.4 | 5.1 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4-arm | $0.0025 | per minute, rounded up | 768 | $0.0350 | 132 | 73.6 | 17.4 | 79.8 | 356 | 76.3 | 26.0 | 33.1 | 17.1 | 11.5 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu-arm | $0.006 | per second | – | – | 50.7 | 29.4 | 7.4 | 38.3 | 165 | – | 149 | 19.9 | 9.7 | 4.0 |

\* Compute cost only. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## macOS

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Groundbox](https://groundbox.dev/) | groundbox-macos | $0.05 | per second | 28.5 | $0.0242 | 13.7 | – | 2.3 | 12.5 | – | – | 10.0 | 6.6 | 3.0 | 4.6 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-macos-26 | $0.03 | per minute, rounded up | 30.8 | $0.0300* | 15.5 | – | 2.6 | 12.8 | – | – | 28.0 | 17.6 | 6.1 | 6.7 |
| [Instabox](https://instabox.sh/) | instabox-macos | $0.04 | per minute, rounded up | 32.1 | $0.0400* | 16.9 | – | 3.4 | 12.2 | – | – | 13.0 | 3.6 | 19.5 | 11.6 |
| [Avrea](https://avrea.com/) | avrea-macos-26-8-vcpu | $0.08 | per second | 32.5 | $0.0440 | 16.5 | – | 2.8 | 13.1 | – | – | 31.0 | 4.0 | 2.6 | 2.3 |
| [Luxor](https://luxor.ai/) | luxor-macos-26-small | $0.08 | per second | 35.1 | $0.0480 | 18.4 | – | 2.9 | 13.8 | – | – | 13.0 | 4.1 | 2.8 | 3.3 |
| [WarpBuild](https://www.warpbuild.com/) | warp-macos-26-arm64-6x | $0.08 | per minute, rounded up | 35.3 | $0.0800 | 18.3 | – | 3.3 | 13.8 | – | – | 5.0 | 4.0 | 2.0 | 2.4 |
| [Tuist](https://tuist.dev/) | tuist-macos | $0.05 | per second | 36.1 | $0.0308 | 19.2 | – | 3.2 | 14.5 | – | – | 8.0 | 3.0 | 2.8 | 2.9 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-6vcpu-macos-26 | $0.08 | per minute, rounded up | 37.9 | $0.0800 | 19.9 | – | 3.4 | 14.6 | – | – | 33.0 | 2.7 | 4.0 | 2.6 |
| [Depot](https://depot.dev/) | depot-macos-26 | $0.08 | per second | 40.1 | $0.0547* | 20.9 | – | 3.7 | 15.6 | – | – | 1,813 | 17.2 | 4.1 | 4.5 |
| [GitHub](https://github.com/features/actions) | macos-26 | $0.062 | per minute, rounded up | 179 | $0.1860 | 111 | – | 22.2 | 46.0 | – | – | 612 | 11.4 | 28.3 | 16.4 |

\* Compute cost only. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. Instabox: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.

## Questions

### Which GitHub Actions runner is the fastest?

On Linux x64, Coreload (16 GB) had the fastest CI total, 198 s, ahead of RunsOn (211 s) and Tuist (216 s). On Linux arm64, Avrea had the fastest CI total, 220 s, ahead of RunsOn (239 s) and WarpBuild (257 s). On macOS, Groundbox had the fastest CI total, 29 s, ahead of Bitrise (31 s) and Instabox (32 s). The CI total is a CI job (a Redis build with make -j, PostHog's lint and ty type check, and Zod's test suite run back to back) plus a cold and a cached Plausible Docker build; Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Times are the median of three runs.

### Which GitHub Actions runner is the cheapest?

On Linux x64, Coreload (8 GB) was the cheapest pay-as-you-go runner at $0.0080 for the CI total, against $0.1440 for GitHub. Homemade's compute cost was lower, at $0.0035, but extra costs apply: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. On Linux arm64, FlameWill was the cheapest pay-as-you-go runner at $0.0154 for the CI total, against $0.0888 for Avrea. RunsOn's compute cost was lower, at $0.0087, but extra costs apply: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute. On macOS, Groundbox was the cheapest pay-as-you-go runner at $0.0242 for the CI total, against $0.1860 for GitHub. Costs use each provider's list price and how it rounds a job's duration; providers that need a plan or charge other fees are listed but not ranked cheapest.

### Which runner providers are compared?

Linux x64: Archil, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat. Linux arm64: Avrea, Blacksmith, Depot, FlameWill, GitHub, Groundbox, RunsOn, Ubicloud and WarpBuild. macOS: Avrea, Bitrise, Blacksmith, Depot, GitHub, Groundbox, Instabox, Luxor, Tuist and WarpBuild. Linux runners are each provider's 4 vCPU size on Ubuntu 24.04; Macs are each provider's smallest Apple Silicon size on macOS 26.

### How are the runners benchmarked?

Every runner runs the same script at the same moment, three times: sysbench CPU and memory tests after a warm-up, fio sequential, 4k random and fsync disk tests, a 10-second sustained download test, package installs, a 1 GB actions/cache save and restore, a cold and a cached build of Plausible's Docker image, a Redis build, PostHog's lint and type check, and Zod's tests. Queue time comes from the GitHub API. The site shows each metric's median and the spread across runs.

### Why do some runners cost more for short jobs?

Archil, Bitrise, Blacksmith, FlameWill, GitHub, Instabox, Latchkey, Monk CI, Namespace, Ubicloud, WarpBuild and WarpBuild (xfast) bill by the minute, rounding every job up, so a 25-second job is charged as a full minute. Per-second providers charge only for the time used, which makes a large difference for short jobs.

### Which runners are faster than GitHub's own runners?

On Linux x64, GitHub's ubuntu-24.04 took 612 s. Faster: Coreload (16 GB) 3.1×, RunsOn 2.9×, Tuist 2.8×, Luxor 2.8×, Avrea (16 GB) 2.6×, Avrea (8 GB) 2.6×, Jog (Max) 2.6×, Coreload (8 GB) 2.6×, Checklane 2.5×, Groundbox 2.5×, Namespace 2.3×, Ubicloud 2.2×, Depot 2.2×, WarpBuild (xfast) 2.1×, boat 2.1×, Blacksmith 2.0×, WarpBuild 2.0×, Buildkite 2.0×, Beam 1.8×, Jog 1.7×, Homemade 1.6×, Celesto 1.3×, Run Cloud 1.3×, RunJob 1.1× and Latchkey 1.1×. About the same: Instabox. Slower: Runloft. On Linux arm64, GitHub's ubuntu-24.04-arm took 593 s. Faster: Avrea 2.7×, RunsOn 2.5×, WarpBuild 2.3×, Depot 2.0× and FlameWill 1.8×. About the same: Blacksmith. Slower: Ubicloud. On macOS, GitHub's macos-26 took 179 s. Faster: Groundbox 6.3×, Bitrise 5.8×, Instabox 5.6×, Avrea 5.5×, Luxor 5.1×, WarpBuild 5.1×, Tuist 4.9×, Blacksmith 4.7× and Depot 4.5×. Each figure is how many times faster the runner ran the CI total than GitHub's runner on the same platform.

### Is GitHub's arm64 runner faster than its x64 runner?

Yes: ubuntu-24.04-arm ran the CI total in 593 s against 612 s on ubuntu-24.04, 1.0× as fast. Zod's tests: 64.6 s on arm64, 65.6 s on x64. PostHog's lint: 9.5 s on arm64, 12.3 s on x64. The Redis build: 48.2 s on arm64, 60.5 s on x64. Both are GitHub's standard 4 vCPU Linux runners on Ubuntu 24.04.

### What is the fastest and cheapest macOS runner for GitHub Actions?

Groundbox was both the fastest Mac, running the CI total in 29 s, and the cheapest pay-as-you-go one, at $0.0242 for the CI total. GitHub's macos-26 took 179 s and $0.1860. Each Mac is the provider's smallest Apple Silicon size on macOS 26.

### Which GitHub Actions runner builds Docker images fastest?

The Docker test builds Plausible Analytics' production image, an Elixir release with npm-built assets, from scratch with buildx, then rebuilds it after a source change on a fresh runner, using each provider's own Docker layer cache where it has one. On Linux x64, Coreload (16 GB) built it fastest, in 103 s, ahead of RunsOn (106 s) and Tuist (111 s), and Buildkite rebuilt it fastest from cache, in 7 s. On Linux arm64, Avrea built it fastest, in 115 s, ahead of RunsOn (121 s) and WarpBuild (127 s), and RunsOn rebuilt it fastest from cache, in 26 s.

### Which GitHub Actions runner starts jobs fastest?

On Linux x64, Depot (3 s), GitHub (4 s) and Groundbox (8 s) started jobs soonest. On Linux arm64, Depot (3 s), GitHub (6 s) and Avrea (13 s) started jobs soonest. On macOS, WarpBuild (5 s), Tuist (8 s) and Groundbox (10 s) started jobs soonest. Queue time is from the job being created to a runner picking it up, from the GitHub API.

### How often are the results updated?

The benchmark runs daily on GitHub Actions and the code is open source. These results were updated on 23 December 2026, covering 35 providers.

## Links

- [Interactive results](https://runnersbench.com/): tables, price and speed chart, leaderboards and comparisons
- [Markdown report](https://runnersbench.com/report.md): every metric, including the hardware tests, with ranges
- [data.json](https://runnersbench.com/data.json): per-runner medians, ranges, specs and prices
- [history.json](https://runnersbench.com/history.json): each runner's median from every daily run
- [results.json](https://runnersbench.com/results.json): every raw sample
- [About](https://runnersbench.com/about), [Contact](https://runnersbench.com/contact) and [Privacy](https://runnersbench.com/privacy)
- [Source and methodology](https://github.com/lockyer-labs/runnersbench): the benchmark script, workflow and provider list
