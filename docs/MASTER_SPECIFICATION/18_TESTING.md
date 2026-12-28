# BI-BUGS EMPIRE OS-X 2.0
# TESTING ARCHITECTURE SPECIFICATION

**Specification ID:** 18_TESTING
**Specification status:** REVIEWED — OWNER ACCEPTANCE PENDING
**Implementation status:** NOT STARTED
**Testing status:** NOT RUN
**Production status:** NOT VERIFIED
**Scope:** Testing strategy, quality gates, evidence, and release verification.

> This document defines target controls. It is not evidence that a test suite, CI pipeline, or production check already exists.

---

# 1. TESTING VISION

Testing is a required engineering control, not a final optional activity. Every implemented capability must have repeatable evidence that it behaves as intended and fails safely.

Verification controls:

- Require measurable pass/fail criteria before a capability can be called verified.
- Trace each quality claim to tests and retained evidence.
- Treat unexecuted tests as unknown, never as passing.

---

# 2. TESTING MISSION

The testing system shall detect defects early, verify interfaces and data integrity, protect security boundaries, and provide a traceable release decision.

Verification controls:

- Verify correctness, safety, and failure handling at each delivery stage.
- Link test outcomes to requirements and risk owners.
- Escalate failures that can cause data loss, security exposure, or service interruption.

---

# 3. QUALITY OBJECTIVES

Quality objectives include correctness, reliability, security, performance, accessibility, maintainability, recoverability, and predictable user experience.

Verification controls:

- Define measurable targets for reliability, security, accessibility, performance, and recovery.
- State measurement method, environment, and acceptable threshold for each target.
- Reassess targets when user impact or architecture changes.

---

# 4. TESTING PRINCIPLES

Tests must be deterministic where practical, isolated, repeatable, readable, risk-based, and maintained with the code they protect.

Verification controls:

- Ensure each test has one clear purpose and assertions that detect meaningful regressions.
- Keep tests independent of execution order, wall-clock timing, personal device state, and uncontrolled external services.
- Prefer the simplest test level that proves the behavior while retaining higher-level coverage for critical user outcomes.

---

# 5. QUALITY STRATEGY

Testing depth shall follow business impact, data sensitivity, complexity, dependency count, and likelihood of failure.

Verification controls:

- Select test depth from impact, likelihood, complexity, and dependency risk.
- Cover high-risk paths even when overall coverage is high.
- Document untested areas and the reason coverage is deferred.

---

# 6. TEST GOVERNANCE

Each test suite shall have an owner, purpose, execution method, pass criteria, and a documented response to failure.

Verification controls:

- Assign a responsible owner and reviewer to each required test gate.
- Keep exceptions scoped, approved, time-limited, and auditable.
- Block completion when required evidence or approval is missing.

---

# 7. TEST PYRAMID

Prefer many fast unit tests, a focused set of integration tests, and fewer broad end-to-end tests that cover critical journeys.

Verification controls:

- Keep fast unit checks broad, integration checks focused, and end-to-end checks limited to critical journeys.
- Avoid duplicating the same assertion at every test level without added value.
- Track slow and flaky suites and assign remediation.

---

# 8. TEST LEVELS

Use unit, component, integration, contract, system, end-to-end, acceptance, and production verification tests where appropriate.

Verification controls:

- Choose unit, component, integration, contract, system, or acceptance level based on the behavior under test.
- Verify external boundaries at the narrowest level that can prove the contract.
- Retain end-to-end coverage for critical user outcomes.

---

# 9. TEST LIFECYCLE

Tests follow WRITE, REVIEW, VERIFY, COMMIT, PUSH, and PROGRESS UPDATE; failed gates block milestone completion.

Verification controls:

- Define setup, execution, assertions, cleanup, and evidence before running a test.
- Preserve failure output and environment details for reproduction.
- Confirm cleanup executes after both success and failure.

---

# 10. REQUIREMENTS TRACEABILITY

Every important requirement shall map to one or more tests or a documented reason why automated testing is unsuitable.

Verification controls:

- Assign stable requirement and test-case identifiers and maintain a bidirectional mapping.
- Identify requirements with no test, tests with no current requirement, and requirements covered only by manual review.
- Update trace links when a requirement changes, is deferred, or is retired; preserve the reason and approving decision.

---

# 11. TEST CASE DESIGN

Test cases shall state preconditions, inputs, steps, expected outcomes, cleanup, and evidence to retain.

Verification controls:

- Specify preconditions, fixture, steps, expected outcome, and cleanup.
- Make each case independently repeatable and traceable to a requirement or risk.
- Avoid ambiguous expected results such as 'works correctly'.

---

# 12. POSITIVE AND NEGATIVE TESTS

Verify valid paths as well as invalid inputs, denied permissions, missing dependencies, timeouts, and malformed data.

Verification controls:

- Verify accepted inputs and expected success responses.
- Verify invalid, unauthorized, malformed, and unsupported inputs fail safely.
- Confirm failures do not leak secrets or partially apply unintended changes.

---

# 13. BOUNDARY VALUE TESTING

Test minimum, maximum, empty, null, zero, just-inside, and just-outside values for constrained fields.

Verification controls:

- Test minimum, maximum, empty, null, zero, and just-inside/just-outside values where applicable.
- Verify numeric precision, overflow, length limits, and inclusive/exclusive boundaries.
- Record the boundary rule that makes each expected result correct.

---

# 14. EQUIVALENCE PARTITIONS

Group equivalent input classes to keep suites efficient while retaining representative valid and invalid cases.

Verification controls:

- Define partitions from the actual validation and business rules, not merely from convenient sample values.
- Select at least one representative from each valid and invalid partition, including distinct error classes.
- Revisit partitions when validation rules, accepted formats, or downstream behavior changes.

---

# 15. UNIT TESTING

Unit tests isolate one function or class, mock external boundaries where needed, and verify return values and side effects.

Verification controls:

- Exercise function/class behavior with deterministic inputs and isolated external dependencies.
- Assert return values, exceptions, state changes, and side effects.
- Include regression tests for fixed defects.

---

# 16. COMPONENT TESTING

Component tests verify a module's behavior and public interface with controlled dependencies.

Verification controls:

- Verify each component's public interface and invariants with controlled dependencies.
- Test configuration errors and dependency failures at component boundaries.
- Ensure component tests fail when observable behavior is broken.

---

# 17. INTEGRATION TESTING

Integration tests verify real interactions between modules, databases, queues, file systems, and external adapters in a controlled environment.

Verification controls:

- Verify real interactions among modules, persistence, queues, and adapters in a controlled environment.
- Exercise timeouts, partial failures, retries, and transaction boundaries.
- Keep integration data isolated from production data.

---

# 18. CONTRACT TESTING

Provider and consumer contracts shall verify endpoint shape, required fields, status codes, schemas, and compatibility.

Verification controls:

- Validate request/response schemas, required fields, error codes, and compatibility.
- Test consumer expectations against provider contracts.
- Version contract changes and detect breaking changes before release.

---

# 19. API TESTING

API tests cover authentication, authorization, validation, pagination, error responses, rate limits, idempotency, and version behavior.

Verification controls:

