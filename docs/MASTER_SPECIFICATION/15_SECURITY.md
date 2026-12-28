# BI-BUGS EMPIRE OS-X 2.0
# 15 — SECURITY ARCHITECTURE

**Document:** Security Architecture Specification
**Project:** BI-BUGS EMPIRE OS-X 2.0
**Specification:** 15
**Specification status:** REVIEWED — OWNER ACCEPTANCE PENDING
**Implementation status:** NOT STARTED
**Testing status:** NOT RUN
**Production status:** NOT VERIFIED

---

# 1. SECURITY VISION

BI-BUGS EMPIRE OS-X 2.0 shall use a security-first architecture protecting users, services, APIs, data, AI systems, plugins, infrastructure, credentials, and operational processes.

Security shall be treated as a permanent architectural requirement.

---

# 2. SECURITY MISSION

The security system shall prevent, detect, contain, investigate, recover from, and learn from unauthorized or unsafe activity.

Security shall operate across the complete system lifecycle.

---

# 3. SECURITY OBJECTIVES

The security architecture shall provide:

- confidentiality
- integrity
- availability
- authenticity
- accountability
- privacy
- resilience
- traceability
- controlled access
- secure recovery

---

# 4. SECURITY PRINCIPLES

Security shall follow:

- least privilege
- defense in depth
- zero trust
- secure defaults
- explicit authorization
- separation of duties
- continuous verification
- fail-safe behavior
- auditability
- minimal exposure

---

# 5. SECURITY BOUNDARIES

Security boundaries shall exist between:

- users
- frontend
- backend
- services
- databases
- AI systems
- plugins
- external APIs
- infrastructure
- administrative systems

Crossing a protected boundary shall require appropriate authorization.

---

# 6. THREAT MODEL

The threat model shall consider:

- unauthorized users
- compromised accounts
- malicious inputs
- prompt injection
- malicious plugins
- compromised dependencies
- credential theft
- data theft
- insider misuse
- accidental destructive actions
- network attacks
- supply-chain attacks

---

# 7. SECURITY ASSET CLASSIFICATION

Assets shall be classified according to security sensitivity.

Classification levels:

```text
PUBLIC
INTERNAL
CONFIDENTIAL
RESTRICTED
CRITICAL
```

# 8. SECURITY ARCHITECTURE

BI-BUGS EMPIRE OS-X security architecture shall use layered defense.

Security layers shall include:

- Identity security
- Authentication
- Authorization
- Access control
- Data protection
- Application security
- API security
- Network security
- Infrastructure security
- AI security
- Plugin security
- Database security
- Device security
- Secrets management
- Monitoring
- Auditing
- Incident response
- Recovery

No single security mechanism shall be treated as sufficient protection.

---

# 9. DEFENSE IN DEPTH

The system shall use multiple independent security controls.

A failure of one control must not automatically result in unrestricted compromise.

Security controls shall exist at:

- User layer
- Application layer
- Service layer
- API layer
- Database layer
- Infrastructure layer
- Network layer
- Operating-system layer
- Hardware layer

---

# 10. ZERO TRUST SECURITY MODEL

Every request shall be treated as untrusted until verified.

The system shall verify:

- Identity
- Authentication state
- Authorization
- Resource
- Action
- Context
- Risk
- Policy

Trust shall not be granted solely because a request originates from an internal component.

---

# 11. IDENTITY SECURITY

Every user, service, plugin, agent, device, and automated component shall have a unique identity.

Identity records shall support:

- Unique identifier
- Type
- Status
- Creation time
- Last activity
- Permissions
- Security metadata
- Revocation state

---

# 12. AUTHENTICATION

Authentication shall establish that an entity is who it claims to be.

Supported authentication mechanisms may include:

- Password authentication
- Multi-factor authentication
- Device authentication
- Token authentication
- Service authentication
- Cryptographic authentication

Authentication secrets shall never be stored in plaintext.

---

# 13. MULTI-FACTOR AUTHENTICATION

Sensitive operations should support multi-factor authentication.

Additional authentication shall be required for high-risk operations such as:

- Security configuration changes
- Administrative access
- Credential changes
- Financial operations
- Production deployment
- Destructive operations

---

# 14. AUTHORIZATION

Authentication alone shall never grant permission to perform an action.

Authorization shall evaluate:

- Identity
- Role
- Resource
- Action
- Context
- Policy
- Risk

---

# 15. ROLE BASED ACCESS CONTROL

The system shall support role-based access control.

Example roles:

- Owner
- Administrator
- Developer
- Operator
- Auditor
- Service
- Read-only user

Roles shall provide minimum required privileges.

---

# 16. LEAST PRIVILEGE

Every component shall receive only the permissions required for its assigned task.

Privileges shall be:

- Minimal
- Explicit
- Auditable
- Revocable
- Time-bounded where possible

---

# 17. PRIVILEGE ESCALATION PROTECTION

Unauthorized privilege escalation shall be prevented.

The system shall monitor:

- Permission changes
- Role changes
- Administrative commands
- Privileged processes
- Suspicious authorization attempts

---

# 18. SESSION SECURITY

Sessions shall be securely managed.

Controls shall include:

- Session expiration
- Secure session identifiers
- Session revocation
- Idle timeout
- Concurrent-session controls
- Reauthentication for sensitive operations

---

# 19. TOKEN SECURITY

Tokens shall:

- Have limited scope
- Have expiration
- Be revocable
- Avoid unnecessary privileges
- Never be logged in plaintext

Long-lived tokens shall be avoided whenever practical.

---

# 20. PASSWORD SECURITY

Passwords shall never be stored directly.

Password storage shall use strong password hashing mechanisms with appropriate salts and work factors.

Password policies shall support:

- Minimum strength
- Failed-login protection
- Credential rotation when required
- Recovery controls

---

# 21. SECRETS MANAGEMENT

Secrets shall be isolated from application source code.

Secrets include:

- API keys
- Passwords
- Tokens
- Private keys
- Encryption keys
- Database credentials
- Service credentials

Secrets shall not be committed to Git.

---

# 22. KEY MANAGEMENT

Cryptographic keys shall have controlled lifecycle management.

Lifecycle stages:

- Generation
- Registration
- Storage
- Usage
- Rotation
- Revocation
- Destruction

Keys shall be accessible only to authorized components.

---

# 23. ENCRYPTION AT REST

Sensitive stored data shall be encrypted where appropriate.

Protected data may include:

- Credentials
- Personal data
- Security logs
- Database records
- Backup data
- Configuration secrets

---

# 24. ENCRYPTION IN TRANSIT

Sensitive communication shall use secure encrypted transport.

Examples include:

- HTTPS
- TLS
- Secure service-to-service communication
- Secure database connections

