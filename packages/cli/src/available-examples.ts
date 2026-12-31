import { HIMRING_OPERATION_IDS, type HimringOperationId } from '@himring/sdk'

export function availableExamples(examples: Readonly<Record<string, readonly string[]>>) {
  const available: Partial<Record<HimringOperationId, readonly string[]>> = {}
  for (const id of HIMRING_OPERATION_IDS) {
    const commands = examples[id]
    if (commands !== undefined) available[id] = commands
  }
  return available
}