- Validate request/response schemas, status codes, authentication, authorization, and error contracts.
- Test malformed inputs, pagination boundaries, duplicate requests, rate limits, and version compatibility.
- Keep contract tests tied to documented consumer/provider expectations.

---

# 20. DATABASE TESTING

Database tests verify schema constraints, indexes where material, transactions, relationships, migrations, and rollback behavior.

Verification controls:

- Exercise constraints, transaction rollback, concurrent updates, and referential integrity.
- Test migrations from supported prior schemas and validate data before and after upgrade.
- Use isolated databases and prove cleanup cannot target production data.

---

# 21. DATA INTEGRITY TESTING

Data changes must preserve invariants, references, uniqueness, ownership, and audit requirements.

Verification controls:

- Verify that records preserve defined invariants and required fields.
- Check uniqueness, referential integrity, ownership boundaries, and valid state transitions.
- Confirm that updates and deletes preserve required audit history and do not create orphaned or inconsistent records.
- Test invalid, partial, and concurrent writes where relevant; confirm failures leave data in a valid state.
---

# 22. MIGRATION TESTING

Migrations shall be tested against representative prior versions, empty installations, populated data, and safe rollback or recovery procedures.

Verification controls:

- Test upgrade, interruption, retry, idempotency, and rollback limits from known prior states.
- Compare record counts and critical invariants before and after migration.
- Record schema version, input fixture, result, and recovery procedure.

---

# 23. AI CORE TESTING

AI components shall be tested for task routing, structured output, refusal boundaries, failure handling, latency, and reproducibility limits.

Verification controls:

- Test deterministic orchestration, permission enforcement, retrieval boundaries, and tool-call schemas independently of model quality.
- Include adversarial and ambiguous inputs and verify safe abstention or clarification where confidence is insufficient.
- Re-run the relevant safety and quality suite after model, prompt, retrieval, tool, or policy changes.

---

# 24. AI EVALUATION DATASETS

Evaluation datasets must be versioned, permissioned, representative, and reviewed for leakage, bias, and sensitive information.

Verification controls:

- Record dataset provenance, licensing/permission, collection date, version, intended population, and exclusions.
- Separate development/tuning examples from held-out evaluation examples and document leakage controls.
- Review representativeness, sensitive-data minimization, retention, and retirement criteria before each evaluation cycle.

---

# 25. AI QUALITY METRICS

Use task-specific accuracy, groundedness, calibration, latency, cost, and harmful-error metrics; no single score proves general intelligence.

Verification controls:

- Define metric formulas, thresholds, denominators, confidence intervals where appropriate, and severity-weighted failure categories before scoring.
- Report task success, factuality/groundedness, refusal quality, harmful error rate, latency, and cost only where each is relevant and measurable.
- Disaggregate results by task and important input groups; do not hide severe failures inside an aggregate average.

---

# 26. PROMPT AND INJECTION TESTING

Test hostile instructions embedded in user input, retrieved content, documents, tool results, and cross-agent messages.

Verification controls:

- Treat retrieved documents, user files, and tool output as untrusted data.
- Test instruction override attempts, data exfiltration, tool misuse, and permission bypass.
- Verify safety controls remain effective when malicious text is embedded in otherwise useful content.

---

# 27. KNOWLEDGE GRAPH TESTING

Verify node and edge validity, relationship constraints, provenance, deduplication, query correctness, and safe graph updates.

Verification controls:

- Check provenance, timestamps, deduplication, conflicting facts, and stale-data handling.
- Verify uncertain or unverified information is not promoted as confirmed knowledge.
- Trace each retained claim to its source and review decision.

---

# 28. PLUGIN TESTING

Plugins must pass manifest validation, permission checks, schema checks, isolation tests, timeout tests, and compatibility tests.

Verification controls:

- Test capability declarations, input schemas, authorization, timeout, and failure isolation.
- Verify untrusted plugins cannot access undeclared resources or secrets.
- Test version incompatibility and clean disable/uninstall behavior.

---

# 29. MICROSERVICES TESTING

Test service boundaries, independent deployment, discovery, version compatibility, failure isolation, and dependency outages.

Verification controls:

- Test service contracts, timeout budgets, retries, idempotency, and partial failure.
- Verify tracing/correlation IDs across service boundaries without leaking sensitive payloads.
- Check that one unavailable service does not create uncontrolled cascading failure.

---

# 30. EVENT AND QUEUE TESTING

Verify delivery semantics, duplicate events, ordering assumptions, retries, dead-letter handling, poison messages, and idempotent consumers.

Verification controls:

- Test duplicate delivery, ordering assumptions, retry caps, dead-letter handling, and replay.
- Verify consumers are idempotent for the delivery guarantees actually provided.
- Record message IDs and safe failure evidence for reproducibility.

---

# 31. SECURITY TESTING

Security tests cover threat scenarios, trust boundaries, least privilege, input validation, data exposure, and secure defaults.

Verification controls:

- Verify both allowed and denied cases; include bypass attempts and least-privilege assertions.
- Use synthetic identities and never place real credentials or sensitive data in fixtures.
- Capture safe evidence and convert confirmed vulnerabilities into regression tests.

---

# 32. AUTHENTICATION TESTING

Test valid and invalid credentials, session expiry, revocation, recovery flows, and resistance to enumeration where applicable.

Verification controls:

- Cover valid, invalid, expired, revoked, and repeated authentication attempts.
- Check session lifecycle, rate limits, recovery paths, and safe user-facing errors.
- Confirm secrets and tokens never appear in logs, URLs, or test reports.

---

# 33. AUTHORIZATION TESTING

Verify role and resource permissions on every protected path, including direct object references and alternate API routes.

Verification controls:

- Test every relevant role against allowed and forbidden resources and actions.
- Verify authorization server-side at the resource boundary, not only in the interface.
- Include cross-user and privilege-escalation negative cases.

---

# 34. PERMISSION TESTING

Protected actions must be denied by default and proceed only after valid explicit authorization under the governing policy.

Verification controls:

- Test that protected actions are denied without the required authority or explicit approval.
- Verify approval scope, expiry, cancellation, and audit trail where applicable.
- Confirm a denial leaves protected state unchanged.

---

# 35. SECRET HANDLING TESTING

Secrets must not appear in logs, test fixtures, reports, repository history, crash output, or client bundles.

Verification controls:

- Use disposable test credentials supplied through the environment or a secret manager.
- Assert secrets are absent from logs, artifacts, screenshots, and committed fixtures.
- Exercise missing, invalid, rotated, and revoked credentials safely.

---

# 36. DEPENDENCY SECURITY TESTING

Review dependency versions, known vulnerabilities, integrity, license constraints, and unnecessary packages before release.

Verification controls:

- Scan dependency versions against an approved vulnerability database or scanner.
- Verify package integrity, lockfile consistency, and declared license constraints.
- Record findings, severity, affected dependency, and remediation or approved exception.
- Re-run relevant checks after dependency updates and before release.
---

# 37. INPUT VALIDATION TESTING

Test malformed encodings, oversized input, injection strings, path traversal, unexpected types, and Unicode edge cases.

Verification controls:

- Test malformed encodings, oversized payloads, unexpected types, and injection-like input.
- Validate at every trust boundary rather than relying on UI-only checks.
- Confirm rejection is bounded, understandable, and free of sensitive details.

---

# 38. PRIVACY TESTING

Verify data minimization, access boundaries, retention rules, deletion behavior, and redaction of sensitive information.

Verification controls:

- Use synthetic or approved masked data and minimize collected test evidence.
- Verify consent, access, redaction, retention, and deletion behaviors where implemented.
- Check logs and reports for personal data leakage.

---

# 39. PERFORMANCE TESTING

Define measurable response-time and throughput objectives for critical user journeys and APIs.

Verification controls:

- Define workload, measurement window, warm-up, environment, and target before running the test.
- Measure latency percentiles, throughput, resource saturation, and error rate together.
- Set explicit abort thresholds to protect shared or production systems.

---

# 40. LOAD TESTING

Test expected peak traffic with realistic request mixes, datasets, and dependency behavior.

Verification controls:

- Model expected concurrency, traffic mix, and ramp-up rather than using arbitrary request volume.
- Monitor dependencies and distinguish client, application, and infrastructure bottlenecks.
- Run against approved non-production targets unless explicitly authorized otherwise.

---

# 41. STRESS TESTING

Increase load beyond expected limits to discover failure modes, resource exhaustion, and recovery behavior.

Verification controls:

- Increase load in controlled steps beyond expected capacity and define stop conditions first.
- Observe graceful degradation, queue growth, recovery, and data correctness.
- Do not run uncontrolled stress tests against production.

---

# 42. SCALABILITY TESTING

Measure whether capacity grows predictably as workers, data volume, traffic, or service instances increase.

Verification controls:

- Define workload, concurrency, duration, resource ceiling, and latency/error targets in advance.
- Increase load in controlled steps and monitor bottlenecks and saturation.
- Run only in an approved non-production environment unless explicitly authorized.

---

# 43. SOAK TESTING

Run sustained workloads to detect memory leaks, queue growth, connection exhaustion, and gradual degradation.

Verification controls:

- Hold a representative workload for a documented duration and monitor resource trends.
- Look for leaks, growing queues, degraded latency, and accumulating background work.
- Compare initial and final health metrics and retain the workload configuration.

---

# 44. RELIABILITY TESTING

Measure successful operation over time and verify graceful handling of transient failures.

Verification controls:

- Measure success rate, error rate, latency, and recovery over a stated interval.
- Include sustained operation and dependency degradation scenarios.
- Compare results to explicit service objectives and retain the environment details.

---

# 45. RESILIENCE TESTING

Verify timeouts, bounded retries, circuit breakers, bulkheads, fallback behavior, and recovery after dependencies return.

Verification controls:

- Verify bounded retries, timeouts, circuit breaking, and graceful degradation where implemented.
- Confirm recovery does not duplicate operations or corrupt state.
- Check user-visible behavior while dependencies are unavailable.

---

# 46. FAULT INJECTION

Introduce controlled failures only in isolated non-production environments unless a separately approved production exercise exists.

Verification controls:

- Define the fault, target, scope, stop conditions, and recovery plan before injection.
- Verify detection, containment, alerting, and recovery behavior.
- Require explicit approval; never inject faults into production by default.

---

# 47. CHAOS TESTING

Chaos experiments require explicit scope, safety limits, monitoring, abort conditions, and rollback plans.

Verification controls:

- Start with a narrow, reversible hypothesis and a controlled blast radius.
- Define steady-state indicators, abort thresholds, and rollback before execution.
- Record observed impact and corrective actions; do not equate a single run with proof of resilience.

---

# 48. END-TO-END TESTING

Automate critical journeys across UI, API, services, persistence, notifications, and audit records.

Verification controls:

- Verify critical user journeys across the real integrated path.
- Assert visible outcomes and persisted state, not only internal implementation details.
- Use stable test data and ensure cleanup cannot affect unrelated users.

---

# 49. ACCEPTANCE TESTING

Acceptance criteria must be defined before completion and confirmed by the authorized product owner or delegate.

Verification controls:

- Map acceptance scenarios to agreed user outcomes and explicit pass criteria.
- Include authorization, error states, accessibility, and important edge cases.
- Obtain a recorded human decision before declaring acceptance complete.

---

# 50. REGRESSION TESTING

Defects shall produce regression tests where feasible; run relevant regression suites after changes and full critical suites before release.

Verification controls:

- Add a repeatable regression case for each confirmed defect where practical.
- Run affected-area tests plus required critical-path suites after changes.
- Investigate new failures instead of suppressing them to obtain a green result.

---

# 51. SMOKE TESTING

A smoke suite verifies that the deployed build starts and critical paths are minimally functional.

Verification controls:

- Check that the build starts and critical entry points respond after deployment or packaging.
- Keep smoke checks fast, deterministic, and safe to rerun.
- Fail the gate when a critical dependency or core journey is unavailable.

---

# 52. SANITY TESTING

Sanity tests check the changed area and its immediate dependencies after a small fix.

Verification controls:

- Verify the narrow changed area and its immediate dependencies after a focused fix.
- Confirm the fix addresses the reported behavior without obvious adjacent regressions.
- Do not substitute sanity checks for the required full regression gate.

---

# 53. UI AND UX TESTING

Verify navigation, forms, validation, loading states, empty states, errors, confirmation dialogs, and responsive layouts.

Verification controls:

- Validate page hierarchy, navigation labels, feedback, error recovery, and task completion against approved user journeys.
- Check layout behavior at agreed viewport sizes and ensure content is not clipped, obscured, or dependent on color alone.
- Test keyboard, pointer, and touch interaction with visible focus and understandable state changes.

---

# 54. ACCESSIBILITY TESTING

Test semantic structure, keyboard access, focus order, contrast, labels, screen-reader behavior, and non-color status cues.

Verification controls:

- Combine automated checks with keyboard-only and assistive-technology review.
- Verify focus order, labels, contrast, zoom/reflow, errors, and reduced-motion behavior.
- Document the supported assistive technology and any known limitation.

---

# 55. CROSS-BROWSER TESTING

Test supported browsers and versions based on the declared compatibility matrix.

Verification controls:

- Verify supported browsers for critical flows, layout, validation, and accessibility.
- Record browser/version and viewport for reproducible failures.
- Define the supported browser matrix rather than implying universal compatibility.

---

# 56. CROSS-DEVICE TESTING

Test supported mobile, tablet, and desktop sizes, touch behavior, orientation, and input methods.

Verification controls:

- Test supported screen sizes, touch input, orientation, and device-specific permissions.
- Verify layout, readable content, keyboard behavior, and interrupted/resumed flows.
- Record device/OS versions and distinguish emulation from physical-device evidence.

---

# 57. MOBILE TESTING

Validate app lifecycle, permissions, network changes, backgrounding, storage limits, and device-specific failures where mobile clients exist.

Verification controls:

- Test supported screen sizes, app lifecycle, permissions, interrupted connectivity, and orientation where supported.
- Verify installation, upgrade, data persistence, and safe behavior after process termination.
- Record device/OS version and steps needed to reproduce a failure.