Unencrypted sensitive communication shall not be permitted.

---

# 25. DATA CLASSIFICATION

Data shall be classified according to sensitivity.

Suggested levels:

- Public
- Internal
- Confidential
- Restricted
- Critical

Security controls shall increase with classification level.

---

# 26. DATA MINIMIZATION

The system shall collect and retain only the data necessary for legitimate functionality.

Unnecessary sensitive information shall not be collected.

---

# 27. DATA INTEGRITY

Critical data shall be protected against unauthorized modification.

Integrity mechanisms may include:

- Hashing
- Digital signatures
- Checksums
- Versioning
- Audit trails

---

# 28. DATA VALIDATION

All external and internal inputs shall be validated.

Validation shall include:

- Type validation
- Length validation
- Format validation
- Range validation
- Encoding validation
- Permission validation

---

# 29. INPUT SECURITY

Untrusted input shall never be executed directly.

The system shall protect against:

- Injection
- Command injection
- SQL injection
- Script injection
- Path traversal
- Malformed payloads
- Prompt injection

---

# 30. OUTPUT SECURITY

System outputs shall be checked before reaching sensitive destinations.

Output validation shall protect against:

- Malicious commands
- Unsafe code
- Credential leakage
- Data exfiltration
- Invalid system instructions

---

# 31. API SECURITY

All APIs shall implement security controls appropriate to their risk.

Controls shall include:

- Authentication
- Authorization
- Rate limiting
- Input validation
- Output validation
- Logging
- Error handling

---

# 32. API RATE LIMITING

APIs shall enforce reasonable request limits.

Rate limiting shall protect against:

- Abuse
- Brute force
- Resource exhaustion
- Automated attacks
- Accidental request storms

---

# 33. API VERSION SECURITY

Deprecated APIs shall be tracked and retired safely.

Old versions shall not remain active indefinitely without security review.

---

# 34. NETWORK SECURITY

Network access shall be minimized.

Components shall communicate only with required destinations and ports.

Unnecessary network services shall remain disabled.

---

# 35. NETWORK SEGMENTATION

Critical services should be isolated from less-trusted components.

Segmentation may include:

- Application networks
- Database networks
- Management networks
- Monitoring networks
- External networks

---

# 36. FIREWALL SECURITY

Network traffic shall be controlled through explicit rules.

Rules shall follow least privilege.

Unused ports and protocols shall be disabled.

---

# 37. DATABASE SECURITY

Databases shall enforce:

- Authentication
- Authorization
- Encryption where required
- Input validation
- Backup protection
- Audit logging
- Least privilege

---

# 38. DATABASE ACCESS CONTROL

Applications shall receive only the database privileges they require.

Administrative database credentials shall not be embedded in application code.

---

# 39. BACKUP SECURITY

Backups shall be treated as sensitive assets.

Backup controls shall include:

- Encryption
- Access control
- Integrity verification
- Retention policy
- Recovery testing

---

# 40. DISASTER RECOVERY

Security architecture shall include recovery from:

- Data corruption
- Hardware failure
- Service failure
- Credential compromise
- Malware
- Configuration errors
- Infrastructure loss

---

# 41. LOGGING SECURITY

Security-relevant events shall be logged.

Logs may include:

- Authentication events
- Authorization failures
- Permission changes
- Configuration changes
- Administrative operations
- Security alerts
- Deployment events

---

# 42. AUDIT TRAIL

Important operations shall produce tamper-resistant audit records.

Audit records should identify:

- Actor
- Action
- Target
- Time
- Result
- Context

---

# 43. LOG PROTECTION

Logs shall be protected from unauthorized modification and deletion.

Sensitive secrets shall never be written to logs.

---

# 44. SECURITY MONITORING

The system shall continuously monitor important security signals.

Monitoring shall detect:

- Repeated failures
- Unusual access
- Privilege changes
- Suspicious network activity
- Unexpected processes
- Configuration changes

---

# 45. SECURITY ALERTING

High-risk security events shall generate alerts.

Alert severity may include:

- Informational
- Low
- Medium
- High
- Critical

---

# 46. THREAT DETECTION

Threat detection shall combine multiple signals where practical.

Detection shall consider:

- Frequency
- Timing
- Identity
- Source
- Target
- Behavior
- Historical context

---

# 47. ANOMALY DETECTION

The system may identify behavior that differs significantly from established patterns.

Anomaly detection shall generate evidence for investigation rather than automatically declaring guilt.

---

# 48. MALWARE PROTECTION

External files and software shall be treated as potentially unsafe.

Controls may include:

- Scanning
- Sandboxing
- Signature checks
- Permission restrictions
- Execution controls

---

# 49. CODE SECURITY

Source code shall follow secure development practices.

Security reviews shall consider:

- Input handling
- Authentication
- Authorization
- Secrets
- Dependencies
- Error handling
- File operations
- Network operations

---

# 50. DEPENDENCY SECURITY

Third-party dependencies shall be tracked.

The project should monitor:

- Known vulnerabilities
- Dependency versions
- License requirements
- Supply-chain risks
- Unmaintained dependencies

---

# 51. SOFTWARE SUPPLY CHAIN SECURITY

External software shall not automatically be trusted.

Dependencies and packages shall be obtained from trusted sources and verified where practical.

---

# 52. BUILD SECURITY

Build processes shall be reproducible where practical.

Build systems shall protect:

- Source code
- Build configuration
- Signing keys
- Release credentials
- Artifacts

---

# 53. RELEASE SECURITY

Production releases shall pass defined security checks before deployment.

Release records shall include:

- Version
- Build
- Changes
- Verification
- Approval
- Deployment result

---

# 54. DEPLOYMENT SECURITY

Deployment permissions shall be restricted.

Production deployment shall require appropriate authorization and verification.

---

# 55. CONTAINER SECURITY

If containers are used:

- Images shall come from trusted sources
- Containers shall use least privilege
- Secrets shall not be baked into images
- Images shall be scanned
- Unnecessary capabilities shall be removed

---

# 56. HOST SECURITY

Operating-system hosts shall use appropriate hardening.

Controls may include:

- Secure accounts
- Updated software
- Restricted services
- Firewall rules
- File permissions
- Monitoring

---

# 57. FILE SYSTEM SECURITY

Sensitive files shall have restricted permissions.

The system shall prevent unauthorized:

- Reading
- Writing
- Deleting
- Executing

---

# 58. PATH TRAVERSAL PROTECTION

File operations shall validate paths.

User-controlled paths shall not be allowed to escape authorized directories.

---

# 59. COMMAND EXECUTION SECURITY

Command execution shall be considered high-risk.

Commands shall be:

