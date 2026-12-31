# Sprint 1 · Implementation tickets

31 December 2026 – 13 January 2027 · R numbers are planning references. Use the assigned Jira key for branches and commits. Proposed details in these tickets refine the existing starter.

## R01 Define routing interface and fixture selector

- Owner: Terseer Solomon TERZUNGWE-TEMBE
- Sprint 01
- Depends on: None
- Due: 2027-01-04
- Reviewer: Waris
- Files: app/routing/ and tests/unit/test_routing.py

**Implementation**
Keep select(eligible_ids) working for the starter. Add a frozen Candidate in app/routing/types.py with deployment_id (unique non-empty string), is_local (bool), capabilities (frozenset of strings), estimated_cost_usd_micros and estimated_latency_ms (non-negative integers). Reject negative estimates. Publish synthetic examples for R07 and R09.
Add a pure selector taking eligible candidates and returning an ID or None. Use alphabetical ID order for the fixture policy. Provide a handler factory accepting an async executor (deployment_id, request, request_id) -> Completion. Return a Handler matching app/contracts.py. Raise the existing NoEligibleDeployment on None. Leave app/main.py wiring to R08. No training or provider calls.

**Acceptance criteria**
Reverse the same two candidates and get the same ID. Empty set raises the refusal in the handler with zero executor calls. One eligible candidate triggers exactly one call with the unchanged request and ID. Existing starter tests pass.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R02 Create FastAPI skeleton and CI

- Owner: Adriel Madukwe OGBUREKE
- Sprint 01
- Depends on: None
- Due: 2027-01-04
- Reviewer: Wahida
- Files: app/api/gateway.py, .github/workflows/tests.yml and README.md

**Implementation**
Review the existing FastAPI app and CI from a fresh clone. Keep GET /health public and POST /v1/chat/completions protected by ROUTER_API_KEY. Preserve the existing Handler interface. Add tests for a wrong key, a missing server key and malformed JSON. Keep error bodies free of submitted text. Document any OS-specific setup fixes. Do not implement routing or change adapters.

**Acceptance criteria**
GET /health returns 200 and {"status":"ok"}. Valid authenticated POST returns 200 and X-Request-ID. Valid body with wrong key or unset server key returns 401 unauthorized. Malformed JSON with valid key returns 422 invalid_request. Attach the CI run and a redacted smoke result.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R03 Create database and ledger migrations

- Owner: Maryam Bawa DAHIRU
- Sprint 01
- Depends on: None
- Due: 2027-01-05
- Reviewer: Adriel
- Files: app/storage/, migrations/, local database setup and tests/integration/

**Implementation**
Provide a local PostgreSQL service and versioned migrations. Document startup, migration, seed, rollback and shutdown. Use DATABASE_URL from the environment. Make database tests explicitly opt-in. Keep the default API and tests database-free.
Create budgets(account_id PK, remaining_usd_micros), requests(request_id PK, account_id FK, status, elapsed_ms, cost_usd_micros nullable), attempts(request_id FK, ordinal, status, composite PK), reservations(request_id, ordinal, amount_usd_micros, state, composite PK and FK to attempts). Use integer micros, nonnegative checks and positive ordinals. No raw payloads. Seed demo account with 10000 micros idempotently.

**Acceptance criteria**
On a disposable database upgrade from empty, seed twice and verify a single demo balance of 10000. Reject duplicate attempts, orphan reservations and negative balances. Roll back then reapply. Attach commands and redacted output. Defer transactional charging to R15.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R04 Define acceptance scenarios

- Owner: Wahida Abdulrasheed BELLO
- Sprint 01
- Depends on: None
- Due: 2027-01-05
- Reviewer: Adriel
- Files: docs/acceptance-matrix.md and tests/acceptance/fixtures/

**Implementation**
Create synthetic JSON requests and a matrix with case ID, requirement, precondition, input file, expected HTTP status, error code, executor call count and evidence location. Use model auto and one user message for the valid request. Use injected fakes for refusal and timeout. Keep secrets out of fixtures. R10 owns automation.

**Acceptance criteria**
Cover success (200, one call), missing and bad keys (401 unauthorized, zero), empty messages and stream=true (422 invalid_request, zero), empty eligible set (409 no_eligible_deployment, zero) and timeout (504 upstream_timeout, one). Include X-Request-ID and a redaction check for each case. Label later requirements as planned.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R05 Build fake adapter and profile Ollama

- Owner: Abdulwaris Omotayo SODIQ
- Sprint 01
- Depends on: None
- Due: 2027-01-05
- Reviewer: Solomon
- Files: app/adapters/fake.py, tests/unit/test_fake.py and docs/local-profile.md

**Implementation**
Preserve async complete(request: ChatRequest) -> Completion. Add an injectable timeout double raising TimeoutError. Keep the success deployment fake-local. Do not trigger failures using prompt content. No network or GPU in default tests.
Separately run Ollama on one team laptop using an approved local model. Record OS, GPU/VRAM, engine version, exact model tag/digest, quantisation, context limit, command, one cold and three warm timings in ms and observed memory. Keep weights outside Git. No hosted calls.