---

# 58. OFFLINE AND NETWORK TESTING

Test disconnection, slow links, DNS failures, interrupted uploads, retries, and recovery without corrupting user data.

Verification controls:

- Simulate loss, delay, intermittent connectivity, and restoration.
- Verify unsent changes are clearly represented and are not silently duplicated or lost.
- Confirm retry and resumption behavior is idempotent.

---

# 59. COMPATIBILITY TESTING

Verify compatibility across supported operating systems, runtimes, databases, browsers, and API versions.

Verification controls:

- Maintain an explicit supported browser, device, OS, runtime, and dependency matrix.
- Test boundary versions and upgrade paths that are actually supported.
- Record excluded combinations and the reason for each exclusion.

---

# 60. CONFIGURATION TESTING

Validate required configuration, invalid values, missing variables, environment separation, and secure defaults.

Verification controls:

- Validate required values, types, allowed ranges, and safe defaults.
- Ensure invalid critical configuration fails clearly and early.
- Keep environment-specific settings separate and never commit production secrets.

---

# 61. ENVIRONMENT PARITY

Development, test, staging, and production differences must be documented; tests must not silently depend on developer-only settings.

Verification controls:

- Keep environment configuration and access boundaries explicit.
- Document dependencies and version differences that could change test results.
- Never use production customer data as a shortcut for test setup.

---

# 62. DEPLOYMENT TESTING

Test artifact creation, installation, startup, health checks, configuration loading, and post-deployment verification.

Verification controls:

- Verify artifact identity, configuration validation, health checks, migration ordering, and shutdown behavior.
- Exercise rollback or forward-fix procedures in a representative environment.
- Keep deployment evidence tied to the exact artifact and commit.

---

# 63. ROLLBACK TESTING

A release is not rollback-ready until rollback or forward-recovery steps are documented and rehearsed in a safe environment.

Verification controls:

- Define the rollback trigger and verify it does not destroy newer valid data.
- Test compatibility between application rollback and database/schema state.
- Record recovery steps, owner, elapsed time, and any manual intervention.

---

# 64. BACKUP AND RESTORE TESTING

Verify backup completeness, restore integrity, access control, retention, and measured recovery time.

Verification controls:

- Restore into an isolated environment rather than treating backup creation as proof of recoverability.
- Verify integrity, access controls, recovery-point objective, and recovery-time objective where defined.
- Record the backup identifier, restore steps, validation results, and cleanup.

---

# 65. DISASTER RECOVERY TESTING

Exercise documented recovery scenarios and record recovery time and recovery point results against approved objectives.

Verification controls:

- Restore a protected backup into an isolated target and verify integrity.
- Measure achieved recovery time and data-loss window against approved RTO/RPO.
- Keep restore evidence dated; backup existence alone is not a passing result.

---

# 66. OBSERVABILITY TESTING

Verify critical operations produce useful, correlated, appropriately redacted logs, metrics, traces, and health signals.

Verification controls:

- Trigger representative success and failure paths and verify logs, metrics, traces, and alerts.
- Check correlation identifiers and useful context while redacting sensitive fields.
- Verify alert routing and avoid noisy or unowned alerts.

---

# 67. MONITORING TESTING

Alerts shall be tested for trigger conditions, routing, severity, deduplication, and actionable messages.

Verification controls:

- Verify health checks, alerts, thresholds, and routing with safe synthetic events.
- Test missing telemetry and noisy/duplicate alert behavior.
- Confirm dashboards and alerts do not expose credentials or unnecessary personal data.

---

# 68. LOGGING TESTING

Logs must be structured where practical, time-stamped, useful for diagnosis, and free of credentials or unnecessary personal data.

Verification controls:

- Check structured fields, severity, correlation IDs, and redaction behavior.
- Ensure tokens, passwords, private keys, and unnecessary personal data are excluded.
- Verify logs remain useful when a dependency fails or an exception is raised.

---

# 69. AUDIT TESTING

Sensitive administrative and protected actions must create accurate, tamper-resistant audit evidence where required.

Verification controls:

- Verify protected actions produce attributable, timestamped, tamper-resistant records where required.
- Check denied actions and permission decisions as well as successful actions.
- Restrict access to audit evidence and avoid storing secrets in audit payloads.

---

# 70. TEST DATA MANAGEMENT

Use synthetic or approved masked data; do not copy production secrets or personal data into ordinary test environments.

Verification controls:

- Prefer synthetic data; use masked or approved data only when necessary and authorized.
- Minimize collected fields and exclude production credentials, secrets, and unnecessary personal data.
- Enforce least-privilege access to test datasets and restrict copying or exporting sensitive data.
- Document data provenance, permitted use, retention, and disposal requirements.
- Verify that test datasets comply with applicable privacy, security, and project policies.

---

# 71. TEST FIXTURES AND CLEANUP

Fixtures must be isolated, reproducible, and cleaned up even when tests fail.

Verification controls:

- Make fixture state explicit and independent between tests.
- Use teardown/finally handling so failed tests do not contaminate later runs.
- Prove cleanup paths cannot delete unrelated user or production data.

---

# 72. MOCKING POLICY

Mock external systems when isolation is needed, but retain integration tests that validate real contracts and critical behavior.

Verification controls:

- Mock external boundaries only when isolation is needed and document the behavior simulated.
- Keep integration coverage for critical contracts against real compatible dependencies.
- Avoid mocks that merely repeat the implementation and cannot detect realistic defects.

---

# 73. FLAKY TEST MANAGEMENT

Flaky tests must be recorded, investigated, and fixed; retries must not conceal recurring defects or make a red build appear green.

Verification controls:

- Track intermittent failures with an owner, cause, issue reference, and expiry.
- Do not silently rerun until green or permanently ignore a failure.
- Retain a reliable compensating check while the flake is investigated.

---

# 74. TEST AUTOMATION

Automate repeatable high-value checks and keep automation maintainable, observable, and independent of personal device state.

Verification controls:

- Keep automated checks deterministic, bounded in runtime, and actionable on failure.
- Separate setup, action, assertion, and cleanup so failures can be diagnosed.
- Review automation code like production code and maintain it as interfaces change.

---

# 75. CI TEST GATES

Continuous integration shall run formatting, static checks, unit tests, and relevant integration/security suites before accepting a change.

Verification controls:

- Run required checks on the exact proposed revision in a clean, reproducible CI environment.
- Publish machine-readable results and actionable failure logs; protect credentials and sensitive test data in CI output.
- Make required gates branch-protection conditions and record any authorized, time-limited exception without disguising a failed or skipped check as a pass.

---

# 76. RELEASE QUALITY GATES

Release gates require critical tests to pass, known risks to be accepted by an authorized owner, and evidence to be retained.

Verification controls:

- Define release-blocking failures and approval ownership before release.
- Verify critical tests, known risks, monitoring, rollback readiness, and artifact identity.
- Require an explicit recorded waiver for any permitted exception.

---

# 77. DEFECT SEVERITY

Classify defects by user impact, security impact, data loss risk, reach, and availability; critical unresolved defects block release.

Verification controls:

