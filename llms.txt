# runnersbench

> Independent, open-source benchmarks of 34 GitHub Actions runner providers (Archil, Avrea, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, FlameWill, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat), run side by side on 4 vCPU Linux x64 and arm64 runners and each provider's smallest Apple Silicon Mac. Results are refreshed daily; these were updated on 19 December 2026.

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
| [Coreload (16 GB)](https://coreload.com/) | coreload-fast-4core-4thread-16gb | $0.004 | per second | 200 | $0.0133 | 28.6 | 17.0 | 4.4 | 21.3 | 102 | 24.9 | 8.0 | 2.7 | 1.5 | 3.4 |
| [Avrea (16 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu | $0.008 | per second | 204 | $0.0275 | 31.4 | 15.7 | 5.0 | 22.9 | 106 | 22.3 | 9.0 | 3.1 | 1.6 | 1.9 |
| [Avrea (8 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu-8gb | $0.006 | per second | 208 | $0.0209 | 31.6 | 18.1 | 4.9 | 22.9 | 107 | 23.3 | 12.0 | 3.0 | 1.6 | 1.8 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404 | $0.008 | per minute, rounded up | 209 | $0.0400 | 30.7 | 16.6 | 4.8 | 23.2 | 114 | 20.0 | 9.0 | 20.3 | 2.0 | 2.1 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-x64/env=bench | $0.0027 | per second, 1 min minimum | 210 | $0.0111* | 32.2 | 16.8 | 4.8 | 26.3 | 104 | 22.7 | 17.0 | 3.5 | 1.3 | 2.1 |
| [Luxor](https://luxor.ai/) | luxor-ubuntu-medium-4c-8g | $0.008 | per second | 215 | $0.0289 | 33.2 | 19.9 | 5.6 | 23.0 | 111 | 22.9 | 7.0 | 3.1 | 1.3 | 2.2 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu | $0.007 | per second | 227 | $0.0267 | 32.1 | 18.1 | 5.0 | 24.0 | 119 | 31.0 | 10.0 | 4.7 | 1.7 | 3.1 |
| [Checklane](https://checklane.sh/) | checklane-4vcpu-ubuntu-2404 | $0.004 | per second | 229 | $0.0154 | 33.3 | 17.9 | 5.2 | 22.9 | 122 | 26.4 | 7.0 | 2.6 | 3.3 | 1.5 |
| [Coreload (8 GB)](https://coreload.com/) | coreload-fast-2core-4thread-8gb | $0.002 | per second | 233 | $0.0078 | 36.1 | 20.3 | 6.1 | 29.6 | 113 | 27.7 | 8.0 | 2.6 | 1.6 | 3.3 |
| [Tuist](https://tuist.dev/) | tuist-linux-large | $0.0048 | per second | 234 | $0.0190 | 31.6 | 16.7 | 4.7 | 22.8 | 124 | 32.2 | 10.0 | 3.7 | 1.5 | 2.2 |
| [Jog (Max)](https://usejog.com/) | jog-max-4vcpu | $0.0048 | per second | 235 | $0.0189 | 33.9 | 18.5 | 5.3 | 24.6 | 119 | 32.6 | 15.0 | 2.4 | 4.2 | 14.4 |
| [Namespace](https://namespace.so/) | nscloud-ubuntu-24.04-amd64-4x8 | $0.004 | per minute, rounded up after 15 s, 1 min minimum | 238 | $0.0160 | 30.4 | 16.7 | 4.9 | 22.7 | 128 | 35.1 | 7.0 | 4.7 | 3.7 | 3.9 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-4 | $0.012 | per second | 249 | $0.0502* | 34.5 | 18.7 | 5.3 | 25.8 | 129 | 36.5 | 3.0 | 3.1 | 1.9 | 3.5 |
| [Jog](https://usejog.com/) | jog-4vcpu | $0.0024 | per second | 266 | $0.0107 | 37.5 | 21.3 | 6.0 | 27.0 | 142 | 31.9 | 15.0 | 3.9 | 3.0 | 15.9 |
| [boat](https://boat.dev/) | boat | $0.0035 | per second | 273 | $0.0160* | 41.1 | 21.9 | 6.2 | 29.6 | 137 | 34.5 | 8.0 | 7.5 | 3.5 | 14.4 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4 | $0.004 | per minute, rounded up | 273 | $0.0240 | 44.8 | 24.6 | 7.2 | 35.4 | 121 | 31.5 | 14.0 | 8.3 | 16.2 | 10.0 |
| [WarpBuild (xfast)](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-2x-xfast | $0.006 | per minute, rounded up | 302 | $0.0360 | 43.7 | 25.9 | 7.7 | 36.4 | 144 | 33.9 | 9.0 | 7.1 | 2.3 | 3.4 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-4x | $0.008 | per minute, rounded up | 304 | $0.0560 | 47.3 | 32.1 | 8.4 | 39.5 | 130 | 35.6 | 9.0 | 7.8 | 2.4 | 3.6 |
| [Buildkite](https://buildkite.com/) | buildkite-linux-amd64-4x16 | $0.016 | per second | 310 | $0.0829* | 36.2 | 23.5 | 6.3 | 26.6 | 211 | 6.6 | 9.4 | 7.7 | 7.8 | 6.4 |
| [Monk CI](https://monkci.com/) | monkci-ubuntu-24.04-4 | $0.008 | per minute, rounded up | 317 | $0.0560* | 46.7 | 30.2 | 8.3 | 40.3 | 148 | 43.8 | 46.0 | 9.8 | 14.9 | 35.9 |
| [Celesto](https://celesto.ai/) | celesto-large | $0.00133333 | per second | 323 | $0.0072 | 43.3 | 24.3 | 7.6 | 30.3 | 173 | 39.0 | 9.0 | 2.0 | 2.8 | 4.1 |
| [Beam](https://www.beam.cloud/) | beam-4vcpu-ubuntu-2404 | $0.006 | per second | 350 | $0.0352 | 32.4 | 18.6 | 4.8 | 30.5 | 130 | 134 | 9.0 | 6.7 | 18.8 | 4.4 |
| [Archil](https://archil.com/) | archil-ubuntu-24.04-4cpu | $0.009 | per minute, rounded up | 378 | $0.0720* | 37.4 | 24.5 | 5.8 | 31.7 | 136 | 145 | 8.0 | 8.1 | 19.6 | 5.8 |
| [Homemade](https://homemade.dev/) | homemade-small | $0.00054 | per second | 395 | $0.0036* | 47.0 | 36.5 | 8.5 | 40.7 | 220 | 45.0 | 14.0 | 10.1 | 6.8 | 9.4 |
| [Instabox](https://instabox.sh/) | instabox-medium | $0.000567 | per second | 451 | $0.0043* | 42.6 | 30.8 | 6.5 | 29.6 | 168 | 185 | 11.0 | 6.5 | 16.2 | 6.6 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04 | $0.012 | per minute, rounded up | 456 | $0.1200* | 76.2 | 48.0 | 15.1 | 66.4 | 187 | 62.8 | 4.0 | 13.5 | 6.3 | 4.9 |
| [RunJob](https://runjob.eu/) | puzl-ubuntu-24.04 | – | per second | 482 | – | 48.5 | 26.8 | 5.7 | 27.5 | 296 | 97.8 | 15.0 | 25.3 | 29.8 | 7.8 |
| [Runloft](https://runloft.dev/) | runloft-ubuntu-24.04-4cpu | $0.006 | per second | 507 | $0.0509 | 68.8 | 43.7 | 10.6 | 43.6 | 245 | 68.6 | 95.0 | 9.7 | 15.3 | 11.7 |
| [Latchkey](https://latchkey.dev/) | latchkey-medium | $0.005 | per minute, rounded up | 539 | $0.0550* | 75.8 | 48.7 | 13.7 | 91.3 | 247 | 61.9 | 49.0 | 51.3 | 6.2 | 4.1 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-linux-x64 | $0.0125 | per minute, rounded up | – | – | 46.1 | 25.7 | 7.8 | 39.6 | 142 | – | 24.0 | 10.1 | 4.5 | 7.0 |
| [CircleCI](https://circleci.com/) | circleci-linux-x86-large | $0.012 | per second | – | – | 74.3 | 46.2 | 14.5 | 63.2 | – | – | 2.0 | 13.8 | 3.1 | 3.6 |
| [StarSling](https://starsling.dev/) | starsling-ubuntu-24.04 | $0.008 | per second | – | – | 30.0 | 20.1 | 4.7 | 22.1 | 142 | – | 8.0 | 8.1 | 6.8 | 4.0 |

\* Compute cost only. Archil: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. boat: Needs a plan from $20 a month, which comes back as CI and VM time. Buildkite: 4 vCPU hosted agents need the Pro plan, $30 per active user a month. CircleCI: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. Homemade: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. Instabox: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. Latchkey: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month. Monk CI: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Linux arm64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Avrea](https://avrea.com/) | avrea-ubuntu-24.04-arm-4-vcpu | $0.024 | per second | 196 | $0.0792 | 23.4 | 15.1 | 3.9 | 19.2 | 108 | 23.1 | 12.0 | 4.0 | 2.1 | 2.1 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-arm64-4x | $0.006 | per minute, rounded up | 247 | $0.0360 | 38.4 | 19.8 | 5.5 | 29.9 | 121 | 32.5 | 20.0 | 15.8 | 3.8 | 2.4 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-arm64/env=bench | $0.0019 | per second, 1 min minimum | 251 | $0.0090* | 38.4 | 20.5 | 5.5 | 32.1 | 126 | 26.6 | 17.0 | 5.4 | 1.7 | 2.1 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu-arm | $0.006 | per second | 269 | $0.0271 | 50.1 | 29.2 | 7.5 | 38.4 | 119 | 23.6 | 146 | 19.0 | 7.8 | 4.0 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-arm-4 | $0.012 | per second | 289 | $0.0580* | 37.9 | 21.1 | 5.6 | 30.2 | 157 | 37.1 | 3.0 | 4.1 | 2.4 | 4.5 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04-arm | $0.008 | per minute, rounded up | 404 | $0.0640* | 65.1 | 42.6 | 9.4 | 44.7 | 189 | 56.8 | 6.0 | 18.2 | 6.1 | 4.8 |
| [FlameWill](https://flamewill.com/) | flamewill-4vcpu-16gb-ubuntu-2404 | $0.0022 | per minute, rounded up | 417 | $0.0176 | 67.7 | 39.8 | 9.9 | 51.5 | 227 | 31.7 | 36.0 | 115 | 7.1 | 8.0 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404-arm | $0.005 | per minute, rounded up | 506 | $0.0500 | 83.5 | 48.0 | 11.4 | 53.3 | 260 | 46.8 | 10.0 | 13.7 | 4.7 | 4.1 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4-arm | $0.0025 | per minute, rounded up | 680 | $0.0325 | 107 | 68.0 | 16.7 | 75.1 | 340 | 73.8 | 20.0 | 26.7 | 14.4 | 10.7 |

\* Compute cost only. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## macOS

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Groundbox](https://groundbox.dev/) | groundbox-macos | $0.05 | per second | 28.2 | $0.0242 | 13.4 | – | 2.3 | 12.5 | – | – | 29.0 | 6.4 | 2.9 | 4.7 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-macos-26 | $0.03 | per minute, rounded up | 30.6 | $0.0300* | 15.4 | – | 2.6 | 12.6 | – | – | 30.0 | 17.6 | 3.8 | 6.0 |
| [Tuist](https://tuist.dev/) | tuist-macos | $0.05 | per second | 31.0 | $0.0258 | 15.4 | – | 2.6 | 13.0 | – | – | 7.0 | 4.4 | 1.8 | 1.8 |
| [Instabox](https://instabox.sh/) | instabox-macos | $0.04 | per minute, rounded up | 31.9 | $0.0400* | 16.3 | – | 3.6 | 12.2 | – | – | 12.0 | 3.5 | 18.7 | 13.8 |
| [Avrea](https://avrea.com/) | avrea-macos-26-8-vcpu | $0.08 | per second | 32.6 | $0.0440 | 16.4 | – | 2.8 | 13.3 | – | – | 23.0 | 4.2 | 2.6 | 2.4 |
| [Luxor](https://luxor.ai/) | luxor-macos-26-small | $0.08 | per second | 32.8 | $0.0440 | 15.7 | – | 2.7 | 14.1 | – | – | 15.0 | 4.1 | 3.2 | 3.5 |
| [WarpBuild](https://www.warpbuild.com/) | warp-macos-26-arm64-6x | $0.08 | per minute, rounded up | 36.2 | $0.0800 | 18.5 | – | 3.2 | 14.1 | – | – | 6.0 | 3.9 | 1.7 | 2.3 |
| [Depot](https://depot.dev/) | depot-macos-26 | $0.08 | per second | 40.3 | $0.0547* | 20.8 | – | 3.6 | 15.7 | – | – | 10.0 | 16.8 | 4.0 | 4.6 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-6vcpu-macos-26 | $0.08 | per minute, rounded up | 42.9 | $0.0800 | 21.6 | – | 4.3 | 17.2 | – | – | 31.0 | 2.7 | 4.0 | 2.8 |
| [GitHub](https://github.com/features/actions) | macos-26 | $0.062 | per minute, rounded up | 152 | $0.1860 | 87.4 | – | 18.1 | 45.3 | – | – | 10.0 | 10.9 | 20.9 | 13.3 |

\* Compute cost only. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. Instabox: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.

## Questions

### Which GitHub Actions runner is the fastest?

On Linux x64, Coreload (16 GB) had the fastest CI total, 200 s, ahead of Avrea (16 GB) (204 s) and Avrea (8 GB) (208 s). On Linux arm64, Avrea had the fastest CI total, 196 s, ahead of WarpBuild (247 s) and RunsOn (251 s). On macOS, Groundbox had the fastest CI total, 28 s, ahead of Bitrise (31 s) and Tuist (31 s). The CI total is a CI job (a Redis build with make -j, PostHog's lint and ty type check, and Zod's test suite run back to back) plus a cold and a cached Plausible Docker build; Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Times are the median of three runs.

### Which GitHub Actions runner is the cheapest?

On Linux x64, Celesto was the cheapest pay-as-you-go runner at $0.0072 for the CI total, against $0.1200 for GitHub. Homemade's compute cost was lower, at $0.0036, but extra costs apply: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. On Linux arm64, FlameWill was the cheapest pay-as-you-go runner at $0.0176 for the CI total, against $0.0792 for Avrea. RunsOn's compute cost was lower, at $0.0090, but extra costs apply: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute. On macOS, Groundbox was the cheapest pay-as-you-go runner at $0.0242 for the CI total, against $0.1860 for GitHub. Costs use each provider's list price and how it rounds a job's duration; providers that need a plan or charge other fees are listed but not ranked cheapest.

### Which runner providers are compared?

Linux x64: Archil, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat. Linux arm64: Avrea, Blacksmith, Depot, FlameWill, GitHub, Groundbox, RunsOn, Ubicloud and WarpBuild. macOS: Avrea, Bitrise, Blacksmith, Depot, GitHub, Groundbox, Instabox, Luxor, Tuist and WarpBuild. Linux runners are each provider's 4 vCPU size on Ubuntu 24.04; Macs are each provider's smallest Apple Silicon size on macOS 26.

### How are the runners benchmarked?

Every runner runs the same script at the same moment, three times: sysbench CPU and memory tests after a warm-up, fio sequential, 4k random and fsync disk tests, a 10-second sustained download test, package installs, a 1 GB actions/cache save and restore, a cold and a cached build of Plausible's Docker image, a Redis build, PostHog's lint and type check, and Zod's tests. Queue time comes from the GitHub API. The site shows each metric's median and the spread across runs.

### Why do some runners cost more for short jobs?

Archil, Bitrise, Blacksmith, FlameWill, GitHub, Instabox, Latchkey, Monk CI, Namespace, Ubicloud, WarpBuild and WarpBuild (xfast) bill by the minute, rounding every job up, so a 25-second job is charged as a full minute. Per-second providers charge only for the time used, which makes a large difference for short jobs.

### Which runners are faster than GitHub's own runners?

On Linux x64, GitHub's ubuntu-24.04 took 456 s. Faster: Coreload (16 GB) 2.3×, Avrea (16 GB) 2.2×, Avrea (8 GB) 2.2×, Blacksmith 2.2×, RunsOn 2.2×, Luxor 2.1×, Groundbox 2.0×, Checklane 2.0×, Coreload (8 GB) 2.0×, Tuist 1.9×, Jog (Max) 1.9×, Namespace 1.9×, Depot 1.8×, Jog 1.7×, boat 1.7×, Ubicloud 1.7×, WarpBuild (xfast) 1.5×, WarpBuild 1.5×, Buildkite 1.5×, Monk CI 1.4×, Celesto 1.4×, Beam 1.3×, Archil 1.2× and Homemade 1.2×. About the same: Instabox. Slower: RunJob, Runloft and Latchkey. On Linux arm64, GitHub's ubuntu-24.04-arm took 404 s. Faster: Avrea 2.1×, WarpBuild 1.6×, RunsOn 1.6×, Groundbox 1.5× and Depot 1.4×. About the same: FlameWill. Slower: Blacksmith and Ubicloud. On macOS, GitHub's macos-26 took 152 s. Faster: Groundbox 5.4×, Bitrise 5.0×, Tuist 4.9×, Instabox 4.8×, Avrea 4.7×, Luxor 4.6×, WarpBuild 4.2×, Depot 3.8× and Blacksmith 3.5×. Each figure is how many times faster the runner ran the CI total than GitHub's runner on the same platform.

### Is GitHub's arm64 runner faster than its x64 runner?

Yes: ubuntu-24.04-arm ran the CI total in 404 s against 456 s on ubuntu-24.04, 1.1× as fast. Zod's tests: 65.1 s on arm64, 76.2 s on x64. PostHog's lint: 9.4 s on arm64, 15.1 s on x64. The Redis build: 44.7 s on arm64, 66.4 s on x64. Both are GitHub's standard 4 vCPU Linux runners on Ubuntu 24.04.

### What is the fastest and cheapest macOS runner for GitHub Actions?

Groundbox was both the fastest Mac, running the CI total in 28 s, and the cheapest pay-as-you-go one, at $0.0242 for the CI total. GitHub's macos-26 took 152 s and $0.1860. Each Mac is the provider's smallest Apple Silicon size on macOS 26.

### Which GitHub Actions runner builds Docker images fastest?

The Docker test builds Plausible Analytics' production image, an Elixir release with npm-built assets, from scratch with buildx, then rebuilds it after a source change on a fresh runner, using each provider's own Docker layer cache where it has one. On Linux x64, Coreload (16 GB) built it fastest, in 102 s, ahead of RunsOn (104 s) and Avrea (16 GB) (106 s), and Buildkite rebuilt it fastest from cache, in 7 s. On Linux arm64, Avrea built it fastest, in 108 s, ahead of Groundbox (119 s) and WarpBuild (121 s), and Avrea rebuilt it fastest from cache, in 23 s.

### Which GitHub Actions runner starts jobs fastest?

On Linux x64, CircleCI (2 s), Depot (3 s) and GitHub (4 s) started jobs soonest. On Linux arm64, Depot (3 s), GitHub (6 s) and Blacksmith (10 s) started jobs soonest. On macOS, WarpBuild (6 s), Tuist (7 s) and Depot (10 s) started jobs soonest. Queue time is from the job being created to a runner picking it up, from the GitHub API.

### How often are the results updated?

The benchmark runs daily on GitHub Actions and the code is open source. These results were updated on 19 December 2026, covering 34 providers.

## Links

- [Interactive results](https://runnersbench.com/): tables, price and speed chart, leaderboards and comparisons
- [Markdown report](https://runnersbench.com/report.md): every metric, including the hardware tests, with ranges
- [data.json](https://runnersbench.com/data.json): per-runner medians, ranges, specs and prices
- [history.json](https://runnersbench.com/history.json): each runner's median from every daily run
- [results.json](https://runnersbench.com/results.json): every raw sample
- [About](https://runnersbench.com/about), [Contact](https://runnersbench.com/contact) and [Privacy](https://runnersbench.com/privacy)
- [Source and methodology](https://github.com/lockyer-labs/runnersbench): the benchmark script, workflow and provider list
