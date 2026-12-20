import { type HimringClient, isHimringApiError, isRefusal, type PollDeviceAuthorizationOutput } from '@himring/sdk'
import { openInBrowser } from './browser-launch.js'
import { type CommandContext, clientFor } from './command-context.js'
import { checkInput, checkOutput } from './spec-schemas.js'
import { UsageError } from './usage-error.js'

const CLI_CLIENT_ID = 'himring_cli' as const
const RFC_8628_SLOW_DOWN_SECONDS = 5
const MILLISECONDS_PER_SECOND = 1_000
const SECONDS_PER_MINUTE = 60
const SIGN_IN_AGAIN = 'Run himring auth sign-in --web again.'

export interface BrowserSignInOptions {
  openBrowser: boolean
}

function pause(milliseconds: number): Promise<void> {
  return new Promise(resolve => {
    setTimeout(resolve, milliseconds)
  })
}

function isPassingFailure(error: unknown): boolean {
  return isHimringApiError(error) && (error.kind === 'network' || error.kind === 'timeout')
}

function lifetimeText(seconds: number): string {
  const minutes = Math.floor(seconds / SECONDS_PER_MINUTE)
  return minutes >= 1 ? `${minutes} min` : `${seconds} s`
}

async function waitForApproval(
  client: HimringClient,
  deviceCode: string,
  intervalSeconds: number,
  expiresAt: number,
): Promise<PollDeviceAuthorizationOutput> {
  const input = { device_code: deviceCode, client_id: CLI_CLIENT_ID }
  let interval = intervalSeconds
  while (Date.now() < expiresAt) {
    await pause(interval * MILLISECONDS_PER_SECOND)
    try {
      const signedIn = await client.pollDeviceAuthorization(input)
      checkOutput('poll_device_authorization', signedIn)
      return signedIn
    } catch (error) {
      if (isRefusal(error, 'authorization_pending') || isPassingFailure(error)) continue
      if (isRefusal(error, 'slow_down')) {
        interval += RFC_8628_SLOW_DOWN_SECONDS
        continue
      }
      throw error
    }
  }
  throw new UsageError('The sign-in request expired before anyone approved it.', SIGN_IN_AGAIN)
}

export async function signInThroughBrowser(context: CommandContext, options: BrowserSignInOptions) {
  const client = clientFor(context, undefined)
  const startInput = { client_id: CLI_CLIENT_ID }
  checkInput('start_device_authorization', startInput, SIGN_IN_AGAIN)
  const started = await client.startDeviceAuthorization(startInput)
  checkOutput('start_device_authorization', started)
  context.protectSecret(started.device_code)
  const expiresAt = Date.now() + started.expires_in * MILLISECONDS_PER_SECOND
  const opened = options.openBrowser && context.io.stdinIsTerminal && openInBrowser(started.verification_uri_complete)
  const where = opened ? 'Your browser opened' : `Open ${started.verification_uri_complete} in a browser`
  context.io.writeStderr(
    `${where}. Check that it shows the code ${started.user_code}, then approve the sign-in. The code expires in ${lifetimeText(started.expires_in)}.\nIf the page asks for the code, go to ${started.verification_uri} and enter ${started.user_code}.\n`,
  )
  const signedIn = await waitForApproval(client, started.device_code, started.interval, expiresAt)
  context.protectSecret(signedIn.session_token)
  await context.credentials.update(context.options.apiUrl, current => {
    const { challengeToken: _challenge, ...rest } = current
    return { ...rest, sessionToken: signedIn.session_token }
  })
  return {
    state: 'signed_in',
    account: signedIn.session.account,
    expires_at: signedIn.session.expires_at,
    organization_id: signedIn.organization_id,
    credentials_file: context.credentials.path,
  }
}
