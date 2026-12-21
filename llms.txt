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
| [Coreload (16 GB)](https://coreload.com/) | coreload-fast-4core-4thread-16gb | $0.004 | per second | 197 | $0.0133 | 28.8 | 16.8 | 4.4 | 21.4 | 103 | 24.1 | 8.0 | 2.6 | 1.5 | 3.4 |
| [Avrea (16 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu | $0.008 | per second | 205 | $0.0275 | 31.1 | 15.4 | 4.9 | 22.7 | 107 | 22.9 | 12.0 | 3.0 | 1.6 | 2.0 |
| [Avrea (8 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu-8gb | $0.006 | per second | 206 | $0.0207 | 31.3 | 16.2 | 4.9 | 22.7 | 107 | 22.8 | 11.0 | 3.0 | 1.6 | 1.9 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-x64/env=bench | $0.0027 | per second, 1 min minimum | 207 | $0.0111* | 32.2 | 17.8 | 4.8 | 26.5 | 104 | 22.1 | 16.0 | 5.0 | 1.3 | 2.0 |
| [Namespace](https://namespace.so/) | nscloud-ubuntu-24.04-amd64-4x8 | $0.004 | per minute, rounded up after 15 s, 1 min minimum | 212 | $0.0160 | 30.5 | 16.5 | 4.8 | 22.7 | 103 | 35.1 | 7.0 | 4.7 | 6.3 | 3.9 |
| [Luxor](https://luxor.ai/) | luxor-ubuntu-medium-4c-8g | $0.008 | per second | 217 | $0.0291 | 33.1 | 19.7 | 5.7 | 23.1 | 114 | 21.6 | 7.0 | 3.1 | 1.5 | 2.3 |
| [Coreload (8 GB)](https://coreload.com/) | coreload-fast-2core-4thread-8gb | $0.002 | per second | 228 | $0.0076 | 36.2 | 22.9 | 6.1 | 29.3 | 114 | 20.8 | 13.0 | 2.6 | 1.6 | 3.4 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404 | $0.008 | per minute, rounded up | 229 | $0.0480 | 32.8 | 18.2 | 5.2 | 25.3 | 121 | 19.9 | 9.0 | 25.1 | 2.0 | 2.0 |
| [Tuist](https://tuist.dev/) | tuist-linux-large | $0.0048 | per second | 232 | $0.0186 | 31.1 | 18.0 | 4.5 | 22.9 | 126 | 29.7 | 10.0 | 2.6 | 2.0 | 2.0 |
| [Jog (Max)](https://usejog.com/) | jog-max-4vcpu | $0.0048 | per second | 240 | $0.0194 | 32.5 | 17.9 | 5.0 | 22.9 | 124 | 32.1 | 23.0 | 4.4 | 3.3 | 26.5 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-4 | $0.012 | per second | 247 | $0.0496* | 34.9 | 18.9 | 5.3 | 26.4 | 130 | 32.8 | 2.0 | 3.3 | 1.6 | 3.5 |
| [Checklane](https://checklane.sh/) | checklane-4vcpu-ubuntu-2404 | $0.004 | per second | 253 | $0.0169 | 37.1 | 18.1 | 5.3 | 25.1 | 142 | 27.1 | 8.0 | 3.3 | 1.9 | 1.7 |
| [WarpBuild (xfast)](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-2x-xfast | $0.006 | per minute, rounded up | 272 | $0.0360 | 43.1 | 22.4 | 5.8 | 27.4 | 148 | 36.3 | 9.0 | 6.8 | 2.1 | 2.9 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-4x | $0.008 | per minute, rounded up | 281 | $0.0480 | 48.1 | 23.7 | 7.1 | 29.9 | 137 | 32.1 | 9.0 | 6.2 | 1.5 | 2.4 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu | $0.007 | per second | 284 | $0.0334 | 36.4 | 24.9 | 5.3 | 25.4 | 164 | 28.1 | 7.0 | 10.6 | 1.6 | 2.5 |
| [boat](https://boat.dev/) | boat | $0.0035 | per second | 291 | $0.0170* | 38.2 | 21.3 | 5.9 | 27.9 | 167 | 30.5 | 8.0 | 3.2 | 2.8 | 12.7 |
| [Buildkite](https://buildkite.com/) | buildkite-linux-amd64-4x16 | $0.016 | per second | 310 | $0.0829* | 36.2 | 23.5 | 6.3 | 26.6 | 211 | 6.6 | 9.4 | 7.7 | 7.8 | 6.4 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4 | $0.004 | per minute, rounded up | 311 | $0.0280 | 51.9 | 29.7 | 7.9 | 36.9 | 150 | 34.1 | 14.0 | 8.9 | 11.1 | 9.6 |
| [Beam](https://www.beam.cloud/) | beam-4vcpu-ubuntu-2404 | $0.006 | per second | 324 | $0.0325 | 32.6 | 19.7 | 4.7 | 30.5 | 115 | 123 | 8.0 | 7.1 | 14.5 | 5.1 |
| [Celesto](https://celesto.ai/) | celesto-large | $0.00133333 | per second | 335 | $0.0075 | 60.7 | 30.8 | 9.6 | 38.4 | 159 | 41.9 | 11.0 | 3.5 | 5.6 | 6.0 |
| [Instabox](https://instabox.sh/) | instabox-medium | $0.000567 | per second | 351 | $0.0033* | 43.1 | 26.8 | 6.3 | 28.9 | 192 | 39.9 | 11.0 | 6.7 | 11.4 | 6.6 |
| [Archil](https://archil.com/) | archil-ubuntu-24.04-4cpu | $0.009 | per minute, rounded up | 370 | $0.0720* | 37.2 | 23.0 | 5.9 | 27.0 | 132 | 144 | 8.0 | 7.3 | 21.3 | 5.9 |
| [Jog](https://usejog.com/) | jog-4vcpu | $0.0024 | per second | 378 | $0.0152 | 53.6 | 33.6 | 7.0 | 36.1 | 180 | 37.4 | 21.0 | 22.0 | 3.9 | 16.5 |
| [Run Cloud](https://run.cloud/) | runcloud-standard-4 | $0.00138888 | per second | 389 | $0.0091 | 43.6 | 27.0 | 6.5 | 28.5 | 195 | 90.4 | 13.0 | 4.3 | 57.1 | 31.9 |
| [Homemade](https://homemade.dev/) | homemade-small | $0.00054 | per second | 397 | $0.0036* | 48.6 | 36.7 | 9.3 | 39.1 | 223 | 42.5 | 16.0 | 11.1 | 6.9 | 8.7 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04 | $0.012 | per minute, rounded up | 430 | $0.1080* | 55.4 | 34.3 | 10.3 | 55.9 | 227 | 62.6 | 3.0 | 13.0 | 6.8 | 4.6 |
| [Monk CI](https://monkci.com/) | monkci-ubuntu-24.04-4 | $0.008 | per minute, rounded up | 433 | $0.0720* | 47.8 | 28.7 | 8.6 | 41.9 | 148 | 154 | 183 | 10.8 | 10.1 | 31.2 |
| [RunJob](https://runjob.eu/) | puzl-ubuntu-24.04 | – | per second | 522 | – | 50.2 | 26.5 | 5.9 | 28.4 | 308 | 105 | 12.0 | 26.5 | 20.8 | 7.7 |
| [Latchkey](https://latchkey.dev/) | latchkey-medium | $0.005 | per minute, rounded up | 539 | $0.0550* | 74.9 | 48.1 | 13.6 | 96.6 | 245 | 62.2 | 50.0 | 47.0 | 6.4 | 4.7 |
| [Runloft](https://runloft.dev/) | runloft-ubuntu-24.04-4cpu | $0.006 | per second | 694 | $0.0696 | 62.9 | 44.2 | 9.2 | 39.4 | 471 | 61.2 | 664 | 9.4 | 11.5 | 10.6 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-linux-x64 | $0.0125 | per minute, rounded up | – | – | 49.3 | 29.5 | 7.9 | 42.4 | 146 | – | 26.0 | 9.8 | 7.0 | 8.3 |
| [CircleCI](https://circleci.com/) | circleci-linux-x86-large | $0.012 | per second | – | – | 74.7 | 45.7 | 14.5 | 64.5 | – | – | 2.3 | 35.3 | 3.1 | 3.6 |
| [StarSling](https://starsling.dev/) | starsling-ubuntu-24.04 | $0.008 | per second | – | – | 30.6 | 18.7 | 4.9 | 22.0 | 142 | – | 9.0 | 7.5 | 4.5 | 3.8 |

\* Compute cost only. Archil: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. boat: Needs a plan from $20 a month, which comes back as CI and VM time. Buildkite: 4 vCPU hosted agents need the Pro plan, $30 per active user a month. CircleCI: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. Homemade: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. Instabox: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. Latchkey: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month. Monk CI: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Linux arm64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Avrea](https://avrea.com/) | avrea-ubuntu-24.04-arm-4-vcpu | $0.024 | per second | 196 | $0.0792 | 24.9 | 14.1 | 3.9 | 19.1 | 110 | 22.7 | 12.0 | 4.0 | 2.1 | 2.2 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-arm64/env=bench | $0.0019 | per second, 1 min minimum | 240 | $0.0087* | 37.0 | 19.6 | 5.4 | 32.0 | 119 | 25.7 | 15.0 | 5.4 | 1.7 | 2.1 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-arm64-4x | $0.006 | per minute, rounded up | 248 | $0.0360 | 37.9 | 20.1 | 5.5 | 29.4 | 123 | 32.6 | 22.0 | 16.4 | 3.7 | 2.3 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu-arm | $0.006 | per second | 260 | $0.0262 | 51.2 | 28.8 | 7.5 | 38.6 | 126 | 24.0 | 147 | 20.0 | 7.7 | 3.6 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-arm-4 | $0.012 | per second | 290 | $0.0584* | 38.2 | 23.4 | 5.5 | 29.7 | 154 | 39.5 | 4.0 | 3.9 | 2.2 | 4.4 |
| [FlameWill](https://flamewill.com/) | flamewill-4vcpu-16gb-ubuntu-2404 | $0.0022 | per minute, rounded up | 468 | $0.0198 | 67.9 | 38.2 | 9.9 | 56.6 | 246 | 45.7 | 38.0 | 151 | 7.5 | 6.6 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04-arm | $0.008 | per minute, rounded up | 493 | $0.0800* | 67.4 | 43.5 | 9.7 | 47.3 | 195 | 127 | 6.0 | 18.5 | 10.0 | 5.4 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404-arm | $0.005 | per minute, rounded up | 531 | $0.0500 | 82.9 | 59.7 | 11.1 | 49.9 | 271 | 46.5 | 10.0 | 13.0 | 4.8 | 4.4 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4-arm | $0.0025 | per minute, rounded up | 750 | $0.0350 | 132 | 75.3 | 19.4 | 91.1 | 342 | 74.8 | 21.0 | 27.5 | 13.0 | 10.5 |

\* Compute cost only. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## macOS

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Groundbox](https://groundbox.dev/) | groundbox-macos | $0.05 | per second | 28.4 | $0.0242 | 13.6 | – | 2.3 | 12.5 | – | – | 26.0 | 5.6 | 3.0 | 4.8 |
| [Tuist](https://tuist.dev/) | tuist-macos | $0.05 | per second | 31.2 | $0.0267 | 15.5 | – | 2.6 | 13.1 | – | – | 8.0 | 4.1 | 1.9 | 1.5 |
| [Avrea](https://avrea.com/) | avrea-macos-26-8-vcpu | $0.08 | per second | 32.3 | $0.0440 | 16.3 | – | 2.9 | 13.1 | – | – | 32.0 | 4.2 | 2.6 | 2.5 |
| [Instabox](https://instabox.sh/) | instabox-macos | $0.04 | per minute, rounded up | 32.5 | $0.0400* | 16.4 | – | 3.7 | 12.4 | – | – | 12.0 | 3.6 | 23.4 | 11.4 |
| [WarpBuild](https://www.warpbuild.com/) | warp-macos-26-arm64-6x | $0.08 | per minute, rounded up | 36.5 | $0.0800 | 19.0 | – | 3.3 | 13.6 | – | – | 6.0 | 4.5 | 1.7 | 2.5 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-6vcpu-macos-26 | $0.08 | per minute, rounded up | 36.9 | $0.0800 | 19.5 | – | 3.2 | 14.2 | – | – | 27.0 | 2.7 | 4.0 | 2.7 |
| [Luxor](https://luxor.ai/) | luxor-macos-26-small | $0.08 | per second | 39.1 | $0.0533 | 20.3 | – | 3.1 | 15.5 | – | – | 27.0 | 5.8 | 2.7 | 2.3 |
| [Depot](https://depot.dev/) | depot-macos-26 | $0.08 | per second | 40.3 | $0.0547* | 20.5 | – | 3.7 | 16.0 | – | – | 9.0 | 17.1 | 3.9 | 4.6 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-macos-26 | $0.03 | per minute, rounded up | 41.7 | $0.0300* | 23.4 | – | 3.0 | 15.4 | – | – | 30.0 | 21.3 | 5.5 | 6.8 |
| [GitHub](https://github.com/features/actions) | macos-26 | $0.062 | per minute, rounded up | 171 | $0.1860 | 99.2 | – | 17.8 | 50.4 | – | – | 9.0 | 9.2 | 24.4 | 14.0 |

\* Compute cost only. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. Instabox: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.

## Questions

### Which GitHub Actions runner is the fastest?

On Linux x64, Coreload (16 GB) had the fastest CI total, 197 s, ahead of Avrea (16 GB) (205 s) and Avrea (8 GB) (206 s). On Linux arm64, Avrea had the fastest CI total, 196 s, ahead of RunsOn (240 s) and WarpBuild (248 s). On macOS, Groundbox had the fastest CI total, 28 s, ahead of Tuist (31 s) and Avrea (32 s). The CI total is a CI job (a Redis build with make -j, PostHog's lint and ty type check, and Zod's test suite run back to back) plus a cold and a cached Plausible Docker build; Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Times are the median of three runs.

### Which GitHub Actions runner is the cheapest?

On Linux x64, Celesto was the cheapest pay-as-you-go runner at $0.0075 for the CI total, against $0.1080 for GitHub. Instabox's compute cost was lower, at $0.0033, but extra costs apply: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. On Linux arm64, FlameWill was the cheapest pay-as-you-go runner at $0.0198 for the CI total, against $0.0800 for GitHub. RunsOn's compute cost was lower, at $0.0087, but extra costs apply: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute. On macOS, Groundbox was the cheapest pay-as-you-go runner at $0.0242 for the CI total, against $0.1860 for GitHub. Costs use each provider's list price and how it rounds a job's duration; providers that need a plan or charge other fees are listed but not ranked cheapest.

### Which runner providers are compared?

Linux x64: Archil, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat. Linux arm64: Avrea, Blacksmith, Depot, FlameWill, GitHub, Groundbox, RunsOn, Ubicloud and WarpBuild. macOS: Avrea, Bitrise, Blacksmith, Depot, GitHub, Groundbox, Instabox, Luxor, Tuist and WarpBuild. Linux runners are each provider's 4 vCPU size on Ubuntu 24.04; Macs are each provider's smallest Apple Silicon size on macOS 26.

### How are the runners benchmarked?

Every runner runs the same script at the same moment, three times: sysbench CPU and memory tests after a warm-up, fio sequential, 4k random and fsync disk tests, a 10-second sustained download test, package installs, a 1 GB actions/cache save and restore, a cold and a cached build of Plausible's Docker image, a Redis build, PostHog's lint and type check, and Zod's tests. Queue time comes from the GitHub API. The site shows each metric's median and the spread across runs.

### Why do some runners cost more for short jobs?

Archil, Bitrise, Blacksmith, FlameWill, GitHub, Instabox, Latchkey, Monk CI, Namespace, Ubicloud, WarpBuild and WarpBuild (xfast) bill by the minute, rounding every job up, so a 25-second job is charged as a full minute. Per-second providers charge only for the time used, which makes a large difference for short jobs.

### Which runners are faster than GitHub's own runners?

On Linux x64, GitHub's ubuntu-24.04 took 430 s. Faster: Coreload (16 GB) 2.2×, Avrea (16 GB) 2.1×, Avrea (8 GB) 2.1×, RunsOn 2.1×, Namespace 2.0×, Luxor 2.0×, Coreload (8 GB) 1.9×, Blacksmith 1.9×, Tuist 1.9×, Jog (Max) 1.8×, Depot 1.7×, Checklane 1.7×, WarpBuild (xfast) 1.6×, WarpBuild 1.5×, Groundbox 1.5×, boat 1.5×, Buildkite 1.4×, Ubicloud 1.4×, Beam 1.3×, Celesto 1.3×, Instabox 1.2×, Archil 1.2×, Jog 1.1×, Run Cloud 1.1× and Homemade 1.1×. About the same: Monk CI. Slower: RunJob, Latchkey and Runloft. On Linux arm64, GitHub's ubuntu-24.04-arm took 493 s. Faster: Avrea 2.5×, RunsOn 2.1×, WarpBuild 2.0×, Groundbox 1.9×, Depot 1.7× and FlameWill 1.1×. Slower: Blacksmith and Ubicloud. On macOS, GitHub's macos-26 took 171 s. Faster: Groundbox 6.0×, Tuist 5.5×, Avrea 5.3×, Instabox 5.3×, WarpBuild 4.7×, Blacksmith 4.6×, Luxor 4.4×, Depot 4.2× and Bitrise 4.1×. Each figure is how many times faster the runner ran the CI total than GitHub's runner on the same platform.

### Is GitHub's arm64 runner faster than its x64 runner?

No: ubuntu-24.04-arm ran the CI total in 493 s against 430 s on ubuntu-24.04. Zod's tests: 67.4 s on arm64, 55.4 s on x64. PostHog's lint: 9.7 s on arm64, 10.3 s on x64. The Redis build: 47.3 s on arm64, 55.9 s on x64. Both are GitHub's standard 4 vCPU Linux runners on Ubuntu 24.04.

### What is the fastest and cheapest macOS runner for GitHub Actions?

Groundbox was both the fastest Mac, running the CI total in 28 s, and the cheapest pay-as-you-go one, at $0.0242 for the CI total. GitHub's macos-26 took 171 s and $0.1860. Each Mac is the provider's smallest Apple Silicon size on macOS 26.

### Which GitHub Actions runner builds Docker images fastest?

The Docker test builds Plausible Analytics' production image, an Elixir release with npm-built assets, from scratch with buildx, then rebuilds it after a source change on a fresh runner, using each provider's own Docker layer cache where it has one. On Linux x64, Namespace built it fastest, in 103 s, ahead of Coreload (16 GB) (103 s) and RunsOn (104 s), and Buildkite rebuilt it fastest from cache, in 7 s. On Linux arm64, Avrea built it fastest, in 110 s, ahead of RunsOn (119 s) and WarpBuild (123 s), and Avrea rebuilt it fastest from cache, in 23 s.

### Which GitHub Actions runner starts jobs fastest?

On Linux x64, Depot (2 s), CircleCI (2 s) and GitHub (3 s) started jobs soonest. On Linux arm64, Depot (4 s), GitHub (6 s) and Blacksmith (10 s) started jobs soonest. On macOS, WarpBuild (6 s), Tuist (8 s) and Depot (9 s) started jobs soonest. Queue time is from the job being created to a runner picking it up, from the GitHub API.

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
