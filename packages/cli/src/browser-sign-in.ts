import { authorizeDevice } from '@himring/sdk/device'
import { openInBrowser } from './browser-launch.js'
import { type CommandContext, clientFor } from './command-context.js'

export interface BrowserSignInOptions {
  openBrowser: boolean
}

export async function signInThroughBrowser(context: CommandContext, options: BrowserSignInOptions) {
  const client = clientFor(context, undefined)
  const signedIn = await authorizeDevice(client, 'himring_cli', request => {
    if (options.openBrowser && context.io.stdinIsTerminal) openInBrowser(request.verification_uri_complete)
    context.io.writeStderr(
      `Open ${request.verification_uri_complete} and check that the page shows ${request.user_code} before you approve. If the page asks for a code, enter ${request.user_code}.\n`,
    )
  })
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
