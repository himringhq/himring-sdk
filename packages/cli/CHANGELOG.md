## 0.9.0 (2026-12-31)

### Features

- **cli:** show database uploads, member key counts, and audit events as readable tables ([1a4dd6c](https://github.com/himringhq/himring-sdk/commit/1a4dd6c39386f95860bdc2ea308627d527be0252))
- **cli:** document the commands for email forwarding, roles, company sign-on, audit logs, backups, and database uploads ([b480ff3](https://github.com/himringhq/himring-sdk/commit/b480ff399d195e0a19c34010064256750909eae9))
- **cli:** show the progress of a first import in the source list ([e358c83](https://github.com/himringhq/himring-sdk/commit/e358c832262373034620b8c120e65eb9ad9d8b6a))

### Fixes

- **clients:** match examples to the API and share browser sign-in across the CLI and MCP ([b4e1299](https://github.com/himringhq/himring-sdk/commit/b4e1299f992bf43e1261ee093bb8f413808a227d))
- **cli:** read sign-on and memory rule text from files and keep HIMRING\_PROJECT out of optional filters ([a545b61](https://github.com/himringhq/himring-sdk/commit/a545b61bbbeca9bafa9c374a43c8c4bf8dd54585))

## 0.8.0 (2026-12-13)

### Features

- **search:** support multi-search in the TypeScript SDK and CLI ([b7696c8](https://github.com/himringhq/himring-sdk/commit/b7696c823c4320e5de0491e636b7484ee7c544a3))

## 0.7.0 (2026-12-13)

### Fixes

- **cli:** describe every command group in the help ([76fe01d](https://github.com/himringhq/himring-sdk/commit/76fe01d661f0b91a436e30cc443e97d69365a518))

### Other changes

- **cli:** stub the sign-in reply with its challenge and known-device expiries ([26b89fa](https://github.com/himringhq/himring-sdk/commit/26b89fa7419a9d3a59f4e2c5fb125961e7091b91))

## 0.6.0 (2026-12-09)

This release records no changes to the package.

## 0.5.0 (2026-12-04)

### Other changes

- **cli:** include embedding details in the index response fixture ([f39c00f](https://github.com/himringhq/himring-sdk/commit/f39c00fce38d5b4ef8dccf2a94543ec3cee71504))

## 0.4.0 (2026-12-03)

This release records no changes to the package.

## 0.3.0 (2026-12-03)

### Fixes

- **downloads:** select the file extension from the response media type ([3dcc950](https://github.com/himringhq/himring-sdk/commit/3dcc950392faae1ea08480068b57946df0e4efc2))

### Other changes

- drop the checks against released clients before launch ([ab0847e](https://github.com/himringhq/himring-sdk/commit/ab0847e2b0f6d3577fb73942d1672c9330cf3213))

## 0.2.0 (2026-11-29)

### Features

- **clients:** derive commands and tool exposure from OpenAPI ([cdc1d79](https://github.com/himringhq/himring-sdk/commit/cdc1d795a2906c84afc84a38126fbc4590ea4492))
- **release:** stage npm packages for maintainer approval instead of publishing them ([dc7f331](https://github.com/himringhq/himring-sdk/commit/dc7f3311589fff04f3d839ef8cc194d5500eafbc))

### Fixes

- **sdk:** bound file-backed blob uploads and preserve CLI refusal exits ([3aebfd1](https://github.com/himringhq/himring-sdk/commit/3aebfd1292652763bf5296e470d10e74d468337a))
- **clients:** check released tools and commands against their pinned contract ([1ad5108](https://github.com/himringhq/himring-sdk/commit/1ad510812bcc911efb7b2dc742225ce52e30d192))

### Other changes

- update the npm, Python, and agent-hooks dependencies ([6e44985](https://github.com/himringhq/himring-sdk/commit/6e44985da6e7d3b80397b3574980b95f76a6fe58))
- bump the production group with 2 updates ([daa1ce9](https://github.com/himringhq/himring-sdk/commit/daa1ce9ab2369581a363d169478bb92e2d0f7af8))
