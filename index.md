# runnersbench

> Independent, open-source benchmarks of 37 GitHub Actions runner providers (Archil, Avrea, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Coreload Lite, Depot, FlameWill, GitHub, Groundbox, Heaven, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat), run side by side on 4 vCPU Linux x64 and arm64 runners and each provider's smallest Apple Silicon Mac. Results are refreshed daily; these were updated on 1 January 2027.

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
| [Coreload (16 GB)](https://coreload.com/) | coreload-fast-4core-4thread-16gb | $0.004 | per second | 197 | $0.0133 | 28.7 | 15.0 | 4.4 | 21.5 | 103 | 24.5 | 12.0 | 2.6 | 3.2 | 1.5 |
| [Luxor](https://luxor.ai/) | luxor-ubuntu-medium-4c-8g | $0.008 | per second | 203 | $0.0273 | 32.6 | 16.4 | 5.0 | 22.8 | 104 | 21.4 | 8.0 | 2.7 | 1.5 | 2.4 |
| [Namespace](https://namespace.so/) | nscloud-ubuntu-24.04-amd64-4x8 | $0.004 | per minute, rounded up after 15 s, 1 min minimum | 207 | $0.0160 | 30.3 | 16.6 | 4.7 | 22.4 | 103 | 29.9 | 6.0 | 194 | 4.7 | 3.9 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-x64/env=bench | $0.0027 | per second, 1 min minimum | 207 | $0.0111* | 32.3 | 16.6 | 4.8 | 26.4 | 105 | 22.0 | 14.0 | 4.0 | 1.3 | 2.0 |
| [Avrea (16 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu | $0.008 | per second | 208 | $0.0280 | 30.3 | 15.8 | 5.0 | 23.0 | 110 | 23.2 | 6.0 | 2.8 | 1.5 | 1.8 |
| [Avrea (8 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu-8gb | $0.006 | per second | 209 | $0.0210 | 30.2 | 18.3 | 4.9 | 23.0 | 109 | 22.4 | 7.0 | 3.1 | 1.6 | 1.9 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404 | $0.008 | per minute, rounded up | 211 | $0.0400 | 30.7 | 17.1 | 4.7 | 22.9 | 114 | 20.5 | 9.0 | 17.1 | 1.9 | 2.1 |
| [Jog (Max)](https://usejog.com/) | jog-max-4vcpu | $0.0048 | per second | 213 | $0.0172 | 31.0 | 15.7 | 4.9 | 22.7 | 103 | 37.6 | 6.0 | 2.3 | 1.6 | 1.9 |
| [Tuist](https://tuist.dev/) | tuist-linux-large | $0.0048 | per second | 226 | $0.0182 | 37.7 | 16.8 | 5.1 | 25.2 | 109 | 28.5 | 11.0 | 4.0 | 1.7 | 2.0 |
| [Coreload (8 GB)](https://coreload.com/) | coreload-fast-2core-4thread-8gb | $0.002 | per second | 234 | $0.0078 | 36.1 | 20.2 | 6.2 | 29.4 | 116 | 26.5 | 10.0 | 2.8 | 3.2 | 1.6 |
| [Heaven](https://heaven.dev/) | heaven-medium | $0.00054 | per second | 236 | $0.0021 | 32.7 | 17.5 | 5.1 | 23.3 | 120 | 39.2 | 6.0 | 3.2 | 24.7 | 11.1 |
| [Coreload Lite](https://coreload.com/) | coreload-lite-4vcpu-8gb | $0.001 | per second | 237 | $0.0040 | 34.0 | 25.3 | 6.3 | 30.3 | 112 | 29.0 | 11.0 | 2.8 | 3.8 | 1.7 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-4 | $0.012 | per second | 244 | $0.0492* | 38.3 | 21.5 | 5.6 | 27.8 | 125 | 25.2 | 3.0 | 3.3 | 2.0 | 3.6 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu | $0.007 | per second | 245 | $0.0287 | 34.3 | 19.5 | 5.3 | 25.0 | 130 | 33.8 | 6.0 | 5.7 | 6.5 | 3.4 |
| [Checklane](https://checklane.sh/) | checklane-4vcpu-ubuntu-2404 | $0.004 | per second | 250 | $0.0167 | 32.2 | 20.1 | 5.5 | 25.3 | 133 | 23.2 | 8.0 | 3.3 | 2.2 | 1.8 |
| [Beam](https://www.beam.cloud/) | beam-4vcpu-ubuntu-2404 | $0.006 | per second | 270 | $0.0271 | 38.5 | 21.5 | 5.5 | 30.4 | 138 | 36.1 | 15.0 | 7.4 | 14.4 | 4.4 |
| [boat](https://boat.dev/) | boat | $0.0035 | per second | 270 | $0.0158* | 41.9 | 21.4 | 5.8 | 27.8 | 143 | 30.0 | 8.0 | 7.6 | 2.5 | 9.5 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-4x | $0.008 | per minute, rounded up | 278 | $0.0480 | 37.5 | 20.5 | 5.9 | 26.4 | 151 | 30.3 | 6.0 | 4.2 | 1.4 | 2.6 |
| [Archil](https://archil.com/) | archil-ubuntu-24.04-4cpu | $0.009 | per minute, rounded up | 285 | $0.0540* | 37.2 | 23.7 | 5.8 | 32.8 | 135 | 47.0 | 31.0 | 10.9 | 18.6 | 5.6 |
| [WarpBuild (xfast)](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-2x-xfast | $0.006 | per minute, rounded up | 289 | $0.0360 | 39.1 | 19.5 | 5.4 | 25.5 | 156 | 34.5 | 6.0 | 4.6 | 1.7 | 2.2 |
| [Jog](https://usejog.com/) | jog-4vcpu | $0.0024 | per second | 293 | $0.0118 | 46.6 | 24.0 | 7.0 | 27.2 | 124 | 36.6 | 6.0 | 2.4 | 2.0 | 2.3 |
| [StarSling](https://starsling.dev/) | starsling-ubuntu-24.04 | $0.008 | per second | 293 | $0.0395 | 32.8 | 20.8 | 5.1 | 24.7 | 153 | 54.5 | 8.0 | 9.6 | 13.5 | 9.0 |
| [Buildkite](https://buildkite.com/) | buildkite-linux-amd64-4x16 | $0.016 | per second | 310 | $0.0829* | 36.2 | 23.5 | 6.3 | 26.6 | 211 | 6.6 | 9.4 | 7.7 | 7.8 | 6.4 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4 | $0.004 | per minute, rounded up | 310 | $0.0280 | 52.4 | 31.0 | 8.2 | 40.7 | 137 | 40.1 | 12.0 | 8.9 | 11.0 | 9.4 |
| [Monk CI](https://monkci.com/) | monkci-ubuntu-24.04-4 | $0.008 | per minute, rounded up | 317 | $0.0560* | 46.8 | 30.9 | 8.4 | 40.9 | 149 | 42.5 | 7.0 | 12.5 | 11.8 | 38.9 |
| [Homemade](https://homemade.dev/) | homemade-small | $0.00054 | per second | 385 | $0.0035* | 54.1 | 33.5 | 9.0 | 38.7 | 211 | 38.6 | 7.0 | 13.2 | 5.1 | 5.8 |
| [Celesto](https://celesto.ai/) | celesto-large | $0.00133333 | per second | 428 | $0.0096 | 65.9 | 32.3 | 9.7 | 42.0 | 228 | 47.7 | 7.0 | 3.4 | 3.9 | 4.6 |
| [Instabox](https://instabox.sh/) | instabox-medium | $0.000567 | per second | 461 | $0.0044* | 43.6 | 28.4 | 7.0 | 29.2 | 173 | 173 | 10.0 | 7.1 | 17.9 | 6.9 |
| [Run Cloud](https://run.cloud/) | runcloud-standard-4 | $0.00138888 | per second | 473 | $0.0110 | 43.9 | 24.7 | 6.6 | 30.4 | 161 | 204 | 12.0 | 4.2 | 49.4 | 23.4 |
| [Runloft](https://runloft.dev/) | runloft-ubuntu-24.04-4cpu | $0.006 | per second | 504 | $0.0505 | 72.4 | 43.8 | 10.7 | 47.4 | 273 | 55.3 | 8.0 | 10.8 | 13.3 | 5.1 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04 | $0.012 | per minute, rounded up | 504 | $0.1080* | 63.6 | 40.8 | 12.5 | 54.0 | 256 | 54.9 | 3.0 | 11.6 | 5.8 | 4.7 |
| [Latchkey](https://latchkey.dev/) | latchkey-medium | $0.005 | per minute, rounded up | 526 | $0.0550* | 75.2 | 48.1 | 13.6 | 85.5 | 244 | 62.8 | 51.0 | 33.3 | 5.7 | 4.0 |
| [RunJob](https://runjob.eu/) | puzl-ubuntu-24.04 | – | per second | 675 | – | 49.4 | 28.1 | 5.8 | 27.3 | 298 | 246 | 12.0 | 25.6 | 20.9 | 7.7 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-linux-x64 | $0.0125 | per minute, rounded up | – | – | 47.7 | 29.9 | 7.8 | 40.4 | 153 | – | 23.0 | 10.8 | 5.2 | 6.0 |
| [CircleCI](https://circleci.com/) | circleci-linux-x86-large | $0.012 | per second | – | – | 75.2 | 47.6 | 14.8 | 62.7 | – | – | 17.4 | 15.4 | 3.2 | 3.6 |

\* Compute cost only. Archil: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. boat: Needs a plan from $20 a month, which comes back as CI and VM time. Buildkite: 4 vCPU hosted agents need the Pro plan, $30 per active user a month. CircleCI: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. Homemade: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. Instabox: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. Latchkey: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month. Monk CI: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Linux arm64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Avrea](https://avrea.com/) | avrea-ubuntu-24.04-arm-4-vcpu | $0.024 | per second | 201 | $0.0812 | 26.9 | 20.2 | 3.7 | 19.1 | 109 | 22.7 | 9.0 | 3.9 | 2.1 | 2.2 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-arm64/env=bench | $0.0019 | per second, 1 min minimum | 252 | $0.0091* | 36.9 | 20.4 | 5.4 | 31.5 | 132 | 25.7 | 16.0 | 5.8 | 1.6 | 2.1 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-arm64-4x | $0.006 | per minute, rounded up | 252 | $0.0360 | 37.1 | 21.2 | 5.4 | 29.3 | 121 | 41.1 | 19.0 | 15.4 | 3.7 | 2.5 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-arm-4 | $0.012 | per second | 278 | $0.0558* | 40.0 | 21.7 | 5.6 | 29.3 | 151 | 28.1 | 3.0 | 3.9 | 2.2 | 4.5 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu-arm | $0.006 | per second | 283 | $0.0284 | 24.0 | 16.1 | 3.9 | 20.1 | 189 | 42.8 | 14.0 | 20.4 | 1.9 | 2.6 |
| [FlameWill](https://flamewill.com/) | flamewill-4vcpu-16gb-ubuntu-2404 | $0.0022 | per minute, rounded up | 331 | $0.0154 | 52.1 | 30.1 | 7.5 | 40.6 | 172 | 28.8 | 26.0 | 5.7 | 4.4 | 4.7 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04-arm | $0.008 | per minute, rounded up | 414 | $0.0640* | 66.0 | 44.2 | 9.3 | 49.8 | 206 | 50.3 | 6.0 | 20.5 | 6.5 | 5.1 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404-arm | $0.005 | per minute, rounded up | 510 | $0.0500 | 79.6 | 49.9 | 10.3 | 49.2 | 263 | 48.0 | 10.0 | 11.2 | 4.5 | 4.6 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4-arm | $0.0025 | per minute, rounded up | 644 | $0.0325 | 93.2 | 56.8 | 13.6 | 63.3 | 332 | 73.5 | 16.0 | 26.8 | 14.8 | 10.0 |

\* Compute cost only. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## macOS

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Bitrise](https://bitrise.io/) | bitrise-runner-macos-26 | $0.03 | per minute, rounded up | 30.7 | $0.0300* | 15.4 | – | 2.6 | 12.7 | – | – | 29.0 | 17.9 | 4.2 | 5.6 |
| [Instabox](https://instabox.sh/) | instabox-macos | $0.04 | per minute, rounded up | 32.1 | $0.0400* | 16.4 | – | 3.7 | 12.0 | – | – | 9.0 | 3.6 | 17.1 | 11.2 |
| [Tuist](https://tuist.dev/) | tuist-macos | $0.05 | per second | 32.2 | $0.0275 | 16.3 | – | 2.6 | 13.3 | – | – | 6.0 | 2.6 | 39.5 | 8.6 |
| [Groundbox](https://groundbox.dev/) | groundbox-macos | $0.05 | per second | 32.2 | $0.0275 | 16.2 | – | 3.0 | 13.0 | – | – | 33.0 | 7.1 | 4.2 | 15.4 |
| [Avrea](https://avrea.com/) | avrea-macos-26-8-vcpu | $0.08 | per second | 32.3 | $0.0440 | 16.4 | – | 2.9 | 13.2 | – | – | 22.0 | 4.1 | 2.7 | 2.4 |
| [Luxor](https://luxor.ai/) | luxor-macos-26-small | $0.08 | per second | 33.6 | $0.0453 | 16.2 | – | 2.9 | 14.2 | – | – | 14.0 | 4.2 | 2.7 | 2.7 |
| [WarpBuild](https://www.warpbuild.com/) | warp-macos-26-arm64-6x | $0.08 | per minute, rounded up | 34.7 | $0.0800 | 18.2 | – | 3.3 | 13.2 | – | – | 5.0 | 3.9 | 1.7 | 2.3 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-6vcpu-macos-26 | $0.08 | per minute, rounded up | 37.9 | $0.0800 | 20.2 | – | 3.4 | 14.7 | – | – | 33.0 | 4.9 | 3.6 | 2.8 |
| [Depot](https://depot.dev/) | depot-macos-26 | $0.08 | per second | 42.1 | $0.0573* | 21.7 | – | 3.6 | 16.1 | – | – | 8.0 | 12.5 | 4.3 | 4.7 |
| [GitHub](https://github.com/features/actions) | macos-26 | $0.062 | per minute, rounded up | 161 | $0.1860 | 95.2 | – | 23.3 | 44.3 | – | – | 7.0 | 10.3 | 24.2 | 17.5 |

\* Compute cost only. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. Instabox: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.

## Questions

### Which GitHub Actions runner is the fastest?

On Linux x64, Coreload (16 GB) had the fastest CI total, 197 s, ahead of Luxor (203 s) and Namespace (207 s). On Linux arm64, Avrea had the fastest CI total, 201 s, ahead of RunsOn (252 s) and WarpBuild (252 s). On macOS, Bitrise had the fastest CI total, 31 s, ahead of Instabox (32 s) and Tuist (32 s). The CI total is a CI job (a Redis build with make -j, PostHog's lint and ty type check, and Zod's test suite run back to back) plus a cold and a cached Plausible Docker build; Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Times are the median of three runs.

### Which GitHub Actions runner is the cheapest?

On Linux x64, Heaven was the cheapest pay-as-you-go runner at $0.0021 for the CI total, against $0.1080 for GitHub. On Linux arm64, FlameWill was the cheapest pay-as-you-go runner at $0.0154 for the CI total, against $0.0812 for Avrea. RunsOn's compute cost was lower, at $0.0091, but extra costs apply: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute. On macOS, Groundbox was the cheapest pay-as-you-go runner at $0.0275 for the CI total, against $0.1860 for GitHub. Costs use each provider's list price and how it rounds a job's duration; providers that need a plan or charge other fees are listed but not ranked cheapest.

### Which runner providers are compared?

Linux x64: Archil, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Coreload Lite, Depot, GitHub, Groundbox, Heaven, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat. Linux arm64: Avrea, Blacksmith, Depot, FlameWill, GitHub, Groundbox, RunsOn, Ubicloud and WarpBuild. macOS: Avrea, Bitrise, Blacksmith, Depot, GitHub, Groundbox, Instabox, Luxor, Tuist and WarpBuild. Linux runners are each provider's 4 vCPU size on Ubuntu 24.04; Macs are each provider's smallest Apple Silicon size on macOS 26.

### How are the runners benchmarked?

Every runner runs the same script at the same moment, three times: sysbench CPU and memory tests after a warm-up, fio sequential, 4k random and fsync disk tests, a 10-second sustained download test, package installs, a 1 GB actions/cache save and restore, a cold and a cached build of Plausible's Docker image, a Redis build, PostHog's lint and type check, and Zod's tests. Queue time comes from the GitHub API. The site shows each metric's median and the spread across runs.

### Why do some runners cost more for short jobs?

Archil, Bitrise, Blacksmith, FlameWill, GitHub, Instabox, Latchkey, Monk CI, Namespace, Ubicloud, WarpBuild and WarpBuild (xfast) bill by the minute, rounding every job up, so a 25-second job is charged as a full minute. Per-second providers charge only for the time used, which makes a large difference for short jobs.

### Which runners are faster than GitHub's own runners?

On Linux x64, GitHub's ubuntu-24.04 took 504 s. Faster: Coreload (16 GB) 2.6×, Luxor 2.5×, Namespace 2.4×, RunsOn 2.4×, Avrea (16 GB) 2.4×, Avrea (8 GB) 2.4×, Blacksmith 2.4×, Jog (Max) 2.4×, Tuist 2.2×, Coreload (8 GB) 2.2×, Heaven 2.1×, Coreload Lite 2.1×, Depot 2.1×, Groundbox 2.1×, Checklane 2.0×, Beam 1.9×, boat 1.9×, WarpBuild 1.8×, Archil 1.8×, WarpBuild (xfast) 1.7×, Jog 1.7×, StarSling 1.7×, Buildkite 1.6×, Ubicloud 1.6×, Monk CI 1.6×, Homemade 1.3×, Celesto 1.2×, Instabox 1.1× and Run Cloud 1.1×. About the same: Runloft and Latchkey. Slower: RunJob. On Linux arm64, GitHub's ubuntu-24.04-arm took 414 s. Faster: Avrea 2.1×, RunsOn 1.6×, WarpBuild 1.6×, Depot 1.5×, Groundbox 1.5× and FlameWill 1.2×. Slower: Blacksmith and Ubicloud. On macOS, GitHub's macos-26 took 161 s. Faster: Bitrise 5.2×, Instabox 5.0×, Tuist 5.0×, Groundbox 5.0×, Avrea 5.0×, Luxor 4.8×, WarpBuild 4.6×, Blacksmith 4.2× and Depot 3.8×. Each figure is how many times faster the runner ran the CI total than GitHub's runner on the same platform.

### Is GitHub's arm64 runner faster than its x64 runner?

Yes: ubuntu-24.04-arm ran the CI total in 414 s against 504 s on ubuntu-24.04, 1.2× as fast. Zod's tests: 66.0 s on arm64, 63.6 s on x64. PostHog's lint: 9.3 s on arm64, 12.5 s on x64. The Redis build: 49.8 s on arm64, 54.0 s on x64. Both are GitHub's standard 4 vCPU Linux runners on Ubuntu 24.04.

### What is the fastest and cheapest macOS runner for GitHub Actions?

Bitrise had the fastest CI total on macOS, in 31 s, and Groundbox was the cheapest pay-as-you-go Mac at $0.0275 for the CI total. GitHub's macos-26 took 161 s and $0.1860. Each Mac is the provider's smallest Apple Silicon size on macOS 26.

### Which GitHub Actions runner builds Docker images fastest?

The Docker test builds Plausible Analytics' production image, an Elixir release with npm-built assets, from scratch with buildx, then rebuilds it after a source change on a fresh runner, using each provider's own Docker layer cache where it has one. On Linux x64, Namespace built it fastest, in 103 s, ahead of Coreload (16 GB) (103 s) and Jog (Max) (103 s), and Buildkite rebuilt it fastest from cache, in 7 s. On Linux arm64, Avrea built it fastest, in 109 s, ahead of WarpBuild (121 s) and RunsOn (132 s), and Avrea rebuilt it fastest from cache, in 23 s.

### Which GitHub Actions runner starts jobs fastest?

On Linux x64, Depot (3 s), GitHub (3 s) and Avrea (16 GB) (6 s) started jobs soonest. On Linux arm64, Depot (3 s), GitHub (6 s) and Avrea (9 s) started jobs soonest. On macOS, WarpBuild (5 s), Tuist (6 s) and GitHub (7 s) started jobs soonest. Queue time is from the job being created to a runner picking it up, from the GitHub API.

### How often are the results updated?

The benchmark runs daily on GitHub Actions and the code is open source. These results were updated on 1 January 2027, covering 37 providers.

## Links

- [Interactive results](https://runnersbench.com/): tables, price and speed chart, leaderboards and comparisons
- [Markdown report](https://runnersbench.com/report.md): every metric, including the hardware tests, with ranges
- [data.json](https://runnersbench.com/data.json): per-runner medians, ranges, specs and prices
- [history.json](https://runnersbench.com/history.json): each runner's median from every daily run
- [results.json](https://runnersbench.com/results.json): every raw sample
- [About](https://runnersbench.com/about), [Contact](https://runnersbench.com/contact) and [Privacy](https://runnersbench.com/privacy)
- [Source and methodology](https://github.com/lockyer-labs/runnersbench): the benchmark script, workflow and provider list