- Define severity levels with explicit impact examples and release-blocking rules before triage.
- Consider exploitability, affected users/data, service availability, reversibility, and viable workarounds when assigning severity.
- Record severity changes with rationale and approver; do not downgrade a defect solely to meet a release date.

---

# 78. DEFECT WORKFLOW

Record reproduction steps, expected and actual behavior, environment, severity, evidence, owner, fix, and regression coverage.

Verification controls:

- Move each defect through explicit states such as reported, triaged, assigned, in progress, fixed, verified, and closed; define reopen criteria.
- Require an owner, target milestone or review date, affected revision, and linked regression coverage for confirmed defects.
- Preserve rejected, duplicate, deferred, and accepted-risk outcomes with rationale and authorized decision references.

---

# 79. TEST REPORTING

Reports must summarize scope, pass/fail/blocked counts, skipped tests, environment, build revision, and links or paths to evidence.

Verification controls:

- Report revision, environment, scope, pass/fail/blocked/skipped counts, and evidence locations.
- Distinguish failures from tests not run and explain blockers.
- Keep reports reproducible and useful for a release decision.

---

# 80. TEST EVIDENCE

Evidence must identify the exact revision, command or procedure, environment, timestamp, result, and relevant output without exposing secrets.

Verification controls:

- Capture exact revision, command/procedure, environment, timestamp, result, and relevant safe output.
- Redact secrets and minimize personal data before retaining evidence.
- Link evidence to the test case and requirement it supports.

---

# 81. COVERAGE POLICY

Coverage metrics are diagnostic signals, not proof of quality; critical paths and risk scenarios matter more than a raw percentage.

Verification controls:

- Map critical requirements and risk scenarios to tests in addition to measuring code coverage.
- Review untested branches and error paths by risk, not percentage alone.
- Record the tool and scope used so coverage results are comparable.

---

# 82. MUTATION AND PROPERTY TESTING

Use mutation, property-based, or fuzz testing where complexity and risk justify them, with deterministic seeds when reproducibility matters.

Verification controls:

- Use property-based or fuzz tests for complex input spaces with reproducible seeds where possible.
- Use mutation testing to evaluate whether assertions detect meaningful defects.
- Bound runtime and isolate generated inputs from external or production resources.

---

# 83. PRODUCTION VERIFICATION

Production checks must be safe, read-only by default, privacy-aware, and limited to approved health and synthetic transactions.

Verification controls:

- Default to read-only health checks and approved synthetic transactions.
- Define authorization, blast-radius limits, monitoring, and abort conditions in advance.
- Never run destructive, load, fault-injection, or data-mutating tests without explicit approval.

---

# 84. TEST MATURITY MODEL

Maturity advances from documented strategy to repeatable manual tests, automated gates, measurable reliability, and continuous risk-based improvement.

Verification controls:

- Track maturity by repeatability, coverage of critical risks, automation, and evidence quality.
- Base status on demonstrated capability, not a planned tool or document.
- Define the next measurable improvement and its owner.

---

# 85. OWNERSHIP AND MAINTENANCE

Module owners maintain tests as interfaces and requirements change; obsolete tests must be updated or removed with rationale.

Verification controls:

- Assign a named owner or accountable role to each critical test suite.
- Review tests whenever related requirements, interfaces, dependencies, or risks change.
- Record review dates and update or retire obsolete tests with a documented rationale.
- Keep test maintenance responsibilities and unresolved gaps visible in the project tracker.
---

# 86. EXCEPTIONS AND WAIVERS

Any test waiver requires a reason, scope, compensating control, approver, expiry, and tracking entry; security-critical controls cannot be silently waived.

Verification controls:

- Record the exact test or control being waived, the reason, and the affected scope.
- Identify the approver and document compensating controls and residual risk.
- Set an expiry or review date and track the waiver until it is closed or renewed.
- Preserve an auditable decision record; never silently waive security-critical controls.
---

# 87. COMPLETION CRITERIA

A milestone is complete only when required tests pass, failures are resolved or formally accepted, evidence is recorded, and tracker, commit, and push are verified.

Verification controls:

- Require all mandated checks to pass or have an authorized, explicit exception.
- Verify unresolved risks, evidence links, tracker status, and exact revision.
- Do not declare a milestone complete until its acceptance criteria are demonstrated.

---

# 88. TESTING STATUS AND IMPLEMENTATION BOUNDARY

This document defines the target testing architecture. It does not prove that tests or automation have already been implemented or executed.

Specification review status: STRUCTURAL REVIEW PASS — OWNER REVIEW AND CROSS-DOCUMENT CONSISTENCY CHECK PENDING

Implementation status: NOT STARTED

Automated test execution status: NOT VERIFIED

Production verification status: NOT STARTED

No test suite shall be reported as passing until its command, environment, revision, and result are recorded.

# 89. BI-BUGS TESTING SCOPE, EVIDENCE, AND RELEASE GATES

This specification describes a risk-based testing strategy for the BI-BUGS Pest Control Services website and only owner-approved supporting workflows. Listing a test type in this document does not mean the corresponding subsystem exists or must be built. AI, graph, plugin, microservice, event-queue, mobile, offline, payment, hardware, and IoT tests are conditional on separately approved scope.

## 89.1 Test scope by delivery stage

**Current repository baseline:** project-control tests validate documentation lifecycle parsing, the website source decision gate, and the limited static website shell. These tests are not product acceptance tests for a live customer enquiry journey. No backend/API, database, authentication, booking, payment, staff workflow, AI runtime, production deployment, backup/restore, or end-to-end business journey is verified.

**Next product requirements/design stage:** derive test cases from owner-approved website requirements. At minimum, identify content correctness, navigation, responsive layouts, keyboard/accessibility, supported browser/device expectations, approved customer contact/enquiry behavior (if selected), privacy/consent, input validation, abuse/rate controls, failure/retry behavior, and staff authorization where a staff system is approved.

**Before first production release:** require traceability from each accepted requirement to test cases and results; unit/component tests for implemented code; integration/contract tests for actual interfaces; end-to-end tests for the approved customer journey; security and privacy checks; accessibility and responsive checks; operational smoke/health checks; backup/restore and recovery evidence where persistent data exists; and explicit release-owner approval. Record skipped tests and risk acceptance; do not waive mandatory security/privacy controls silently.

## 89.2 Test evidence record

Every reported test result must include the exact revision, command or procedure, environment, date, pass/fail outcome, relevant output/artifact, and known limitations. A test is not evidence for code that was not present at that revision. A test-suite pass does not prove production deployment, external service behavior, or user acceptance.

## 89.3 Current verified control suite

At the 2026-11-19 documentation review baseline, `python -m unittest discover -s testing -v` passed 19 project-control/frontend-shell tests. `python scripts/validate_spec_lifecycle.py --strict` reported 34 specifications and zero metadata issues. `python scripts/validate_website_source_gate.py --strict` passed the `NEW WEBSITE BUILD` source route. These checks validate repository controls and the static shell only; they do not establish a complete product test strategy execution or production readiness.

## 89.4 Quality ownership and gates

