# runnersbench

> Independent, open-source benchmarks of 37 GitHub Actions runner providers (Archil, Avrea, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Coreload Lite, Depot, FlameWill, GitHub, Groundbox, Heaven, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat), run side by side on 4 vCPU Linux x64 and arm64 runners and each provider's smallest Apple Silicon Mac. Results are refreshed daily; these were updated on 31 December 2026.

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
| [Jog (Max)](https://usejog.com/) | jog-max-4vcpu | $0.0048 | per second | 199 | $0.0161 | 30.1 | 15.6 | 4.9 | 22.6 | 102 | 24.2 | 6.0 | 3.5 | 1.6 | 1.7 |
| [Coreload (16 GB)](https://coreload.com/) | coreload-fast-4core-4thread-16gb | $0.004 | per second | 200 | $0.0135 | 28.6 | 16.9 | 4.4 | 21.5 | 102 | 25.7 | 11.0 | 2.6 | 3.2 | 2.3 |
| [Luxor](https://luxor.ai/) | luxor-ubuntu-medium-4c-8g | $0.008 | per second | 206 | $0.0277 | 32.3 | 16.6 | 4.9 | 22.8 | 107 | 21.4 | 7.0 | 2.9 | 1.3 | 2.3 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-x64/env=bench | $0.0027 | per second, 1 min minimum | 210 | $0.0112* | 32.3 | 19.2 | 4.8 | 26.4 | 105 | 22.0 | 15.0 | 3.5 | 1.3 | 2.7 |
| [Avrea (16 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu | $0.008 | per second | 211 | $0.0284 | 31.3 | 16.9 | 5.3 | 24.0 | 109 | 23.4 | 6.0 | 2.8 | 1.7 | 2.0 |
| [Tuist](https://tuist.dev/) | tuist-linux-large | $0.0048 | per second | 216 | $0.0174 | 31.4 | 18.1 | 4.6 | 22.5 | 113 | 28.3 | 11.0 | 2.2 | 1.2 | 1.5 |
| [Avrea (8 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu-8gb | $0.006 | per second | 222 | $0.0223 | 35.7 | 19.0 | 5.2 | 23.7 | 117 | 23.6 | 6.0 | 2.9 | 1.8 | 2.0 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404 | $0.008 | per minute, rounded up | 233 | $0.0480 | 31.8 | 20.6 | 5.1 | 24.8 | 128 | 22.4 | 9.0 | 19.1 | 2.6 | 2.7 |
| [Coreload Lite](https://coreload.com/) | coreload-lite-4vcpu-8gb | $0.001 | per second | 238 | $0.0040 | 34.1 | 25.0 | 6.3 | 30.3 | 111 | 30.1 | 14.0 | 2.8 | 3.7 | 2.3 |
| [Heaven](https://heaven.dev/) | heaven-medium | $0.00054 | per second | 239 | $0.0022 | 36.1 | 21.1 | 5.8 | 27.0 | 117 | 29.5 | 8.0 | 2.4 | 30.7 | 11.2 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu | $0.007 | per second | 241 | $0.0282 | 33.1 | 20.7 | 5.2 | 24.6 | 126 | 32.7 | 6.0 | 4.8 | 1.4 | 2.1 |
| [Coreload (8 GB)](https://coreload.com/) | coreload-fast-2core-4thread-8gb | $0.002 | per second | 241 | $0.0081 | 36.3 | 20.2 | 6.2 | 29.5 | 115 | 28.5 | 20.0 | 3.0 | 3.2 | 1.9 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-4 | $0.012 | per second | 245 | $0.0496* | 37.1 | 20.6 | 5.7 | 27.0 | 128 | 26.9 | 3.0 | 3.3 | 2.2 | 4.0 |
| [Namespace](https://namespace.so/) | nscloud-ubuntu-24.04-amd64-4x8 | $0.004 | per minute, rounded up after 15 s, 1 min minimum | 250 | $0.0200 | 30.6 | 16.7 | 4.8 | 22.5 | 134 | 41.4 | 6.0 | 186 | 4.7 | 4.1 |
| [Checklane](https://checklane.sh/) | checklane-4vcpu-ubuntu-2404 | $0.004 | per second | 252 | $0.0169 | 35.6 | 18.3 | 5.2 | 24.5 | 145 | 24.6 | 13.0 | 4.6 | 2.5 | 2.0 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-4x | $0.008 | per minute, rounded up | 271 | $0.0480 | 48.0 | 28.7 | 6.9 | 31.8 | 144 | 31.5 | 7.0 | 4.9 | 1.7 | 2.8 |
| [Jog](https://usejog.com/) | jog-4vcpu | $0.0024 | per second | 275 | $0.0110 | 44.0 | 21.8 | 5.8 | 26.3 | 144 | 29.7 | 8.0 | 3.8 | 3.1 | 3.3 |
| [Archil](https://archil.com/) | archil-ubuntu-24.04-4cpu | $0.009 | per minute, rounded up | 284 | $0.0540* | 38.5 | 25.7 | 5.9 | 31.2 | 138 | 46.5 | 8.0 | 3.6 | 20.2 | 5.4 |
| [boat](https://boat.dev/) | boat | $0.0035 | per second | 284 | $0.0166* | 46.8 | 22.4 | 6.1 | 30.2 | 145 | 32.2 | 9.0 | 7.4 | 3.6 | 11.9 |
| [Beam](https://www.beam.cloud/) | beam-4vcpu-ubuntu-2404 | $0.006 | per second | 286 | $0.0288 | 39.6 | 21.2 | 5.1 | 28.0 | 155 | 43.8 | 13.0 | 4.2 | 11.7 | 4.5 |
| [WarpBuild (xfast)](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-2x-xfast | $0.006 | per minute, rounded up | 293 | $0.0360 | 48.5 | 26.7 | 7.5 | 31.9 | 140 | 32.4 | 7.0 | 5.5 | 1.8 | 2.5 |
| [StarSling](https://starsling.dev/) | starsling-ubuntu-24.04 | $0.008 | per second | 302 | $0.0405 | 30.7 | 22.2 | 4.9 | 22.8 | 157 | 63.0 | 9.0 | 9.1 | 9.6 | 19.9 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4 | $0.004 | per minute, rounded up | 308 | $0.0280 | 47.7 | 28.7 | 7.4 | 34.3 | 149 | 36.4 | 12.0 | 9.7 | 12.5 | 10.2 |
| [Buildkite](https://buildkite.com/) | buildkite-linux-amd64-4x16 | $0.016 | per second | 310 | $0.0829* | 36.2 | 23.5 | 6.3 | 26.6 | 211 | 6.6 | 9.4 | 7.7 | 7.8 | 6.4 |
| [Monk CI](https://monkci.com/) | monkci-ubuntu-24.04-4 | $0.008 | per minute, rounded up | 321 | $0.0560* | 47.2 | 31.5 | 8.8 | 40.9 | 149 | 42.2 | 9.0 | 13.8 | 10.0 | 38.4 |
| [Celesto](https://celesto.ai/) | celesto-large | $0.00133333 | per second | 347 | $0.0077 | 55.7 | 32.5 | 10.1 | 45.8 | 164 | 37.0 | 8.0 | 2.0 | 3.7 | 5.1 |
| [Homemade](https://homemade.dev/) | homemade-small | $0.00054 | per second | 399 | $0.0036* | 51.3 | 38.3 | 8.9 | 38.6 | 213 | 47.2 | 7.0 | 10.0 | 4.5 | 4.9 |
| [RunJob](https://runjob.eu/) | puzl-ubuntu-24.04 | – | per second | 474 | – | 49.6 | 24.1 | 5.7 | 27.4 | 195 | 86.9 | 12.0 | 20.2 | 21.1 | 7.7 |
| [Run Cloud](https://run.cloud/) | runcloud-standard-4 | $0.00138888 | per second | 536 | $0.0124 | 63.4 | 34.6 | 9.7 | 47.2 | 164 | 170 | 12.0 | 4.5 | 69.5 | 15.9 |
| [Latchkey](https://latchkey.dev/) | latchkey-medium | $0.005 | per minute, rounded up | 538 | $0.0550* | 76.4 | 53.5 | 13.8 | 89.6 | 245 | 62.4 | 46.0 | 30.2 | 5.3 | 3.9 |
| [Instabox](https://instabox.sh/) | instabox-medium | $0.000567 | per second | 548 | $0.0052* | 65.5 | 38.2 | 8.1 | 35.9 | 207 | 193 | 13.0 | 7.4 | 24.7 | 8.8 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04 | $0.012 | per minute, rounded up | 564 | $0.1260* | 68.8 | 40.8 | 11.5 | 56.4 | 219 | 176 | 4.0 | 18.6 | 6.0 | 5.2 |
| [Runloft](https://runloft.dev/) | runloft-ubuntu-24.04-4cpu | $0.006 | per second | 718 | $0.0720 | 94.9 | 56.5 | 13.8 | 61.0 | 360 | 62.3 | 1,895 | 9.8 | 8.8 | 6.5 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-linux-x64 | $0.0125 | per minute, rounded up | – | – | 47.1 | 27.1 | 7.9 | 39.6 | 138 | – | 24.0 | 8.3 | 4.5 | 6.6 |
| [CircleCI](https://circleci.com/) | circleci-linux-x86-large | $0.012 | per second | – | – | 75.4 | 46.4 | 14.6 | 63.7 | – | – | 36.5 | 18.5 | 3.2 | 3.6 |

\* Compute cost only. Archil: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. boat: Needs a plan from $20 a month, which comes back as CI and VM time. Buildkite: 4 vCPU hosted agents need the Pro plan, $30 per active user a month. CircleCI: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. Homemade: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. Instabox: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. Latchkey: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month. Monk CI: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Linux arm64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Avrea](https://avrea.com/) | avrea-ubuntu-24.04-arm-4-vcpu | $0.024 | per second | 201 | $0.0812 | 23.0 | 13.5 | 3.7 | 19.3 | 111 | 22.2 | 12.0 | 3.9 | 2.1 | 2.2 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-arm64/env=bench | $0.0019 | per second, 1 min minimum | 241 | $0.0087* | 36.6 | 19.5 | 5.4 | 31.6 | 121 | 25.8 | 15.0 | 4.2 | 1.7 | 2.1 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-arm64-4x | $0.006 | per minute, rounded up | 246 | $0.0360 | 37.4 | 19.5 | 5.5 | 29.3 | 122 | 34.2 | 21.0 | 16.1 | 3.9 | 2.4 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-arm-4 | $0.012 | per second | 284 | $0.0570* | 42.9 | 23.1 | 5.6 | 30.6 | 153 | 29.0 | 4.0 | 5.1 | 2.4 | 4.5 |
| [FlameWill](https://flamewill.com/) | flamewill-4vcpu-16gb-ubuntu-2404 | $0.0022 | per minute, rounded up | 338 | $0.0154 | 51.0 | 29.2 | 7.5 | 40.1 | 171 | 29.8 | 36.0 | 5.2 | 4.2 | 4.7 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu-arm | $0.006 | per second | 351 | $0.0353 | 51.8 | 29.6 | 7.5 | 38.7 | 171 | 52.0 | 83.0 | 18.5 | 9.0 | 4.1 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04-arm | $0.008 | per minute, rounded up | 419 | $0.0640* | 66.1 | 41.7 | 9.4 | 53.2 | 202 | 52.0 | 7.0 | 17.5 | 6.0 | 5.6 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404-arm | $0.005 | per minute, rounded up | 544 | $0.0500 | 93.5 | 54.4 | 11.6 | 54.7 | 286 | 45.8 | 12.0 | 15.5 | 5.0 | 4.1 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4-arm | $0.0025 | per minute, rounded up | 734 | $0.0325 | 101 | 63.4 | 13.9 | 66.6 | 392 | 75.2 | 18.0 | 25.1 | 12.7 | 10.5 |

\* Compute cost only. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## macOS

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Groundbox](https://groundbox.dev/) | groundbox-macos | $0.05 | per second | 30.5 | $0.0258 | 15.6 | – | 2.4 | 12.5 | – | – | 110 | 6.9 | 3.2 | 5.4 |
| [Instabox](https://instabox.sh/) | instabox-macos | $0.04 | per minute, rounded up | 32.2 | $0.0400* | 16.4 | – | 3.7 | 12.1 | – | – | 10.0 | 3.5 | 19.5 | 11.1 |
| [Tuist](https://tuist.dev/) | tuist-macos | $0.05 | per second | 32.7 | $0.0275 | 16.7 | – | 2.7 | 13.2 | – | – | 8.0 | 2.7 | 29.4 | 6.4 |
| [Avrea](https://avrea.com/) | avrea-macos-26-8-vcpu | $0.08 | per second | 32.7 | $0.0440 | 16.7 | – | 2.9 | 13.2 | – | – | 25.0 | 4.2 | 2.7 | 2.5 |
| [Luxor](https://luxor.ai/) | luxor-macos-26-small | $0.08 | per second | 33.5 | $0.0453 | 17.5 | – | 2.7 | 14.0 | – | – | 14.0 | 4.1 | 2.7 | 3.5 |
| [WarpBuild](https://www.warpbuild.com/) | warp-macos-26-arm64-6x | $0.08 | per minute, rounded up | 38.6 | $0.0800 | 18.9 | – | 3.4 | 16.3 | – | – | 5.0 | 4.0 | 1.8 | 2.3 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-6vcpu-macos-26 | $0.08 | per minute, rounded up | 39.8 | $0.0800 | 20.8 | – | 3.3 | 15.3 | – | – | 29.0 | 5.7 | 4.6 | 2.9 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-macos-26 | $0.03 | per minute, rounded up | 41.6 | $0.0300* | 22.6 | – | 3.5 | 15.4 | – | – | 29.0 | 21.7 | 4.6 | 8.4 |
| [Depot](https://depot.dev/) | depot-macos-26 | $0.08 | per second | 49.0 | $0.0653* | 26.5 | – | 4.4 | 18.0 | – | – | 9.0 | 12.6 | 3.8 | 4.7 |
| [GitHub](https://github.com/features/actions) | macos-26 | $0.062 | per minute, rounded up | 184 | $0.2480 | 107 | – | 25.6 | 51.4 | – | – | 158 | 14.4 | 14.1 | 12.8 |

\* Compute cost only. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. Instabox: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.

## Questions

### Which GitHub Actions runner is the fastest?

On Linux x64, Jog (Max) had the fastest CI total, 199 s, ahead of Coreload (16 GB) (200 s) and Luxor (206 s). On Linux arm64, Avrea had the fastest CI total, 201 s, ahead of RunsOn (241 s) and WarpBuild (246 s). On macOS, Groundbox had the fastest CI total, 30 s, ahead of Instabox (32 s) and Tuist (33 s). The CI total is a CI job (a Redis build with make -j, PostHog's lint and ty type check, and Zod's test suite run back to back) plus a cold and a cached Plausible Docker build; Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Times are the median of three runs.

### Which GitHub Actions runner is the cheapest?

On Linux x64, Heaven was the cheapest pay-as-you-go runner at $0.0022 for the CI total, against $0.1260 for GitHub. On Linux arm64, FlameWill was the cheapest pay-as-you-go runner at $0.0154 for the CI total, against $0.0812 for Avrea. RunsOn's compute cost was lower, at $0.0087, but extra costs apply: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute. On macOS, Groundbox was the cheapest pay-as-you-go runner at $0.0258 for the CI total, against $0.2480 for GitHub. Costs use each provider's list price and how it rounds a job's duration; providers that need a plan or charge other fees are listed but not ranked cheapest.

### Which runner providers are compared?

Linux x64: Archil, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Coreload Lite, Depot, GitHub, Groundbox, Heaven, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, Run Cloud, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat. Linux arm64: Avrea, Blacksmith, Depot, FlameWill, GitHub, Groundbox, RunsOn, Ubicloud and WarpBuild. macOS: Avrea, Bitrise, Blacksmith, Depot, GitHub, Groundbox, Instabox, Luxor, Tuist and WarpBuild. Linux runners are each provider's 4 vCPU size on Ubuntu 24.04; Macs are each provider's smallest Apple Silicon size on macOS 26.

### How are the runners benchmarked?

Every runner runs the same script at the same moment, three times: sysbench CPU and memory tests after a warm-up, fio sequential, 4k random and fsync disk tests, a 10-second sustained download test, package installs, a 1 GB actions/cache save and restore, a cold and a cached build of Plausible's Docker image, a Redis build, PostHog's lint and type check, and Zod's tests. Queue time comes from the GitHub API. The site shows each metric's median and the spread across runs.

### Why do some runners cost more for short jobs?

Archil, Bitrise, Blacksmith, FlameWill, GitHub, Instabox, Latchkey, Monk CI, Namespace, Ubicloud, WarpBuild and WarpBuild (xfast) bill by the minute, rounding every job up, so a 25-second job is charged as a full minute. Per-second providers charge only for the time used, which makes a large difference for short jobs.

### Which runners are faster than GitHub's own runners?

On Linux x64, GitHub's ubuntu-24.04 took 564 s. Faster: Jog (Max) 2.8×, Coreload (16 GB) 2.8×, Luxor 2.7×, RunsOn 2.7×, Avrea (16 GB) 2.7×, Tuist 2.6×, Avrea (8 GB) 2.5×, Blacksmith 2.4×, Coreload Lite 2.4×, Heaven 2.4×, Groundbox 2.3×, Coreload (8 GB) 2.3×, Depot 2.3×, Namespace 2.3×, Checklane 2.2×, WarpBuild 2.1×, Jog 2.1×, Archil 2.0×, boat 2.0×, Beam 2.0×, WarpBuild (xfast) 1.9×, StarSling 1.9×, Ubicloud 1.8×, Buildkite 1.8×, Monk CI 1.8×, Celesto 1.6×, Homemade 1.4×, RunJob 1.2× and Run Cloud 1.1×. About the same: Latchkey and Instabox. Slower: Runloft. On Linux arm64, GitHub's ubuntu-24.04-arm took 419 s. Faster: Avrea 2.1×, RunsOn 1.7×, WarpBuild 1.7×, Depot 1.5×, FlameWill 1.2× and Groundbox 1.2×. Slower: Blacksmith and Ubicloud. On macOS, GitHub's macos-26 took 184 s. Faster: Groundbox 6.0×, Instabox 5.7×, Tuist 5.6×, Avrea 5.6×, Luxor 5.5×, WarpBuild 4.8×, Blacksmith 4.6×, Bitrise 4.4× and Depot 3.8×. Each figure is how many times faster the runner ran the CI total than GitHub's runner on the same platform.

### Is GitHub's arm64 runner faster than its x64 runner?

Yes: ubuntu-24.04-arm ran the CI total in 419 s against 564 s on ubuntu-24.04, 1.3× as fast. Zod's tests: 66.1 s on arm64, 68.8 s on x64. PostHog's lint: 9.4 s on arm64, 11.5 s on x64. The Redis build: 53.2 s on arm64, 56.4 s on x64. Both are GitHub's standard 4 vCPU Linux runners on Ubuntu 24.04.

### What is the fastest and cheapest macOS runner for GitHub Actions?

Groundbox was both the fastest Mac, running the CI total in 30 s, and the cheapest pay-as-you-go one, at $0.0258 for the CI total. GitHub's macos-26 took 184 s and $0.2480. Each Mac is the provider's smallest Apple Silicon size on macOS 26.

### Which GitHub Actions runner builds Docker images fastest?

The Docker test builds Plausible Analytics' production image, an Elixir release with npm-built assets, from scratch with buildx, then rebuilds it after a source change on a fresh runner, using each provider's own Docker layer cache where it has one. On Linux x64, Jog (Max) built it fastest, in 102 s, ahead of Coreload (16 GB) (102 s) and RunsOn (105 s), and Buildkite rebuilt it fastest from cache, in 7 s. On Linux arm64, Avrea built it fastest, in 111 s, ahead of RunsOn (121 s) and WarpBuild (122 s), and Avrea rebuilt it fastest from cache, in 22 s.

### Which GitHub Actions runner starts jobs fastest?

On Linux x64, Depot (3 s), GitHub (4 s) and Avrea (16 GB) (6 s) started jobs soonest. On Linux arm64, Depot (4 s), GitHub (7 s) and Avrea (12 s) started jobs soonest. On macOS, WarpBuild (5 s), Tuist (8 s) and Depot (9 s) started jobs soonest. Queue time is from the job being created to a runner picking it up, from the GitHub API.

### How often are the results updated?

The benchmark runs daily on GitHub Actions and the code is open source. These results were updated on 31 December 2026, covering 37 providers.

## Links

- [Interactive results](https://runnersbench.com/): tables, price and speed chart, leaderboards and comparisons
- [Markdown report](https://runnersbench.com/report.md): every metric, including the hardware tests, with ranges
- [data.json](https://runnersbench.com/data.json): per-runner medians, ranges, specs and prices
- [history.json](https://runnersbench.com/history.json): each runner's median from every daily run
- [results.json](https://runnersbench.com/results.json): every raw sample
- [About](https://runnersbench.com/about), [Contact](https://runnersbench.com/contact) and [Privacy](https://runnersbench.com/privacy)
- [Source and methodology](https://github.com/lockyer-labs/runnersbench): the benchmark script, workflow and provider list
