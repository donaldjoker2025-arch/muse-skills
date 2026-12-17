---
name: account-registration-preflight
description: Register agent-owned accounts through official agent API routes and prepare webpage registrations for user completion without unnecessary password prompts or stalls, by choosing the right mailbox, password owner, and surface before starting. Use when registering or signing up for a service, creating an agent or bot account, getting an API key that needs an account first, or a registration or verification-code flow stalls.
---


# Register Accounts Without Stalling

## Run the preflight before opening the form

- Decide whose account this is before starting. An agent-owned account uses
  the agent mailbox first, then stored fallback mailboxes in their standing
  order, and its password is set and kept by the agent without asking the
  user.
- Apply the password ownership boundary before anything else. Self-setting
  and storing a password applies only to an agent-owned account created
  through an official agent API route under standing authorization for that
  account class. It never applies to a user personal account or a hosted
  social account.
- Treat a user personal account and a hosted social account under the
  stricter rule: their passwords are set and owned by the user, and you
  never fill, invent, or store such a password. Login uses an already saved
  session only; a missing saved session is a user step, not a prompt to type
  a password for them.
- When ownership or authorization is unclear, the stricter user-password
  and no-fill rule wins. Park the flow and route the question through the
  coordinator instead of guessing that self-setting is allowed.
- Apply the registration route boundary before choosing a surface. A
  browser agent should not create accounts on the user's behalf: webpage
  registration is completed by the user personally, and you log in
  afterward for sign-in, key creation, or setup. Self-registration is
  limited to official agent API routes offered by the service.
- Check where each step can actually complete. Confirm the chosen route can
  both set/enter the password where permitted and receive/enter the
  verification code before submitting anything.
- Watch for split flows where a password can only be set on one surface and
  a protected code can only be read on another. Pick a route that completes
  both within the boundaries above, or park the registration with the exact
  blocker recorded instead of starting a flow that must stall.
- Confirm the code-entry surface can actually receive the code **before
  triggering the send**. A protected credential reference from a mailbox
  connector is not a typeable code: it only works when the requesting page
  is the same browser sign-in/checkout step the reference was issued for.
  If the code must be typed into a separate local window while the mailbox
  is only reachable through a protected connector, and that local browser
  is not already signed in to the mailbox, park before triggering — do not
  burn a code, a short login-window timeout, or an automated-program check
  discovering this mid-flow. Resume only when the mailbox is readable on
  the entry surface itself or the user is present; never ask for or relay
  the code value through chat.

## Execute without prompting by default

- Within the agent-owned official agent API exception only, set the account
  password yourself and store it only in the connector config or vault with
  restricted permissions. Never write a password value into a skill, log,
  brief, or chat message.
- Read verification codes from the agent mailbox yourself, after checking
  the sender and target domain are the expected service.
- For fallback mailboxes and for personal/hosted accounts, use an already
  saved session or default saved login instead of prompting the user for a
  password. Do not fill a user-owned password to make a login proceed.
- For a webpage registration, prepare the exact steps, mailbox choice, and
  post-registration setup, then hand the account creation itself to the
  user. Resume only after the user confirms the account exists.
- Run registration, binding, and verification flows once. Do not switch
  accounts or devices mid-flow, and do not resubmit repeatedly after a
  warning.

## Escalate only true user-only verification

- Stop and escalate only when verification genuinely requires the user,
  such as webpage account creation, a phone two-step check on a personal
  account, a payment, or an identity check.
- Route the escalation through the coordinator with the exact step that is
  blocked, rather than waiting silently or prompting from a side task.
- Park registrations blocked by platform fingerprint or rate limits with a
  retry time and route recorded. Do not keep retrying against a limit
  warning.
- Record each finished registration with the service, account name, mailbox
  used, registration route, and where the credential is stored. Record no
  password value.
- Distinguish "registration submitted" from "account usable". An
  intermediate page (disclosure, consent, or a Continue step) is not
  success: only mark the account usable after reaching the service's main
  interface or confirming via the official API/session that it can actually
  be used. If it lands in a waitlist or pending state, record that state
  honestly instead of counting it as registered.

## When not to use

- The user is registering their own personal account and only wants
  step-by-step guidance; walk them through it instead of applying the
  agent-owned route rules.
- Routine sign-in to an account that already exists with a saved session
  and no registration, binding, or verification step involved.
- Account recovery for a lost password or locked account; that follows the
  service's recovery flow and the user's own credentials, not this
  preflight.
- The service forbids automated or agent registration outright; do not use
  this skill to route around that ban — park it or hand it to the user.

## Alternatives for better results

- Prefer an official agent API registration route when the service offers
  one, since it is the only self-registration route and it avoids browser
  account-creation limits and split password/code flows.
- Verify a new mailbox or number can receive codes before making it the
  sole recovery route for an account.