The project owner approves business acceptance criteria and release authorization. The implementation owner maintains automated tests; the security/privacy reviewer evaluates relevant risk; and the release owner verifies the required evidence. Named people/roles must be assigned in the delivery plan before a production release; this specification does not invent current assignments.

**Review result:** Testing architecture reviewed for BI-BUGS scope. Test types for unapproved/absent subsystems remain conditional. Product acceptance criteria and production test execution remain pending requirements, implementation, and owner approval.


## 89.5 Enquiry threat-model test plan — M-112 (2026-12-27)

This is a proposed test plan only. No live enquiry endpoint, provider, mailbox integration or real-data test is authorized. Use synthetic data exclusively until the privacy/security and owner-release gates pass.

| Test area | Required cases before future activation | Pass evidence |
|---|---|---|
| Schema and tampering | Exact six-key allowlist; DEC-BBE-015 requiredness; missing/empty required values; unexpected keys; wrong types; malformed encodings; excessive lengths | Server-side unit/contract test results and code review |
| Injection and output safety | HTML/script payloads, reflected/stored XSS paths, injection payloads; database injection only if a DB is later approved | Automated security tests plus output-encoding/parameterization review |
| Request integrity | Content-type mismatch, oversized body, malformed JSON/form body, CSRF when cookies/sessions create that risk | Negative integration tests and configuration evidence |
| Abuse and availability | Repeated submissions, burst traffic, rate-limit bypass attempts, duplicate/retry behavior, provider timeout/outage | Load/rate-limit tests, outage simulation, recovery record |
| Authorization and secrets | Public caller cannot reach admin functions; secrets absent from repo/frontend/logs; owner-only mailbox permissions | Authorization-negative tests, secret scan, mailbox access review |
| Privacy leakage | No personal data in URL, browser storage, analytics, frontend bundles, public errors, debug logs or test fixtures | Browser/network inspection, repository scan, redacted-log review using synthetic values |
| Delivery correctness | Provider acceptance vs actual mailbox receipt; unknown/failed send; retry and duplicate semantics; no false success | End-to-end synthetic test and timestamped owner-mailbox receipt evidence |
| Accessibility and UX | Labels, keyboard, visible focus, field-level error announcements, mobile responsive layout | Manual and automated accessibility results against approved target |

A test is mandatory only if applicable to the final approved architecture; applicability must be documented rather than silently skipped. A threat-model checklist is not proof that controls are deployed or operating.


## 89.6 Owner-only enquiry lifecycle test plan — M-113 (2026-12-27)

This is a future test plan only; no live workflow is implemented or authorized.

| Test | Expected safety property | Evidence |
|---|---|---|
| Sole destination | Only the owner-approved company email is configured; no alternate recipient or staff access | Configuration review and negative recipient test |
| Provider vs mailbox receipt | Provider acceptance is not reported as owner receipt | Synthetic end-to-end receipt evidence |
| Send failure / unknown result | Failed or uncertain delivery is not shown as success | Failure injection and UI/API result tests |
| Duplicate message | No automatic discard or merge without an approved rule | Duplicate/retry tests |
| Unauthorized access | No non-owner account or public visitor can access enquiries | Access-control negative tests and mailbox review |
| No unapproved automation | No auto acknowledgement, reminder, SLA, CRM, status UI or channel integration appears | Feature/configuration review |
| Retention / rights | DEC-BBE-010 safeguards and customer-rights route are respected | Approved procedure and synthetic workflow tests |

Use synthetic data only. These tests become applicable only after owner approval of the workflow and completion of privacy/security gates.


## 89.7 Release-1 copy integrity tests — M-114 (2026-12-27)

Before publication, verify that approved copy:
- matches the exact supplied identity, two phone numbers, company email and address;
- contains no unsupported service, coverage, certification, guarantee, 24/7, emergency, pricing, testimonial or response-time claim;
- does not imply the enquiry form is operational while WREQ-DATA-001 remains blocked;
- does not invent Previous Work records or customer evidence;
- uses only the owner-approved launch language(s) and final copy;
- remains keyboard-readable, semantically structured and responsive in the rendered site.

Draft-copy checks are repository integrity tests only; publication requires explicit owner approval and rendered-page review.
## 89.8 Release-1 acceptance and final verification matrix — M-115, reconciled by M-124/DEC-BBE-017

This is an owner-partially-accepted requirements baseline and future test plan, not evidence that the website is implemented or tested. DEC-BBE-017 controls only the amended acceptance direction and explicit validation rules it records; residual technical thresholds remain open. Record build/commit, environment, tester, date, test data type, result, defect reference and evidence location for every executed case.

| Test group | Minimum execution | Pass evidence | Release blocker |
|---|---|---|---|
| Scope/content | Compare rendered routes, headings, contact values, exact address and copy against DEC-BBE-009/-011/-012 and approved copy | Automated assertions plus rendered-page review | Extra page/claim, wrong contact/address, unapproved language |
| Form structure | Verify six approved field concepts and DEC-BBE-015 requiredness in rendered/accessibility tree | Synthetic form contract report | Missing/extra field or requiredness mismatch |
| Privacy/data flow | Inspect browser requests, endpoints, storage, logs, provider and processor configuration; no real data before approval | Approved data-flow review and synthetic network evidence | Unapproved processing, third party or data leakage |
| Validation/failure | Test DEC-BBE-017 owner-approved Name/mobile/Email/Message/problem-choice rules; separately test residual limits only after approval; test encoding, timeout, provider failure, unknown result, retry and duplicate behavior | Client/server test report and failure-injection evidence | False success, unsafe input, unhandled failure or implementation outside approved rules |
| Accessibility | Keyboard-only navigation, visible focus, labels, headings/landmarks, error association/announcement, contrast and screen-reader spot checks | Automated scan and manual review record | Critical/serious unresolved barrier; unsupported conformance claim |
| Responsive/device | Run approved viewport/device matrix; inspect overflow, clipping, touch targets and layout | Screenshots and recorded device/browser results | Any critical usability defect or untested target claimed supported |
| Security | Execute applicable M-112 threat tests with synthetic data; secret/dependency/configuration review | Security report and resolved finding list | Critical/high unresolved issue, unauthorized access or secret exposure |
| Portfolio | Verify every item against genuine job evidence and publication permission; test empty state when none approved | Evidence/permission register and rendered review | Fabricated or unauthorized customer/job content |
| Operations/release | Verify HTTPS, backup/restore, monitoring, incident route, rollback and exact artifact identity | Runbook and witnessed recovery/rollback record | Missing evidence or absent explicit owner release approval |

**Execution rules:** Use synthetic data only until all privacy/security approvals are complete. Do not require owner re-approval of the explicit DEC-BBE-017 requirements; test them as approved requirements after implementation authorization. Residual technical thresholds still need approval. Mark each case PASS, FAIL, BLOCKED or NOT APPLICABLE with rationale; never collapse these states. A NOT APPLICABLE decision requires documented architecture rationale and reviewer sign-off. Define and approve numeric performance, compatibility, uptime, RPO/RTO and rate-limit thresholds before testing; this specification intentionally invents none. Production release requires a complete evidence package and explicit owner authorization.
## 89.9 Enquiry validation test plan — M-116 reconciled by M-119/DEC-BBE-017

