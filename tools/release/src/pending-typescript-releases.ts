import { appendFileSync } from 'node:fs'
import { findLastTag } from './lib/git-history.ts'
import { isPublishedOnNpm, readNpmManifest, workspaceDependenciesOf } from './lib/npm-manifest.ts'
import { tryRun } from './lib/run.ts'

const SPEC_MANIFEST_PATH = 'spec/package.json'
const SPEC_PACKAGE = '@himring/openapi'

const RELEASE_ORDER = [
  { project: 'sdk-typescript', directory: 'sdks/typescript' },
  { project: 'cli', directory: 'packages/cli' },
  { project: 'mcp-server', directory: 'packages/mcp-server' },
] as const

type ReleaseProject = (typeof RELEASE_ORDER)[number]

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

function releasedSpecVersionOf(project: string): string | undefined {
  const tag = findLastTag(`${project}@v`)
  return tag === undefined ? undefined : pinnedSpecVersionAt(tag)
}

function waitingReasonOf(
  release: ReleaseProject,
  currentSpecVersion: string,
  releasedSpecVersions: ReadonlyMap<string, string | undefined>,
): string | undefined {
  const projectOfPackage = new Map(RELEASE_ORDER.map(entry => [readNpmManifest(entry.directory).name, entry]))
  for (const name of workspaceDependenciesOf(readNpmManifest(release.directory))) {
    const dependency = projectOfPackage.get(name)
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
  const releasedSpecVersions = new Map(RELEASE_ORDER.map(({ project }) => [project, releasedSpecVersionOf(project)]))
  const pending: string[] = []
  for (const release of RELEASE_ORDER) {
    const released = releasedSpecVersions.get(release.project)
    if (released === undefined) {
      process.stdout.write(`${release.project} has no release tag, so its first release stays manual.\n`)
      continue
    }
    if (released === currentSpecVersion) continue
    const waiting = waitingReasonOf(release, currentSpecVersion, releasedSpecVersions)
    if (waiting !== undefined) {
      process.stdout.write(`${release.project} waits, because ${waiting}.\n`)
      continue
    }
    process.stdout.write(
      `${release.project} was released for ${released} and needs a release for ${currentSpecVersion}.\n`,
    )
    pending.push(release.project)
  }
  const outputPath = process.env.GITHUB_OUTPUT
  if (outputPath !== undefined) appendFileSync(outputPath, `projects=${JSON.stringify(pending)}\n`)
}

main()
