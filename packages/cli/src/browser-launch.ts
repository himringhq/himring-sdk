import { spawn } from 'node:child_process'

const WEB_PROTOCOLS: ReadonlySet<string> = new Set(['https:', 'http:'])

function launcherFor(platform: NodeJS.Platform, url: string): { command: string; args: string[] } {
  if (platform === 'darwin') return { command: 'open', args: [url] }
  if (platform === 'win32') return { command: 'rundll32', args: ['url.dll,FileProtocolHandler', url] }
  return { command: 'xdg-open', args: [url] }
}

function webAddressOf(address: string): string | undefined {
  try {
    const url = new URL(address)
    return WEB_PROTOCOLS.has(url.protocol) ? url.toString() : undefined
  } catch {
    return undefined
  }
}

function ignoreLaunchFailure(): void {}

export function openInBrowser(address: string): boolean {
  const url = webAddressOf(address)
  if (url === undefined) return false
  const { command, args } = launcherFor(process.platform, url)
  try {
    const child = spawn(command, args, { stdio: 'ignore', detached: true, shell: false })
    child.on('error', ignoreLaunchFailure)
    child.unref()
    return true
  } catch {
    return false
  }
}
