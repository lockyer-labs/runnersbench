# Runner benchmark report

Benchmark version 6. 155 samples from 2 workflow run(s). Benchmark values are medians across samples, with the lowest to highest sample in brackets; the best median in each column is bold.

## Runners

| Provider | Label | CPU | vCPUs | Memory (GiB) | Disk (GB) | Virtualization | Location | Network | Samples |
|---|---|---|---|---|---|---|---|---|---|
| avrea | `avrea-ubuntu-24.04-arm-4-vcpu` | - | 4 | 14.7 | 155 | vm-other | Helsinki, FI | AS209378 Inios Oy | 3 |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404-arm` | Ampere-1a | 4 | 11.7 | 133 | – | Phoenix, US | AS20454 SECURED SERVERS LLC | 3 |
| depot | `depot-ubuntu-24.04-arm-4` | Neoverse-V3 | 4 | 15.6 | 156 | – | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| flamewill | `flamewill-4vcpu-16gb-ubuntu-2404` | Neoverse-V2 | 4 | 30.8 | 879 | – | Stockholm, SE | AS16509 Amazon.com, Inc. | 3 |
| github | `ubuntu-24.04-arm` | Neoverse-N2 | 4 | 15.6 | 155 | microsoft | Cheyenne, US | AS8075 Microsoft Corporation | 3 |
| groundbox | `groundbox-4vcpu-arm` | -<br>Neoverse-V2 | 4 | 15.6 | 77 | google | North Charleston, US | AS396982 Google LLC | 3 |
| runson | `runs-on/fleet=ubuntu-arm64/env=bench` | Neoverse-V3 | 4 | 15.3 | 15 | amazon | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| ubicloud | `ubicloud-standard-4-arm` | Neoverse-N1 | 4 | 11.6 | 155 | – | Frankfurt am Main, DE | AS28753 Leaseweb Deutschland GmbH | 3 |
| warpbuild | `warp-ubuntu-2404-arm64-4x` | Neoverse-V3 | 4 | 15.3 | 155 | amazon | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| avrea | `avrea-macos-26-8-vcpu` | Apple M5 Max (Virtual) | 8 | 24.0 | 361 | apple | Helsinki, FI | AS209378 Inios Oy | 3 |
| bitrise | `bitrise-runner-macos-26` | Apple M5 Pro (Virtual) | 9 | 27.0 | 340 | apple | Ashburn, US | AS36480 Bitrise | 3 |
| blacksmith | `blacksmith-6vcpu-macos-26` | Apple M5 Max (Virtual) | 6 | 24.0 | 439 | apple | San Jose, US | AS402960 MACWEB | 3 |
| depot | `depot-macos-26` | Apple M4 (Virtual) | 8 | 20.0 | 424 | apple | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| github | `macos-26` | Apple M1 (Virtual) | 3 | 7.0 | 343 | apple | Dulles Town Center, US | AS8075 Microsoft Corporation | 2 |
| groundbox | `groundbox-macos` | Apple M6 (Virtual) | 12 | 12.0 | 139 | apple | Hillsboro, US | AS16276 OVH SAS | 3 |
| instabox | `instabox-macos` | Apple M6 (Virtual) | 6 | 8.0 | 193 | apple | St. Louis, US | AS30083 velia.net | 3 |
| luxor | `luxor-macos-26-small` | Apple M5 Pro (Virtual) | 9 | 19.0 | 499 | apple | Seattle, US | AS19538 Luxor | 3 |
| tuist | `tuist-macos` | Apple M5 Pro (Virtual) | 9 | 24.0 | 284 | apple | Berlin, DE | AS218377 Tuist GmbH | 3 |
| warpbuild | `warp-macos-26-arm64-6x` | Apple M5 Pro (Virtual) | 6 | 22.0 | 424 | apple | San Francisco, US | AS395337 MacStadium, Inc. | 3 |
| archil | `archil-ubuntu-24.04-4cpu` | AMD EPYC | 4 | 15.6 | 1081 | kvm | Boardman, US | AS16509 Amazon.com, Inc. | 3 |
| avrea | `avrea-ubuntu-24.04-4-vcpu` | AMD EPYC 4585PX 16-Core Processor | 4 | 14.7 | 156 | kvm | Roubaix, FR | AS16276 OVH SAS | 3 |
| avrea | `avrea-ubuntu-24.04-4-vcpu-8gb` | AMD EPYC 4585PX 16-Core Processor | 4 | 7.3 | 156 | kvm | Roubaix, FR | AS16276 OVH SAS | 3 |
| beam | `beam-4vcpu-ubuntu-2404` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 16.2 | 53 | kvm | Dallas, US | AS26863 Gameserverkings | 3 |
| bitrise | `bitrise-runner-linux-x64` | AMD EPYC-Genoa Processor | 4 | 15.6 | 155 | kvm | Chicago, US | AS36480 Bitrise | 3 |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404` | AMD EPYC | 4 | 15.4 | 161 | kvm | Phoenix, US | AS20454 SECURED SERVERS LLC | 3 |
| boat | `boat` | AMD EPYC<br>AMD EPYC 4585PX 16-Core Processor | 4 | 7.8 | 84 | kvm | Roubaix, FR | AS16276 OVH SAS | 3 |
| buildkite | `buildkite-linux-amd64-4x16` | AMD EPYC | 4 | 15.7 | 101 | kvm + container | Ashburn, US | AS401483 Namespace Labs | 3 |
| celesto | `celesto-large` | AMD EPYC-Milan Processor | 4 | 14.5 | 59 | kvm | Hillsboro, US | AS16276 OVH SAS | 3 |
| checklane | `checklane-4vcpu-ubuntu-2404` | AMD Ryzen 9 9950X | 4 | 15.6 | 169 | kvm | London, GB | AS212027 PebbleHost Ltd | 3 |
| circleci | `circleci-linux-x86-large` | Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz | 4 | 15.3 | 155 | amazon | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| coreload | `coreload-fast-2core-4thread-8gb` | AMD Ryzen 7 9700X 8-Core Processor | 4 | 8.0 | 113 | kvm | Gravelines, FR | AS16276 OVH SAS | 3 |
| coreload | `coreload-fast-4core-4thread-16gb` | AMD Ryzen 7 9700X 8-Core Processor | 4 | 16.0 | 143 | kvm | Gravelines, FR | AS16276 OVH SAS | 3 |
| depot | `depot-ubuntu-24.04-4` | AMD EPYC 9R45<br>AMD EPYC 9R45 96-Core Processor | 4 | 15.6 | 156 | kvm | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| github | `ubuntu-24.04` | AMD EPYC 7763 64-Core Processor<br>INTEL(R) XEON(R) PLATINUM 8573C | 4 | 15.6 | 155 | microsoft | Des Moines, US | AS8075 Microsoft Corporation | 3 |
| groundbox | `groundbox-4vcpu` | AMD EPYC | 4 | 15.6 | 105 | kvm | Warrenton, US | AS16276 OVH SAS | 3 |
| homemade | `homemade-small` | AMD EPYC | 4 | 7.8 | 32 | kvm | Gravelines, FR | AS16276 OVH SAS | 3 |
| instabox | `instabox-medium` | AMD EPYC | 4 | 7.8 | 21 | kvm | Strasbourg, FR | AS29066 velia.net Internetdienste GmbH | 3 |
| jog | `jog-4vcpu` | AMD EPYC | 4 | 15.6 | 106 | kvm | Roubaix, FR | AS16276 OVH SAS | 3 |
| jog | `jog-max-4vcpu` | AMD EPYC | 4 | 15.6 | 106 | kvm | Gravelines, FR | AS16276 OVH SAS | 3 |
| latchkey | `latchkey-medium` | AMD EPYC 7R13 Processor | 4 | 15.2 | 103 | amazon | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| luxor | `luxor-ubuntu-medium-4c-8g` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 7.8 | 156 | kvm | Seattle, US | AS19538 Luxor | 3 |
| monkci | `monkci-ubuntu-24.04-4` | AMD EPYC 9B45 | 4 | 14.6 | 144 | google | North Charleston, US | AS396982 Google LLC | 3 |
| namespace | `nscloud-ubuntu-24.04-amd64-4x8` | AMD EPYC 4565P 16-Core Processor | 4 | 7.7 | 68 | kvm + container | Ashburn, US | AS401483 Namespace Labs | 3 |
| runcloud | `runcloud-standard-4` | AMD EPYC | 4 | 17.2 | 42 | – | Falkenstein, DE | AS24940 Hetzner Online GmbH | 3 |
| runjob | `puzl-ubuntu-24.04` | AMD EPYC 7502 32-Core Processor | 12 | 30.7 | 158 | kvm | Maardu, EE | AS57063 GPU Computing OU | 3 |
| runloft | `runloft-ubuntu-24.04-4cpu` | AMD EPYC | 4 | 12.0 | 20 | – | Hounslow, GB | AS13335 Cloudflare, Inc. | 3 |
| runson | `runs-on/fleet=ubuntu-x64/env=bench` | AMD EPYC 9R05 | 4 | 15.3 | 15 | amazon | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| starsling | `starsling-ubuntu-24.04` | AMD EPYC 9755 128-Core Processor | 5 | 15.1 | 541 | kvm | Phoenix, US | AS20454 SECURED SERVERS LLC | 3 |
| tuist | `tuist-linux-large` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 17.6 | 105 | – | Gravelines, FR | AS16276 OVH SAS | 3 |
| ubicloud | `ubicloud-standard-4` | AMD EPYC 4565P 16-Core Processor | 4 | 15.6 | 155 | kvm | Amsterdam, NL | AS60439 SERVERNET INTERNET LIMITED | 3 |
| warpbuild | `warp-ubuntu-2404-x64-2x-xfast` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 7.8 | 265 | kvm | Chicago, US | AS398418 WarpBuild | 3 |
| warpbuild | `warp-ubuntu-2404-x64-4x` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 15.6 | 265 | kvm | Chicago, US | AS398418 WarpBuild | 3 |

