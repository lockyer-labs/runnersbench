# Runner benchmark report

Benchmark version 6. 3 samples from 1 workflow run(s). Benchmark values are medians across samples, with the lowest to highest sample in brackets; the best median in each column is bold.

## Runners

| Provider | Label | CPU | vCPUs | Memory (GiB) | Disk (GB) | Virtualization | Location | Network | Samples |
|---|---|---|---|---|---|---|---|---|---|
| lizard | `lizard-medium-ubuntu-2404` | Intel(R) Xeon(R) Processor @ 2.20GHz<br>Intel(R) Xeon(R) Processor @ 2.40GHz | 4 | 7.8 | 17 | kvm | Warrenton, US | AS16276 OVH SAS | 3 |

## Benchmarks

| Provider | Label | CI job (s) | $ per CI job | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) | Plausible Docker build, cached (s) | CPU 1 thread (events/s) | CPU all threads (events/s) | Memory bandwidth (MiB/s) | Seq read (MB/s) | Seq write (MB/s) | 4k rand read (IOPS) | 4k rand write (IOPS) | fsync writes (/s) | Download (MB/s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lizard | `lizard-medium-ubuntu-2404` | 227 (207 to 232) | $0.0020 ($0.0019 to $0.0021)\* | 87.6 (80.7 to 95.4) | 55.9 (48.7 to 62.1) | 15.0 (14.0 to 15.5) | 64.0 (62.3 to 65.1) | 329 (322 to 341) | 51.0 | 16.3 (15.5 to 17.0) | 8.2 (7.0 to 8.2) | 11.8 (11.6 to 12.7) | 72.1 (68.7 to 92.3) | 1,027 (972 to 1,049) | 4,070 (3,793 to 4,172) | 30,440 (25,947 to 32,281) | 2,118 (1,402 to 2,267) | 614 (357 to 698) | 205,699 (195,331 to 220,600) | 51,326 (50,385 to 60,812) | 4,097 (3,863 to 4,140) | 590 (354 to 596) |

\* Not plain pay-as-you-go, so the cost above leaves out:

- `lizard-medium-ubuntu-2404`: Pro costs $19 a month and includes $19 of usage.