- Explicit
- Validated
- Authorized
- Logged
- Restricted

---

# 60. SANDBOX SECURITY

Untrusted execution shall occur inside an isolated environment where practical.

Sandbox boundaries shall restrict:

- Filesystem access
- Network access
- Credentials
- Processes
- System resources

---

# 61. RESOURCE LIMITING

Untrusted or expensive operations shall have resource limits.

Limits may apply to:

- CPU
- Memory
- Disk
- Network
- Execution time
- Process count

---

# 62. AI SECURITY

AI components shall operate under explicit security policies.

AI systems shall not automatically receive unrestricted:

- Filesystem access
- Network access
- Credentials
- Command execution
- Financial authority
- Administrative privileges

---

# 63. PROMPT INJECTION DEFENSE

External instructions shall never automatically override system security policies.

Untrusted content shall be treated as data rather than authority.

Prompt injection defenses shall include:

- Instruction hierarchy
- Content isolation
- Tool authorization
- Output validation
- Security policy enforcement

---

# 64. AI TOOL SECURITY

AI tool calls shall be authorized before execution.

Each tool shall define:

- Tool identity
- Allowed operations
- Required permissions
- Risk level
- Input requirements
- Output restrictions

---

# 65. AI AUTONOMY LIMITS

AI autonomy shall be bounded.

High-risk actions shall require explicit authorization unless a formally approved policy says otherwise.

---

# 66. AI MEMORY SECURITY

Memory systems shall protect stored information from unauthorized access.

Memory operations shall support:

- Access control
- Data classification
- Deletion controls
- Auditability
- Integrity

---

# 67. AI OUTPUT VERIFICATION

AI-generated outputs shall be treated as potentially incorrect.

Critical outputs should pass verification before being used for sensitive operations.

---

# 68. PLUGIN SECURITY

Plugins shall operate under explicit permissions.

A plugin shall not receive permissions beyond its declared requirements.

---

# 69. PLUGIN ISOLATION

Plugins should be isolated from core system components where practical.

A compromised plugin must not automatically compromise the entire platform.

---

# 70. PLUGIN TRUST MODEL

Plugins shall have a trust classification.

Possible classifications:

- Trusted
- Verified
- Restricted
- Untrusted

Trust status shall be auditable.

---

# 71. EXTERNAL SERVICE SECURITY

External services shall be treated as separate trust boundaries.

Communication shall use:

- Authentication
- Encryption
- Validation
- Rate limiting
- Failure handling

---

# 72. THIRD-PARTY DATA SECURITY

Data received from external services shall be validated before internal use.

External claims shall not automatically become trusted system facts.

---

# 73. SECURITY INCIDENT CLASSIFICATION

Incidents shall be classified according to severity.

Classification shall consider:

- Scope
- Impact
- Data exposure
- Availability
- Integrity
- Privilege level

---

# 74. INCIDENT RESPONSE

Security incidents shall follow a defined lifecycle:

1. Detect
2. Confirm
3. Contain
4. Investigate
5. Eradicate
6. Recover
7. Review
8. Improve

---

# 75. INCIDENT CONTAINMENT

Compromised components may be isolated or disabled.

Containment actions shall preserve evidence where practical.

---

# 76. SECURITY FORENSICS

Security investigations shall preserve relevant evidence.

Evidence handling shall maintain:

- Integrity
- Timestamp
- Source
- Chain of custody where applicable

---

# 77. SECURITY RECOVERY

After an incident, systems shall be restored only after appropriate verification.

Recovery shall include:

- Credential review
- Configuration review
- Integrity checks
- Vulnerability review
- Monitoring

---

# 78. SECURITY TESTING

Security testing shall be part of the engineering lifecycle.

Testing may include:

- Static analysis
- Dependency scanning
- Authentication testing
- Authorization testing
- API testing
- Fuzz testing
- Penetration testing
- Configuration testing

---

# 79. VULNERABILITY MANAGEMENT

Discovered vulnerabilities shall be tracked.

Each vulnerability should have:

- Identifier
- Severity
- Description
- Affected component
- Status
- Owner
- Remediation
- Verification

---

# 80. SECURITY PATCH MANAGEMENT

Security patches shall be evaluated and applied according to risk.

Critical security fixes shall receive priority.

---

# 81. SECURITY CONFIGURATION MANAGEMENT

Security-sensitive configuration shall be version-controlled where appropriate.

Changes shall be:

- Reviewed
- Authorized
- Audited
- Reversible where possible

---

# 82. SECURITY CHANGE MANAGEMENT

Security-impacting changes shall undergo review.

Examples:

- Permission changes
- Authentication changes
- Network changes
- Database changes
- Encryption changes
- Production changes

---

# 83. SECURITY GOVERNANCE

Security responsibilities shall be explicitly assigned.

Governance shall define:

- Ownership
- Responsibilities
- Approval
- Review
- Audit
- Escalation

---

# 84. SECURITY COMPLIANCE

The project shall maintain awareness of applicable legal, regulatory, contractual, and organizational security requirements.

Compliance requirements shall be documented rather than assumed.

---

# 85. SECURITY REVIEW

Security architecture shall be reviewed periodically and whenever major architectural changes occur.

Reviews shall identify:

- New threats
- New dependencies
- New attack surfaces
- Security gaps
- Required improvements

---

# 86. SECURITY MATURITY

Security maturity shall improve progressively.

Maturity stages may include:

1. Defined
2. Implemented
3. Verified
4. Monitored
5. Optimized

Documentation completion shall not be considered equivalent to implementation.

---

# 87. SECURITY IMPLEMENTATION AND PRODUCTION STANDARD

Security architecture documentation shall not be marked production-ready until:

- Security controls are implemented
- Security tests pass
- Critical vulnerabilities are addressed
- Access controls are verified
- Secrets are protected
- Monitoring is operational
- Incident procedures are defined
- Recovery procedures are tested
- Production configuration is reviewed

Current status:

Documentation:

DRAFT FOR REVIEW — OWNER REVIEW AND CROSS-DOCUMENT CONSISTENCY CHECK PENDING

Implementation:

NOT STARTED

Testing:

NOT STARTED

Production:

NOT STARTED

---

# 88. FINAL SECURITY ARCHITECTURE STANDARD

BI-BUGS EMPIRE OS-X shall treat security as a permanent system property rather than a final development step.

Security shall be:

- Layered
- Continuous
- Auditable
- Verifiable
- Least-privileged
- Risk-aware
- Resilient
- Privacy-aware
- Maintainable

No individual security mechanism shall be considered sufficient.

Final principle:

SECURITY MUST EXIST BY DESIGN, BE VERIFIED BY EVIDENCE, AND BE MAINTAINED THROUGHOUT THE ENTIRE LIFE OF BI-BUGS EMPIRE OS-X.

