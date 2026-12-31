import { appendFileSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { currentSpecVersion, lastReleaseOf, RELEASE_ORDER, type ReleasedClient } from './lib/client-releases.ts'
import { projectOf, readReleaseOptions } from './lib/release-options.ts'
import { run, tryRun } from './lib/run.ts'
import { compareVersions, firstVersionWithSameMinor, nextBreakingVersion, resolveVersion } from './lib/version.ts'

const SPEC_DIRECTORY = 'spec'
const SPEC_DOCUMENTS = ['openapi.json', 'openapi-session.json']
const COMPATIBILITY_CHECK = 'tools/release/check-api.mjs'
const BREAKING_CHANGE_STATUS = 1

function newestBy(
  clients: readonly ReleasedClient[],
  versionOf: (client: ReleasedClient) => string,
): ReleasedClient | undefined {
  return clients.toSorted((left, right) => compareVersions(versionOf(right), versionOf(left)))[0]
}

function currentSpecBreaks(released: ReleasedClient): boolean {
  run('oasdiff', ['--version'])
  const releasedSpec = mkdtempSync(join(tmpdir(), 'himring-released-spec-'))
  try {
    for (const document of SPEC_DOCUMENTS) {
      writeFileSync(join(releasedSpec, document), run('git', ['show', `${released.tag}:${SPEC_DIRECTORY}/${document}`]))
    }
    const check = tryRun(process.execPath, [COMPATIBILITY_CHECK, releasedSpec, SPEC_DIRECTORY])
    process.stdout.write(`${check.stdout}\n${check.stderr}\n`)
    if (!check.ok && check.status !== BREAKING_CHANGE_STATUS) {
      throw new Error(`${COMPATIBILITY_CHECK} cannot compare the documents with ${released.tag}.`)
    }
    return !check.ok
  } finally {
    rmSync(releasedSpec, { recursive: true, force: true })
  }
}

function main(): void {
  const options = readReleaseOptions(process.argv.slice(2))
  const client = projectOf(Object.fromEntries(RELEASE_ORDER.map(entry => [entry.project, entry])), options.project)
  const current = lastReleaseOf(client)
  if (current === undefined) throw new Error(`${client.project} has no release tag, so its first release stays manual.`)

  const released = RELEASE_ORDER.map(lastReleaseOf).filter(entry => entry !== undefined)
  const newestVersion = newestBy(released, entry => entry.version)?.version ?? current.version
  const sharedVersion = firstVersionWithSameMinor(newestVersion)
  const sharing = released.filter(entry => firstVersionWithSameMinor(entry.version) === sharedVersion)
  const newestSpec = newestBy(sharing, entry => entry.specVersion) ?? current

  const breaking = newestSpec.specVersion !== currentSpecVersion() && currentSpecBreaks(newestSpec)
  const target = breaking ? nextBreakingVersion(newestVersion) : sharedVersion
  const version =
    firstVersionWithSameMinor(current.version) === target
      ? resolveVersion('patch', current.version, { allowPrerelease: false })
      : target

  process.stdout.write(`${client.project} goes from ${current.version} to ${version}.\n`)
  const outputPath = process.env.GITHUB_OUTPUT
  if (outputPath !== undefined) appendFileSync(outputPath, `version=${version}\n`)
}

main()
