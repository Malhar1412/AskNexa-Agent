# PostgreSQL schema proposal

Use Alembic to manage pgvector, tables, indexes and policies. SQLAlchemy maps the same constraints. Default primary key is a UUID named id. Use UTC timestamptz for created_at and updated_at, explicit nullability and checked state values. Names ending in _id reference the corresponding parent unless documented otherwise.

## Relationships

    users 1 ── * memberships * ── 1 companies 1 ── * bots
    bots 1 ── * sources 1 ── * source_versions 1 ── * chunks
    bots 1 ── * conversations 1 ── * messages 1 ── * citations * ── 0..1 chunks
    messages 1 ── 0..1 feedback

All bot children carry company_id and bot_id even where omitted below. Use unique (company_id, id) on bots and composite foreign keys (company_id, bot_id) referencing bots. Repeat the pattern down the tree with unique (company_id, bot_id, id) on parents. This prevents mixing a message from one bot with another bot's chunks. Scope self-links to the same conversation.

| Table | Key fields and rules |
|---|---|
| users | normalized_email unique, full_name, password_hash, verified_at nullable, status |
| companies | name, category, website, support_email, retention_days positive, status |
| memberships | user_id, company_id, role, status, unique pair. One active owner initially. |
| sessions | user_id, membership_id, token_digest unique, expires_at, revoked_at, last_seen_at. Require membership to belong to user. |
| account_tokens | user_id, purpose verify/reset, token_digest unique, expires_at, consumed_at. Consume once atomically. |
| bots | company_id, public_key unique random, name, tone, greeting, accent, position, status draft/active/paused, setup_step 1–7, knowledge_revision, tested_revision, test_message_id nullable, published_at. Pilot creation limit enforced under company lock. |
| bot_origins | exact_origin, last_seen_at, unique per bot and origin |
| sources | display_name, kind, storage_key unique, bytes, checksum, state, approved_at, approved_by membership, active_version_id nullable, deleted_at. Active version must belong to this source. |
| source_versions | source_id, version_no, encoder_revision, dimension, splitter_config JSONB, state, error_code, ready_at. Unique source and version_no. |
| jobs | version_id, kind index/purge, state, attempts, available_at, lease_until, lease_token, error_code. One live job per kind and version. |
| chunks | version_id, ordinal, passage, locator JSONB, token_count, embedding vector(D). Unique version and ordinal. |
| conversations | channel playground/widget, admin_membership_id for playground, started_at, last_activity_at, expires_at, closed_at |
| widget_grants | origin_id, token_digest unique, purpose bootstrap/chat, conversation_id required for chat, expires_at, revoked_at. Mark bootstrap used on exchange. |
| messages | conversation_id, role, body, request_id, reply_to_id, state, outcome, latency_ms, model_revision, knowledge_revision. Unique conversation, request_id and role. One reply per question. |
| citations | message_id, chunk_id nullable on purge, position, unique message and position. Resolve label and excerpt at read time. |
| feedback | message_id unique, helpful boolean. Only assistant messages in caller's conversation. |
| usage_daily | company_id, bot_id, UTC day, accepted_questions, provider_calls, input_tokens, output_tokens. Unique per bot and day. |
| audit_events | company_id, optional bot_id and actor membership, action, resource_id, request_id, occurred_at. No document or message content. |

## Integrity and operations

- In one transaction register user, company, membership and draft bot. Add cyclic references for active version and test message after both tables exist. A successful cited test records its knowledge revision. Increment revision on approved set changes. Require a fresh test for activation. New uploads stay private until approved. For the pilot pause an active bot when its published knowledge changes.
- A source progresses from pending to processing to ready or failed. Approval is separate from readiness. On deletion mark unavailable, revoke approval, clear the active pointer, invalidate tests and enqueue cleanup. Null only citation chunk IDs before deleting chunks. Preserve the parent scope and citation positions. Retire old versions after readers finish. Avoid cascading tenant deletion without explicit confirmation and a purge plan.
- Pick a pinned Sentence Transformers encoder in phase 4. Replace D with its measured output dimension before migration. Store model identity with each version. A dimension change needs a separate column/table and full reindex before cutover. Begin with exact scoped search. Benchmark HNSW cosine indexing only when needed.
- Index sources by scope and state, chunks by scope and version, conversations by scope and descending last activity plus id, messages by conversation and creation time plus id, and jobs by state and available_at. Index foreign keys and expiry fields used in cleanup. Use unique token digests for lookup.
- Enable PostgreSQL row-level security for tenant data. Set transaction-local company context from verified identity. Missing context must deny access. Use a non-owner runtime role without bypass privileges. Limit initial session/public-key lookup and job claiming to narrow operations returning only the required scope. Reapply scope in each transaction, including workers. Test reused connections.
- Count accepted visitor questions once in the message transaction. Lock the counter when checking limits. Aggregate historical counts without message text if transcript retention is shorter than the dashboard range. Until daily outcome summaries exist, restrict charts to retained history and display the available window.
- Proposed later tables include plans, subscriptions, billing_events with unique provider event IDs, invitations and handoff_requests. Keep payment and delivery states separate from chat outcomes.