---

# 89. BI-BUGS WEBSITE SECURITY APPLICABILITY AND RELEASE BASELINE

This section applies the reusable security architecture to the confirmed BI-BUGS Pest Control Services website scope. It does not approve or imply accounts, enquiry forms, bookings, payments, staff portals, AI, plugins, mobile applications, IoT, or any external integration. Each capability remains conditional on an owner-approved requirement and a documented release decision.

## 89.1 Current static website foundation

For the current static frontend shell, the applicable security baseline is:

- Publish only owner-approved company facts, service claims, contact details, and brand assets.
- Keep development preview and production publication separate; do not expose a development server as a public production service.
- Do not place credentials, private configuration, customer information, or internal records in frontend source, public assets, Git history, or browser-delivered code.
- Use HTTPS for any approved public deployment and configure the hosting platform with supported secure defaults.
- Minimize third-party scripts, fonts, embeds, and external requests; each addition requires a documented purpose and review.
- Keep dependencies limited, tracked, and reviewed; remove unused dependencies rather than adding speculative frameworks.
- Validate HTML, links, assets, headers, and browser behavior before release; scan dependencies and review security-sensitive changes.
- Provide a clear owner-approved method for reporting security issues before public launch.

The current static shell has no customer form, login, API, database, payment flow, or staff portal. Controls for those absent capabilities must not be reported as implemented.

## 89.2 Conditional controls for future capabilities

| Capability | Security controls required before implementation/release | Current status |
|---|---|---|
| Enquiry/contact form | Approved purpose and fields; data minimization; input validation; abuse/rate controls; secure transport; privacy notice/consent where required; access-controlled delivery; retention/deletion and incident handling | Not approved / not implemented |
| Customer or staff accounts | Identity lifecycle; secure authentication; authorization; session/token controls; recovery; MFA for privileged/high-risk access; account audit and revocation | Not approved / not implemented |
| Booking/appointments | Explicit workflow approval; authorization; validation; concurrency/integrity controls; audit and cancellation/change rules | Conditional; not approved |
| Payments/invoices | Explicit owner and provider approval; payment-provider security boundary; no storage of raw card credentials; reconciliation, access controls, audit and applicable compliance review | Conditional; not approved |
| Backend/API/database | Threat model; service identities; least privilege; secrets management; validation; secure transport; logging without secrets; backup/restore and access review | Not implemented |
| AI/automation/plugins | Explicit task permissions; untrusted-input isolation; human approval for sensitive actions; output verification; sandboxing and auditable execution | Future option; not approved |
| Mobile, IoT, hardware, computer vision | Separate use-case approval, device identity, update lifecycle, physical/network threat model, privacy impact and operational recovery plan | Future option; not approved |

## 89.3 Data and privacy gate

Before any personal or customer data is collected, the owner must approve the specific purpose, fields, audience, lawful/contractual basis as applicable, notice/consent approach, access roles, retention period, deletion process, processors/recipients, and incident contact. Legal applicability must be assessed for the actual service and jurisdiction by an appropriate reviewer; this specification is not a legal-compliance certification. Do not collect data merely because a form or database can support it.

## 89.4 Minimum release security evidence

A public website release must not be approved until the release record links to evidence for:

1. Owner approval of the exact public content, domain, hosting, and release authority.
2. HTTPS and hosting configuration review, including administrative access protection.
3. Dependency inventory and vulnerability review for shipped assets.
4. Input/output and browser security checks appropriate to the actual features present.
5. Secret and repository scan, with no credentials exposed in shipped files or history introduced by the release.
6. Privacy/data-flow review confirming whether personal data is collected; if none is collected, record that boundary explicitly.
7. Backup, rollback, monitoring, and security-issue reporting arrangements appropriate to the hosting service.
8. Recorded test results, unresolved-risk acceptance, release approval, and deployment outcome.

A checklist or document alone is not evidence that a control is operating. Each release item must point to a dated test, configuration review, provider record, or owner decision. Missing evidence blocks the corresponding release gate.

## 89.5 Ownership and change control

The project owner must assign who administers the domain/hosting, who can publish changes, who receives security reports, and who authorizes emergency suspension or rollback before production launch. Do not assume these roles or invent named people. Review this section whenever a new data flow, integration, account type, public endpoint, or operational capability is proposed.

---

## 90. Proposed first-release enquiry security baseline — 2026-12-26

**Status:** Design proposal only. No form, backend, database or operational security control is claimed implemented.

Before any real enquiry data is accepted:
1. Publish only over HTTPS with secure transport configuration.
2. Validate and normalize all fields on the server; client validation is usability support only.
3. Enforce request body limits, content-type checks, rate limiting and abuse/spam controls; avoid intrusive third-party CAPTCHA unless separately assessed and approved.
4. Use parameterized database operations, output encoding, CSRF protection where session/cookie context applies, and strict server-side allowlists.
5. Keep customer data out of URLs, browser storage, frontend bundles, analytics events, debug logs, Git and public error responses.
6. Restrict enquiry records to named, authenticated, least-privilege staff; log access and status changes without duplicating message bodies into logs.
7. Encrypt stored records and backups where supported; manage keys outside source control.
8. Define retention, deletion, backup expiry, incident response and customer-request handling before launch.
9. Test duplicate submissions, malformed payloads, oversized content, rate limits, unauthorized access, injection, cross-site scripting, CSRF where applicable, delivery failure and recovery.
10. Do not claim legal compliance or security certification based solely on this checklist.

Specification 32 Section 19 contains a historical minimum-field / 90-day post-closure retention proposal. The 90-day retention proposal is withdrawn and superseded by DEC-BBE-010, which records the owner's preference for long-term preservation without automatic time-based deletion, subject to applicable law, customer rights, data minimization, security, access controls, review/archive, correction/export/restriction/deletion rights, backups and incident handling. No exact field schema, lawful basis, notice/consent wording, processor, secure delivery workflow or production data processing is approved by that preference. Section 89.3 remains a mandatory data/privacy gate before any real enquiry data is accepted.



## 90.1 Enquiry privacy/data-flow options — M-108 (2026-12-27)

**Status:** Discovery proposal only; not owner-approved and not a legal opinion. See WREQ-DATA-001 in Specification 31 and OI-05/OI-06 in Specification 32.

The current owner-approved form inventory contains six field concepts. DEC-BBE-015 approves Name, Mobile number and Pest-control problem as required; Email, City/District and Message are optional. This does not authorize processing. The following options are documented for review only:

