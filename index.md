# runnersbench

> Independent, open-source benchmarks of 37 GitHub Actions runner providers (Archil, Avrea, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Coreload Lite, Depot, FlameWill, GitHub, Groundbox, Heaven, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat), run side by side on 4 vCPU Linux x64 and arm64 runners and each provider's smallest Apple Silicon Mac. Results are refreshed daily; these were updated on 2 January 2027.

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
| [Coreload (16 GB)](https://coreload.com/) | coreload-fast-4core-4thread-16gb | $0.004 | per second | 199 | $0.0133 | 28.7 | 17.0 | 4.5 | 21.5 | 103 | 26.0 | 9.0 | 2.7 | 3.5 | 1.6 |
| [Jog (Max)](https://usejog.com/) | jog-max-4vcpu | $0.0048 | per second | 202 | $0.0162 | 30.4 | 17.4 | 4.9 | 22.6 | 102 | 25.0 | 4.0 | 2.9 | 1.6 | 1.8 |
| [Namespace](https://namespace.so/) | nscloud-ubuntu-24.04-amd64-4x8 | $0.004 | per minute, rounded up after 15 s, 1 min minimum | 203 | $0.0200 | 30.6 | 18.1 | 4.8 | 24.6 | 102 | 24.1 | 4.0 | 243 | 4.4 | 4.1 |
| [Luxor](https://luxor.ai/) | luxor-ubuntu-medium-4c-8g | $0.008 | per second | 204 | $0.0273 | 32.4 | 18.9 | 4.9 | 22.4 | 105 | 20.9 | 6.0 | 2.8 | 1.4 | 2.2 |
| [Coreload Lite](https://coreload.com/) | coreload-lite-4vcpu-8gb | $0.001 | per second | 205 | $0.0035 | 29.8 | 21.3 | 4.5 | 21.8 | 105 | 25.9 | 9.0 | 2.7 | 3.4 | 1.7 |
| [WarpBuild (xfast)](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-2x-xfast | $0.006 | per minute, rounded up | 207 | $0.0300 | 31.0 | 16.6 | 4.9 | 23.5 | 102 | 31.6 | 6.0 | 4.3 | 1.5 | 2.3 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-x64/env=bench | $0.0027 | per second, 1 min minimum | 208 | $0.0111* | 32.1 | 19.3 | 4.8 | 26.3 | 104 | 22.1 | 14.0 | 4.6 | 1.3 | 2.1 |
| [Avrea (16 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu | $0.008 | per second | 208 | $0.0279 | 31.9 | 16.4 | 5.0 | 24.4 | 109 | 22.5 | 6.0 | 2.8 | 1.6 | 1.8 |
| [Avrea (8 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu-8gb | $0.006 | per second | 210 | $0.0212 | 30.6 | 19.4 | 5.0 | 23.4 | 108 | 22.3 | 6.0 | 2.9 | 1.7 | 1.9 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404 | $0.008 | per minute, rounded up | 210 | $0.0400 | 30.9 | 18.4 | 5.0 | 24.0 | 108 | 20.7 | 7.0 | 18.8 | 2.1 | 2.0 |
| [Tuist](https://tuist.dev/) | tuist-linux-large | $0.0048 | per second | 225 | $0.0181 | 35.4 | 18.7 | 5.1 | 25.5 | 114 | 29.2 | 9.0 | 2.7 | 1.4 | 2.1 |
| [Checklane](https://checklane.sh/) | checklane-4vcpu-ubuntu-2404 | $0.004 | per second | 229 | $0.0153 | 32.6 | 16.2 | 5.2 | 23.0 | 123 | 25.0 | 7.0 | 3.1 | 1.9 | 1.4 |
| [Coreload (8 GB)](https://coreload.com/) | coreload-fast-2core-4thread-8gb | $0.002 | per second | 235 | $0.0079 | 35.6 | 20.3 | 6.0 | 30.5 | 116 | 27.8 | 9.0 | 2.6 | 3.4 | 1.5 |
| [Jog](https://usejog.com/) | jog-4vcpu | $0.0024 | per second | 241 | $0.0097 | 35.8 | 20.4 | 5.7 | 25.4 | 123 | 28.9 | 4.0 | 2.5 | 3.9 | 3.6 |
| [Beam](https://www.beam.cloud/) | beam-4vcpu-ubuntu-2404 | $0.006 | per second | 242 | $0.0243 | 33.0 | 19.2 | 5.1 | 27.5 | 135 | 23.5 | 15.0 | 6.3 | 11.1 | 4.2 |
| [Heaven](https://heaven.dev/) | heaven-medium | $0.00054 | per second | 249 | $0.0023 | 32.9 | 18.8 | 5.2 | 23.9 | 122 | 45.3 | 8.0 | 3.1 | 23.8 | 14.3 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-4 | $0.012 | per second | 254 | $0.0512* | 37.2 | 23.4 | 5.7 | 27.3 | 131 | 26.6 | 2.0 | 3.3 | 1.6 | 2.0 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-4x | $0.008 | per minute, rounded up | 254 | $0.0480 | 35.7 | 19.7 | 5.8 | 25.5 | 138 | 29.9 | 6.0 | 4.8 | 1.5 | 2.3 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu | $0.007 | per second | 262 | $0.0308 | 34.2 | 18.0 | 5.4 | 24.9 | 136 | 33.7 | 6.0 | 5.4 | 1.9 | 3.2 |
| [StarSling](https://starsling.dev/) | starsling-ubuntu-24.04 | $0.008 | per second | 267 | $0.0359 | 31.7 | 20.2 | 5.0 | 22.6 | 146 | 36.7 | 8.0 | 7.9 | 28.3 | 7.4 |
| [boat](https://boat.dev/) | boat | $0.0035 | per second | 285 | $0.0167* | 37.6 | 22.5 | 5.7 | 26.5 | 159 | 33.6 | 6.0 | 6.5 | 2.0 | 4.4 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4 | $0.004 | per minute, rounded up | 286 | $0.0240 | 42.5 | 26.1 | 7.0 | 34.2 | 138 | 36.1 | 12.0 | 10.8 | 11.5 | 10.8 |
| [Buildkite](https://buildkite.com/) | buildkite-linux-amd64-4x16 | $0.016 | per second | 310 | $0.0829* | 36.2 | 23.5 | 6.3 | 26.6 | 211 | 6.6 | 9.4 | 7.7 | 7.8 | 6.4 |
| [Monk CI](https://monkci.com/) | monkci-ubuntu-24.04-4 | $0.008 | per minute, rounded up | 317 | $0.0560* | 46.8 | 30.9 | 8.3 | 40.4 | 149 | 42.5 | 45.0 | 14.0 | 12.9 | 38.0 |
| [Archil](https://archil.com/) | archil-ubuntu-24.04-4cpu | $0.009 | per minute, rounded up | 322 | $0.0540* | 43.1 | 29.9 | 6.2 | 30.6 | 154 | 54.1 | 7.0 | 7.5 | 20.7 | 5.6 |
| [Instabox](https://instabox.sh/) | instabox-medium | $0.000567 | per second | 352 | $0.0033* | 43.4 | 29.7 | 6.5 | 30.0 | 168 | 52.7 | 12.0 | 7.7 | 16.1 | 7.2 |
| [Celesto](https://celesto.ai/) | celesto-large | $0.00133333 | per second | 386 | $0.0086 | 60.1 | 30.1 | 9.0 | 37.5 | 231 | 53.3 | 9.0 | 2.9 | 4.4 | 5.7 |
| [Homemade](https://homemade.dev/) | homemade-small | $0.00054 | per second | 393 | $0.0036* | 50.9 | 36.3 | 7.9 | 38.8 | 214 | 43.4 | 6.0 | 9.5 | 4.5 | 4.8 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04 | $0.012 | per minute, rounded up | 458 | $0.1080* | 64.4 | 41.4 | 11.8 | 59.3 | 216 | 61.1 | 3.0 | 15.4 | 8.3 | 5.5 |
| [Run Cloud](https://run.cloud/) | runcloud-standard-4 | $0.00138888 | per second | 475 | $0.0110 | 42.5 | 24.1 | 6.5 | 28.5 | 160 | 207 | 13.0 | 4.1 | 69.0 | 36.8 |
| [RunJob](https://runjob.eu/) | puzl-ubuntu-24.04 | – | per second | 492 | – | 49.4 | 25.1 | 5.7 | 27.6 | 291 | 88.4 | 13.0 | 25.9 | 23.3 | 8.0 |
| [Latchkey](https://latchkey.dev/) | latchkey-medium | $0.005 | per minute, rounded up | 526 | $0.0550* | 75.2 | 48.1 | 13.6 | 85.5 | 244 | 62.8 | 51.0 | 33.3 | 5.7 | 4.0 |
| [Runloft](https://runloft.dev/) | runloft-ubuntu-24.04-4cpu | $0.006 | per second | 528 | $0.0530 | 68.1 | 49.3 | 10.6 | 47.1 | 240 | 55.9 | 9.0 | 8.5 | 7.5 | 6.3 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-linux-x64 | $0.0125 | per minute, rounded up | – | – | 48.6 | 27.9 | 7.9 | 41.7 | 165 | – | 20.0 | 10.3 | 3.9 | 7.1 |
| [CircleCI](https://circleci.com/) | circleci-linux-x86-large | $0.012 | per second | – | – | 73.8 | 45.6 | 14.5 | 62.4 | – | – | 1.6 | 14.8 | 3.3 | 3.5 |

\* Compute cost only. Archil: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. boat: Needs a plan from $20 a month, which comes back as CI and VM time. Buildkite: 4 vCPU hosted agents need the Pro plan, $30 per active user a month. CircleCI: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. Homemade: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. Instabox: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. Latchkey: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month. Monk CI: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Linux arm64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Avrea](https://avrea.com/) | avrea-ubuntu-24.04-arm-4-vcpu | $0.024 | per second | 191 | $0.0772 | 23.0 | 13.3 | 3.7 | 19.1 | 109 | 22.4 | 9.0 | 3.9 | 2.1 | 2.2 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu-arm | $0.006 | per second | 227 | $0.0229 | 24.0 | 16.5 | 3.9 | 20.0 | 115 | 36.2 | 14.0 | 17.3 | 1.9 | 2.6 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-arm64/env=bench | $0.0019 | per second, 1 min minimum | 245 | $0.0089* | 39.3 | 20.5 | 5.6 | 32.9 | 124 | 25.9 | 13.0 | 4.9 | 1.7 | 2.1 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-arm64-4x | $0.006 | per minute, rounded up | 246 | $0.0300 | 37.0 | 22.8 | 5.4 | 29.3 | 119 | 32.9 | 18.0 | 16.1 | 3.9 | 2.3 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-arm-4 | $0.012 | per second | 282 | $0.0566* | 38.1 | 21.9 | 5.5 | 30.0 | 156 | 31.3 | 3.0 | 3.7 | 2.2 | 2.2 |
| [FlameWill](https://flamewill.com/) | flamewill-4vcpu-16gb-ubuntu-2404 | $0.0022 | per minute, rounded up | 334 | $0.0154 | 51.0 | 31.4 | 7.7 | 40.4 | 169 | 28.1 | 27.0 | 5.8 | 4.3 | 4.6 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04-arm | $0.008 | per minute, rounded up | 420 | $0.0640* | 64.4 | 42.4 | 9.6 | 47.8 | 211 | 51.0 | 6.0 | 25.3 | 7.1 | 4.7 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404-arm | $0.005 | per minute, rounded up | 540 | $0.0500 | 86.5 | 58.4 | 11.2 | 52.0 | 287 | 47.0 | 10.0 | 14.5 | 4.9 | 4.2 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4-arm | $0.0025 | per minute, rounded up | 707 | $0.0350 | 111 | 64.6 | 15.6 | 73.0 | 365 | 69.9 | 19.0 | 34.2 | 13.6 | 11.2 |

\* Compute cost only. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## macOS

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Bitrise](https://bitrise.io/) | bitrise-runner-macos-26 | $0.03 | per minute, rounded up | 30.6 | $0.0300* | 15.4 | – | 2.6 | 12.7 | – | – | 29.0 | 17.5 | 5.1 | 5.9 |
| [Tuist](https://tuist.dev/) | tuist-macos | $0.05 | per second | 30.9 | $0.0258 | 15.5 | – | 2.5 | 12.9 | – | – | 18.0 | 2.5 | 28.6 | 7.7 |
| [Instabox](https://instabox.sh/) | instabox-macos | $0.04 | per minute, rounded up | 32.1 | $0.0400* | 16.3 | – | 3.7 | 12.1 | – | – | 8.0 | 3.5 | 19.2 | 11.4 |
| [Avrea](https://avrea.com/) | avrea-macos-26-8-vcpu | $0.08 | per second | 32.5 | $0.0440 | 16.5 | – | 2.8 | 13.1 | – | – | 21.0 | 4.1 | 2.7 | 2.4 |
| [Groundbox](https://groundbox.dev/) | groundbox-macos | $0.05 | per second | 33.6 | $0.0283 | 17.4 | – | 2.6 | 13.6 | – | – | 35.0 | 6.2 | 4.4 | 15.7 |
| [WarpBuild](https://www.warpbuild.com/) | warp-macos-26-arm64-6x | $0.08 | per minute, rounded up | 36.5 | $0.0800 | 18.3 | – | 3.4 | 13.8 | – | – | 5.0 | 4.1 | 1.6 | 2.3 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-6vcpu-macos-26 | $0.08 | per minute, rounded up | 41.9 | $0.0800 | 22.1 | – | 3.7 | 15.9 | – | – | 33.0 | 5.5 | 4.0 | 2.8 |
| [Luxor](https://luxor.ai/) | luxor-macos-26-small | $0.08 | per second | 42.7 | $0.0573 | 22.1 | – | 3.9 | 16.6 | – | – | 14.0 | 2.5 | 3.2 | 3.9 |
| [Depot](https://depot.dev/) | depot-macos-26 | $0.08 | per second | 45.9 | $0.0613* | 26.0 | – | 4.4 | 15.6 | – | – | 8.0 | 12.4 | 4.1 | 4.6 |
| [GitHub](https://github.com/features/actions) | macos-26 | $0.062 | per minute, rounded up | 147 | $0.1860 | 87.0 | – | 19.7 | 40.1 | – | – | 4.0 | 8.4 | 16.2 | 12.0 |

\* Compute cost only. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. Instabox: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.

## Questions

### Which GitHub Actions runner is the fastest?

On Linux x64, Coreload (16 GB) had the fastest CI total, 199 s, ahead of Jog (Max) (202 s) and Namespace (203 s). On Linux arm64, Avrea had the fastest CI total, 191 s, ahead of Groundbox (227 s) and RunsOn (245 s). On macOS, Bitrise had the fastest CI total, 31 s, ahead of Tuist (31 s) and Instabox (32 s). The CI total is a CI job (a Redis build with make -j, PostHog's lint and ty type check, and Zod's test suite run back to back) plus a cold and a cached Plausible Docker build; Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Times are the median of three runs.

### Which GitHub Actions runner is the cheapest?

On Linux x64, Heaven was the cheapest pay-as-you-go runner at $0.0023 for the CI total, against $0.1080 for GitHub. On Linux arm64, FlameWill was the cheapest pay-as-you-go runner at $0.0154 for the CI total, against $0.0772 for Avrea. RunsOn's compute cost was lower, at $0.0089, but extra costs apply: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute. On macOS, Tuist was the cheapest pay-as-you-go runner at $0.0258 for the CI total, against $0.1860 for GitHub. Costs use each provider's list price and how it rounds a job's duration; providers that need a plan or charge other fees are listed but not ranked cheapest.

### Which runner providers are compared?

Linux x64: Archil, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Coreload Lite, Depot, GitHub, Groundbox, Heaven, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat. Linux arm64: Avrea, Blacksmith, Depot, FlameWill, GitHub, Groundbox, RunsOn, Ubicloud and WarpBuild. macOS: Avrea, Bitrise, Blacksmith, Depot, GitHub, Groundbox, Instabox, Luxor, Tuist and WarpBuild. Linux runners are each provider's 4 vCPU size on Ubuntu 24.04; Macs are each provider's smallest Apple Silicon size on macOS 26.

### How are the runners benchmarked?

Every runner runs the same script at the same moment, three times: sysbench CPU and memory tests after a warm-up, fio sequential, 4k random and fsync disk tests, a 10-second sustained download test, package installs, a 1 GB actions/cache save and restore, a cold and a cached build of Plausible's Docker image, a Redis build, PostHog's lint and type check, and Zod's tests. Queue time comes from the GitHub API. The site shows each metric's median and the spread across runs.

### Why do some runners cost more for short jobs?

Archil, Bitrise, Blacksmith, FlameWill, GitHub, Instabox, Latchkey, Monk CI, Namespace, Ubicloud, WarpBuild and WarpBuild (xfast) bill by the minute, rounding every job up, so a 25-second job is charged as a full minute. Per-second providers charge only for the time used, which makes a large difference for short jobs.

### Which runners are faster than GitHub's own runners?

On Linux x64, GitHub's ubuntu-24.04 took 458 s. Faster: Coreload (16 GB) 2.3×, Jog (Max) 2.3×, Namespace 2.3×, Luxor 2.2×, Coreload Lite 2.2×, WarpBuild (xfast) 2.2×, RunsOn 2.2×, Avrea (16 GB) 2.2×, Avrea (8 GB) 2.2×, Blacksmith 2.2×, Tuist 2.0×, Checklane 2.0×, Coreload (8 GB) 2.0×, Jog 1.9×, Beam 1.9×, Heaven 1.8×, Depot 1.8×, WarpBuild 1.8×, Groundbox 1.7×, StarSling 1.7×, boat 1.6×, Ubicloud 1.6×, Buildkite 1.5×, Monk CI 1.4×, Archil 1.4×, Instabox 1.3×, Celesto 1.2× and Homemade 1.2×. About the same: Run Cloud. Slower: RunJob, Latchkey and Runloft. On Linux arm64, GitHub's ubuntu-24.04-arm took 420 s. Faster: Avrea 2.2×, Groundbox 1.9×, RunsOn 1.7×, WarpBuild 1.7×, Depot 1.5× and FlameWill 1.3×. Slower: Blacksmith and Ubicloud. On macOS, GitHub's macos-26 took 147 s. Faster: Bitrise 4.8×, Tuist 4.8×, Instabox 4.6×, Avrea 4.5×, Groundbox 4.4×, WarpBuild 4.0×, Blacksmith 3.5×, Luxor 3.4× and Depot 3.2×. Each figure is how many times faster the runner ran the CI total than GitHub's runner on the same platform.

### Is GitHub's arm64 runner faster than its x64 runner?

Yes: ubuntu-24.04-arm ran the CI total in 420 s against 458 s on ubuntu-24.04, 1.1× as fast. Zod's tests: 64.4 s on arm64, 64.4 s on x64. PostHog's lint: 9.6 s on arm64, 11.8 s on x64. The Redis build: 47.8 s on arm64, 59.3 s on x64. Both are GitHub's standard 4 vCPU Linux runners on Ubuntu 24.04.

### What is the fastest and cheapest macOS runner for GitHub Actions?

Bitrise had the fastest CI total on macOS, in 31 s, and Tuist was the cheapest pay-as-you-go Mac at $0.0258 for the CI total. GitHub's macos-26 took 147 s and $0.1860. Each Mac is the provider's smallest Apple Silicon size on macOS 26.

### Which GitHub Actions runner builds Docker images fastest?

The Docker test builds Plausible Analytics' production image, an Elixir release with npm-built assets, from scratch with buildx, then rebuilds it after a source change on a fresh runner, using each provider's own Docker layer cache where it has one. On Linux x64, WarpBuild (xfast) built it fastest, in 102 s, ahead of Namespace (102 s) and Jog (Max) (102 s), and Buildkite rebuilt it fastest from cache, in 7 s. On Linux arm64, Avrea built it fastest, in 109 s, ahead of Groundbox (115 s) and WarpBuild (119 s), and Avrea rebuilt it fastest from cache, in 22 s.

### Which GitHub Actions runner starts jobs fastest?

On Linux x64, CircleCI (2 s), Depot (2 s) and GitHub (3 s) started jobs soonest. On Linux arm64, Depot (3 s), GitHub (6 s) and Avrea (9 s) started jobs soonest. On macOS, GitHub (4 s), WarpBuild (5 s) and Depot (8 s) started jobs soonest. Queue time is from the job being created to a runner picking it up, from the GitHub API.

### How often are the results updated?

The benchmark runs daily on GitHub Actions and the code is open source. These results were updated on 2 January 2027, covering 37 providers.

## Links

- [Interactive results](https://runnersbench.com/): tables, price and speed chart, leaderboards and comparisons
- [Markdown report](https://runnersbench.com/report.md): every metric, including the hardware tests, with ranges
- [data.json](https://runnersbench.com/data.json): per-runner medians, ranges, specs and prices
- [history.json](https://runnersbench.com/history.json): each runner's median from every daily run
- [results.json](https://runnersbench.com/results.json): every raw sample
- [About](https://runnersbench.com/about), [Contact](https://runnersbench.com/contact) and [Privacy](https://runnersbench.com/privacy)
- [Source and methodology](https://github.com/lockyer-labs/runnersbench): the benchmark script, workflow and provider list
