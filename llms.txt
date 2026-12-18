# runnersbench

> Independent, open-source benchmarks of 34 GitHub Actions runner providers (Archil, Avrea, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, FlameWill, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat), run side by side on 4 vCPU Linux x64 and arm64 runners and each provider's smallest Apple Silicon Mac. Results are refreshed daily; these were updated on 18 December 2026.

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
| [Coreload (16 GB)](https://coreload.com/) | coreload-fast-4core-4thread-16gb | $0.004 | per second | 196 | $0.0132 | 28.7 | 15.6 | 4.4 | 21.5 | 102 | 24.1 | 8.0 | 2.5 | 1.5 | 3.3 |
| [Jog (Max)](https://usejog.com/) | jog-max-4vcpu | $0.0048 | per second | 202 | $0.0162 | 32.0 | 17.4 | 5.2 | 23.2 | 116 | 3.3 | 20.0 | 4.8 | 2.2 | 14.6 |
| [Namespace](https://namespace.so/) | nscloud-ubuntu-24.04-amd64-4x8 | $0.004 | per minute, rounded up after 15 s, 1 min minimum | 208 | $0.0200 | 34.4 | 18.3 | 4.9 | 23.8 | 103 | 21.4 | 7.0 | 4.7 | 4.7 | 4.2 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-x64/env=bench | $0.0027 | per second, 1 min minimum | 209 | $0.0112* | 32.3 | 16.8 | 4.8 | 26.3 | 105 | 22.4 | 18.0 | 5.0 | 1.5 | 2.1 |
| [Avrea (8 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu-8gb | $0.006 | per second | 216 | $0.0217 | 32.6 | 17.1 | 5.0 | 23.5 | 115 | 23.1 | 9.0 | 3.1 | 1.6 | 1.9 |
| [Avrea (16 GB)](https://avrea.com/) | avrea-ubuntu-24.04-4-vcpu | $0.008 | per second | 216 | $0.0291 | 32.7 | 16.0 | 5.0 | 23.1 | 115 | 23.4 | 9.0 | 3.3 | 1.6 | 1.9 |
| [Luxor](https://luxor.ai/) | luxor-ubuntu-medium-4c-8g | $0.008 | per second | 218 | $0.0293 | 33.0 | 21.5 | 5.7 | 23.0 | 112 | 22.6 | 7.0 | 3.0 | 1.4 | 2.2 |
| [Jog](https://usejog.com/) | jog-4vcpu | $0.0024 | per second | 221 | $0.0089 | 34.9 | 19.3 | 5.4 | 23.5 | 134 | 4.3 | 20.0 | 3.0 | 2.6 | 24.4 |
| [Checklane](https://checklane.sh/) | checklane-4vcpu-ubuntu-2404 | $0.004 | per second | 230 | $0.0154 | 33.1 | 18.1 | 5.2 | 22.8 | 127 | 26.1 | 7.0 | 2.5 | 2.2 | 1.5 |
| [Coreload (8 GB)](https://coreload.com/) | coreload-fast-2core-4thread-8gb | $0.002 | per second | 231 | $0.0078 | 36.2 | 20.2 | 6.1 | 29.6 | 115 | 21.0 | 8.0 | 2.5 | 1.6 | 3.3 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-4 | $0.012 | per second | 235 | $0.0472* | 37.8 | 22.7 | 5.4 | 27.1 | 134 | 7.6 | 3.0 | 3.3 | 2.1 | 3.3 |
| [Tuist](https://tuist.dev/) | tuist-linux-large | $0.0048 | per second | 240 | $0.0194 | 31.9 | 17.0 | 4.7 | 22.6 | 132 | 27.4 | 18.0 | 5.4 | 2.0 | 1.9 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404 | $0.008 | per minute, rounded up | 254 | $0.0480 | 41.7 | 22.2 | 6.1 | 31.6 | 129 | 25.3 | 9.0 | 29.0 | 2.4 | 2.1 |
| [boat](https://boat.dev/) | boat | $0.0035 | per second | 283 | $0.0166* | 36.9 | 23.7 | 5.9 | 29.9 | 148 | 37.8 | 8.0 | 6.7 | 3.1 | 12.1 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4 | $0.004 | per minute, rounded up | 301 | $0.0240 | 44.9 | 25.0 | 7.3 | 36.6 | 134 | 46.8 | 12.0 | 10.6 | 14.4 | 10.0 |
| [WarpBuild (xfast)](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-2x-xfast | $0.006 | per minute, rounded up | 302 | $0.0360 | 47.1 | 26.7 | 7.0 | 37.2 | 148 | 39.4 | 9.0 | 6.4 | 2.2 | 2.9 |
| [Buildkite](https://buildkite.com/) | buildkite-linux-amd64-4x16 | $0.016 | per second | 310 | $0.0829* | 36.2 | 23.5 | 6.3 | 26.6 | 211 | 6.6 | 9.4 | 7.7 | 7.8 | 6.4 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-x64-4x | $0.008 | per minute, rounded up | 333 | $0.0560 | 49.9 | 29.5 | 8.0 | 38.5 | 145 | 42.9 | 9.0 | 6.7 | 2.2 | 3.0 |
| [Beam](https://www.beam.cloud/) | beam-4vcpu-ubuntu-2404 | $0.006 | per second | 353 | $0.0354 | 32.2 | 19.9 | 4.9 | 30.5 | 120 | 141 | 8.0 | 7.0 | 20.5 | 5.4 |
| [Instabox](https://instabox.sh/) | instabox-medium | $0.000567 | per second | 353 | $0.0034* | 42.0 | 27.6 | 6.5 | 29.4 | 164 | 103 | 13.0 | 5.4 | 28.3 | 7.0 |
| [Archil](https://archil.com/) | archil-ubuntu-24.04-4cpu | $0.009 | per minute, rounded up | 380 | $0.0720* | 39.3 | 26.5 | 5.8 | 28.7 | 144 | 138 | 9.0 | 8.4 | 21.6 | 5.9 |
| [Homemade](https://homemade.dev/) | homemade-small | $0.00054 | per second | 400 | $0.0036* | 51.4 | 36.9 | 8.8 | 39.8 | 220 | 41.0 | 9.0 | 14.5 | 7.7 | 8.7 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04 | $0.012 | per minute, rounded up | 403 | $0.1080* | 55.3 | 35.0 | 10.4 | 58.3 | 185 | 59.2 | 4.0 | 21.3 | 12.5 | 5.5 |
| [StarSling](https://starsling.dev/) | starsling-ubuntu-24.04 | $0.008 | per second | 425 | $0.0569 | 32.9 | 19.5 | 5.0 | 23.9 | 144 | 182 | 7.0 | 7.2 | 6.3 | 4.6 |
| [Monk CI](https://monkci.com/) | monkci-ubuntu-24.04-4 | $0.008 | per minute, rounded up | 434 | $0.0720* | 47.1 | 30.9 | 8.5 | 40.5 | 149 | 159 | 6.0 | 11.2 | 9.4 | 23.2 |
| [Celesto](https://celesto.ai/) | celesto-large | $0.00133333 | per second | 466 | $0.0104 | 64.9 | 31.5 | 9.8 | 40.2 | 239 | 70.2 | 13.0 | 3.8 | 4.7 | 6.1 |
| [RunJob](https://runjob.eu/) | puzl-ubuntu-24.04 | – | per second | 484 | – | 50.6 | 26.3 | 5.7 | 27.5 | 287 | 88.7 | 15.0 | 24.3 | 26.7 | 7.9 |
| [Latchkey](https://latchkey.dev/) | latchkey-medium | $0.005 | per minute, rounded up | 543 | $0.0550* | 75.3 | 48.7 | 13.8 | 94.2 | 245 | 62.6 | 47.0 | 41.5 | 6.2 | 4.6 |
| [Runloft](https://runloft.dev/) | runloft-ubuntu-24.04-4cpu | $0.006 | per second | 646 | $0.0648 | 90.0 | 61.0 | 12.6 | 53.8 | 336 | 113 | 616 | 12.6 | 16.6 | 15.4 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-linux-x64 | $0.0125 | per minute, rounded up | – | – | 53.7 | 34.0 | 9.0 | 45.0 | 160 | – | 29.0 | 10.9 | 6.0 | 8.3 |
| [CircleCI](https://circleci.com/) | circleci-linux-x86-large | $0.012 | per second | – | – | 76.8 | 46.9 | 14.8 | 66.2 | – | – | 14.1 | 18.1 | 3.5 | 3.7 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu | $0.007 | per second | – | – | 46.5 | 28.4 | 6.7 | 34.6 | 206 | – | 25.0 | 15.7 | 7.3 | 9.0 |

\* Compute cost only. Archil: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. boat: Needs a plan from $20 a month, which comes back as CI and VM time. Buildkite: 4 vCPU hosted agents need the Pro plan, $30 per active user a month. CircleCI: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. Homemade: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits. Instabox: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. Latchkey: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month. Monk CI: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Linux arm64

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Avrea](https://avrea.com/) | avrea-ubuntu-24.04-arm-4-vcpu | $0.024 | per second | 192 | $0.0772 | 23.5 | 13.9 | 3.9 | 19.3 | 108 | 22.9 | 11.0 | 4.2 | 2.3 | 2.3 |
| [RunsOn](https://runs-on.com/) | runs-on/fleet=ubuntu-arm64/env=bench | $0.0019 | per second, 1 min minimum | 238 | $0.0086* | 37.9 | 20.3 | 5.5 | 32.0 | 118 | 28.0 | 15.0 | 6.5 | 1.7 | 2.3 |
| [WarpBuild](https://www.warpbuild.com/) | warp-ubuntu-2404-arm64-4x | $0.006 | per minute, rounded up | 257 | $0.0360 | 39.4 | 20.9 | 5.6 | 30.6 | 124 | 34.6 | 7.0 | 17.4 | 3.8 | 2.4 |
| [Groundbox](https://groundbox.dev/) | groundbox-4vcpu-arm | $0.006 | per second | 287 | $0.0288 | 52.7 | 30.0 | 7.4 | 39.4 | 134 | 22.8 | 187 | 20.5 | 8.3 | 3.6 |
| [Depot](https://depot.dev/) | depot-ubuntu-24.04-arm-4 | $0.012 | per second | 324 | $0.0652* | 57.1 | 29.9 | 7.6 | 46.5 | 176 | 6.6 | 4.0 | 21.9 | 2.7 | 2.9 |
| [FlameWill](https://flamewill.com/) | flamewill-4vcpu-16gb-ubuntu-2404 | $0.0022 | per minute, rounded up | 389 | $0.0176 | 51.2 | 29.0 | 7.5 | 40.4 | 227 | 32.2 | 41.0 | 101 | 6.4 | 6.6 |
| [GitHub](https://github.com/features/actions) | ubuntu-24.04-arm | $0.008 | per minute, rounded up | 424 | $0.0640* | 61.9 | 39.9 | 9.4 | 49.4 | 206 | 51.2 | 8.0 | 18.2 | 10.3 | 5.5 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-4vcpu-ubuntu-2404-arm | $0.005 | per minute, rounded up | 579 | $0.0550 | 94.6 | 60.7 | 11.8 | 53.1 | 304 | 52.9 | 11.0 | 13.0 | 4.8 | 4.3 |
| [Ubicloud](https://www.ubicloud.com/) | ubicloud-standard-4-arm | $0.0025 | per minute, rounded up | 726 | $0.0338 | 128 | 70.3 | 14.3 | 68.7 | 351 | 80.7 | 19.0 | 23.9 | 17.0 | 11.7 |

\* Compute cost only. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. GitHub: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan. RunsOn: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## macOS

| Provider | Runner label | $ per minute | Billing | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Groundbox](https://groundbox.dev/) | groundbox-macos | $0.05 | per second | 28.6 | $0.0242 | 13.9 | – | 2.3 | 12.3 | – | – | 10.0 | 6.1 | 3.0 | 4.8 |
| [Instabox](https://instabox.sh/) | instabox-macos | $0.04 | per minute, rounded up | 32.1 | $0.0400* | 16.4 | – | 3.5 | 12.2 | – | – | 14.0 | 3.6 | 22.3 | 11.0 |
| [Avrea](https://avrea.com/) | avrea-macos-26-8-vcpu | $0.08 | per second | 32.7 | $0.0440 | 16.7 | – | 2.9 | 13.2 | – | – | 22.0 | 4.1 | 2.6 | 2.4 |
| [Luxor](https://luxor.ai/) | luxor-macos-26-small | $0.08 | per second | 33.0 | $0.0440 | 16.3 | – | 2.7 | 13.6 | – | – | 13.0 | 4.4 | 2.9 | 3.2 |
| [Tuist](https://tuist.dev/) | tuist-macos | $0.05 | per second | 38.1 | $0.0325 | 19.3 | – | 3.0 | 15.7 | – | – | 7.0 | 5.0 | 2.1 | 1.8 |
| [WarpBuild](https://www.warpbuild.com/) | warp-macos-26-arm64-6x | $0.08 | per minute, rounded up | 39.6 | $0.0800 | 20.6 | – | 3.8 | 15.4 | – | – | 5.0 | 4.3 | 1.9 | 2.8 |
| [Depot](https://depot.dev/) | depot-macos-26 | $0.08 | per second | 40.5 | $0.0547* | 21.0 | – | 3.7 | 15.7 | – | – | 159 | 17.3 | 4.1 | 4.5 |
| [Bitrise](https://bitrise.io/) | bitrise-runner-macos-26 | $0.03 | per minute, rounded up | 41.5 | $0.0300* | 22.5 | – | 3.3 | 15.6 | – | – | 32.0 | 22.1 | 5.8 | 6.5 |
| [Blacksmith](https://www.blacksmith.sh/) | blacksmith-6vcpu-macos-26 | $0.08 | per minute, rounded up | 41.5 | $0.0800 | 21.7 | – | 3.6 | 16.1 | – | – | 32.0 | 2.8 | 3.7 | 2.7 |
| [GitHub](https://github.com/features/actions) | macos-26 | $0.062 | per minute, rounded up | 158 | $0.1860 | 97.1 | – | 20.9 | 43.8 | – | – | 262 | 11.3 | 17.5 | 13.6 |

\* Compute cost only. Bitrise: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate. Depot: Needs a plan: Developer is $20 a month with 2,000 minutes included. Instabox: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.

## Questions

### Which GitHub Actions runner is the fastest?

On Linux x64, Coreload (16 GB) had the fastest CI total, 196 s, ahead of Jog (Max) (202 s) and Namespace (208 s). On Linux arm64, Avrea had the fastest CI total, 192 s, ahead of RunsOn (238 s) and WarpBuild (257 s). On macOS, Groundbox had the fastest CI total, 29 s, ahead of Instabox (32 s) and Avrea (33 s). The CI total is a CI job (a Redis build with make -j, PostHog's lint and ty type check, and Zod's test suite run back to back) plus a cold and a cached Plausible Docker build; Macs skip the type check, which needs more memory than the smallest Macs have, and Docker. Times are the median of three runs.

### Which GitHub Actions runner is the cheapest?

On Linux x64, Coreload (8 GB) was the cheapest pay-as-you-go runner at $0.0078 for the CI total, against $0.1080 for GitHub. Instabox's compute cost was lower, at $0.0034, but extra costs apply: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time. On Linux arm64, FlameWill was the cheapest pay-as-you-go runner at $0.0176 for the CI total, against $0.0772 for Avrea. RunsOn's compute cost was lower, at $0.0086, but extra costs apply: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute. On macOS, Groundbox was the cheapest pay-as-you-go runner at $0.0242 for the CI total, against $0.1860 for GitHub. Costs use each provider's list price and how it rounds a job's duration; providers that need a plan or charge other fees are listed but not ranked cheapest.

### Which runner providers are compared?

Linux x64: Archil, Avrea (16 GB), Avrea (8 GB), Beam, Bitrise, Blacksmith, Buildkite, Celesto, Checklane, CircleCI, Coreload (16 GB), Coreload (8 GB), Depot, GitHub, Groundbox, Homemade, Instabox, Jog, Jog (Max), Latchkey, Luxor, Monk CI, Namespace, RunJob, Runloft, RunsOn, StarSling, Tuist, Ubicloud, WarpBuild, WarpBuild (xfast) and boat. Linux arm64: Avrea, Blacksmith, Depot, FlameWill, GitHub, Groundbox, RunsOn, Ubicloud and WarpBuild. macOS: Avrea, Bitrise, Blacksmith, Depot, GitHub, Groundbox, Instabox, Luxor, Tuist and WarpBuild. Linux runners are each provider's 4 vCPU size on Ubuntu 24.04; Macs are each provider's smallest Apple Silicon size on macOS 26.

### How are the runners benchmarked?

Every runner runs the same script at the same moment, three times: sysbench CPU and memory tests after a warm-up, fio sequential, 4k random and fsync disk tests, a 10-second sustained download test, package installs, a 1 GB actions/cache save and restore, a cold and a cached build of Plausible's Docker image, a Redis build, PostHog's lint and type check, and Zod's tests. Queue time comes from the GitHub API. The site shows each metric's median and the spread across runs.

### Why do some runners cost more for short jobs?

Archil, Bitrise, Blacksmith, FlameWill, GitHub, Instabox, Latchkey, Monk CI, Namespace, Ubicloud, WarpBuild and WarpBuild (xfast) bill by the minute, rounding every job up, so a 25-second job is charged as a full minute. Per-second providers charge only for the time used, which makes a large difference for short jobs.

### Which runners are faster than GitHub's own runners?

On Linux x64, GitHub's ubuntu-24.04 took 403 s. Faster: Coreload (16 GB) 2.1×, Jog (Max) 2.0×, Namespace 1.9×, RunsOn 1.9×, Avrea (8 GB) 1.9×, Avrea (16 GB) 1.9×, Luxor 1.8×, Jog 1.8×, Checklane 1.8×, Coreload (8 GB) 1.7×, Depot 1.7×, Tuist 1.7×, Blacksmith 1.6×, boat 1.4×, Ubicloud 1.3×, WarpBuild (xfast) 1.3×, Buildkite 1.3×, WarpBuild 1.2×, Beam 1.1×, Instabox 1.1× and Archil 1.1×. About the same: Homemade. Slower: StarSling, Monk CI, Celesto, RunJob, Latchkey and Runloft. On Linux arm64, GitHub's ubuntu-24.04-arm took 424 s. Faster: Avrea 2.2×, RunsOn 1.8×, WarpBuild 1.6×, Groundbox 1.5×, Depot 1.3× and FlameWill 1.1×. Slower: Blacksmith and Ubicloud. On macOS, GitHub's macos-26 took 158 s. Faster: Groundbox 5.5×, Instabox 4.9×, Avrea 4.8×, Luxor 4.8×, Tuist 4.2×, WarpBuild 4.0×, Depot 3.9×, Bitrise 3.8× and Blacksmith 3.8×. Each figure is how many times faster the runner ran the CI total than GitHub's runner on the same platform.

### Is GitHub's arm64 runner faster than its x64 runner?

No: ubuntu-24.04-arm ran the CI total in 424 s against 403 s on ubuntu-24.04. Zod's tests: 61.9 s on arm64, 55.3 s on x64. PostHog's lint: 9.4 s on arm64, 10.4 s on x64. The Redis build: 49.4 s on arm64, 58.3 s on x64. Both are GitHub's standard 4 vCPU Linux runners on Ubuntu 24.04.

### What is the fastest and cheapest macOS runner for GitHub Actions?

Groundbox was both the fastest Mac, running the CI total in 29 s, and the cheapest pay-as-you-go one, at $0.0242 for the CI total. GitHub's macos-26 took 158 s and $0.1860. Each Mac is the provider's smallest Apple Silicon size on macOS 26.

### Which GitHub Actions runner builds Docker images fastest?

The Docker test builds Plausible Analytics' production image, an Elixir release with npm-built assets, from scratch with buildx, then rebuilds it after a source change on a fresh runner, using each provider's own Docker layer cache where it has one. On Linux x64, Coreload (16 GB) built it fastest, in 102 s, ahead of Namespace (103 s) and RunsOn (105 s), and Jog (Max) rebuilt it fastest from cache, in 3 s. On Linux arm64, Avrea built it fastest, in 108 s, ahead of RunsOn (118 s) and WarpBuild (124 s), and Depot rebuilt it fastest from cache, in 7 s.

### Which GitHub Actions runner starts jobs fastest?

On Linux x64, Depot (3 s), GitHub (4 s) and Monk CI (6 s) started jobs soonest. On Linux arm64, Depot (4 s), WarpBuild (7 s) and GitHub (8 s) started jobs soonest. On macOS, WarpBuild (5 s), Tuist (7 s) and Groundbox (10 s) started jobs soonest. Queue time is from the job being created to a runner picking it up, from the GitHub API.

### How often are the results updated?

The benchmark runs daily on GitHub Actions and the code is open source. These results were updated on 18 December 2026, covering 34 providers.

## Links

- [Interactive results](https://runnersbench.com/): tables, price and speed chart, leaderboards and comparisons
- [Markdown report](https://runnersbench.com/report.md): every metric, including the hardware tests, with ranges
- [data.json](https://runnersbench.com/data.json): per-runner medians, ranges, specs and prices
- [history.json](https://runnersbench.com/history.json): each runner's median from every daily run
- [results.json](https://runnersbench.com/results.json): every raw sample
- [About](https://runnersbench.com/about), [Contact](https://runnersbench.com/contact) and [Privacy](https://runnersbench.com/privacy)
- [Source and methodology](https://github.com/lockyer-labs/runnersbench): the benchmark script, workflow and provider list
