import { appendFileSync } from 'node:fs'
import {
  type ClientRelease,
  currentSpecVersion,
  lastReleaseOf,
  RELEASE_ORDER,
  SPEC_PACKAGE,
} from './lib/client-releases.ts'
import { isPublishedOnNpm, readNpmManifest, workspaceDependenciesOf } from './lib/npm-manifest.ts'

function npmWaitingReasonOf(
  release: ClientRelease,
  specVersion: string,
  releasedSpecVersions: ReadonlyMap<string, string | undefined>,
): string | undefined {
  const npmReleases = RELEASE_ORDER.filter(entry => entry.registry === 'npm')
  const releaseOfPackage = new Map(npmReleases.map(entry => [readNpmManifest(entry.directory).name, entry]))
  for (const name of workspaceDependenciesOf(readNpmManifest(release.directory))) {
    const dependency = releaseOfPackage.get(name)
    if (dependency === undefined) return `${name} is not a package that this workflow releases`
    if (releasedSpecVersions.get(dependency.project) !== specVersion) {
      return `${dependency.project} has no release for ${SPEC_PACKAGE} ${specVersion} yet`
    }
    const version = readNpmManifest(dependency.directory).version
    if (!isPublishedOnNpm(name, version)) return `${name}@${version} waits for a maintainer to approve it on npm`
  }
  return undefined
}

function main(): void {
  const specVersion = currentSpecVersion()
  const releasedSpecVersions = new Map(
    RELEASE_ORDER.map(release => [release.project, lastReleaseOf(release)?.specVersion]),
  )
  const pending: { workflow: string; client: string; project: string }[] = []
  for (const release of RELEASE_ORDER) {
    const released = releasedSpecVersions.get(release.project)
    if (released === undefined) {
      process.stdout.write(`${release.project} has no release tag, so its first release stays manual.\n`)
      continue
    }
    if (released === specVersion) continue
    const waiting =
      release.registry === 'npm' ? npmWaitingReasonOf(release, specVersion, releasedSpecVersions) : undefined
    if (waiting !== undefined) {
      process.stdout.write(`${release.project} waits, because ${waiting}.\n`)
      continue
    }
    process.stdout.write(`${release.project} was released for ${released} and needs a release for ${specVersion}.\n`)
    pending.push({
      workflow: release.workflow,
      client: release.project,
      project: release.projectInput ? release.project : '',
    })
  }
  const outputPath = process.env.GITHUB_OUTPUT
  if (outputPath !== undefined) appendFileSync(outputPath, `releases=${JSON.stringify(pending)}\n`)
}

main()