**Status:** FUTURE TEST PLAN ONLY. Apply owner-approved rules from DEC-BBE-017; use synthetic fixtures and isolated test doubles only. No live form processing is approved.

| Test | Synthetic test cases | Expected result / evidence |
|---|---|---|
| Requiredness | Empty Name, Mobile number and Pest-control problem individually and together; empty optional Email, City/District and Message | Required values rejected; optional blanks accepted; exact DEC-BBE-015 matrix retained |
| Unicode and normalization | Indian/local-language names, combining marks, hyphen/apostrophe, whitespace, non-Latin locality, formatted phone examples | Legitimate Unicode preserved; only approved whitespace/phone normalization applied; no ASCII-only rejection |
| Name boundaries | 1, 2, 80 and 81 characters, including valid Unicode and boundary whitespace | Accept 2–80 characters under DEC-BBE-017; reject outside the approved range after agreed normalization |
| Mobile formats | 10-digit Indian mobile, common +91 prefix, spaces, hyphens, invalid length and invalid starting digit | Apply the owner-approved Indian 10-digit rule; no OTP; document exact normalization and edge-case behavior before implementation |
| Remaining field limits | Email length, locality component lengths, optional Other detail length | M-116 suggestions remain unapproved; do not enforce as owner rules until approved |
| Problem choice and Message | Valid/invalid option identifiers; Message at 2,000 and 2,001 characters; optional blank Message | Required selection must be from the approved final taxonomy; Message maximum 2,000 under DEC-BBE-017 |
| Injection/output | Markup, script-like strings, control characters and hostile text in all text fields | Server rejects/normalizes per approved contract; output safely encoded; no raw values in logs/errors |
| Error accessibility | Keyboard-only invalid submission, field association, screen-reader announcement, focus order | Errors are programmatically associated, announced and usable without colour-only cues |
| Failure/delivery | Synthetic provider accepted, rejected, timeout/unknown, duplicate and mailbox-receipt outcomes | No false success; accepted is not equated with mailbox receipt; retries follow approved idempotency policy |
| Privacy/security | Inspect URL, browser storage, analytics, logs, source, request body, endpoint and provider configuration | No live personal data; no unapproved provider, tracking, secret or prohibited data exposure |
| Abuse controls | Synthetic bursts, oversized requests, repeated payloads and bot-like submissions | Approved limits safely enforced; no arbitrary threshold or IP-retention policy invented |

Record commit/build, environment, synthetic fixture identifier, test result, reviewer, evidence location and defects. A test must distinguish DEC-BBE-017 owner-approved rules from remaining M-116 proposals. Before execution against a product, the approved processing architecture and WREQ-DATA-001 privacy/security gates are prerequisites.
## 89.10 Phase 2 exit-gate reconciliation checks — M-117

Future/ongoing verification must confirm: all OI-01–OI-11 appear exactly once in the exit register; each group has a current disposition and closure evidence; all owner-approved decisions DEC-BBE-009–015 remain controlling; WREQ-DATA-001 remains proposed until privacy/data approval; no live-data processing is implied; deferred service, selector, portfolio and production work cannot be promoted into Release 1; and Phase 2 cannot be marked closed while mandatory owner/qualified-review gates remain unresolved. This is a documentation-control checklist, not evidence that any product or legal/security test has passed.\n## 89.11 Bilingual Release-1 requirements regression checks — M-118

Verify DEC-BBE-016 and WREQ-UX-003 remain owner-approved for Hindi and English across Contact, Address and Previous Work; both language variants preserve equivalent owner-supplied facts; no extra page/service claim is introduced; final copy remains subject to editorial review; and default language, switcher/navigation behavior and legal/privacy wording are not inferred. This checklist validates documentation consistency only; it is not a rendered bilingual-site accessibility or translation-quality test.\n

## 89.12 DEC-BBE-017 owner decision regression checks — M-119

Documentation regression must verify that DEC-BBE-017 is present in the canonical log and registry; approved field rules match the decision; requiredness remains consistent with DEC-BBE-015; location assistance is permission-based with manual fallback; full address includes postal PIN 476001 without invented map coordinates; selectable pest-problem taxonomy remains pending; Admin Panel and previous-customer lookup are owner-only; no staff/public lookup is introduced; security controls are requirements rather than implementation claims; and live data processing remains blocked pending privacy/security/data architecture gates. This is documentation consistency only, not a runtime, geolocation, authentication, privacy-compliance or security test.

## 89.13 M-120 bilingual problem taxonomy and customer journey checks

Documentation checks must verify that WREQ-CJ-006 contains bilingual problem labels, a required primary selection, “Multiple”/“Other”/“Not sure” paths, and an explicit statement that the list is not a BI-BUGS service promise. Confirm the excluded fertilizer/khad-bhandar category is absent. Confirm the customer journey keeps Name/Mobile/problem required, Email/Message optional, locality and location assistance optional pending separate requiredness approval, location permission user-initiated, manual fallback available, Admin Panel owner-only, and no fake form-submission success before delivery is approved. These checks do not test a live form, geolocation, map provider, customer database, authentication or email delivery.


## 89.14 M-121 location, customer-data and Admin security architecture regression

Documentation checks must verify: (1) the location hierarchy is State → District → Tehsil → Ward and source IDs/provenance/version/licensing/coverage are tracked; (2) partial imports cannot replace the last approved catalogue; (3) unavailable/ambiguous Ward values have a manual fallback and are never invented; (4) address text and coordinates are separate; location permission is explicit, optional and user-initiated; raw coordinates are not retained/logged by default; (5) enquiry, customer and interaction records are separate, with no automatic enquiry promotion or fuzzy auto-merge; (6) customer lookup is owner-only, server-side, bounded and paginated; (7) exactly one owner account is specified, no public/staff accounts; password storage uses adaptive salted hashes; (8) server-side authorization, secure session/cookie, CSRF, rate-limit, recovery, secret and minimal audit requirements are present; (9) STRIDE threats map to positive/negative synthetic tests; and (10) no provider, lawful basis, customer source/schema, MFA method or live processing is silently approved. Runtime security, legal compliance and provider behavior are not tested by this documentation regression.


## 89.15 M-122 official LGD hierarchy-level coverage audit regression

Run python scripts/audit_lgd_hierarchy_coverage.py and python -m unittest testing.test_audit_lgd_hierarchy_coverage -v. Tests verify the pinned source checksum and 353,197-row count, exact source entity-type counts, zero Ward rows, preservation of Village as a separate type, Madhya Pradesh counts, Full/Partial coverage counts, all 577 exceptions remaining unresolved, and deterministic agreement between generated and committed audit JSON. The audit is read-only and must not modify source data or assign missing hierarchy IDs. These checks establish only source-snapshot contents, not completeness of the national Tehsil/Ward hierarchy, source licence approval, current ground truth or service coverage.


## 89.16 M-123 DEC-BBE-017 validation supersession regression