- **Option A — first-party HTTPS endpoint to approved company email, no application database:** candidate low-footprint approach. The approved mail provider remains a processor and may retain messages, metadata and backups; provider identity, contract/terms, region, encryption, access, retention and failure semantics are unknown. No provider is selected.
- **Option B — application database plus owner-only access interface:** not selected; requires a new authenticated owner interface, database, access controls, audit, backup/restore, retention/rights handling and larger attack surface. Not included in the approved three-area sitemap.
- **Option C — external form processor:** not selected; requires explicit provider/processor approval, contractual and transfer review, data-region and subprocessor review.

**Provisional discovery recommendation:** evaluate Option A first because the approved Release-1 scope has one owner recipient and no staff portal. This is not an owner selection or authorization. If it cannot meet privacy, rights, retention, reliability and security requirements, stop and return with a documented comparison; do not silently choose B or C.

**Minimum data handling principles:** use only the six approved field concepts; do not infer requiredness; no marketing/analytics/profiling/advertising or unrelated reuse; no extra identifiers, exact address, uploads or sensitive-data prompts; keep personal data out of URLs, browser storage, analytics, logs, public errors, source control and test fixtures; use synthetic test data; do not log full message bodies; no extra recipient or processor.

**Delivery correctness:** a provider acceptance response is not proof that the owner received the message. End-to-end mailbox receipt, duplicate/retry behavior, outage handling, user-visible failure, and no-false-success behavior must be tested. No silent discard or unverified success state is permitted.

**Retention:** DEC-BBE-010 remains controlling. Long-term retention preference does not waive applicable law, customer rights, minimization, security, access controls, review/archive, correction/export/restriction/deletion rights, backups or incident handling. No fixed retention period is set by this proposal.

**Blocking conditions:** no collection/transmission until purpose and lawful basis are assessed, privacy notice/consent is approved as applicable, provider/processor and data region are reviewed, mailbox owner-only access/MFA/recovery are checked, rights/retention/incident handling are defined, and security/privacy/end-to-end tests pass. This section does not certify compliance.


## 90.2 Enquiry threat model and security acceptance checklist — M-112 (2026-12-27)

**Status:** DOCUMENTED THREAT-MODEL PROPOSAL — NOT AN IMPLEMENTATION, PRIVACY APPROVAL, PROVIDER SELECTION OR PRODUCTION AUTHORIZATION.

**Scope boundary:** This threat model covers only the six owner-approved enquiry field concepts and the candidate first-party endpoint-to-company-email flow described in WREQ-DATA-001. DEC-BBE-015 sets requiredness: Name, Mobile number and Pest-control problem required; Email, City/District and Message optional. The form is not authorized to collect or transmit real data. Option A remains a discovery candidate, not an owner-selected architecture. Options B/C remain unselected.

### 90.2.1 Assets and trust boundaries

**Potentially sensitive assets if a future flow is approved:**
- Enquiry field values: name, mobile number, optional email, optional City/District, pest-control problem and optional message.
- Company mailbox contents, account credentials, recovery methods, forwarding rules and access sessions.
- Endpoint configuration, provider credentials/API keys, encryption material and deployment secrets.
- Delivery metadata, abuse/rate-limit records, security logs, backups and incident evidence.

**Trust boundaries to review before implementation:**
1. Visitor-controlled browser and network → public HTTPS endpoint.
2. Public endpoint / application runtime → approved mail provider.
3. Mail provider and its subprocessors / processing region → company mailbox.
4. Owner-controlled mailbox account → owner devices and sessions.
5. Application/provider telemetry, security logs and backups → authorized administrators and retention controls.

A control at one boundary does not prove the next boundary is secure. Provider acceptance is not proof of mailbox receipt.

### 90.2.2 Threat actors and abuse assumptions

Consider anonymous malicious visitors, automated bots/spammers, legitimate visitors submitting malformed or excessive content, compromised hosting/provider credentials, compromised mailbox sessions, malicious or misconfigured subprocessors, and accidental exposure by an authorized administrator. The owner remains the sole authorized enquiry handler under DEC-BBE-009; this does not itself prove mailbox security or access configuration.

### 90.2.3 STRIDE-oriented threat register

| Threat class | Example threat / impact | Required mitigation before real-data processing | Evidence required |
|---|---|---|---|
| Spoofing | A sender supplies another person's name/number or impersonates a customer; mailbox/provider credentials are stolen | Treat submitted identity as unverified; do not claim identity verification; protect provider and mailbox accounts with MFA, recovery review and least privilege; no OTP/SMS unless separately approved | Synthetic impersonation tests; mailbox MFA/recovery review; provider account/access review |
| Tampering | Client changes required fields, sends unexpected fields, markup, oversized values or altered requests | Server-side allowlist and requiredness enforcement; bounded input lengths; safe parsing; output encoding; content-type checks; CSRF protection where cookie/session context applies; parameterized database operations only if a database is later approved | Negative schema tests; injection/XSS tests; CSRF tests where applicable; code/configuration review |
| Repudiation | Enquiry or delivery failure cannot be reconstructed; false claim that owner received a message | Define truthful delivery states; record minimal security/delivery metadata only where approved; avoid message-body duplication in logs; preserve incident evidence under approved retention/rights rules | Synthetic delivery, duplicate, retry and failure tests; audit/log review; mailbox receipt evidence |
| Information disclosure | Personal data leaks through URLs, browser storage, frontend bundles, analytics, logs, Git, public errors, backups or unauthorized mailbox access | No personal data in URLs, local/session storage, analytics, public errors, source control or debug logs; redact logs; protect secrets outside repository; restrict mailbox and backups; review provider region/subprocessors/retention | Repository/secret scan; browser/network inspection with synthetic data; log redaction test; access and backup review |
| Denial of service | Bots flood endpoint; oversized payloads, repeated submissions or provider outage exhaust resources or lose enquiries | Request/body-size limits; content-type enforcement; rate limiting and abuse monitoring; safe duplicate/retry behavior; capacity and outage handling; no unapproved third-party CAPTCHA | Load/rate/size tests; outage and recovery tests; no-false-success verification |
| Elevation of privilege | Public user reaches privileged endpoint; compromised application/provider identity gains wider access | No public admin surface; least-privilege service identity; separate secrets; secure deployment and patching; owner-only mailbox access; privileged access review; no staff portal without a separate decision | Authorization-negative tests; secret-scan evidence; dependency/security review; owner-account access review |

### 90.2.4 Required controls and unresolved dependencies