## Benchmarks

| Provider | Label | CI total (s) | $ for CI total | Zod tests (s) | PostHog type check (s) | PostHog lint (s) | Redis build (s) | Plausible Docker build (s) | Plausible Docker build, cached (s) | Queue (s) | Package install (s) | Cache restore 1 GB (s) | Cache save 1 GB (s) | CPU 1 thread (events/s) | CPU all threads (events/s) | Memory bandwidth (MiB/s) | Seq read (MB/s) | Seq write (MB/s) | 4k rand read (IOPS) | 4k rand write (IOPS) | fsync writes (/s) | Download (MB/s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| avrea | `avrea-ubuntu-24.04-arm-4-vcpu` | – | – | 27.5 (25.3 to 28.5) | **15.0 (13.8 to 16.3)** | 3.7 (3.7 to 4.6) | 19.1 (19.1 to 19.2) | 109 (106 to 109) | – | 16.0 (15.0 to 17.0) | 3.7 (3.6 to 3.9) | 2.1 (2.1 to 2.1) | 2.2 (2.0 to 2.3) | **13,329 (13,236 to 13,393)** | **49,950 (48,920 to 50,318)** | 83,834 (83,799 to 88,734) | 33,238 (32,613 to 35,027) | **29,113 (26,958 to 33,364)** | 87,296 (85,971 to 87,860) | 114,663 (109,313 to 115,719) | 4,956 (4,808 to 5,072) | 209 (199 to 302) |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404-arm` | – | – | 95.7 (94.5 to 98.4) | 64.4 (51.8 to 74.4) | 11.2 (11.2 to 11.6) | 52.6 (52.1 to 52.7) | 300 (294 to 310) | – | 11.0 | 15.5 (13.1 to 15.9) | 4.8 (4.5 to 5.1) | 4.9 (4.2 to 5.8) | 929 (928 to 930) | 3,646 (3,642 to 3,658) | 55,278 (54,904 to 56,298) | 1,556 (1,480 to 1,716) | 910 (826 to 920) | 229,263 (213,610 to 232,887) | 93,107 (88,327 to 93,421) | 11,474 (11,031 to 13,350) | 290 (285 to 316) |
| depot | `depot-ubuntu-24.04-arm-4` | 302 (299 to 302) | $0.0606 ($0.0600 to $0.0606)\* | 43.1 (42.8 to 43.4) | 22.9 (22.8 to 24.9) | 5.7 (5.6 to 5.8) | 32.1 (31.1 to 32.5) | 154 (153 to 155) | 42.7 (42.5 to 42.8) | 4.0 (3.0 to 4.0) | 4.2 (3.9 to 4.6) | 2.5 (2.3 to 2.7) | 4.5 (2.3 to 4.7) | 4,028 (4,027 to 4,031) | 15,830 (15,817 to 15,865) | 97,564 (95,905 to 111,398) | 8,156 (7,945 to 9,370) | 9,110 (9,054 to 11,469) | 251,353 (248,910 to 276,484) | 247,365 (246,566 to 270,109) | 470,352 (463,830 to 531,227) | 678 (655 to 723) |
| flamewill | `flamewill-4vcpu-16gb-ubuntu-2404` | – | – | 55.1 (54.8 to 55.2) | 31.2 (30.8 to 31.2) | 7.7 (7.6 to 7.8) | 42.5 (42.2 to 43.3) | 161 (159 to 177) | – | 34.0 (34.0 to 35.0) | 6.9 (5.7 to 7.8) | 4.3 (4.2 to 4.4) | 4.7 (4.4 to 4.9) | 3,344 (3,328 to 3,349) | 13,301 (13,273 to 13,310) | 78,530 (60,890 to 80,611) | 1,058 | 826 (826 to 826) | 157,549 (157,427 to 159,356) | 82,501 (82,501 to 82,502) | 34,775 (19,257 to 34,898) | 651 (614 to 744) |
| github | `ubuntu-24.04-arm` | – | – | 65.8 (64.8 to 66.4) | 43.9 (41.0 to 47.8) | 9.5 (9.2 to 9.9) | 48.5 (44.9 to 54.2) | 151 (145 to 199) | – | 7.0 (6.0 to 17.0) | 21.2 (18.1 to 30.0) | 7.1 (6.4 to 14.2) | 5.1 (5.1 to 6.4) | 3,958 (3,954 to 3,960) | 15,739 (15,730 to 15,742) | 106,029 (104,172 to 106,046) | 413 (412 to 414) | 351 (330 to 352) | 19,605 (19,569 to 19,615) | 19,566 (19,564 to 19,612) | 3,623 (2,288 to 3,900) | 576 (375 to 608) |
| groundbox | `groundbox-4vcpu-arm` | – | – | 51.1 (23.6 to 51.6) | 29.7 (13.6 to 32.2) | 7.3 (3.8 to 7.4) | 38.3 (20.0 to 39.2) | 124 (111 to 125) | – | 148 (16.0 to 248) | 18.4 (16.5 to 20.8) | 8.9 (1.8 to 9.0) | 4.6 (2.5 to 4.7) | 3,562 (3,557 to 16,425) | 14,228 (14,194 to 59,276) | 106,134 (68,732 to 108,364) | 264 (264 to 41,717) | 264 (264 to 43,756) | 3,448 (3,446 to 386,454) | 3,448 (3,448 to 275,097) | 923 (744 to 2,298) | 530 (49.1 to 624) |
| runson | `runs-on/fleet=ubuntu-arm64/env=bench` | 242 | $0.0087\* | 39.3 (37.7 to 40.1) | 20.9 (20.1 to 21.2) | 5.6 (5.5 to 5.6) | 33.1 (32.6 to 33.2) | 120 (119 to 120) | 26.3 | 17.0 (16.0 to 17.0) | 6.6 (5.2 to 6.8) | 1.7 (1.7 to 1.7) | 2.1 (2.1 to 2.7) | 3,766 (3,766 to 3,773) | 15,045 (15,038 to 15,052) | 70,687 (70,427 to 119,408) | 13,446 (12,667 to 13,838) | 8,099 (7,024 to 8,899) | 608,154 (603,503 to 629,141) | 574,447 (569,313 to 617,515) | 830,704 (830,227 to 880,139) | 813 (794 to 843) |
| ubicloud | `ubicloud-standard-4-arm` | – | – | 105 (101 to 144) | 68.4 (58.6 to 68.7) | 15.1 (13.6 to 18.5) | 70.7 (67.7 to 82.9) | 362 (356 to 426) | – | 153 (131 to 164) | 26.1 (25.0 to 34.5) | 14.7 (13.2 to 15.9) | 12.5 (9.5 to 12.8) | 3,332 (3,328 to 3,335) | 13,140 (13,126 to 13,212) | 58,527 (53,578 to 58,761) | 988 (908 to 1,003) | 964 (863 to 996) | 98,268 (97,903 to 100,748) | 84,891 (80,234 to 95,333) | 4,271 (3,825 to 5,075) | 204 (196 to 218) |
| warpbuild | `warp-ubuntu-2404-arm64-4x` | – | – | 38.3 (38.3 to 38.6) | 20.5 (19.4 to 21.3) | 5.4 (5.4 to 5.4) | 29.6 (29.5 to 29.8) | 122 (119 to 124) | – | 37.0 (34.0 to 38.0) | 16.8 (16.5 to 19.7) | 4.1 (3.6 to 4.5) | 2.4 (2.2 to 2.5) | 4,027 (4,024 to 4,029) | 16,026 (16,023 to 16,044) | 94,628 (94,313 to 119,513) | 315 (315 to 315) | 315 (315 to 315) | 4,197 (4,197 to 4,198) | 4,198 | 521 (521 to 521) | 730 (712 to 738) |
| avrea | `avrea-macos-26-8-vcpu` | 32.6 (31.6 to 32.7) | $0.0440 ($0.0427 to $0.0440) | 16.7 (15.6 to 16.8) | – | 2.9 (2.8 to 2.9) | 13.0 (13.0 to 13.2) | – | – | 28.0 (28.0 to 38.0) | 4.0 (4.0 to 4.3) | 2.5 (2.4 to 2.5) | 2.3 (2.3 to 2.4) | – | – | 112,813 (111,390 to 122,483) | 17,588 (17,559 to 17,621) | 17,570 (17,448 to 17,760) | 101,714 (101,383 to 102,036) | 61,915 (61,181 to 62,357) | – | 196 (176 to 227) |
| bitrise | `bitrise-runner-macos-26` | 42.0 (30.8 to 42.5) | $0.0300\* | 23.1 (15.5 to 23.1) | – | 3.0 (2.6 to 3.2) | 15.9 (12.8 to 16.2) | – | – | 28.0 (27.0 to 33.0) | 21.2 (17.3 to 22.2) | 5.9 (5.4 to 7.7) | 7.1 (6.8 to 7.1) | – | – | 143,279 (142,000 to 157,768) | 9,954 (9,798 to 10,996) | 10,048 (9,161 to 11,830) | 71,579 (70,303 to 97,792) | 32,133 (31,533 to 52,305) | – | 548 (537 to 569) |
| blacksmith | `blacksmith-6vcpu-macos-26` | 38.6 (37.0 to 41.5) | $0.0800 | 20.2 (17.5 to 22.6) | – | 3.4 (3.0 to 3.4) | 15.5 (14.9 to 16.5) | – | – | 28.0 (27.0 to 32.0) | **2.5 (2.2 to 2.9)** | 4.0 (3.7 to 4.0) | 2.7 (2.6 to 2.8) | – | – | 169,984 (140,527 to 176,054) | 12,669 (12,531 to 12,860) | 9,693 (5,452 to 10,678) | 56,889 (54,237 to 57,316) | 25,100 (25,063 to 26,826) | – | 291 (273 to 359) |
| depot | `depot-macos-26` | 41.0 (39.9 to 50.8) | $0.0560 ($0.0533 to $0.0680)\* | 21.9 (20.4 to 26.4) | – | 3.9 (3.6 to 5.9) | 15.9 (15.3 to 18.5) | – | – | 10.0 (10.0 to 11.0) | 16.9 (16.7 to 18.5) | 3.9 (3.8 to 4.3) | 4.6 (4.2 to 4.9) | – | – | 58,427 (58,421 to 61,692) | 18,454 (18,315 to 18,458) | 13,028 (3,111 to 17,901) | 97,749 (97,575 to 99,255) | 28,315 (26,221 to 40,315) | – | 543 (522 to 562) |
| github | `macos-26` | 141 (136 to 145) | $0.1860 | 81.3 (76.2 to 86.5) | – | 17.6 (16.0 to 19.2) | 41.8 (39.6 to 44.0) | – | – | 462 (313 to 612) | 10.0 (9.2 to 10.7) | 9.4 (8.6 to 10.2) | 10.9 (10.8 to 11.0) | – | – | 45,067 (43,752 to 46,381) | 5,681 (5,497 to 5,866) | 4,763 (4,723 to 4,802) | 33,153 (31,499 to 34,808) | 17,444 (16,924 to 17,964) | – | 220 (211 to 228) |
| groundbox | `groundbox-macos` | **28.6 (28.5 to 31.1)** | $0.0242 ($0.0242 to $0.0267) | **13.8 (13.6 to 15.2)** | – | **2.3 (2.3 to 2.8)** | **12.6 (12.5 to 13.1)** | – | – | 9.0 (9.0 to 195) | 6.2 (6.2 to 6.9) | 3.0 (2.9 to 3.7) | 5.1 (4.7 to 5.9) | – | – | 98,393 (98,090 to 108,168) | 14,384 (14,351 to 14,946) | 12,484 (9,717 to 12,799) | 112,988 (91,107 to 113,383) | 64,201 (59,323 to 65,006) | – | 33.5 (12.7 to 58.0) |
| instabox | `instabox-macos` | 43.0 (31.9 to 45.5) | $0.0400\* | 23.0 (16.3 to 24.1) | – | 4.7 (3.6 to 5.9) | 15.2 (12.0 to 15.5) | – | – | 1,719 (1,687 to 2,487) | 4.6 (3.5 to 5.5) | 19.0 (18.7 to 20.8) | 11.3 (10.9 to 11.3) | – | – | 117,095 (101,664 to 129,253) | 5,252 (4,764 to 6,543) | 4,956 (875 to 5,811) | 15,967 (3,955 to 17,843) | 8,663 (5,543 to 9,982) | – | 115 (112 to 116) |
| luxor | `luxor-macos-26-small` | 36.0 (32.6 to 36.6) | $0.0480 ($0.0440 to $0.0493) | 19.0 (16.4 to 19.5) | – | 2.8 (2.8 to 3.0) | 14.0 (13.5 to 14.2) | – | – | 16.0 (14.0 to 16.0) | 4.1 (3.7 to 4.2) | 3.0 (2.0 to 3.0) | 3.4 (3.0 to 3.4) | – | – | 99,941 (98,142 to 210,640) | 11,134 (11,102 to 14,555) | 10,716 (10,687 to 13,108) | 70,926 (70,239 to 87,758) | 43,677 (42,854 to 55,439) | – | 455 (198 to 506) |
| tuist | `tuist-macos` | 35.8 (31.8 to 46.9) | $0.0300 ($0.0267 to $0.0392) | 17.9 (16.0 to 21.6) | – | 2.9 (2.6 to 4.0) | 14.9 (13.2 to 21.3) | – | – | 8.0 (7.0 to 8.0) | 4.4 (4.4 to 5.7) | 2.0 (1.9 to 3.0) | 2.1 (1.8 to 2.5) | – | – | **195,197 (194,470 to 204,011)** | 25,830 (24,165 to 29,733) | 26,801 (24,870 to 28,016) | 92,018 (84,266 to 102,818) | 46,461 (46,311 to 53,352) | – | 392 (376 to 498) |
| warpbuild | `warp-macos-26-arm64-6x` | 36.5 (36.3 to 46.1) | $0.0800 | 19.1 (18.4 to 23.3) | – | 3.3 (3.3 to 4.3) | 14.7 (13.8 to 18.5) | – | – | 5.0 (4.0 to 7.0) | 4.8 (4.5 to 5.0) | 2.2 (1.6 to 2.4) | 2.4 (2.1 to 2.6) | – | – | 161,913 (160,935 to 168,787) | 7,667 (6,655 to 8,030) | 7,747 (4,702 to 8,493) | 15,291 (12,730 to 15,797) | 8,677 (6,795 to 9,056) | – | 674 (468 to 761) |
| archil | `archil-ubuntu-24.04-4cpu` | – | – | 38.5 (38.3 to 38.5) | 24.7 (23.2 to 25.0) | 5.8 (5.7 to 5.9) | 39.7 (36.3 to 44.8) | 143 (138 to 147) | – | 39.0 | 13.7 (12.4 to 13.7) | 20.6 (20.6 to 23.3) | 5.9 (5.9 to 6.1) | 5,530 (5,388 to 5,605) | 22,018 (21,965 to 22,136) | 52,558 (25,188 to 55,139) | 7,404 (4,946 to 7,960) | 3,460 (2,134 to 4,825) | 144,081 (36,224 to 234,189) | 177,277 (171,948 to 179,475) | 3,324 (3,304 to 3,379) | 162 (98.4 to 603) |
| avrea | `avrea-ubuntu-24.04-4-vcpu` | – | – | 58.3 (45.4 to 64.1) | 18.9 (16.8 to 29.7) | 5.4 (5.0 to 8.8) | 30.7 (30.1 to 42.6) | 129 (118 to 142) | – | 14.0 (14.0 to 18.0) | 3.9 (3.7 to 4.3) | 2.5 (2.0 to 2.6) | 2.3 (2.1 to 2.8) | 6,373 (5,389 to 6,572) | 24,930 (21,578 to 25,860) | 16,286 (15,803 to 20,196) | 10,152 (7,733 to 31,469) | 16,412 (5,312 to 16,657) | 250,402 (196,463 to 630,657) | 309,031 (194,892 to 528,826) | 34,815 (28,468 to 111,739) | 97.8 (97.7 to 680) |
| avrea | `avrea-ubuntu-24.04-4-vcpu-8gb` | – | – | 46.4 (38.7 to 49.5) | 23.4 (22.0 to 25.7) | 5.9 (5.9 to 6.1) | 24.5 (24.4 to 31.6) | 132 (123 to 142) | – | 16.0 (15.0 to 16.0) | 4.3 (3.9 to 4.4) | 2.1 (2.0 to 2.3) | 2.2 (2.2 to 2.5) | 6,146 (6,146 to 6,317) | 24,702 (24,691 to 25,006) | 16,911 (15,814 to 17,014) | 31,470 (16,656 to 32,363) | 15,039 (9,603 to 15,730) | 531,157 (444,826 to 722,494) | 410,046 (353,449 to 547,301) | 127,084 (79,798 to 130,967) | 128 (122 to 436) |
| beam | `beam-4vcpu-ubuntu-2404` | – | – | 39.3 (32.6 to 42.5) | 38.1 (24.3 to 39.0) | 7.0 (5.9 to 7.7) | 31.8 (26.6 to 35.8) | 147 (125 to 157) | – | 10.0 (9.0 to 10.0) | 7.8 (7.3 to 8.2) | 20.7 (17.0 to 23.8) | 5.8 (4.9 to 6.7) | 7,042 (6,877 to 7,070) | 25,773 (25,221 to 27,295) | 10,393 (8,250 to 17,224) | 10,538 (8,214 to 15,262) | 3,433 (3,065 to 4,097) | 320,398 (112,375 to 386,082) | 262,532 (217,848 to 315,045) | 29,884 (16,780 to 41,348) | 54.6 (48.0 to 55.9) |
| bitrise | `bitrise-runner-linux-x64` | – | – | 56.8 (48.4 to 58.4) | 36.6 (30.5 to 41.1) | 8.8 (8.0 to 8.9) | 45.2 (41.7 to 47.2) | 161 (152 to 179) | – | 27.0 (27.0 to 28.0) | 11.1 (10.5 to 11.1) | 5.2 (3.8 to 5.6) | 7.8 (7.1 to 8.7) | 5,038 (5,003 to 5,113) | 10,520 (10,500 to 10,546) | 32,692 (30,200 to 59,805) | **45,525 (44,340 to 45,710)** | 5,118 (4,880 to 5,201) | 194,461 (154,024 to 195,564) | 191,923 (150,232 to 192,937) | 6,306 (5,849 to 6,647) | **903 (648 to 931)** |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404` | – | – | 68.4 (35.8 to 69.0) | 50.1 (20.9 to 58.2) | 8.0 (5.5 to 10.5) | 44.3 (28.4 to 47.2) | 204 (198 to 205) | – | 11.0 (10.0 to 11.0) | 23.1 (20.4 to 23.3) | 3.5 (3.4 to 4.2) | 3.5 (2.7 to 4.0) | 5,072 (4,610 to 5,443) | 19,511 (18,066 to 21,770) | 12,458 (12,372 to 14,740) | 4,443 (3,377 to 5,699) | 1,297 (1,200 to 2,048) | 595,252 (390,075 to 713,731) | 281,833 (201,511 to 348,532) | 20,829 (15,553 to 43,947) | 444 (397 to 520) |
| boat | `boat` | 348 (305 to 366) | $0.0204 ($0.0178 to $0.0214)\* | 44.0 (40.4 to 67.0) | 23.7 (22.0 to 34.6) | 6.4 (5.7 to 9.0) | 27.8 (26.9 to 41.1) | 176 (166 to 218) | 37.4 (35.2 to 37.9) | 9.0 | 3.8 (3.2 to 8.2) | 2.1 (1.8 to 2.3) | 5.9 (5.7 to 8.6) | 6,137 (5,993 to 6,199) | 24,158 (23,889 to 24,830) | 20,214 (13,442 to 21,452) | 15,560 (15,440 to 19,555) | 8,711 (8,525 to 11,979) | 620,953 (422,659 to 695,257) | 241,030 (123,108 to 319,328) | 6,313 (3,062 to 9,762) | 605 (358 to 655) |
| buildkite | `buildkite-linux-amd64-4x16` | 310 (298 to 334) | $0.0829 ($0.0800 to $0.0893)\* | 36.2 (36.0 to 43.7) | 23.5 (22.9 to 31.7) | 6.3 (6.2 to 6.7) | 26.6 (23.8 to 27.1) | 211 (199 to 221) | **6.6 (6.4 to 6.9)** | 9.4 (6.5 to 10.1) | 7.7 (5.4 to 8.4) | 7.8 (7.2 to 8.2) | 6.4 (5.7 to 7.0) | 6,194 (6,172 to 6,203) | 24,629 (24,597 to 24,639) | 75,649 (73,081 to 93,113) | 2,389 (2,160 to 2,442) | 1,742 (1,669 to 1,770) | 236,025 (220,246 to 250,770) | 205,961 (203,928 to 220,912) | 6,271 (6,025 to 6,403) | 667 (641 to 756) |
| celesto | `celesto-large` | – | – | 58.0 (57.7 to 58.4) | 34.9 (29.7 to 36.6) | 9.0 (8.9 to 9.8) | 38.2 (37.9 to 38.8) | 217 (176 to 238) | – | 14.0 (11.0 to 14.0) | 4.2 (3.7 to 4.6) | 4.9 (4.5 to 11.9) | 5.6 (5.3 to 15.2) | 4,296 (4,294 to 4,328) | 17,056 (17,042 to 17,084) | 55,990 (47,266 to 68,986) | 15,201 (14,683 to 15,474) | 12,707 (8,688 to 13,297) | 64,919 (59,693 to 70,722) | 66,033 (59,975 to 67,128) | 3,751 (2,824 to 3,761) | 739 (618 to 745) |
| checklane | `checklane-4vcpu-ubuntu-2404` | – | – | 45.3 (43.7 to 49.8) | 32.8 (20.5 to 35.2) | 8.9 (6.2 to 9.4) | 32.9 (31.7 to 37.4) | 220 (197 to 242) | – | 9.0 (8.0 to 9.0) | 6.3 (5.2 to 6.5) | 3.4 (2.4 to 3.5) | 2.5 (2.1 to 3.0) | 6,181 (5,979 to 6,239) | 24,075 (23,676 to 24,124) | 12,431 (11,108 to 14,018) | 10,289 (9,890 to 14,362) | 6,334 (5,767 to 6,745) | 357,162 (225,621 to 477,644) | 382,273 (369,071 to 465,116) | 62,976 (30,044 to 75,532) | 436 (276 to 437) |
| circleci | `circleci-linux-x86-large` | – | – | 77.7 (75.4 to 78.9) | 49.5 (47.9 to 56.8) | 14.9 (14.6 to 15.1) | 65.3 (63.2 to 65.6) | – | – | **2.2 (0.5 to 3.0)** | 15.0 (14.0 to 15.2) | 3.7 (3.2 to 4.6) | 3.9 (3.7 to 4.6) | 2,978 (2,973 to 2,978) | 6,170 (6,167 to 6,189) | 22,514 (21,915 to 23,282) | 262 | 262 (262 to 262) | 2,997 (2,997 to 2,998) | 2,998 (2,997 to 2,998) | 348 (347 to 351) | 595 (502 to 602) |
| coreload | `coreload-fast-2core-4thread-8gb` | 227 (226 to 229) | **$0.0076 ($0.0076 to $0.0077)** | 35.7 (35.5 to 36.3) | 22.0 (20.2 to 22.1) | 6.2 (6.0 to 6.2) | 29.1 (29.0 to 29.8) | 114 (114 to 114) | 20.8 (20.6 to 20.9) | 9.0 (9.0 to 10.0) | 2.6 (2.5 to 2.6) | 1.6 (1.6 to 1.6) | 3.4 (3.4 to 3.4) | 6,877 (6,844 to 6,880) | 14,354 (14,310 to 14,364) | 23,937 (22,791 to 23,937) | 13,514 (13,291 to 13,576) | 9,605 (9,591 to 9,638) | 380,798 (367,429 to 386,213) | 340,425 (340,228 to 343,212) | 25,449 (25,320 to 25,703) | 100 (99.7 to 102) |
| coreload | `coreload-fast-4core-4thread-16gb` | 189 | $0.0127 | 28.6 (28.3 to 28.7) | 15.6 (15.0 to 16.8) | 4.4 (4.4 to 4.4) | 21.4 (21.3 to 21.5) | **102 (101 to 103)** | 17.4 | 9.0 (9.0 to 10.0) | 2.5 (2.5 to 2.6) | 1.5 (1.5 to 1.5) | 3.4 (3.3 to 3.5) | 6,877 (6,864 to 6,882) | 27,397 (27,394 to 27,410) | 23,558 (23,556 to 24,579) | 13,414 (13,409 to 13,531) | 9,630 (9,566 to 9,642) | 416,041 (411,289 to 417,402) | 359,137 (353,128 to 366,995) | 26,383 (26,286 to 26,439) | 101 (100 to 102) |
| depot | `depot-ubuntu-24.04-4` | 265 (262 to 268) | $0.0532 ($0.0528 to $0.0540)\* | 36.8 (34.8 to 41.6) | 21.2 (20.2 to 26.2) | 5.8 (5.5 to 6.2) | 28.4 (27.8 to 29.3) | 129 (128 to 129) | 42.9 (39.0 to 43.4) | 3.0 | 3.5 (3.5 to 3.5) | 3.1 (1.6 to 3.6) | 2.5 (2.4 to 3.4) | 5,113 (4,661 to 5,128) | 19,580 (18,491 to 20,129) | 32,286 (31,683 to 55,493) | 8,549 (7,835 to 8,554) | 11,278 (8,767 to 12,006) | 416,464 (357,442 to 445,568) | 412,795 (328,265 to 427,223) | 530,258 (466,063 to 563,384) | 758 (717 to 762) |
| github | `ubuntu-24.04` | – | – | 81.3 (75.5 to 82.2) | 57.5 (51.2 to 61.0) | 15.0 (14.9 to 15.3) | 66.6 (65.5 to 71.8) | 190 (182 to 255) | – | 4.0 | 13.4 (13.2 to 19.1) | 8.3 (7.8 to 9.4) | 5.6 (5.0 to 5.7) | 3,677 (2,610 to 3,680) | 8,216 (5,360 to 8,218) | 23,908 (22,625 to 24,012) | 414 (250 to 414) | 414 (220 to 414) | 19,563 (18,505 to 19,576) | 19,559 (18,486 to 19,579) | 3,495 (2,518 to 4,000) | 434 (277 to 461) |
| groundbox | `groundbox-4vcpu` | – | – | 46.6 (45.7 to 46.7) | 26.4 (26.2 to 29.1) | 6.3 (6.2 to 6.4) | 30.7 (30.5 to 34.0) | 157 (150 to 172) | – | 12.0 | 5.4 (5.3 to 5.7) | 1.8 (1.8 to 1.9) | 3.2 (2.6 to 5.6) | 6,567 (6,527 to 6,607) | 25,545 (25,397 to 25,723) | 11,957 (6,378 to 17,208) | 6,909 (4,826 to 7,358) | 1,766 (1,469 to 2,045) | 357,273 (345,967 to 368,466) | 321,035 (250,672 to 324,337) | 30,185 (29,006 to 30,477) | 66.9 (47.7 to 109) |
| homemade | `homemade-small` | – | – | 61.3 (57.6 to 64.4) | 46.0 (45.6 to 52.8) | 9.8 (9.4 to 11.0) | 51.5 (48.3 to 51.8) | 233 (227 to 234) | – | 8.0 (8.0 to 9.0) | 11.2 (10.8 to 11.9) | 11.1 (9.6 to 13.3) | 10.3 (9.4 to 11.3) | 5,165 (4,732 to 5,178) | 14,757 (14,096 to 16,208) | 7,170 (7,157 to 12,383) | 2,792 (2,333 to 4,048) | 461 (379 to 770) | 254,330 (162,657 to 265,798) | 120,561 (120,529 to 144,626) | 3,921 (3,625 to 5,797) | 29.4 (28.4 to 49.3) |
| instabox | `instabox-medium` | – | – | 59.6 (54.5 to 63.8) | 37.9 (32.8 to 40.0) | 8.6 (8.1 to 8.8) | 38.3 (35.3 to 39.3) | 205 (186 to 272) | – | 1,614 (1,608 to 1,619) | 9.4 (7.4 to 9.6) | 26.5 (13.7 to 42.9) | 7.7 (7.7 to 8.5) | 4,593 (4,572 to 4,606) | 18,133 (17,755 to 18,194) | 65,193 (62,901 to 66,521) | 1,356 (1,291 to 2,555) | 941 (613 to 2,118) | 225,786 (135,754 to 258,127) | 107,111 (73,094 to 135,804) | 3,386 (1,035 to 5,763) | 400 (321 to 448) |
| jog | `jog-4vcpu` | 256 (248 to 275) | $0.0103 ($0.0100 to $0.0111) | 39.5 (33.3 to 41.0) | 23.0 (22.7 to 23.9) | 5.5 (5.5 to 6.7) | 26.4 (25.6 to 31.3) | 133 (127 to 139) | 33.0 (28.1 to 34.8) | 61.0 (61.0 to 62.0) | 4.2 (3.7 to 4.5) | 2.7 (1.9 to 3.2) | 15.3 (14.3 to 15.9) | 6,404 (5,916 to 6,655) | 23,946 (21,195 to 24,165) | 17,281 (13,285 to 21,881) | 3,470 (2,894 to 3,728) | 1,734 (1,463 to 1,892) | 104,945 (103,853 to 115,663) | 92,945 (90,546 to 115,790) | 257,534 (207,577 to 261,178) | 109 (76.6 to 110) |
| jog | `jog-max-4vcpu` | 279 (238 to 282) | $0.0224 ($0.0192 to $0.0227) | 36.5 (35.9 to 40.1) | 21.1 (19.8 to 22.9) | 5.7 (5.7 to 6.2) | 25.6 (24.5 to 25.8) | 163 (116 to 164) | 28.2 (28.2 to 28.8) | 67.0 | 3.9 (3.1 to 4.4) | 3.2 (2.1 to 3.4) | 15.7 (15.6 to 15.8) | 6,323 (6,055 to 6,538) | 24,841 (23,794 to 25,565) | 15,137 (13,918 to 16,142) | 2,118 (2,074 to 2,541) | 1,316 (1,036 to 1,677) | 108,604 (94,739 to 111,127) | 101,439 (97,120 to 106,125) | 215,603 (214,854 to 231,508) | 102 (54.8 to 102) |
| latchkey | `latchkey-medium` | – | – | 75.8 (75.1 to 76.2) | 48.9 (48.6 to 49.5) | 13.9 (13.7 to 14.0) | 84.6 (84.0 to 90.4) | 242 (234 to 242) | – | 47.0 (46.0 to 50.0) | 27.6 (25.4 to 30.0) | 6.1 (5.9 to 6.7) | 4.7 (4.5 to 4.8) | 4,075 (4,075 to 4,076) | 9,111 (9,110 to 9,111) | 21,568 (21,358 to 21,838) | 59.3 (22.8 to 120) | 131 (131 to 131) | 2,996 (2,996 to 3,097) | 2,997 (2,997 to 2,998) | 345 (342 to 355) | 619 (575 to 647) |
| luxor | `luxor-ubuntu-medium-4c-8g` | – | – | 33.1 (32.8 to 34.3) | 19.9 (19.8 to 20.0) | 5.7 (5.7 to 5.7) | 23.2 (23.1 to 23.3) | 112 (108 to 112) | – | 8.0 (7.0 to 8.0) | 3.0 (3.0 to 3.1) | **1.4 (1.3 to 1.5)** | 2.1 (2.0 to 2.1) | 6,873 (6,816 to 6,874) | 26,772 (26,517 to 26,782) | 21,407 (21,401 to 21,430) | 36,589 (36,274 to 37,668) | 18,420 (18,245 to 18,729) | **868,651 (848,733 to 891,792)** | 697,862 (665,922 to 709,364) | 160,985 (157,216 to 167,827) | 671 (487 to 776) |
| monkci | `monkci-ubuntu-24.04-4` | – | – | 47.3 (46.8 to 47.3) | 28.1 (27.3 to 31.3) | 8.5 (8.1 to 8.7) | 40.4 (40.2 to 41.3) | 148 (147 to 155) | – | 6.0 (6.0 to 43.0) | 10.6 (10.6 to 11.9) | 9.4 (9.0 to 9.6) | 24.3 (16.9 to 24.8) | 5,123 (5,111 to 5,124) | 10,694 (10,656 to 10,720) | 31,844 (31,553 to 32,016) | 367 (367 to 367) | 367 (367 to 367) | 3,830 (3,830 to 3,830) | 3,827 (3,827 to 3,828) | 730 (702 to 842) | 626 (614 to 629) |
| namespace | `nscloud-ubuntu-24.04-amd64-4x8` | 215 (214 to 235) | $0.0160 ($0.0160 to $0.0200) | 30.6 (30.1 to 36.2) | 17.2 (16.7 to 24.4) | 4.8 (4.8 to 6.3) | 22.7 (22.3 to 28.7) | 104 (104 to 104) | 35.4 (35.0 to 36.2) | 6.0 | 262 | 3.8 (3.7 to 3.9) | 4.1 (4.0 to 5.0) | 6,909 | 27,180 | 21,867 | 16,112 | 15,812 | 628,106 | 403,369 | 92,636 | 787 (704 to 818) |
| runcloud | `runcloud-standard-4` | – | – | 43.3 (42.5 to 50.7) | 27.5 (27.0 to 33.1) | 6.7 (6.6 to 8.3) | 30.6 (29.3 to 36.1) | 159 (153 to 162) | – | 15.0 | 4.3 (4.1 to 7.7) | 56.2 (54.7 to 58.1) | 29.2 (27.4 to 38.0) | 6,254 (5,642 to 6,324) | 24,066 (20,592 to 24,541) | 28,784 (27,023 to 28,962) | 3,561 (2,978 to 5,675) | 517 (425 to 614) | 181,297 (174,132 to 205,812) | 156,062 (111,909 to 160,327) | 6,284 (5,239 to 6,507) | 92.8 (92.0 to 93.9) |
| runjob | `puzl-ubuntu-24.04` | – | – | 49.6 (49.2 to 50.6) | 28.3 (27.4 to 30.4) | 5.6 (5.4 to 5.7) | 27.3 (27.3 to 27.7) | 309 (303 to 330) | – | 14.0 (12.0 to 14.0) | 25.4 (22.2 to 26.6) | 22.3 (21.7 to 32.5) | 7.6 (7.6 to 8.1) | 1,224 (1,216 to 1,225) | 14,661 (14,575 to 14,664) | 65,788 (32,038 to 74,268) | 15,501 (7,858 to 17,588) | 5,322 (3,598 to 7,680) | 186,625 (117,698 to 200,577) | 156,083 (100,587 to 159,291) | 6,070 (5,110 to 7,069) | 650 (568 to 673) |
| runloft | `runloft-ubuntu-24.04-4cpu` | – | – | 144 (75.3 to 150) | 97.1 (48.7 to 123) | 19.1 (12.8 to 20.3) | 88.3 (51.7 to 89.5) | 313 (277 to 400) | – | 681 (621 to 746) | 13.5 (12.6 to 18.8) | 22.1 (15.3 to 27.4) | 15.9 (7.9 to 20.1) | 2,998 (2,963 to 3,913) | 11,731 (11,420 to 15,032) | 9,916 (7,177 to 56,578) | 1,059 (605 to 1,165) | 646 (425 to 1,836) | 73,652 (37,327 to 85,841) | 59,995 (58,441 to 111,216) | 1,793 (1,365 to 3,103) | 312 (218 to 345) |
| runson | `runs-on/fleet=ubuntu-x64/env=bench` | – | – | 32.5 (32.4 to 32.6) | 17.5 (16.7 to 18.0) | 4.8 (4.8 to 4.9) | 26.4 (26.4 to 26.6) | 106 (103 to 118) | – | 20.0 (20.0 to 21.0) | 5.4 (4.7 to 6.0) | 1.5 (1.4 to 1.6) | **2.1 (2.1 to 2.1)** | 5,626 (5,490 to 5,631) | 22,484 (22,461 to 22,503) | 59,005 (58,817 to 59,022) | 29,385 (29,012 to 29,698) | 17,567 (17,350 to 17,567) | 819,065 (815,541 to 823,420) | **760,692 (758,160 to 763,321)** | **936,971 (931,952 to 944,398)** | 831 (771 to 870) |
| starsling | `starsling-ubuntu-24.04` | – | – | 37.4 (36.9 to 37.5) | 23.9 (23.7 to 25.9) | 5.6 (5.5 to 5.6) | 26.9 (26.8 to 27.0) | 138 (135 to 142) | – | 9.0 (8.0 to 10.0) | 9.2 (9.2 to 9.9) | 12.7 (12.2 to 12.9) | 8.3 (7.4 to 8.6) | 5,075 (5,046 to 5,077) | 25,182 (25,134 to 25,216) | 65,640 (63,142 to 79,871) | 13,495 (13,470 to 14,668) | 8,533 (7,866 to 10,359) | 186,931 (172,368 to 191,577) | 187,840 (165,719 to 188,904) | 19,449 (18,261 to 23,712) | 428 (339 to 554) |
| tuist | `tuist-linux-large` | – | – | 31.5 (31.5 to 31.9) | 16.9 (16.5 to 18.8) | 4.6 (4.6 to 4.6) | 22.7 (22.5 to 23.9) | 123 (108 to 130) | – | 10.0 (10.0 to 11.0) | 2.5 (2.3 to 2.8) | 3.1 (2.2 to 4.1) | 2.3 (1.7 to 2.8) | 6,651 (6,480 to 6,705) | 26,394 (25,728 to 26,672) | 19,350 (18,007 to 20,767) | 26,270 (25,925 to 26,561) | 7,191 (6,461 to 7,998) | 748,064 (707,242 to 823,705) | 374,800 (370,255 to 383,857) | 94,401 (87,647 to 95,913) | 111 (107 to 115) |
| ubicloud | `ubicloud-standard-4` | – | – | 54.1 (43.4 to 65.9) | 29.1 (24.8 to 44.1) | 8.3 (7.1 to 8.9) | 37.5 (36.4 to 49.2) | 150 (146 to 155) | – | 14.0 (13.0 to 17.0) | 10.6 (8.0 to 13.9) | 11.0 (10.8 to 14.2) | 11.0 (10.3 to 11.4) | 6,249 (6,007 to 6,459) | 12,948 (12,132 to 13,460) | 12,418 (9,384 to 15,209) | 2,903 (2,237 to 3,008) | 1,366 (1,349 to 1,421) | 183,636 (77,835 to 229,032) | 174,177 (126,349 to 188,216) | 12,554 (11,669 to 15,285) | 645 (612 to 662) |
| warpbuild | `warp-ubuntu-2404-x64-2x-xfast` | – | – | 47.3 (44.9 to 52.0) | 32.2 (25.7 to 32.7) | 7.6 (7.3 to 8.9) | 36.8 (33.7 to 40.3) | 153 (135 to 168) | – | 29.0 (29.0 to 30.0) | 5.2 (4.9 to 5.8) | 2.0 (1.8 to 2.5) | 2.8 (2.8 to 3.4) | 6,247 (6,229 to 6,427) | 20,517 (17,881 to 21,716) | 17,160 (12,413 to 18,279) | 19,768 (14,641 to 21,108) | 7,024 (6,903 to 7,412) | 353,471 (348,212 to 386,551) | 196,484 (188,473 to 218,832) | 63,319 (55,594 to 77,260) | 705 (627 to 731) |
| warpbuild | `warp-ubuntu-2404-x64-4x` | – | – | 42.5 (40.5 to 44.2) | 26.8 (22.6 to 29.4) | 7.6 (7.0 to 7.8) | 32.7 (32.2 to 37.3) | 148 (132 to 159) | – | 30.0 (29.0 to 50.0) | 4.8 (4.4 to 5.2) | 2.0 (1.8 to 2.1) | 2.7 (2.6 to 2.8) | 6,351 (6,189 to 6,548) | 20,671 (18,136 to 21,468) | 14,893 (14,612 to 16,968) | 18,024 (15,546 to 23,041) | 6,873 (5,663 to 7,672) | 415,963 (411,138 to 533,450) | 313,039 (210,167 to 387,485) | 70,367 (62,321 to 102,918) | 785 (582 to 813) |

\* Not plain pay-as-you-go, so the cost above leaves out:

- `depot-ubuntu-24.04-arm-4`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `ubuntu-24.04-arm`: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan.
- `runs-on/fleet=ubuntu-arm64/env=bench`: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.
- `bitrise-runner-macos-26`: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate.
- `depot-macos-26`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `instabox-macos`: macOS jobs need a paid plan; Pro is $20 a month and includes $20 of usage.
- `archil-ubuntu-24.04-4cpu`: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB.
- `bitrise-runner-linux-x64`: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate.
- `boat`: Needs a plan from $20 a month, which comes back as CI and VM time.
- `buildkite-linux-amd64-4x16`: 4 vCPU hosted agents need the Pro plan, $30 per active user a month.
- `circleci-linux-x86-large`: Billed at 20 credits a minute; the price assumes $0.0006 a credit, the Performance plan's rate.
- `depot-ubuntu-24.04-4`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `ubuntu-24.04`: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan.
- `homemade-small`: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits.
- `instabox-medium`: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time.
- `latchkey-medium`: Needs a plan: Developer is $5 a month with 2,000 free small-equivalent minutes (1,000 on this size), and one seat; more seats need Launch, $19 a month.
- `monkci-ubuntu-24.04-4`: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included.
- `runs-on/fleet=ubuntu-x64/env=bench`: Runs in your own AWS account: AWS bills the EC2 spot instance and its disk per second, at spot prices that vary. The RunsOn license is a flat yearly fee ($350 a year on Starter, free for non-commercial use), not per minute.

## Errors

- `ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `luxor-ubuntu-medium-4c-8g` docker: the cached build didn't reuse the Elixir dependencies layer
- `luxor-ubuntu-medium-4c-8g` docker: the cached build didn't reuse the Elixir dependencies layer
- `luxor-ubuntu-medium-4c-8g` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-4-vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-4-vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-4-vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-4-vcpu-8gb` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-4-vcpu-8gb` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-4-vcpu-8gb` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-x64-4x` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-x64-4x` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-x64-4x` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-x64-2x-xfast` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-x64-2x-xfast` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-x64-2x-xfast` docker: the cached build didn't reuse the Elixir dependencies layer
- `checklane-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `checklane-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `checklane-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `groundbox-4vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `groundbox-4vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `groundbox-4vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `groundbox-4vcpu-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `groundbox-4vcpu-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `groundbox-4vcpu-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `blacksmith-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `blacksmith-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `blacksmith-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `nscloud-ubuntu-24.04-amd64-4x8` apt_install: package install timed out after 300s
- `nscloud-ubuntu-24.04-amd64-4x8` cpu_single: [Errno 2] No such file or directory: 'sysbench'
- `nscloud-ubuntu-24.04-amd64-4x8` cpu_multi: [Errno 2] No such file or directory: 'sysbench'
- `nscloud-ubuntu-24.04-amd64-4x8` memory: [Errno 2] No such file or directory: 'sysbench'
- `nscloud-ubuntu-24.04-amd64-4x8` disk: [Errno 2] No such file or directory: 'fio'
- `nscloud-ubuntu-24.04-amd64-4x8` fsync: [Errno 2] No such file or directory: 'fio'
- `nscloud-ubuntu-24.04-amd64-4x8` apt_install: package install timed out after 300s
- `nscloud-ubuntu-24.04-amd64-4x8` cpu_single: [Errno 2] No such file or directory: 'sysbench'
- `nscloud-ubuntu-24.04-amd64-4x8` cpu_multi: [Errno 2] No such file or directory: 'sysbench'
- `nscloud-ubuntu-24.04-amd64-4x8` memory: [Errno 2] No such file or directory: 'sysbench'
- `nscloud-ubuntu-24.04-amd64-4x8` disk: [Errno 2] No such file or directory: 'fio'
- `nscloud-ubuntu-24.04-amd64-4x8` fsync: [Errno 2] No such file or directory: 'fio'
- `celesto-large` zod_test: nub install --frozen-lockfile exited 1: nub: /tmp/celesto-actions-runner/_work/_temp/zod/cache/nub is not usable for the runtime cache (runtime cache ancestor is writable and non-sticky); trying the next location
- `celesto-large` docker: the cached build didn't reuse the Elixir dependencies layer
- `celesto-large` docker: the cached build didn't reuse the Elixir dependencies layer
- `celesto-large` docker: the cached build didn't reuse the Elixir dependencies layer
- `puzl-ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `puzl-ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `puzl-ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `homemade-small` docker: the cached build didn't reuse the Elixir dependencies layer
- `homemade-small` docker: the cached build didn't reuse the Elixir dependencies layer
- `homemade-small` docker: the cached build didn't reuse the Elixir dependencies layer
- `runcloud-standard-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `runcloud-standard-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `runcloud-standard-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `archil-ubuntu-24.04-4cpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `archil-ubuntu-24.04-4cpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `archil-ubuntu-24.04-4cpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `bitrise-runner-linux-x64` docker: the cold build couldn't save its layers to the cache: error writing layer blob: PUT http://172.17.0.1:8080/upload/…
- `bitrise-runner-linux-x64` docker: the cold build couldn't save its layers to the cache: docker buildx build exited 1: failed to build: failed to receive status: rpc error: code = Unavailable desc = error reading from server: EOF
- `bitrise-runner-linux-x64` docker: the cold build couldn't save its layers to the cache: docker buildx build exited 1: failed to build: failed to receive status: rpc error: code = Unavailable desc = error reading from server: EOF
- `instabox-medium` docker: the cached build didn't reuse the Elixir dependencies layer
- `instabox-medium` docker: the cached build didn't reuse the Elixir dependencies layer
- `instabox-medium` docker: the cached build didn't reuse the Elixir dependencies layer
- `starsling-ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `starsling-ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `starsling-ubuntu-24.04` docker: the cached build didn't reuse the Elixir dependencies layer
- `runloft-ubuntu-24.04-4cpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `runloft-ubuntu-24.04-4cpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `runloft-ubuntu-24.04-4cpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `monkci-ubuntu-24.04-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `monkci-ubuntu-24.04-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `monkci-ubuntu-24.04-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `latchkey-medium` docker: the cached build didn't reuse the Elixir dependencies layer
- `latchkey-medium` docker: the cached build didn't reuse the Elixir dependencies layer
- `latchkey-medium` docker: the cached build didn't reuse the Elixir dependencies layer
- `tuist-linux-large` docker: the cached build didn't reuse the Elixir dependencies layer
- `tuist-linux-large` docker: the cached build didn't reuse the Elixir dependencies layer
- `tuist-linux-large` docker: the cached build didn't reuse the Elixir dependencies layer
- `beam-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `beam-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `beam-4vcpu-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubuntu-24.04-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubuntu-24.04-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubuntu-24.04-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-arm-4-vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-arm-4-vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `avrea-ubuntu-24.04-arm-4-vcpu` docker: the cached build didn't reuse the Elixir dependencies layer
- `blacksmith-4vcpu-ubuntu-2404-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `blacksmith-4vcpu-ubuntu-2404-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `blacksmith-4vcpu-ubuntu-2404-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-arm64-4x` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-arm64-4x` docker: the cached build didn't reuse the Elixir dependencies layer
- `warp-ubuntu-2404-arm64-4x` docker: the cached build didn't reuse the Elixir dependencies layer
- `flamewill-4vcpu-16gb-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `flamewill-4vcpu-16gb-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `flamewill-4vcpu-16gb-ubuntu-2404` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubicloud-standard-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubicloud-standard-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubicloud-standard-4` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubicloud-standard-4-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubicloud-standard-4-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `ubicloud-standard-4-arm` docker: the cached build didn't reuse the Elixir dependencies layer
- `runs-on/fleet=ubuntu-x64/env=bench` docker: the cached build didn't reuse the Elixir dependencies layer
- `runs-on/fleet=ubuntu-x64/env=bench` docker: the cached build didn't reuse the Elixir dependencies layer
- `runs-on/fleet=ubuntu-x64/env=bench` docker: the cached build didn't reuse the Elixir dependencies layer
- `runs-on/fleet=ubuntu-arm64/env=bench` docker: the cached build didn't reuse the Elixir dependencies layer
- `runs-on/fleet=ubuntu-arm64/env=bench` docker: the cached build didn't reuse the Elixir dependencies layer
- `coreload-fast-4core-4thread-16gb` docker: the cached build didn't reuse the Elixir dependencies layer
- `coreload-fast-4core-4thread-16gb` docker: the cached build didn't reuse the Elixir dependencies layer
