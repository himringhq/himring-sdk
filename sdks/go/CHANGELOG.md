## 0.9.0 (2027-01-01)

### Other changes

- **spec:** update @himring/openapi from 0\.2\.14 to 0\.2\.26 ([a54ff37](https://github.com/himringhq/himring-sdk/commit/a54ff37a6f8e79fca90bf111ea60017950e971d8))
- **spec:** update @himring/openapi from 0\.2\.10 to 0\.2\.14 ([6590aae](https://github.com/himringhq/himring-sdk/commit/6590aae68783a73e718880b0d160b99e8e8d5824))
- **spec:** update @himring/openapi from 0\.2\.8 to 0\.2\.10 ([34e306b](https://github.com/himringhq/himring-sdk/commit/34e306bbe8bb520cbffada99e92ded387ae515a4))

## 0.2.0 (2026-12-08)

### Features

- **sdk:** accept new string values in response enums ([4698106](https://github.com/himringhq/himring-sdk/commit/46981065178c9fe4336569f6d5d583f01f39cd8f))

### Other changes

- **spec:** update @himring/openapi from 0\.2\.7 to 0\.2\.8 ([ab0d0b4](https://github.com/himringhq/himring-sdk/commit/ab0d0b4f092c67a0bc1e7bec68f1645d33d6e149))
- **spec:** update @himring/openapi from 0\.2\.6 to 0\.2\.7 ([b28c7fc](https://github.com/himringhq/himring-sdk/commit/b28c7fc269923c90038aab1e5d300a6659c8ed99))
- **spec:** update @himring/openapi from 0\.2\.2 to 0\.2\.6 ([cb88013](https://github.com/himringhq/himring-sdk/commit/cb88013aaa6b26c4bc4b3385bdacfd0e4d9bb113))
- **spec:** update @himring/openapi from 0\.2\.1 to 0\.2\.2 ([4358430](https://github.com/himringhq/himring-sdk/commit/4358430dacc063809f57c7a0f91e2ebfd0107524))
- **go:** interrupt answer delivery before checking crash recovery ([3f3419e](https://github.com/himringhq/himring-sdk/commit/3f3419ed50188a08b155a62220e04c82033fe237))

## 0.1.0 (2026-11-24)

### Features

- **sdk-go:** add the Go SDK generated from the spec, with CI and a module tag release ([a480683](https://github.com/himringhq/himring-sdk/commit/a480683319865256fb8795b6b27d5d2f46d2ae4b))

### Fixes

- **sdk-go:** read orphaned spool files outside the recorder lock ([2ee1aed](https://github.com/himringhq/himring-sdk/commit/2ee1aed3a872448b1819aa0317835816f7a52836))
- **sdk-go:** preserve oversized retry-after delays ([72b72be](https://github.com/himringhq/himring-sdk/commit/72b72be96253e24add023f34164fba788064068e))
- **sdk-go:** derive upload bounds from the pinned spec ([f52efde](https://github.com/himringhq/himring-sdk/commit/f52efdebbd79a5fca2fc2838b6e7c6ccf7f64134))
- **sdk-go:** renew spool claims and release failed recoveries ([86ec049](https://github.com/himringhq/himring-sdk/commit/86ec049a5a489f39c0fca59324f1c696ee38bb90))
- **sdk-go:** bound empty upload probes by the idle timeout ([9b29ae6](https://github.com/himringhq/himring-sdk/commit/9b29ae6cfe5aececb09f40b1e1f4477b012686b1))
- **sdk-go:** retain ownership while recovering spool files ([70a44ea](https://github.com/himringhq/himring-sdk/commit/70a44eab1064d0b81e9e99634ff3df13b416f093))
- **sdk-go:** synchronize recorder persistence and shutdown ([3435248](https://github.com/himringhq/himring-sdk/commit/3435248fade8d32c92c5b08eb6e6771c72b39346))
- **sdk-go:** reject trailing delimiters in JSON envelopes ([75b26f3](https://github.com/himringhq/himring-sdk/commit/75b26f36f2388d4bee467a261c48188a8a860367))
