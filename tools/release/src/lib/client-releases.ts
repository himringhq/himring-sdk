import { findLastTag } from './git-history.ts'
import { tryRun } from './run.ts'

export const SPEC_PACKAGE = '@himring/openapi'

const SPEC_MANIFEST_PATH = 'spec/package.json'

export interface ClientRelease {
  project: string
  directory: string
  tagPrefix: string
  workflow: string
  projectInput: boolean
  registry: 'npm' | 'pypi' | 'crates' | 'go'
}

export const RELEASE_ORDER: readonly ClientRelease[] = [
  {
    project: 'sdk-typescript',
    directory: 'sdks/typescript',
    tagPrefix: 'sdk-typescript@v',
    workflow: 'publish-typescript.yml',
    projectInput: true,
    registry: 'npm',
  },
  {
    project: 'cli',
    directory: 'packages/cli',
    tagPrefix: 'cli@v',
    workflow: 'publish-typescript.yml',
    projectInput: true,
    registry: 'npm',
  },
  {
    project: 'mcp-server',
    directory: 'packages/mcp-server',
    tagPrefix: 'mcp-server@v',
    workflow: 'publish-typescript.yml',
    projectInput: true,
    registry: 'npm',
  },
  {
    project: 'sdk-python',
    directory: 'sdks/python',
    tagPrefix: 'sdk-python@v',
    workflow: 'publish-python.yml',
    projectInput: true,
    registry: 'pypi',
  },
  {
    project: 'sdk-rust',
    directory: 'sdks/rust',
    tagPrefix: 'sdk-rust@v',
    workflow: 'publish-rust.yml',
    projectInput: false,
    registry: 'crates',
  },
  {
    project: 'sdk-go',
    directory: 'sdks/go',
    tagPrefix: 'sdks/go/v',
    workflow: 'publish-go.yml',
    projectInput: false,
    registry: 'go',
  },
]

export interface ReleasedClient {
  project: string
  tag: string
  version: string
  specVersion: string
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

function pinnedSpecVersionAt(revision: string): string | undefined {
  const shown = tryRun('git', ['show', `${revision}:${SPEC_MANIFEST_PATH}`])
  if (!shown.ok) return undefined
  const parsed: unknown = JSON.parse(shown.stdout)
  if (!isRecord(parsed) || !isRecord(parsed.devDependencies)) return undefined
  const version = parsed.devDependencies[SPEC_PACKAGE]
  return typeof version === 'string' ? version : undefined
}

export function currentSpecVersion(): string {
  const version = pinnedSpecVersionAt('HEAD')
  if (version === undefined) throw new Error(`${SPEC_MANIFEST_PATH} pins no version of ${SPEC_PACKAGE}.`)
  return version
}

export function lastReleaseOf(release: ClientRelease): ReleasedClient | undefined {
  const tag = findLastTag(release.tagPrefix)
  if (tag === undefined) return undefined
  const specVersion = pinnedSpecVersionAt(tag)
  if (specVersion === undefined) return undefined
  return { project: release.project, tag, version: tag.slice(release.tagPrefix.length), specVersion }
}
