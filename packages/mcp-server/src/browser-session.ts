import { createHimringClient, isRefusal } from '@himring/sdk'
import { authorizeDevice, createCredentialsStore } from '@himring/sdk/device'
import type { McpServerConfig } from './config.js'

export async function browserSession(config: McpServerConfig, args: string[]) {
  const action = args.join(' ')
  if (args.length === 0) return { serve: true, credential: config.credential }
  if (config.credential !== undefined)
    throw new Error('Unset HIMRING_API_KEY and HIMRING_SESSION_TOKEN before using browser sign-in.')
  const store = createCredentialsStore(process.env, 'mcp')
  const client = createHimringClient({ baseUrl: config.apiUrl, timeoutMs: config.timeoutMs })
  const api = client.baseUrl
  if (action === 'auth sign-in --web') {
    const session = await authorizeDevice(client, 'himring_mcp_server', request => {
      process.stderr.write(
        `Open ${request.verification_uri_complete} and check that the page shows ${request.user_code} before you approve access for the MCP server.\n`,
      )
    })
    await store.update(api, () => ({ sessionToken: session.session_token, knownDeviceTokens: {} }))
    process.stderr.write('Signed in. Start himring-mcp with --web to use this session.\n')
    return { serve: false }
  }
  if (action !== '--web' && action !== 'auth sign-out')
    throw new Error('Use himring-mcp, himring-mcp --web, himring-mcp auth sign-in --web, or himring-mcp auth sign-out.')
  const { sessionToken } = await store.read(api)
  if (sessionToken === undefined) throw new Error('Sign in first with himring-mcp auth sign-in --web.')
  if (action === '--web') return { serve: true, credential: sessionToken }
  try {
    await client.withCredential(sessionToken).signOut()
  } catch (error) {
    if (!isRefusal(error, 'credential_invalid')) throw error
  }
  await store.update(api, current => (current.sessionToken === sessionToken ? { knownDeviceTokens: {} } : current))
  process.stderr.write('Signed out.\n')
  return { serve: false }
}