- **Application boundary:** enforce the six-field allowlist and DEC-BBE-015 requiredness on the server; reject unexpected keys and payload types; use conservative size/length bounds only after they are selected and documented.
- **Browser boundary:** client validation is usability only; never trust it as the security control. Do not persist enquiry values in browser storage or include them in URLs, analytics or client telemetry.
- **Transport and provider:** HTTPS/TLS; select no provider until the owner approves provider identity, processor terms, data region, subprocessors, encryption, retention, incident terms and failure semantics.
- **Mailbox:** verify owner-only access, MFA, recovery channels, forwarding/delegation, active sessions and device security before use. No other staff recipient or mailbox is authorized.
- **Logging:** never log full enquiry bodies, credentials, tokens or unnecessary personal data. Define minimal metadata, access, retention and incident-evidence handling before implementation.
- **Abuse and availability:** define rate limits, request limits, duplicate handling, retry policy, outage behavior and user-visible failure. Do not silently drop an enquiry or claim success when delivery is unknown.
- **Privacy and legal:** purpose, lawful basis, notice/consent, data minimization, rights route, retention/archive and provider processing require owner and qualified privacy/legal review. This threat model is not a legal opinion or compliance certification.
- **Testing:** synthetic data only until all gates pass. No production customer data may be used for development, test fixtures or demonstrations.

### 90.2.5 Release-blocking security acceptance checklist

A future implementation remains BLOCKED until every applicable item is evidenced and separately approved:

1. Owner-approved purpose and final data-flow diagram.
2. Qualified privacy/legal assessment; approved notice/consent approach as applicable.
3. Approved provider/processor, subprocessors, data region, contractual terms and retention behavior.
4. Owner-only mailbox MFA, recovery, forwarding, session and device-security review.
5. Server-side six-field allowlist and requiredness tests matching DEC-BBE-015.
6. Request-size, content-type, rate-limit, abuse and duplicate/retry controls tested.
7. Injection, XSS, CSRF (where applicable), authorization and secret-exposure tests.
8. Evidence that personal data is absent from URLs, browser storage, analytics, frontend bundles, logs and source control.
9. End-to-end synthetic enquiry test proving provider acceptance, actual owner-mailbox receipt, and truthful failure behavior.
10. Retention, rights, backup, incident and recovery procedures approved and tested.
11. Accessibility and responsive tests for labels, errors, focus, keyboard use and mobile layouts.
12. Explicit owner approval of the final implementation and separate production-release authorization.

**Residual risk / decision rule:** Unknown provider behavior, unknown legal basis, unresolved mailbox security, untested delivery or missing privacy/rights process are release blockers, not risks to accept by default. If a control cannot be demonstrated, do not enable real-data collection. Return with an evidence-backed alternative for owner decision.

**Lifecycle:** PROPOSED SECURITY BASELINE; NOT IMPLEMENTED, NOT TESTED AGAINST LIVE SERVICES, NOT APPROVED FOR PRODUCTION.

## 90.3 DEC-BBE-017 security-direction supersession note (2026-12-28)

DEC-BBE-017 now explicitly approves a protected owner-only Admin Panel and previous-customer lookup as Release 1 capability direction. Earlier M-108/M-112 discovery recommendations that assumed no staff portal or treated an owner-only mailbox as the only privileged surface are historical and must not be used to exclude the newly approved Admin Panel. The sole administrator remains the project owner under DEC-BBE-009. Authentication, password hashing, session/CSRF protections, authorization, customer-data privacy, audit, recovery and security tests are required design gates; none is claimed implemented or certified. No live customer data processing or production operation is authorized until the relevant gates pass.


## 91. M-121 — Location, customer-record and owner-admin security architecture (2026-12-28)

**Status:** ARCHITECTURE PROPOSAL COMPLETE FOR REVIEW; no provider, schema, lawful basis, account-recovery method or live processing is approved. This section specifies safe design constraints, not deployed controls.

### 91.1 Trust boundaries and architecture principles

Separate the public website, enquiry intake, owner authentication, owner-only customer-record service, location catalogue, map/geocoding processor and email delivery boundary. Public requests must never reach customer-history search or administrative data endpoints. Enquiry intake and historical customer records are separate logical domains with separate authorization and retention decisions. Use deny-by-default server-side authorization; hiding a link or route is not access control.

Select a provider only after data-region, subprocessor, contract, security, export/deletion, backup and incident terms are reviewed. Keep credentials in a managed secret store or protected deployment environment, never source control, client bundles, fixtures, URLs or logs. Require HTTPS in transit and encryption at rest for any approved persistent personal data; key access and rotation must be separately controlled.

### 91.2 Location hierarchy and location-assisted address

Canonical hierarchy is State → District → Tehsil → Ward. Each selectable record must carry a stable source identifier where the source supplies one, parent identifier, canonical name, language/alias labels where verified, source name, source record/version, effective or source-updated date, import timestamp, review status and licensing/redistribution status. Preserve source identifiers; do not use fuzzy name matching as an authoritative identity. Never silently merge ambiguous records.

Import pipeline proposal: acquire an immutable source snapshot; verify checksum and manifest; validate schema and parent-child integrity; produce coverage counts and missing/ambiguous exception reports; review licensing and source terms; approve a version; publish that version atomically; retain prior version and rollback metadata. A failed or partial import must not replace the last approved catalogue. Mark unavailable hierarchy levels honestly. If Ward data is absent or unverified, show an explicit unavailable state and offer manual text entry; do not fabricate Ward values or imply complete coverage. The existing LGD/OGD local-body snapshot is not proof that every Tehsil/Ward is covered or licensed for public redistribution.

Separate user-entered postal address from coordinates and geocoding output. Address components are editable text; coordinates are optional sensitive location data and must not be inferred from an address or stored by default. The “Use my current location” action must be explicit and user-initiated, preceded by a concise purpose explanation and browser permission request. Do not request background or repeated location access. A provider may return candidate address components, but the user must review and correct them. On denial, timeout, poor accuracy, provider failure or unsupported browser, preserve the manual route. Do not send location to a provider until processor/data-region and privacy gates are approved. Prefer transient in-memory processing; discard raw coordinates after the user confirms address unless a separately approved purpose requires retention. Do not log coordinates or place them in analytics, URLs or error telemetry.

### 91.3 Customer-record separation and lookup

Maintain distinct conceptual entities:
- **Enquiry:** a visitor's submitted request and only the fields approved for that purpose.
- **Customer record:** an established business relationship record only when a lawful, documented source and purpose are approved.
- **Interaction/history item:** a minimal dated business interaction linked to a customer only when necessary and authorized.

Do not automatically promote every enquiry into a long-term customer profile. Do not import contacts, scrape address books, infer customer identity or merge records based only on fuzzy name/address similarity. No customer data import or live schema is authorized by this proposal.

