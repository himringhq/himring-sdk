import { isRecord, printable } from './text-cells.js'

export const FIRST_IMPORT_FIELD = 'first_import'

export function firstImportText(value: unknown): string | undefined {
  if (!isRecord(value) || typeof value.state !== 'string') return undefined
  const state = printable(value.state, false)
  const { documents_done: done, documents_found: found } = value
  if (typeof done !== 'number' || typeof found !== 'number' || found === 0) return state
  return `${state} (${done} of ${found} documents)`
}
