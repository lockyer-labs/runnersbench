# runnersbench

> Independent, open-source benchmarks of 35 GitHub Actions runner providers (Archil, Avrea, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, FlameWill, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat), run side by side on 4 vCPU Linux x64 and arm64 runners and each provider's smallest Apple Silicon Mac. Results are refreshed daily; these were updated on 21 December 2026.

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
| [Coreload (16 GB)](https://coreload.com/) | coreload-fast-4core-4thread-16gb | $0.004 | per second | 199 | $0.0133 | 28.7 | 17.1 | 4.4 | 21.5 | 102 | 25.0 | 10.0 | 2.6 | 1.5 | 3.4 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-x64/env=bench | $0.0027 | per second, 1 min minimum | 210 | $0.0112* | 32.2 | 19.7 | 4.9 | 26.5 | 104 | 23.2 | 21.0 | 4.4 | 1.3 | 2.1 |
| [Luxor](https://luxor.ai/) | luxor-ubuntu-medium-4c-8g | $0.008 | per second | 215 | $0.0289 | 32.9 | 20.2 | 5.7 | 23.1 | 111 | 21.7 | 7.0 | 3.2 | 1.5 | 2.4 |
| [Namespace](https://namespace.so/) | nscloud-ubuntu-24.04-amd64-4x8 | $0.004 | per minute, rounded up after 15 s, 1 min minimum | 219 | $0.0200 | 30.8 | 17.4 | 4.8 | 22.7 | 115 | 30.0 | 6.0 | 38.9 | 4.7 | 4.4 |
| [Tuist](https://tuist.dev/) | tuist-linux-large | $0.0048 | per second | 222 | $0.0179 | 30.7 | 15.6 | 4.4 | 21.9 | 122 | 27.0 | 11.5 | 2.9 | 1.6 | 1.6 |
| [Avrea (8 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu-8gb | $0.006 | per second | 226 | $0.0227 | 33.7 | 19.1 | 5.0 | 25.8 | 113 | 24.5 | 13.0 | 3.3 | 1.7 | 1.9 |
| [Jog (Max)](https://usejog.com/) | jog-max-4vcpu | $0.0048 | per second | 229 | $0.0185 | 32.2 | 17.8 | 5.1 | 24.5 | 123 | 28.5 | 18.0 | 3.2 | 2.2 | 14.4 |
| [Avrea (16 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu | $0.008 | per second | 229 | $0.0308 | 33.0 | 18.6 | 5.1 | 27.3 | 120 | 24.6 | 13.0 | 4.1 | 1.8 | 2.0 |
| [Coreload (8 GB)](https://coreload.com/) | coreload-fast-2core-4thread-8gb | $0.002 | per second | 237 | $0.0080 | 36.2 | 22.0 | 6.1 | 29.5 | 115 | 28.7 | 10.0 | 2.5 | 1.6 | 3.5 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404 | $0.008 | per minute, rounded up | 245 | $0.0480 | 33.7 | 18.8 | 5.1 | 25.1 | 135 | 21.7 | 8.0 | 21.7 | 2.2 | 2.1 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-4 | $0.012 | per second | 252 | $0.0506* | 35.0 | 19.8 | 5.4 | 27.4 | 126 | 38.2 | 2.0 | 3.3 | 2.1 | 3.7 |
| [Jog](https://usejog.com/) | jog-4vcpu | $0.0024 | per second | 257 | $0.0104 | 37.7 | 19.5 | 5.5 | 26.0 | 138 | 35.2 | 23.0 | 5.1 | 2.4 | 15.2 |
| [WarpBuild (xfast)](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-2x-xfast | $0.006 | per minute, rounded up | 292 | $0.0360 | 45.5 | 26.9 | 6.9 | 30.6 | 154 | 34.6 | 9.0 | 7.1 | 2.2 | 3.0 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu | $0.007 | per second | 292 | $0.0343 | 43.6 | 24.6 | 5.8 | 28.6 | 162 | 29.0 | 6.0 | 5.1 | 1.9 | 2.9 |
| [boat](https://boat.dev/) | boat | $0.0035 | per second | 293 | $0.0171* | 40.9 | 23.6 | 5.9 | 27.3 | 162 | 33.1 | 8.0 | 3.5 | 2.9 | 8.6 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-4x | $0.008 | per minute, rounded up | 302 | $0.0560 | 49.1 | 26.5 | 8.1 | 37.4 | 144 | 34.4 | 8.0 | 6.7 | 2.0 | 2.7 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4 | $0.004 | per minute, rounded up | 303 | $0.0280 | 53.2 | 30.2 | 7.6 | 38.5 | 138 | 34.7 | 13.0 | 8.9 | 14.3 | 12.4 |
| [Buildkite](https://buildkite.com/) | buildkite-linux-amd64-4x16 | $0.016 | per second | 310 | $0.0829* | 36.2 | 23.5 | 6.3 | 26.6 | 211 | 6.6 | 9.4 | 7.7 | 7.8 | 6.4 |
| [Beam](https://www.beam.cloud/) | beam-4vcpu-ubuntu-2404 | $0.006 | per second | 339 | $0.0341 | 34.0 | 20.9 | 5.4 | 28.8 | 122 | 127 | 9.0 | 6.8 | 16.7 | 5.4 |
| [Checklane](https://checklane.sh/) | checklane-4vcpu-ubuntu-2404 | $0.004 | per second | 369 | $0.0247 | 46.2 | 34.7 | 7.6 | 34.8 | 220 | 29.4 | 9.0 | 3.7 | 3.1 | 2.8 |
| [Archil](https://archil.com/) | archil-ubuntu-24.04-4cpu | $0.009 | per minute, rounded up | 385 | $0.0720* | 38.5 | 28.1 | 6.3 | 28.4 | 134 | 147 | 9.0 | 8.2 | 19.9 | 5.7 |
| [Homemade](https://homemade.dev/) | homemade-small | $0.00054 | per second | 398 | $0.0036* | 52.4 | 37.6 | 10.3 | 39.2 | 220 | 42.3 | 10.0 | 10.3 | 5.6 | 7.9 |
| [Run Cloud](https://run.cloud/) | runcloud-standard-4 | $0.00138888 | per second | 431 | $0.0100 | 43.9 | 27.3 | 6.7 | 29.8 | 158 | 167 | 13.0 | 5.2 | 82.9 | 29.6 |
| [Celesto](https://celesto.ai/) | celesto-large | $0.00133333 | per second | 465 | $0.0104 | 68.2 | 42.6 | 11.3 | 42.3 | 240 | 42.6 | 11.0 | 3.6 | 5.1 | 6.4 |
| [Instabox](https://instabox.sh/) | instabox-medium | $0.000567 | per second | 485 | $0.0046* | 51.2 | 33.9 | 7.7 | 31.6 | 190 | 152 | 15.0 | 7.2 | 41.0 | 11.2 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04 | $0.012 | per minute, rounded up | 490 | $0.1260* | 55.8 | 35.6 | 10.3 | 56.2 | 242 | 64.7 | 3.0 | 23.3 | 6.6 | 4.3 |
| [RunJob](https://runjob.eu/) | puzl-ubuntu-24.04 | – | per second | 507 | – | 50.4 | 27.8 | 5.9 | 28.1 | 298 | 90.9 | 14.0 | 26.5 | 23.7 | 8.0 |
| [Latchkey](https://latchkey.dev/) | latchkey-medium | $0.005 | per minute, rounded up | 531 | $0.0550* | 75.4 | 48.8 | 13.7 | 87.0 | 245 | 62.7 | 49.0 | 46.5 | 6.3 | 5.6 |
| [Runloft](https://runloft.dev/) | runloft-ubuntu-24.04-4cpu | $0.006 | per second | 658 | $0.0659 | 80.7 | 48.9 | 12.0 | 49.9 | 275 | 66.0 | 804 | 14.6 | 8.7 | 14.5 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-linux-x64 | $0.0125 | per minute, rounded up | – | – | 49.6 | 30.3 | 8.5 | 43.2 | 157 | – | 29.0 | 11.0 | 4.9 | 7.5 |
| [CircleCI](https://circleci.com/) | circleci-linux-x86-large | $0.012 | per second | – | – | 74.6 | 45.4 | 14.7 | 63.3 | – | – | 1.1 | 17.7 | 3.4 | 3.9 |
| [Monk CI](https://monkci.com/) | monkci-ubuntu-24.04-4 | $0.008 | per minute, rounded up | – | – | 46.7 | 27.8 | 8.4 | 40.4 | 147 | – | 44.0 | 9.9 | 13.6 | 32.8 |
| [StarSling](https://starsling.dev/) | starsling-ubuntu-24.04 | $0.008 | per second | – | – | 30.1 | 19.3 | 4.7 | 22.1 | 141 | – | 8.0 | 7.9 | 4.4 | 5.1 |

\* Compute cost only. Archil: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. boat: Needs a plan from $20 a month, which comes back as CI and VM time. Buildkite: 4 vCPU hosted agents need the Pro plan, $30 per active user a month. CircleCI: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. Homemade: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. Instabox: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. Latchkey: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month. Monk CI: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Linux arm64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Avrea](https://avrea.com/) | avrea-ubuntu-24.04-arm-4-vcpu | $0.024 | per second | 194 | $0.0780 | 23.4 | 13.9 | 3.8 | 19.2 | 109 | 23.4 | 18.0 | 3.9 | 2.1 | 2.1 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-arm64/env=bench | $0.0019 | per second, 1 min minimum | 258 | $0.0092* | 37.4 | 19.6 | 5.5 | 32.1 | 135 | 27.5 | 17.0 | 5.7 | 1.6 | 2.1 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-arm64-4x | $0.006 | per minute, rounded up | 262 | $0.0360 | 39.4 | 23.0 | 5.5 | 30.6 | 131 | 33.6 | 8.0 | 17.7 | 4.3 | 2.2 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu-arm | $0.006 | per second | 269 | $0.0271 | 50.5 | 29.3 | 7.4 | 38.4 | 123 | 24.3 | 148 | 19.0 | 8.6 | 3.8 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-arm-4 | $0.012 | per second | 298 | $0.0600* | 39.2 | 26.3 | 5.6 | 30.5 | 159 | 40.6 | 3.0 | 4.5 | 2.2 | 4.4 |
| [FlameWill](https://flamewill.com/) | flamewill-4vcpu-16gb-ubuntu-2404 | $0.0022 | per minute, rounded up | 429 | $0.0198 | 56.5 | 36.0 | 7.9 | 43.0 | 251 | 35.9 | 37.0 | 101 | 6.3 | 6.9 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04-arm | $0.008 | per minute, rounded up | 518 | $0.0800* | 64.0 | 41.2 | 9.4 | 46.3 | 196 | 146 | 7.0 | 18.5 | 7.4 | 5.5 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404-arm | $0.005 | per minute, rounded up | 587 | $0.0550 | 89.6 | 56.6 | 11.8 | 52.5 | 321 | 51.4 | 12.0 | 11.4 | 4.6 | 4.3 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4-arm | $0.0025 | per minute, rounded up | 828 | $0.0400 | 139 | 80.8 | 18.0 | 83.1 | 427 | 72.4 | 75.0 | 32.7 | 16.3 | 12.4 |

\* Compute cost only. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## macOS

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Groundbox](https://groundbox.dev/) | groundbox-macos | $0.05 | per second | 29.8 | $0.0250 | 14.0 | – | 3.1 | 12.5 | – | – | 9.0 | 6.1 | 2.9 | 5.3 |
| [Instabox](https://instabox.sh/) | instabox-macos | $0.04 | per minute, rounded up | 32.1 | $0.0400* | 16.4 | – | 3.2 | 12.2 | – | – | 12.0 | 3.5 | 20.1 | 11.3 |
| [Avrea](https://avrea.com/) | avrea-macos-26-8-vcpu | $0.08 | per second | 32.6 | $0.0440 | 16.6 | – | 2.8 | 13.1 | – | – | 31.0 | 4.5 | 2.6 | 2.4 |
| [Tuist](https://tuist.dev/) | tuist-macos | $0.05 | per second | 35.9 | $0.0300 | 18.3 | – | 2.7 | 14.6 | – | – | 8.0 | 4.5 | 2.2 | 1.9 |
| [Luxor](https://luxor.ai/) | luxor-macos-26-small | $0.08 | per second | 39.2 | $0.0533 | 20.1 | – | 3.1 | 15.9 | – | – | 24.0 | 5.5 | 2.5 | 2.2 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-macos-26 | $0.03 | per minute, rounded up | 39.3 | $0.0300* | 20.4 | – | 3.3 | 15.4 | – | – | 26.0 | 21.1 | 5.0 | 7.5 |
| [WarpBuild](https://www.warpbuild.com/) | warp-macos-26-arm64-6x | $0.08 | per minute, rounded up | 40.6 | $0.0800 | 20.9 | – | 4.0 | 18.2 | – | – | 5.0 | 4.7 | 1.9 | 2.2 |
| [Depot](https://depot.dev/) | depot-macos-26 | $0.08 | per second | 41.0 | $0.0547* | 21.4 | – | 3.7 | 15.9 | – | – | 9.0 | 16.9 | 4.3 | 4.9 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-6vcpu-macos-26 | $0.08 | per minute, rounded up | 44.4 | $0.0800 | 25.5 | – | 3.6 | 15.2 | – | – | 30.0 | 2.8 | 4.8 | 3.6 |
| [GitHub](https://github.com/features/actions) | macos-26 | $0.062 | per minute, rounded up | 152 | $0.1860 | 96.2 | – | 18.6 | 37.6 | – | – | 12.0 | 9.0 | 18.8 | 12.2 |

\* Compute cost only. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. Instabox: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.

## Questions

### Which GitHub Actions runner is the fastest?

On Linux x64, Coreload (16 GB) had the fastest CI total, 199 s, ahead of RunsOn (210 s) and Luxor (215 s). On Linux arm64, Avrea had the fastest CI total, 194 s, ahead of RunsOn (258 s) and WarpBuild (262 s). On macOS, Groundbox had the fastest CI total, 30 s, ahead of Instabox (32 s) and Avrea (33 s). The CI total is a CI job (a Redis build with make -j, PostHog's lint and ty type check, and Zod's test suite run back to back) plus a cold and a cached Plausible Docker build; Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Times are the median of three runs.

### Which GitHub Actions runner is the cheapest?

On Linux x64, Coreload (8 GB) was the cheapest pay-as-you-go runner at $0.0080 for the CI total, against $0.1260 for GitHub. Homemade's compute cost was lower, at $0.0036, but extra costs apply: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. On Linux arm64, FlameWill was the cheapest pay-as-you-go runner at $0.0198 for the CI total, against $0.0800 for GitHub. RunsOn's compute cost was lower, at $0.0092, but extra costs apply: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute. On macOS, Groundbox was the cheapest pay-as-you-go runner at $0.0250 for the CI total, against $0.1860 for GitHub. Costs use each provider's list price and how it rounds a job's duration; providers that need a plan or charge other fees are listed but not ranked cheapest.

### Which runner providers are compared?

Linux x64: Archil, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat. Linux arm64: Avrea, Blacksmith, Depot, FlameWill, GitHub, Groundbox, RunsOn, Ubicloud and WarpBuild. macOS: Avrea, Bitrise, Blacksmith, Depot, GitHub, Groundbox, Instabox, Luxor, Tuist and WarpBuild. Linux runners are each provider's 4 vCPU size on Ubuntu 24.04; Macs are each provider's smallest Apple Silicon size on macOS 26.

### How are the runners benchmarked?

Every runner runs the same script at the same moment, three times: sysbench CPU and memory tests after a warm-up, fio sequential, 4k random and fsync disk tests, a 10-second sustained download test, package installs, a 1 GB actions/cache save and restore, a cold and a cached build of Plausible's Docker image, a Redis build, PostHog's lint and type check, and Zod's tests. Queue time comes from the GitHub API. The site shows each metric's median and the spread across runs.

### Why do some runners cost more for short jobs?

Archil, Bitrise, Blacksmith, FlameWill, GitHub, Instabox, Latchkey, Monk CI, Namespace, Ubicloud, WarpBuild and WarpBuild (xfast) bill by the minute, rounding every job up, so a 25-second job is charged as a full minute. Per-second providers charge only for the time used, which makes a large difference for short jobs.

### Which runners are faster than GitHub's own runners?

On Linux x64, GitHub's ubuntu-24.04 took 490 s. Faster: Coreload (16 GB) 2.5×, RunsOn 2.3×, Luxor 2.3×, Namespace 2.2×, Tuist 2.2×, Avrea (8 GB) 2.2×, Jog (Max) 2.1×, Avrea (16 GB) 2.1×, Coreload (8 GB) 2.1×, Blacksmith 2.0×, Depot 1.9×, Jog 1.9×, WarpBuild (xfast) 1.7×, Groundbox 1.7×, boat 1.7×, WarpBuild 1.6×, Ubicloud 1.6×, Buildkite 1.6×, Beam 1.4×, Checklane 1.3×, Archil 1.3×, Homemade 1.2×, Run Cloud 1.1× and Celesto 1.1×. About the same: Instabox and RunJob. Slower: Latchkey and Runloft. On Linux arm64, GitHub's ubuntu-24.04-arm took 518 s. Faster: Avrea 2.7×, RunsOn 2.0×, WarpBuild 2.0×, Groundbox 1.9×, Depot 1.7× and FlameWill 1.2×. Slower: Blacksmith and Ubicloud. On macOS, GitHub's macos-26 took 152 s. Faster: Groundbox 5.1×, Instabox 4.7×, Avrea 4.7×, Tuist 4.2×, Luxor 3.9×, Bitrise 3.9×, WarpBuild 3.8×, Depot 3.7× and Blacksmith 3.4×. Each figure is how many times faster the runner ran the CI total than GitHub's runner on the same platform.

### Is GitHub's arm64 runner faster than its x64 runner?

No: ubuntu-24.04-arm ran the CI total in 518 s against 490 s on ubuntu-24.04. Zod's tests: 64.0 s on arm64, 55.8 s on x64. PostHog's lint: 9.4 s on arm64, 10.3 s on x64. The Redis build: 46.3 s on arm64, 56.2 s on x64. Both are GitHub's standard 4 vCPU Linux runners on Ubuntu 24.04.

### What is the fastest and cheapest macOS runner for GitHub Actions?

Groundbox was both the fastest Mac, running the CI total in 30 s, and the cheapest pay-as-you-go one, at $0.0250 for the CI total. GitHub's macos-26 took 152 s and $0.1860. Each Mac is the provider's smallest Apple Silicon size on macOS 26.

### Which GitHub Actions runner builds Docker images fastest?

The Docker test builds Plausible Analytics' production image, an Elixir release with npm-built assets, from scratch with buildx, then rebuilds it after a source change on a fresh runner, using each provider's own Docker layer cache where it has one. On Linux x64, Coreload (16 GB) built it fastest, in 102 s, ahead of RunsOn (104 s) and Luxor (111 s), and Buildkite rebuilt it fastest from cache, in 7 s. On Linux arm64, Avrea built it fastest, in 109 s, ahead of Groundbox (123 s) and WarpBuild (131 s), and Avrea rebuilt it fastest from cache, in 23 s.

### Which GitHub Actions runner starts jobs fastest?

On Linux x64, CircleCI (1 s), Depot (2 s) and GitHub (3 s) started jobs soonest. On Linux arm64, Depot (3 s), GitHub (7 s) and WarpBuild (8 s) started jobs soonest. On macOS, WarpBuild (5 s), Tuist (8 s) and Depot (9 s) started jobs soonest. Queue time is from the job being created to a runner picking it up, from the GitHub API.

### How often are the results updated?

The benchmark runs daily on GitHub Actions and the code is open source. These results were updated on 21 December 2026, covering 35 providers.

## Links

- [Interactive results](https://runnersbench.com/): tables, price and speed chart, leaderboards and comparisons
- [Markdown report](https://runnersbench.com/report.md): every metric, including the hardware tests, with ranges
- [data.json](https://runnersbench.com/data.json): per-runner medians, ranges, specs and prices
- [history.json](https://runnersbench.com/history.json): each runner's median from every daily run
- [results.json](https://runnersbench.com/results.json): every raw sample
- [About](https://runnersbench.com/about), [Contact](https://runnersbench.com/contact) and [Privacy](https://runnersbench.com/privacy)
- [Source and methodology](https://github.com/lockyer-labs/runnersbench): the benchmark script, workflow and provider list