Documentation regression must confirm that Name 2–80, Indian 10-digit mobile with common +91/space/hyphen formatting and no OTP, optional Email syntax validation, optional Message maximum 2,000, required selectable problem choice and bilingual accessible errors are the current owner-approved direction. It must also confirm that M-116 Name 1–100, Mobile 10–16 and free-text problem 3–500 are marked superseded, while Email 254 and locality 100 remain unapproved proposals. The test must preserve DEC-BBE-015 requiredness and the no-live-processing boundary. This is a documentation regression, not runtime validation or privacy/security approval.

## 89.17 M-125 official OGD District/Sub-District hierarchy regression

Run python scripts/validate_official_ogd_lgd_admin_hierarchy.py and python -m unittest testing.test_official_ogd_lgd_admin_hierarchy -v. Verify the two snapshot SHA-256 manifests and row counts (785 District; 7,151 Sub-District), 36-State/UT coverage, unique codes, all Sub-District parent District codes and matching State codes, zero orphan/mismatch/duplicate/name-conflict rows, selected-state counts, blank local-language labels, the single missing Census code and the row-level last_updated caveat. The test must confirm the generated audit matches the committed JSON. This does not prove every row is current, approve public redistribution beyond the source licence, or satisfy Ward coverage.

## 89.18 M-125 Ward source access boundary regression

Documentation regression must verify the official LGD Ward report route, CAPTCHA boundary, NAPIX authorized-developer access requirement, the Ward endpoint's status as an unverified implementation reference, missing NAPIX credentials, and the fact that no Ward dataset/count has been imported or verified. No CAPTCHA bypass, credential guessing, scraping or fabricated Ward records are allowed. Public four-level selector remains blocked until an approved source is acquired and validated.

## 89.19 M-126 bilingual copy and three-area IA documentation regression

Verify that the recommended Release-1 content contains exactly Contact, Address and Previous Work; both English and Hindi drafts; exact owner-supplied phone, email and Morena address; evidence-gated Previous Work empty state; no invented services/claims; accessible language-control proposal without assumed default; owner-approved form fields/requiredness; no live submit/success state; and a manual fallback while Ward data is unavailable. This is a copy/IA documentation check, not editorial approval, visual implementation, accessibility conformance or production evidence.

## 89.20 M-127 proposed Customer/Enquiry logical data model regression

Verify that the proposal separates Enquiry from Customer and does not automatically promote or merge records; keeps exactly one owner account and owner-only server-side lookup; identifies DATA-0001–DATA-0012 as proposed rather than physical tables; excludes unapproved booking/payment/staff/public accounts; protects PII with field-level encryption/key separation and no PII in logs; treats HMAC mobile lookup and application-layer name/address search as proposals with leakage review; preserves source/lawful-basis, rights, retention, backup and recovery gates; and explicitly claims no physical database/migration or live processing. Use documentation checks and synthetic test concepts only.

## 89.21 M-128 enquiry delivery state and failure-recovery regression

Use synthetic payloads and a provider simulator only. Verify:
1. Validation rejection and not-sent never show submission success.
2. Provider acceptance is represented as accepted-for-delivery only, never owner receipt/read.
3. Provider rejection shows a safe failure and no false success.
4. Timeout/ambiguous response becomes DELIVERY_UNKNOWN; no automatic retry without documented idempotency/status proof.
5. Same logical submission reuses one idempotency key; a new deliberate submission receives a new key.
6. PII-based deduplication, silent discard and blind retries are absent.
7. Provider-reported delivery is not equated with owner reading; bounce/failure is represented separately.
8. Outage and mailbox-compromise scenarios fail closed and use only the two approved phone fallbacks.
9. Logs contain only approved non-PII metadata; no form payload, contact fields, message body, token or secret.
10. No durable queue/outbox/dead-letter store or browser local/session storage is introduced without a separately approved design.
11. No unapproved recipient, provider, auto-response, SLA, SMS, WhatsApp, analytics or CAPTCHA is introduced.
12. All tests are synthetic and no live email or personal-data processing is performed.


## 89.22 M-129 Phase 2 gate register regression

Documentation/project-control regression must verify that Specification 37 contains all 15 unique gate IDs; maps owner decisions DEC-BBE-009–017 without reopening them; separates owner, provider/publisher and qualified-review dependencies; identifies safe deferrals and fallbacks; preserves hard blocks for live personal-data processing, Admin activation and production; and keeps Phase 2 explicitly NOT READY FOR EXIT. Tests must reject any claim that passing validators alone closes Phase 2. No live customer data, provider call, geolocation or production endpoint is used in this regression.


## 89.23 M-130 Phase 2 completion-baseline regression

Verify Specification 31 Section 43 contains all 20 unique N-01–N-20 synthetic cases, preserves DEC-BBE-017 Name/mobile/Email/Message rules, retains DEC-BBE-015 requiredness, and does not promote the proposed Email 254-character limit, 16 KiB request limit or 5-per-10-minute abuse threshold to owner-approved production policy. Confirm conditional “Other detail” remains disabled absent approval. Verify Specification 31 Section 44 and Specification 37 Section 7 separate Phase 2 discovery outputs from later legal/provider/integration/runtime/production gates. Owner acceptance remains required for formal Phase 2 closure. No live customer data, provider, geolocation, mailbox, production endpoint or credentials may be used.


## 89.24 M-131 owner acceptance and Phase 2 closure regression

Verify DEC-BBE-018 is a complete canonical decision-log record and matching registry row; the owner's explicit acceptance of M-130 is traceable in Specification 36 Section 32; Specification 34 and both roadmaps record the Phase 2 to Phase 3 transition; and the current progress snapshot marks Phase 2 100% CLOSED with Phase 3 active. Preserve the acceptance boundary: no live personal-data collection/transmission/storage, customer import, geolocation activation, provider procurement, credentials, purchases, hosting/DNS changes or production release are authorized. Run the complete repository test suite and all ten project validators. These are documentation/project-control checks only, not product runtime or production evidence.

## 89.23. M-132 Release-1 UI/UX blueprint documentation regression

**Test:** `testing/test_m132_release1_ui_ux_blueprint.py`

**Purpose:** Verify that the Phase 3 interaction blueprint preserves the owner-approved three-area sitemap, Hindi/English scope, DEC-BBE-017 enquiry field rules, incomplete Ward-source boundary, evidence-gated Previous Work, owner-only Admin security boundary, and no-live-processing/no-release restrictions.

**Pass criteria:** All focused assertions pass; the blueprint remains explicitly a proposal where owner choices are unresolved; no claim of rendered accessibility, runtime behavior, implementation or production readiness is introduced.

**Test data:** Repository documentation only; no visitor/customer data, network call, provider or live endpoint.


## M-136 — Service publication matrix regression

Run `python scripts/build_service_publication_matrix.py` to deterministically regenerate `data/SERVICE_PUBLICATION_APPROVAL_MATRIX.csv` from the canonical 113-row candidate catalogue in Specification 32. Run `python -m unittest testing.test_m136_service_publication_matrix -v`. The regression requires exactly WDS-001 through WDS-113, all required review fields, blocked-by-default publication, no invented bilingual descriptions and rejection of missing/duplicate source IDs. PASS verifies matrix structure and safe defaults only; it does not establish BI-BUGS capability, qualified compliance approval, coverage or permission to publish any service.
