import { isRecord, printable } from './text-cells.js'

export const AUDIT_EVENT_PARTY_FIELDS: ReadonlySet<string> = new Set(['actor', 'target'])

function textOrNull(value: unknown): string | null {
  return typeof value === 'string' && value.length > 0 ? value : null
}

export function auditEventPartyText(value: unknown): string | undefined {
  if (!isRecord(value) || typeof value.kind !== 'string') return undefined
  const label = textOrNull(value.name) ?? textOrNull(value.email) ?? textOrNull(value.id)
  const text = label === null ? value.kind : `${label} (${value.kind})`
  return printable(text, false)
}
