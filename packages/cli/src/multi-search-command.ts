import { createHimringClient, parseMultiSearch } from '@himring/sdk'
import type { Command } from 'commander'
import * as v from 'valibot'
import { type ContextFor, type RecordExitCode, runCommand } from './command-context.js'
import { readJsonSource } from './input-sources.js'
import { httpUrlOf, nonEmptyText } from './option-values.js'
import { UsageError } from './usage-error.js'

const flags = v.object({ narsilUrl: v.optional(v.string()), inputFile: v.string() })

export function addMultiSearchCommand(program: Command, contextFor: ContextFor, recordExitCode: RecordExitCode): void {
  const group = program.commands.find(command => command.name() === 'indexes')
  if (!group) throw new Error('Multi-search needs the indexes group.')
  group
    .command('multi-search')
    .description('Search several indexes with one project API key. Return separate results or one ranked page.')
    .option('--narsil-url <url>', 'search URL of the project, by default HIMRING_NARSIL_URL')
    .requiredOption('--input-file <path>', 'read the searches and merge options as JSON from a file, or - for stdin')
    .addHelpText(
      'after',
      `
Set HIMRING_API_KEY to a project key with read access to every index.
Use the narsil_url that Himring returns when you create an index. Write search options in snake_case.

Example:
  $ himring indexes multi-search --input-file searches.json --output json

searches.json:
  {
    "mode": "merged",
    "searches": [
      {"index":"ix_8c4b2a0f1e3d5c7b9a8f6e4d2c0b1a3f","query":{"term":"harbor"}},
      {"index":"ix_6e2a1c9f4b8d47e3a5c0d9f2b1e7a463","query":{"term":"harbor"}}
    ],
    "merge": {"limit":10}
  }

Replace both index IDs with IDs from your project. Omit mode and merge for separate results.`,
    )
    .action(async (_options: unknown, command: Command) => {
      const context = contextFor(command)
      if (!context) return
      const options = v.parse(flags, command.opts())
      recordExitCode(
        await runCommand(context, async metadata => {
          const narsilUrl = httpUrlOf(options.narsilUrl ?? context.environment.HIMRING_NARSIL_URL ?? '')
          if (!narsilUrl)
            throw new UsageError('Multi-search needs a search URL.', 'Pass --narsil-url or set HIMRING_NARSIL_URL.')
          metadata.api_url = narsilUrl
          const credential = nonEmptyText(context.environment.HIMRING_API_KEY)
          if (!credential)
            throw new UsageError(
              'Multi-search needs a project API key.',
              'Set HIMRING_API_KEY to a key that can read every index.',
            )
          const input = parseMultiSearch(await readJsonSource(context, options.inputFile, 'The multi-search request'))
          return createHimringClient({ narsilUrl, credential, timeoutMs: context.options.timeoutMs }).multiSearch(input)
        }),
      )
    })
}
