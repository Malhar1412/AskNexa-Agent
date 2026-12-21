# REST contract proposal

Base path /api/v1. Paths below use B for /bots/{bot_id} and C for B/conversations/{conversation_id}. Use UUIDs for private resources. Company comes from the active membership. Never accept a tenant override in the body. All operations after identity require a verified owner session except explicitly public widget routes and health checks.

## Identity and workspace

| Method and path | Input → result |
|---|---|
| GET /health/live and GET /health/ready | Process and database readiness. No secrets or dependency details. |
| POST /auth/register | full_name, company_name, email, password → pending verification. Create draft workspace atomically. |
| POST /auth/verify and POST /auth/resend | Single-use token → verified, or email → generic accepted response. |
| POST /auth/login | email, password, remember → session cookie, CSRF token and next route. |
| GET /auth/me and POST /auth/logout | Current user, membership, verification, CSRF token and setup state, or revoke session. Allow signed-in unverified users here. |
| POST /auth/forgot-password and POST /auth/reset-password | Email → generic accepted response. Token and new password → revoke sessions and require login. |
| GET /company and PATCH /company | Read or edit name, category, website and support email. |
| GET /bots and GET B | List accessible bots or read bot configuration, status and progress. Draft created at registration. |
| PATCH B | Partial name, greeting, tone, accent or position. Disallow publication flags here. |
| GET B/setup and PATCH B/setup | Return derived checklist or save last visited step. Never accept self-certified completion. |
| GET B/integration and PUT B/integration | Return canonical snippet, origin and last seen, or validate and replace origin. Revoke previous grants on change. |
| POST B/activate and POST B/pause | Recheck gates or disable immediately. Repeated calls return current state. |

## Knowledge and operator chat

| Method and path | Behavior |
|---|---|
| POST B/sources | Multipart file, 25 MB pilot cap. Return 202 with source ID and status URL. |
| GET B/sources and GET B/sources/{id} | Page by state or poll one source for readiness, failure reason and preview metadata. |
| GET B/sources/{id}/chunks | Paginated extracted text and locators for owner review. No vectors. |
| POST B/sources/{id}/retry | Queue a failed version once, return 202. |
| PUT B/sources/{id}/approval | approved boolean and reviewed version ID. Reject stale reviews. Invalidate prior test when changed. |
| DELETE B/sources/{id} | Revoke retrieval immediately and schedule cleanup, return 202. |
| POST B/playground | Create private test conversation, return 201 with conversation ID. |
| POST C/messages | Playground only. Submit question, return cited answer, fallback or provider error. |
| GET B/conversations and GET C/messages | Filter by channel, outcome and UTC time range. Page summaries or transcript with citation references and feedback. |
| GET C/citations/{id} | Verify conversation and source access. Return label, locator and bounded excerpt. |
| DELETE C | Revoke grants and remove transcript, citations and feedback. Return 204 after completion. |
| GET B/analytics | range_days of 7, 30 or 90 → effective dates, counts, daily outcomes, latency, source status, usage and comparison period when available. |

## Public widget

No admin credentials here. Only public display settings and approved excerpts may leave the service. Do not expose company IDs, private documents, system prompts or internal scores.

| Method and path | Behavior |
|---|---|
| POST /widget/{public_key}/bootstrap | Check registered request origin, enabled state and rate limits. Return short-lived one-use grant. Record last seen. |
| POST /widget/sessions | Exchange grant for public appearance, greeting and expiring conversation bearer token. |
| POST /widget/messages | Bearer token selects the conversation. Submit question through the shared answer service. |
| GET /widget/citations/{id} | Only a citation from that token's conversation and a still-approved active version. |
| PUT /widget/messages/{id}/feedback | helpful boolean replaces this visitor's prior rating. |
| DELETE /widget/session | Close this conversation and revoke token. Start fresh via bootstrap. |

## Shared conventions

Use JSON except uploads. A message request includes question and client-generated request_id. Return message_id, outcome, answer, citations containing id, source label and locator, and optional contact email. Example outcomes are cited and contact_offered. Never return model-generated URLs. Repeated request IDs replay the saved response without double charging. Return 409 for conflicting reuse or pending work. Allow bounded retry after transient failure with the same ID.

Use opaque cursor pagination with limit default 20 and maximum 100. Return items and next_cursor. Use ISO 8601 UTC. Protect concurrent edits with revision checks. Return structured errors with code, safe message, field_errors and request_id. Use 401 for missing identity, 403 for forbidden operations, 404 for inaccessible resources, 409 for stale state, 413 for oversized uploads, 415 for unsupported media, 422 for invalid fields, 429 with Retry-After for limits and 503 for temporary dependencies. A lack of relevant evidence is a successful fallback response.

Pytest contract coverage should include malformed inputs, reset token replay, duplicate uploads and turns, revoked visitor access, wrong-company IDs, stale approval, purge during generation, retention expiry and provider outages. Generate OpenAPI from FastAPI during implementation and compare with this plan.
