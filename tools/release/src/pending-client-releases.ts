import { appendFileSync } from 'node:fs'
import { findLastTag } from './lib/git-history.ts'
import { isPublishedOnNpm, readNpmManifest, workspaceDependenciesOf } from './lib/npm-manifest.ts'
import { tryRun } from './lib/run.ts'

const SPEC_MANIFEST_PATH = 'spec/package.json'
const SPEC_PACKAGE = '@himring/openapi'

type ClientRelease = {
  project: string
  directory: string
  tagPrefix: string
  workflow: string
  projectInput: boolean
  registry: 'npm' | 'pypi' | 'crates' | 'go'
}

const RELEASE_ORDER: readonly ClientRelease[] = [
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

function releasedSpecVersionOf(release: ClientRelease): string | undefined {
  const tag = findLastTag(release.tagPrefix)
  return tag === undefined ? undefined : pinnedSpecVersionAt(tag)
}

function npmWaitingReasonOf(
  release: ClientRelease,
  currentSpecVersion: string,
  releasedSpecVersions: ReadonlyMap<string, string | undefined>,
): string | undefined {
  const npmReleases = RELEASE_ORDER.filter(entry => entry.registry === 'npm')
  const releaseOfPackage = new Map(npmReleases.map(entry => [readNpmManifest(entry.directory).name, entry]))
  for (const name of workspaceDependenciesOf(readNpmManifest(release.directory))) {
    const dependency = releaseOfPackage.get(name)
    if (dependency === undefined) return `${name} is not a package that this workflow releases`
    if (releasedSpecVersions.get(dependency.project) !== currentSpecVersion) {
      return `${dependency.project} has no release for ${SPEC_PACKAGE} ${currentSpecVersion} yet`
    }
    const version = readNpmManifest(dependency.directory).version
    if (!isPublishedOnNpm(name, version)) return `${name}@${version} waits for a maintainer to approve it on npm`
  }
  return undefined
}

function main(): void {
  const currentSpecVersion = pinnedSpecVersionAt('HEAD')
  if (currentSpecVersion === undefined) throw new Error(`${SPEC_MANIFEST_PATH} pins no version of ${SPEC_PACKAGE}.`)
  const releasedSpecVersions = new Map(RELEASE_ORDER.map(release => [release.project, releasedSpecVersionOf(release)]))
  const pending: { workflow: string; project: string }[] = []
  for (const release of RELEASE_ORDER) {
    const released = releasedSpecVersions.get(release.project)
    if (released === undefined) {
      process.stdout.write(`${release.project} has no release tag, so its first release stays manual.\n`)
      continue
    }
    if (released === currentSpecVersion) continue
    const waiting =
      release.registry === 'npm' ? npmWaitingReasonOf(release, currentSpecVersion, releasedSpecVersions) : undefined
    if (waiting !== undefined) {
      process.stdout.write(`${release.project} waits, because ${waiting}.\n`)
      continue
    }
    process.stdout.write(
      `${release.project} was released for ${released} and needs a release for ${currentSpecVersion}.\n`,
    )
    pending.push({ workflow: release.workflow, project: release.projectInput ? release.project : '' })
  }
  const outputPath = process.env.GITHUB_OUTPUT
  if (outputPath !== undefined) appendFileSync(outputPath, `releases=${JSON.stringify(pending)}\n`)
}

main()