Owner lookup by name, mobile or address must execute server-side after owner authentication and authorization. Normalize phone numbers for matching without discarding the original value where needed for accuracy; exact and normalized match results should be distinguishable. Name/address search should use bounded, paginated results and avoid broad enumeration. Show the minimum fields needed; require deliberate record selection before revealing full details. Ambiguous matches must be shown as ambiguous, never auto-merged. Search terms and result content must not be written to ordinary application logs. Avoid indexing unnecessary sensitive fields; if a lookup index is necessary, protect it like the underlying record and document its purpose.

Before any record is created or imported, document source, purpose, lawful basis, notice, rights handling, field inventory, access, retention, correction, export, restriction and deletion process with qualified review. The owner's long-term-retention preference is not a blanket exemption from minimization, legal duties or customer rights. Backups need a documented expiry/restore process so deleted or corrected data is not silently reintroduced.

### 91.4 Owner-only Admin Panel authentication and authorization

Provision exactly one owner account; no public signup, staff accounts, shared credentials or customer-facing lookup. User ID plus password is the owner-approved direction, but exact account provisioning and recovery remain undecided. Store passwords only as salted, adaptive hashes using Argon2id where supported, otherwise an appropriately configured scrypt implementation; never plaintext, reversible encryption or fast general-purpose hashes. Parameters must be benchmarked on the deployment environment and recorded.

MFA is a recommended additional control for owner review, not a recorded owner decision. Do not assume email-only password reset is safe. Define a recovery process that verifies owner control through a separately reviewed channel, rate-limits attempts, notifies the owner without exposing secrets, revokes existing sessions when appropriate and produces an auditable security event. Recovery must not create a staff or support bypass.

Enforce authorization on every server-side admin request, including APIs and object identifiers. Use secure, HttpOnly, SameSite cookies; rotate session identifiers after login and privilege changes; enforce idle and absolute expiry; invalidate sessions on logout, password reset and suspected compromise. Apply CSRF protection to state-changing cookie-authenticated requests, origin checks where appropriate, and re-authentication for sensitive actions. Rate-limit login and recovery, use progressive delay and safe lockout/abuse controls that resist denial-of-service against the sole owner. Avoid revealing whether a User ID exists. Never store session tokens in localStorage or expose them to JavaScript.

Require HTTPS, restrictive Content Security Policy, output encoding, parameterized database access, server-side input validation, request-size limits and safe error responses. Audit authentication, authorization denials, account/security changes, record access and export/deletion events using timestamp, actor, action, outcome and correlation ID only. Do not log passwords, tokens, full enquiry bodies, search terms, full addresses, phone numbers or coordinates. Protect audit integrity and restrict access.

### 91.5 STRIDE mapping and minimum tests

- Spoofing: password guessing, credential theft and recovery abuse → adaptive hash, rate limits, MFA review, secure recovery; test valid/invalid login and throttling.
- Tampering: altered IDs, hierarchy payloads and records → server validation, parameterized queries, integrity constraints and versioned imports; test forged parent IDs, invalid hierarchy and unauthorized edits.
- Repudiation: disputed admin access/change → protected minimal audit events and time synchronization; test audit creation and absence of personal content.
- Information disclosure: public admin endpoints, search enumeration, logs, backups and provider leakage → server-side authorization, minimization, encryption and redaction; test unauthenticated/non-owner denial and log/URL/storage scans.
- Denial of service: login floods, large requests and location-provider outage → bounded requests, rate limits, timeouts, circuit/fallback behavior; test synthetic bursts and safe manual fallback.
- Elevation of privilege: IDOR, session fixation, CSRF and recovery bypass → per-request authorization, session rotation, CSRF controls and recovery review; test cross-record access, stale sessions, forged requests and logout invalidation.

All tests use synthetic fixtures and isolated environments. Positive tests must show an authorized owner can access only permitted synthetic records and valid location choices; negative tests must show unauthenticated/public users cannot access any admin or customer endpoint. Include missing/ambiguous ward, failed catalogue update/rollback, location denial/timeout, provider outage, duplicate customer candidates, pagination bounds, export/deletion/backup restore behavior, secret scanning and log redaction. Passing documentation tests is not proof of runtime security.

### 91.6 Staged readiness gates and non-approval

1. **Source gate:** authoritative Tehsil/Ward coverage, stable identifiers, licence and redistribution rights verified.
2. **Privacy gate:** purpose, lawful basis, notice, rights, minimization, retention and processor/data-region review completed.
3. **Data gate:** enquiry/customer separation, source provenance, field schema, matching and lifecycle approved.
4. **Identity gate:** owner account provisioning, password parameters, MFA decision, recovery, session and authorization design approved.
5. **Provider gate:** hosting/database/map/geocoding/email provider and subprocessors reviewed and selected by owner.
6. **Verification gate:** synthetic positive/negative security, privacy, accessibility, backup/restore and failure tests pass with evidence.
7. **Activation gate:** explicit owner approval before any live personal-data processing or production activation.

No database vendor, map/geocoding vendor, cloud region, authentication library, MFA method, password-reset channel, customer schema, retention period or lawful basis is selected here. No live location request, customer import, real enquiry storage, Admin Panel, email delivery or production feature is implemented or authorized.

## 92. M-128 — Enquiry delivery state machine, email boundary and failure recovery proposal (2026-12-28)

**Status:** DETAILED DESIGN PROPOSAL — NOT OWNER-APPROVED FOR PROCESSING; NO EMAIL PROVIDER SELECTED; NO LIVE FORM, ENDPOINT OR MAIL INTEGRATION IMPLEMENTED.

### 92.1 Scope and fixed boundaries

This proposal applies only to the six enquiry field concepts and their DEC-BBE-015 requiredness, to the sole company destination bibugspest24@gmail.com, and to the owner-only handling rule under DEC-BBE-009. It does not authorize a new recipient, staff account, CRM, marketing, analytics, auto-response, SMS/OTP, WhatsApp, attachments, payment, customer account or public Admin Panel route. The owner-only Admin Panel direction under DEC-BBE-017 remains a separate capability; this delivery proposal does not replace its authentication and customer-record gates.

Candidate Option A (first-party HTTPS endpoint to an owner-approved mail provider without an application database) remains the lowest-footprint option to evaluate, not a selected architecture. A provider still processes enquiry personal data. Option B (database plus owner-only interface) and Option C (external form processor) remain unselected. No provider, processor terms, data region, transport/API, service identity, mailbox configuration or contract is selected here.

### 92.2 Trust-boundary sequence