**Acceptance criteria**
Two identical fake calls return the same completion without echoing the prompt. Timeout double raises once without retry. Attach tests and a reproducible local profile. If hardware is unavailable mark profiling blocked. Real adapter integration is R11.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R06 Build dashboard shell and event fixture

- Owner: Kabiru Mabudi AHMED
- Sprint 01
- Depends on: None
- Due: 2027-01-05
- Reviewer: Maryam
- Files: dashboard/index.html and dashboard/events.json

**Implementation**
Extend the existing static preview without backend credentials. Read Event objects from events.json. Show total, counts by status, p95 elapsed_ms, known spend and unknown cost count. Compute nearest-rank p95 using sorted values at index ceil(0.95*n)-1. Divide micros by 1000000 for USD. Distinguish null from zero. Label synthetic data and implement loading, empty, invalid and unavailable states.

**Acceptance criteria**
The supplied fixture shows 3 total, 1 per status, 250 ms p95, $0 known and 1 unknown. Empty list shows no requests and unavailable p95. Bad JSON, invalid fields and HTTP failure display a readable error. Attach screenshots and run the Event contract test. No live API required.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R07 Implement baseline policies

- Owner: Terseer Solomon TERZUNGWE-TEMBE
- Sprint 01
- Depends on: R01
- Due: 2027-01-12
- Reviewer: Waris
- Files: app/routing/policies.py and tests/unit/test_policies.py

**Implementation**
Use R01 Candidate objects already filtered for eligibility. Return deployment ID or None. Fixed policy returns only the configured ID if present. Cheapest minimises (cost micros, latency ms, ID). Task policy filters for the supplied capability then applies cheapest. Use cheapest for unknown task and refuse if a known required capability has no match. No provider calls or model training.

**Acceptance criteria**
Use A at 100 micros/80 ms with chat and B at 200 micros/50 ms with chat and code. Fixed B selects B, cheapest selects A, code selects B. Remove B and fixed B and code both refuse. Test empty set, equal cost, equal latency and reversed order. Attach comparison output.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R08 Integrate first HTTP request path

- Owner: Adriel Madukwe OGBUREKE
- Sprint 01
- Depends on: R01, R02, R05
- Due: 2027-01-11
- Reviewer: Solomon
- Files: app/main.py, app/api/ and tests/acceptance/test_wiring.py

**Implementation**
Wire R01 handler to the R05 fake via an executor wrapper. Keep create_app(handler) injectable. Propagate the gateway-generated request ID to the executor. Preserve existing error shapes and stable offline default. Use a spy for dispatch counts. Never accept an endpoint URL from the caller. Leave real inference to Waris.

**Acceptance criteria**
Valid authenticated POST yields fake-local, one call and id equal to chatcmpl- plus X-Request-ID. Repeat and verify a new ID. Wrong key, invalid messages and an extra url field cause zero dispatches. Empty pool gives 409, timeout gives 504 with no retry. Verify existing tests with the new wiring.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R09 Enforce access and spending limits

- Owner: Maryam Bawa DAHIRU
- Sprint 01
- Depends on: R01, R03
- Due: 2027-01-12
- Reviewer: Solomon
- Files: app/accounting/policy.py, app/storage/ and tests/unit/test_policy.py

**Implementation**
Read remaining balance from the R03 account. Implement a pure eligibility check using R01 Candidate, server-side allowed IDs, local_only and remaining_usd_micros. Reject missing accounts, unlisted IDs, hosted deployments under local-only and cost above balance. Return eligible candidates without changing their order. Use synthetic balances in unit tests. No ranking, reservation or deduction in this ticket.

**Acceptance criteria**
For a 100-micro balance accept an authorised local candidate priced at 100 and reject 101. Reject a hosted candidate priced at 1 under local-only. Deny an unknown account and an empty allowlist. Demonstrate unchanged balance and zero attempts after refusal in an opt-in DB test.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py

## R10 Automate first request walkthrough

- Owner: Wahida Abdulrasheed BELLO
- Sprint 01
- Depends on: R04, R08
- Due: 2027-01-13
- Reviewer: Adriel
- Files: tests/acceptance/ and docs/sprint-1-results.md

**Implementation**
Automate the R04 matrix against the R08 app using the existing HTTPX ASGI test pattern. Extend existing tests instead of duplicating them. Inject failures locally. Assert status, error code, request ID and dispatch counts. Use a unique synthetic marker to detect prompt or key leakage in errors and captured logs. Keep this suite offline.

**Acceptance criteria**
Run from a clean checkout using the locked dependencies. Link each matrix row to its test name and result. Record tested commit, OS, command and CI URL. Demonstrate success, wrong key, empty messages, refusal and timeout. List blocked scenarios separately. No live call or database required.

**Definition of done**
Run uv run --locked pytest -q from the repository root. Attach the PR, test result and requested evidence. Obtain review and merge before closing. Coordinate shared contract changes with consumers.

- Shared guide: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/docs/implementation.md
- Starter contracts: https://github.com/SodiqAbdulwaris/Group-3-FYP/blob/main/app/contracts.py
