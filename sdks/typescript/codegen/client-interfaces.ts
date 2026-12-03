export interface ClientInterfaces {
  cli: { command: string; confirm?: true; workflow?: true } | null
  mcp: boolean
}

const COMMAND = /^[a-z][a-z0-9-]*(?: [a-z][a-z0-9-]*)+$/

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

export function clientInterfacesOf(id: string, operation: Record<string, unknown>): ClientInterfaces {
  const cli = operation['x-himring-cli']
  const mcp = operation['x-himring-mcp']
  if (typeof mcp !== 'boolean') throw new Error(`Missing MCP exposure for ${id}.`)
  if (cli === null) return { cli, mcp }
  if (
    !isRecord(cli) ||
    typeof cli.command !== 'string' ||
    !COMMAND.test(cli.command) ||
    (cli.workflow !== true && cli.command.split(' ').length !== 2) ||
    (cli.workflow !== undefined && cli.workflow !== true) ||
    (cli.confirm !== undefined && cli.confirm !== true)
  ) {
    throw new Error(`Invalid CLI command for ${id}.`)
  }
  return {
    cli: {
      command: cli.command,
      ...(cli.confirm === true && { confirm: true }),
      ...(cli.workflow === true && { workflow: true }),
    },
    mcp,
  }
}