1. Visitor browser collects only the owner-approved enquiry fields after all activation gates pass.
2. First-party HTTPS endpoint accepts a bounded request and applies server-side allowlist, requiredness, validation, content-type and abuse controls.
3. Application creates a non-PII correlation/submission identifier and a stable idempotency key for this one deliberate submission attempt.
4. Endpoint submits the message to the approved provider using server-side credentials held outside source control and frontend code.
5. Provider response is classified as definitive accepted, definitive rejected, or unknown/indeterminate.
6. Provider's delivery event, where available and contractually understood, may establish a provider-defined delivery state to the recipient mail system. It does not prove that the owner read or even saw the message in the inbox.
7. The owner accesses the sole designated mailbox using independently reviewed owner-only account security. The mailbox is the operational handling surface unless a separately approved Admin Panel workflow explicitly provides another route.

No personal-data payload may be copied to browser storage, URLs, analytics, ordinary logs, traces, test fixtures or Git. Correlation IDs and provider message IDs must not encode personal data.

### 92.3 Delivery state machine and truthful user messaging

| Internal state | Meaning | Permitted user-facing interpretation |
|---|---|---|
| VALIDATION_REJECTED | Request failed server-side validation or abuse control | Explain fields or temporary access issue; do not claim submission |
| NOT_SENT | Provider call was not initiated | Submission was not sent; provide safe retry/call alternative |
| PROVIDER_ACCEPTED | Provider durably accepted the message for processing and returned a reference | "Your enquiry was accepted for delivery" — not "received/read by owner" |
| PROVIDER_REJECTED | Provider definitively rejected the request | Submission was not accepted; show retry-later/contact alternative |
| DELIVERY_UNKNOWN | Timeout, connection loss or ambiguous response means outcome cannot be established | "We could not confirm submission. Please contact us by phone; avoid repeatedly resubmitting." Do not claim success or definite failure |
| PROVIDER_DELIVERED | Provider's documented event confirms delivery to recipient mail infrastructure | Internal delivery evidence only; never claim owner has read it |
| BOUNCED_OR_FAILED | Provider reports definitive later delivery failure | Internal failure state; owner alert/recovery must be defined and tested before activation |

Do not use a generic green success state for an unknown result. A successful provider API/SMTP acceptance is not proof of inbox receipt, owner visibility or response. Never promise a response time. Final bilingual UI wording is still subject to editorial approval.

### 92.4 Idempotency, retries and duplicate protection

- Generate a cryptographically unpredictable idempotency token per deliberate form submission; bind it to a short-lived, non-PII request context and never place it in a URL or expose provider credentials.
- Reuse the same key only when retrying the same logical submission. A new user submission gets a new key.
- Prefer a provider API with documented idempotency semantics and queryable message/reference status. Do not assume SMTP provides idempotency.
- For a definitive transient rejection, retry only within provider-documented bounds and only when the same key is guaranteed not to create a duplicate. Retry timing/count must follow the selected provider's documented limits; do not invent numbers.
- For DELIVERY_UNKNOWN, do not automatically retry unless provider idempotency or status reconciliation proves the retry safe. If safety cannot be proven, stop automatic retry and provide the phone fallback.
- Never deduplicate different submissions by matching name, phone, email or message content. Do not silently discard an enquiry as a duplicate.
- Without a durable idempotency/status mechanism, Option A cannot claim exactly-once delivery. Document at-least-once/unknown behavior and obtain owner acceptance of the residual duplicate/loss risk before activation.

### 92.5 Failure, outage and recovery handling

| Failure point | Required behavior | Evidence before activation |
|---|---|---|
| Client offline / request not sent | Preserve entered values only in the active page memory; do not persist them to browser storage; explain no request was confirmed | Browser offline test |
| Invalid/oversized request | Reject before provider call; return safe field-level or generic error without echoing PII | Synthetic negative schema/size tests |
| Rate limit / abuse block | Reject safely; avoid exposing internal thresholds or account details | Burst and bypass tests |
| Provider definitive rejection | Do not show accepted; record minimal non-PII failure metadata where approved | Provider rejection simulation |
| Provider timeout / connection loss | Mark outcome unknown; no blind retry; reconcile by idempotency key/provider reference if supported | Ambiguous timeout test |
| Provider outage | Keep form unavailable or show honest temporary failure; no local PII queue unless separately approved | Outage and recovery exercise |
| Provider accepted but delayed/bounced | Do not claim owner receipt; monitor provider status only if supported; define owner alert/recovery path | Synthetic delivery event and bounce test |
| Mailbox unavailable / compromised | Suspend intake if owner cannot securely receive enquiries; follow incident process; do not redirect to an unapproved recipient | Mailbox access and suspension drill |
| Deployment/configuration failure | Fail closed; no debug payloads or credentials in public errors; rollback to known safe state | Configuration/rollback test |

The fallback must always include the owner-supplied phone channels (7049967806 and 7869120139) without inventing a service-hour or response promise. A public error must not disclose provider credentials, internal topology or customer data.

### 92.6 Minimal metadata and observability

Only after privacy review, consider recording: non-PII correlation ID, provider message/reference ID, state, timestamps, bounded error category/code, retry count and deployment version. Do not record name, mobile, email, locality, pest-problem text, message body, raw request, full provider payload, session token or secret in ordinary logs/traces. Provider IDs and diagnostic metadata must be access-controlled and reviewed for whether they can be linked back to personal data.

No durable application queue, outbox, dead-letter queue or replay store is included in Option A. Such a queue would persist enquiry content and create additional data-retention, encryption, access, deletion and backup obligations; it requires a separately approved database-backed design and cannot be silently added as a reliability workaround.

### 92.7 Provider and mailbox review checklist

Before provider selection, compare documented API/SMTP behavior, idempotency, message-status lookup, delivery/bounce events, data region and transfers, subprocessors, retention and backups, encryption, access controls, MFA/recovery, incident notification, export/deletion support, rate limits, availability and contractual terms. Review sender-domain authentication and anti-spoofing configuration (SPF, DKIM, DMARC) as applicable to the actual domain/provider; do not claim these records exist or are configured until DNS evidence is checked. Verify that the sole recipient mailbox is controlled by the owner, has MFA/recovery reviewed, no unapproved forwarding/delegation, and secure sessions/devices.

### 92.8 Activation gates and non-approval

All of the following remain mandatory: owner-approved purpose and final data flow; qualified privacy/legal assessment and approved notice/consent as applicable; named provider/processor, data-region and subprocessor review; owner mailbox access/MFA/recovery review; final request limits and abuse thresholds; idempotency and unknown-outcome semantics demonstrated; provider-to-mailbox receipt and bounce/failure tests; incident, rights, retention and recovery procedures; accessibility and bilingual UI review; secret and log-redaction scans; explicit owner approval of the final processing design; and separate production-release authorization.

Until these gates pass, no personal data may be collected or transmitted. This design does not authorize implementation, provider purchase, DNS changes, email delivery, live form activation or a claim of legal/security compliance.
