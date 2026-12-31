# Himring SDKs

This repository holds the clients of the [Himring](https://himring.ai) API, which lets AI agents answer from what a business knows. Every client is generated from the same OpenAPI documents, so the TypeScript SDK, the Python SDK, the Go SDK, the Rust SDK, the CLI, and the MCP server accept the same fields and enforce the same limits as the API.

| Package | Install | Source |
| --- | --- | --- |
| TypeScript SDK | `npm install @himring/sdk` | [`sdks/typescript`](./sdks/typescript) |
| Python SDK | `pip install himring` | [`sdks/python`](./sdks/python) |
| Go SDK | `go get github.com/himringhq/himring-sdk/sdks/go` | [`sdks/go`](./sdks/go) |
| Rust SDK | `cargo add himring` | [`sdks/rust`](./sdks/rust) |
| Command-line interface | `npm install --global @himring/cli` | [`packages/cli`](./packages/cli) |
| MCP server | `npx @himring/mcp-server` | [`packages/mcp-server`](./packages/mcp-server) |
| Hooks for LiveKit and Pipecat agents | `pip install himring-agent-hooks` | [`packages/agent-hooks-python`](./packages/agent-hooks-python) |

Each package's README covers installation, authentication, and examples.

## Where the spec comes from

The Himring API publishes its OpenAPI documents to npm as [`@himring/openapi`](https://www.npmjs.com/package/@himring/openapi). `spec/package.json` pins one exact version, and `spec/` holds a copy of that version's `openapi.json` and `openapi-session.json`, so that every change to the documents arrives as a reviewed diff. Every hour, a scheduled workflow checks npm for a newer version, copies its documents into `spec/`, regenerates every SDK, runs every test, and opens a pull request. When the new documents keep every released client working, the workflow merges that pull request once CI passes, and otherwise the pull request waits for a maintainer.

The documents carry values that a client needs beyond the JSON Schema, under `x-himring-` keys: the byte limit of each file upload, the extension of each download, the API key permissions of each operation, and the file kinds that Himring reads. The SDKs, the CLI, and the MCP server read those values from the documents and copy none of them.

## Verify a release

The spec update workflow accepts an exact published OpenAPI version. When a run stops partway, the next run picks up where it stopped: it regenerates a branch that has no pull request, and it merges an open pull request once its checks pass. A pull request for documents that break the released clients opens as a draft with `chore(spec)!:` in its title, and the workflow leaves it for a maintainer to merge. Once a newer version has an open pull request or has merged into main, the workflow closes the pull requests for older versions and deletes their branches. After a maintainer or the workflow merges the updated spec, the client release workflow releases one client in each hourly run. It releases the TypeScript SDK first, so that the CLI and the MCP server can install that exact SDK version once a maintainer approves it on npm. The Python, Rust, and Go releases wait for a maintainer's approval on GitHub.

The TypeScript, Python, Rust, and Go SDKs, the CLI, and the MCP server share the first two numbers of their versions, such as 0.9. When a new spec breaks the released clients, every client moves to the next shared version, such as 0.10.0. When the new spec keeps them working, every client gets a patch release. For a fix in one client, start that client's publish workflow with `patch`, and the other clients keep their versions. The third number can therefore differ between clients.

From an SDK checkout, install the workspace dependencies with `pnpm install --frozen-lockfile`. After the packages are available, use `bash tools/release/check-installation.sh` with the seven exact versions in this order: OpenAPI, TypeScript, CLI, MCP, Python, Go, and Rust. The script installs the packages in a temporary directory and reads the deployed operation catalogue through each client. Set `HIMRING_API_URL` to check a review deployment.

## Work on the code

You need Node.js 24, pnpm 11, [uv](https://docs.astral.sh/uv/), Go 1.26 or later, and [rustup](https://rustup.rs). Install the Node packages from the root:

```bash
pnpm install
```

Nx runs every target. Run one target in every project, or one project's target:

```bash
pnpm exec nx run-many -t lint typecheck build test
pnpm exec nx run sdk-python:test
```

`pnpm exec nx run spec:sync` copies the documents of the pinned `@himring/openapi` into `spec/`, and `pnpm exec nx run-many -t generate` regenerates every SDK from them. CI fails when `spec/` differs from the pinned release or when a generated file differs from what the spec produces. The tests run against `tools/contract-server`, a stand-in API built from the documents, which checks every request that a client sends and every answer that a test scripts.

## License

[MIT](./LICENSE)
