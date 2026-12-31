## 0.9.0 (2026-12-31)

### Fixes

- **clients:** match examples to the API and share browser sign-in across the CLI and MCP ([b4e1299](https://github.com/himringhq/himring-sdk/commit/b4e1299f992bf43e1261ee093bb8f413808a227d))

### Other changes

- **spec:** update @himring/openapi from 0\.2\.14 to 0\.2\.26 ([a54ff37](https://github.com/himringhq/himring-sdk/commit/a54ff37a6f8e79fca90bf111ea60017950e971d8))

## 0.8.0 (2026-12-13)

### Features

- **search:** support multi-search in the TypeScript SDK and CLI ([b7696c8](https://github.com/himringhq/himring-sdk/commit/b7696c823c4320e5de0491e636b7484ee7c544a3))

## 0.7.0 (2026-12-10)

### Other changes

- **spec:** update @himring/openapi from 0\.2\.10 to 0\.2\.14 ([6590aae](https://github.com/himringhq/himring-sdk/commit/6590aae68783a73e718880b0d160b99e8e8d5824))

## 0.6.0 (2026-12-08)

### Other changes

- **spec:** update @himring/openapi from 0\.2\.8 to 0\.2\.10 ([34e306b](https://github.com/himringhq/himring-sdk/commit/34e306bbe8bb520cbffada99e92ded387ae515a4))

## 0.5.0 (2026-12-04)

### Other changes

- **spec:** update @himring/openapi from 0\.2\.7 to 0\.2\.8 ([ab0d0b4](https://github.com/himringhq/himring-sdk/commit/ab0d0b4f092c67a0bc1e7bec68f1645d33d6e149))

## 0.4.0 (2026-12-03)

### Other changes

- **spec:** update @himring/openapi from 0\.2\.6 to 0\.2\.7 ([b28c7fc](https://github.com/himringhq/himring-sdk/commit/b28c7fc269923c90038aab1e5d300a6659c8ed99))
- restore the checks against released clients ([7965e16](https://github.com/himringhq/himring-sdk/commit/7965e16d50c64fa58f6b4ae036e02956805206ca))

## 0.3.0 (2026-12-03)

### Features

- **sdk:** accept new string values in response enums ([4698106](https://github.com/himringhq/himring-sdk/commit/46981065178c9fe4336569f6d5d583f01f39cd8f))

### Fixes

- **mcp:** validate the requested name against the snapshot format ([63eaa0e](https://github.com/himringhq/himring-sdk/commit/63eaa0e8c52653c9fb1ac7d09ceaac22138ca8fe))
- **sdk:** preserve suggested names for new download formats ([f20e315](https://github.com/himringhq/himring-sdk/commit/f20e315e3f3030fee18d6b8a22069d63caafbd3f))
- **downloads:** select the file extension from the response media type ([3dcc950](https://github.com/himringhq/himring-sdk/commit/3dcc950392faae1ea08480068b57946df0e4efc2))

### Other changes

- **spec:** update @himring/openapi from 0\.2\.2 to 0\.2\.6 ([cb88013](https://github.com/himringhq/himring-sdk/commit/cb88013aaa6b26c4bc4b3385bdacfd0e4d9bb113))
- drop the checks against released clients before launch ([ab0847e](https://github.com/himringhq/himring-sdk/commit/ab0847e2b0f6d3577fb73942d1672c9330cf3213))

## 0.2.0 (2026-11-29)

### Features

- **clients:** derive commands and tool exposure from OpenAPI ([cdc1d79](https://github.com/himringhq/himring-sdk/commit/cdc1d795a2906c84afc84a38126fbc4590ea4492))
- **release:** stage npm packages for maintainer approval instead of publishing them ([dc7f331](https://github.com/himringhq/himring-sdk/commit/dc7f3311589fff04f3d839ef8cc194d5500eafbc))

### Fixes

- **sdk:** bound file-backed blob uploads and preserve CLI refusal exits ([3aebfd1](https://github.com/himringhq/himring-sdk/commit/3aebfd1292652763bf5296e470d10e74d468337a))
- **sdk:** stream upload bodies without buffering redirect copies ([b9b8b78](https://github.com/himringhq/himring-sdk/commit/b9b8b7862c035ebb6a87166eee035fc71962a434))
- **clients:** check released tools and commands against their pinned contract ([1ad5108](https://github.com/himringhq/himring-sdk/commit/1ad510812bcc911efb7b2dc742225ce52e30d192))

### Other changes

- **spec:** update @himring/openapi from 0\.2\.1 to 0\.2\.2 ([4358430](https://github.com/himringhq/himring-sdk/commit/4358430dacc063809f57c7a0f91e2ebfd0107524))
- update the npm, Python, and agent-hooks dependencies ([6e44985](https://github.com/himringhq/himring-sdk/commit/6e44985da6e7d3b80397b3574980b95f76a6fe58))
