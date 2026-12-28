# 09 — DATABASE ARCHITECTURE

**Specification status:** REVIEWED — OWNER ACCEPTANCE PENDING
**Implementation status:** NOT STARTED
**Testing status:** NOT RUN
**Production status:** NOT VERIFIED

## 1. Purpose

The Database Architecture Specification defines the authoritative architecture
for persistent data within BI-BUGS EMPIRE OS X.

Its purpose is to establish:

- data ownership
- storage boundaries
- schema organization
- relationships
- integrity
- security
- migrations
- backup
- recovery
- performance
- scalability
- auditability
- lifecycle management

The database architecture MUST remain understandable, verifiable, secure,
and evolvable.

---

## 2. Architectural Authority

This specification operates under:

- 01_PROJECT_VISION.md
- 02_ENGINEERING_CONSTITUTION.md
- 03_MASTER_BLUEPRINT.md
- 06_ENGINEERING_RULES.md
- 07_PROJECT_STRUCTURE.md
- 08_FOLDER_ARCHITECTURE.md

Where conflicts exist, higher-level constitutional and architectural rules
take precedence.

---

## 3. Database Architecture Principle

The database is a controlled system of record.

Persistent data MUST have:

- defined ownership
- defined purpose
- defined lifecycle
- defined access boundary
- defined integrity requirements
- defined security classification
- defined recovery expectations

The database MUST NOT become an uncontrolled storage area.

---

## 4. Data Ownership

Every important dataset MUST have an identifiable owner.

Ownership includes responsibility for:

- schema
- validation
- access
- modification
- retention
- deletion
- backup
- migration
- recovery
- security

Ownership MUST remain documented.

---

## 5. Source of Truth

Every important piece of persistent information MUST have a defined source
of truth.

Duplicate copies MAY exist for:

- caching
- indexing
- analytics
- synchronization
- backup
- replication

However, derived copies MUST NOT silently become authoritative.

---

## 6. Data Domains

The database SHOULD be organized around logical data domains.

**BI-BUGS scope boundary:** The domains below are an architecture catalogue, not an approved first-release schema. For this project, only data required by an owner-approved BI-BUGS website/business requirement may be designed or implemented. Booking, payment, invoice, inventory, device, AI knowledge, and AI memory domains remain conditional/future options unless separately approved. The Master Blueprint (`03_MASTER_BLUEPRINT.md`) and accepted scope decisions control feature inclusion.

Possible domains include:

- users
- authentication
- authorization
- customers
- businesses
- services
- bookings
- payments
- invoices
- inventory
- devices
- AI knowledge
- AI memory
- audit
- configuration
- analytics

Actual domains MUST be based on verified product requirements.

---

## 7. Schema Boundary

Schemas MUST represent clear logical boundaries.

A schema SHOULD group related data based on:

- ownership
- security
- lifecycle
- business responsibility
- access patterns

Schemas MUST NOT be created merely for cosmetic organization.

---

## 8. Table Responsibility

Every table MUST have one primary responsibility.

A table SHOULD NOT combine unrelated concepts.

Each table SHOULD have:

- clear name
- clear purpose
- primary key
- ownership
- lifecycle expectations
- indexes where required
- constraints
- documentation

---

## 9. Primary Keys

Every persistent entity MUST have a stable primary identifier.

Primary keys SHOULD be:

- unique
- non-null
- stable
- non-reusable

Identifiers MUST NOT depend on mutable business properties.

---

## 10. Foreign Keys

Relationships between persistent entities SHOULD use explicit foreign-key
constraints where supported and appropriate.

Foreign keys MUST preserve referential integrity.

Deleting a parent record MUST have a deliberate relationship policy such as:

- restrict
- cascade
- soft-delete relationship
- archival

Implicit orphaning MUST be avoided.

---

## 11. Data Types

Database columns MUST use appropriate data types.

Data types SHOULD reflect:

- semantic meaning
- expected range
- precision
- storage requirements
- query requirements

Strings MUST NOT be used as universal replacements for structured types
when stronger types are available.

---

## 12. Nullability

Nullability MUST be intentional.

A nullable field MUST have a defined semantic meaning.

The system MUST distinguish between:

- unknown
- not applicable
- unavailable
- empty
- false
- zero

These states MUST NOT be conflated without justification.

---

## 13. Constraints

Database constraints SHOULD enforce important invariants.

Possible constraints include:

- primary keys
- foreign keys
- unique constraints
- check constraints
- not-null constraints

Critical integrity rules SHOULD be enforced at the database boundary rather
than relying exclusively on application code.

---

## 14. Unique Data

Values that must be unique MUST have database-level uniqueness enforcement
where practical.

Application-side uniqueness checks alone MUST NOT be considered sufficient
when concurrent writes are possible.

---

## 15. Transactions

Operations requiring atomic consistency MUST use transactions.

A transaction SHOULD define:

- required operations
- consistency boundary
- rollback behavior
- failure behavior

Transactions MUST remain appropriately scoped.

Long-running transactions SHOULD be avoided unless explicitly justified.

---

## 16. Concurrency

The database architecture MUST account for concurrent operations.

Concurrency controls MAY include:

- transactions
- locking
- optimistic concurrency
- version fields
- unique constraints
- isolation levels

Race conditions MUST be identified and tested for critical workflows.

---

## 17. Consistency

Data consistency MUST be defined according to the responsibility of each
domain.

The architecture MAY use:

- strong consistency
- eventual consistency
- transactional consistency
- asynchronous synchronization

Consistency choices MUST be explicit for important workflows.

---

## 18. Normalization

Relational data SHOULD be normalized sufficiently to reduce unnecessary
duplication and update anomalies.

Denormalization MAY be introduced for:

- performance
- reporting
- analytics
- caching
- read optimization

Denormalization MUST have a documented reason.

---

## 19. Derived Data

Derived data MAY be stored when recomputation is expensive or operationally
useful.

Derived data MUST identify:

- source data
- generation process
- freshness expectations
- invalidation strategy
- rebuild strategy

Derived data MUST NOT be mistaken for the authoritative source.

---

## 20. Data Classification

Persistent data MUST be classified according to sensitivity.

Possible classifications include:

- public
- internal
- confidential
- sensitive
- highly sensitive

Classification MUST determine appropriate access, storage, logging, backup,
and retention controls.

## 21. Access Control

Database access MUST follow least-privilege principles.

Access SHOULD be granted according to:

- service
- role
- operation
- data sensitivity
- environment

Applications MUST NOT receive unnecessary database privileges.

---

## 22. Read Access

Read access MUST be explicitly defined.

A service SHOULD access only the data required for its responsibility.

Sensitive datasets MUST require appropriate authorization.

Unnecessary broad read access MUST be avoided.

---

## 23. Write Access

Write access MUST be more restricted than ordinary read access.

Services MUST NOT receive write access unless required.

Critical writes SHOULD be auditable.

Destructive writes SHOULD require additional safeguards.

---

## 24. Delete Access

Delete operations MUST be controlled.

Important data SHOULD use deliberate deletion strategies such as:

- soft deletion
- archival
- restricted deletion
- retention-based deletion

Permanent deletion MUST NOT occur accidentally.

---

## 25. Sensitive Data

Sensitive data MUST receive stronger protection.

Sensitive data MAY include:

- credentials
- authentication data
- payment information
- private customer information
- security information
- confidential business data
- private AI memory

Sensitive data MUST NOT be unnecessarily exposed through logs or APIs.

---

## 26. Credential Storage

Passwords MUST NOT be stored as plaintext.

Authentication secrets MUST use approved secure mechanisms.

Database credentials MUST be provided through protected configuration or
secret-management systems.

Credentials MUST NOT be committed to Git.

---

## 27. Encryption

Sensitive data SHOULD be encrypted where appropriate.

Encryption requirements MAY apply to:

- data at rest
- data in transit
- backups
- sensitive fields

Encryption keys MUST be managed separately from protected data whenever
practical.

---

## 28. Audit Data

Important database operations SHOULD produce audit records.

Audit information MAY include:

- actor
- operation
- target
- timestamp
- result
- request identifier
- relevant context

Audit records MUST be protected from unauthorized modification.

---

## 29. Timestamps

Important persistent entities SHOULD maintain appropriate timestamps.

Common timestamps include:

- created_at
- updated_at
- deleted_at
- verified_at

Timestamp semantics MUST be documented.

Timezone handling MUST be deterministic.

---

## 30. Versioning

Entities requiring concurrency or historical tracking SHOULD use version
information.

Versioning MAY support:

- optimistic locking
- change detection
- synchronization
- audit
- historical reconstruction

---

## 31. Soft Deletion

Soft deletion MAY be used where records must remain recoverable or auditable.

Soft-deleted records MUST have clearly defined visibility rules.

Queries MUST NOT accidentally expose deleted records when they should be
hidden.

---

## 32. Hard Deletion

Permanent deletion MUST follow documented retention and authorization rules.

Hard deletion SHOULD require:

- valid reason
- authorized actor
- dependency analysis
- auditability
- recovery consideration

---

## 33. Archival

Data that is no longer operationally active MAY be archived.

Archival MUST define:

- archive location
- retention
- access
- restoration
- security
- deletion policy

Archived data MUST remain distinguishable from active data.

---

## 34. Retention

Every important persistent data category SHOULD have a retention policy.

Retention MAY depend on:

- business requirements
- legal requirements
- security requirements
- operational requirements
- user requirements

Data MUST NOT be retained indefinitely without justification.

---

## 35. Backup Architecture

Critical databases MUST have a backup strategy.

Backup strategy SHOULD define:

- frequency
- retention
- storage
- encryption
- isolation
- verification
- restoration procedure

---

## 36. Backup Verification

Backups MUST be periodically verified.

A successful backup operation MUST NOT automatically be considered a
successful recovery capability.

Restoration tests SHOULD verify:

- integrity
- completeness
- usability
- expected recovery time

---

## 37. Disaster Recovery

Critical database systems MUST have disaster-recovery planning.

Recovery planning SHOULD define:

- recovery point objective
- recovery time objective
- backup source
- restoration procedure
- dependencies
- validation

---

## 38. Migration Architecture

All schema changes MUST be represented through controlled migrations.

Migrations MUST be:

- ordered
- reproducible
- versioned
- reviewable
- testable

Manual undocumented schema changes MUST be avoided.

---

## 39. Migration Safety

Production migrations MUST consider:

- existing data
- backward compatibility
- downtime
- locking
- rollback
- partial failure

Destructive migrations MUST receive additional review.

---

## 40. Backward Compatibility

Database changes SHOULD preserve compatibility where practical.

Breaking changes MUST identify affected:

- services
- APIs
- applications
- reports
- integrations
- jobs

Migration plans MUST be documented.

---

## 41. Indexing

Indexes SHOULD be created according to actual query requirements.

Indexes MAY improve:

- lookup speed
- filtering
- joins
- sorting
- uniqueness

Indexes MUST NOT be added without considering write and storage costs.

---

## 42. Query Performance

Important database queries SHOULD be measurable.

Performance analysis MAY use:

- query plans
- execution time
- indexes
- row counts
- workload measurements

Optimization MUST be evidence-based.

---

## 43. Pagination

Large datasets MUST NOT be loaded unnecessarily into application memory.

APIs and services SHOULD use controlled pagination.

Pagination strategy MAY include:

- offset pagination
- cursor pagination
- keyset pagination

The chosen strategy SHOULD match workload requirements.

---

## 44. Large Data

Large datasets MUST have explicit storage and query considerations.

Architecture SHOULD consider:

- partitioning
- archival
- indexing
- compression
- batching
- asynchronous processing

---

## 45. Connection Management

Applications MUST manage database connections safely.

Connection pools SHOULD have controlled:

- maximum connections
- minimum connections
- timeout
- idle behavior
- retry behavior

Connection leaks MUST be detected and prevented.

---

## 46. Database Availability

Critical database services SHOULD define availability expectations.

Availability architecture MAY use:

- replication
- failover
- managed services
- clustering
- health checks

Availability decisions MUST consider actual business requirements.

---

## 47. Replication

Replication MAY be used for:

- high availability
- read scaling
- disaster recovery
- geographic distribution

Replication MUST define:

- source
- target
- consistency
- lag expectations
- failure behavior

---

## 48. Caching

Caching MAY reduce database load.

Cached data MUST define:

- source of truth
- expiration
- invalidation
- consistency expectations

Cache data MUST NOT silently replace authoritative persistence.

---

## 49. Database Events

Database events MAY be used when they provide clear architectural value.

Events SHOULD identify:

- source
- event type
- timestamp
- payload
- consumers
- delivery guarantees

Event-driven architecture MUST NOT introduce unnecessary complexity.

---

## 50. Asynchronous Processing

Long-running database-related operations SHOULD use asynchronous processing
when appropriate.

Examples include:

- reports
- bulk imports
- analytics
- large exports
- archival
- indexing

Asynchronous jobs MUST be observable and recoverable.

---

## 51. Data Validation

Data MUST be validated before persistence.

Validation SHOULD occur at appropriate boundaries:

- API
- service
- database

Database constraints MUST provide final integrity protection where
appropriate.

---

## 52. Input Safety

Database queries MUST use safe parameterization or equivalent mechanisms.

Raw untrusted input MUST NOT be concatenated into executable database
queries.

Injection vulnerabilities MUST be treated as security defects.

---

## 53. ORM Boundary

If an ORM is used, it MUST remain behind defined persistence boundaries.

Business logic MUST NOT become unnecessarily dependent on ORM-specific
implementation details.

Raw SQL MAY be used when justified by:

- performance
- database capabilities
- complex queries
- migration requirements

---

## 54. Repository Pattern

Persistence access SHOULD use clear repository or data-access boundaries
when appropriate.

Repositories SHOULD isolate:

- query logic
- persistence implementation
- transaction handling
- mapping

Repositories MUST NOT contain unrelated business workflows.

---

## 55. Data Mapping

Database models SHOULD remain distinguishable from:

- API models
- frontend models
- domain objects
- external integration models

Mappings MUST be explicit where semantic differences exist.

---

## 56. Transaction Boundary

Transaction boundaries MUST correspond to meaningful consistency requirements.

Transactions SHOULD remain:

- atomic
- short-lived
- predictable
- observable

Cross-service transactions SHOULD be avoided unless explicitly justified.

---

## 57. Distributed Data

If data is distributed across services, ownership MUST remain explicit.

Each service SHOULD have authority over its own persistent domain.

Cross-service data access SHOULD use:

- APIs
- events
- controlled replication
- documented synchronization

Direct database coupling between independent services SHOULD be avoided.

---

## 58. Multi-Tenant Data

If multi-tenancy is introduced, tenant isolation MUST be explicit.

Architecture MUST define:

- tenant identifier
- isolation strategy
- authorization
- indexing
- backup
- deletion
- audit

Tenant data MUST NOT leak across authorization boundaries.

---

## 59. Customer Data

Customer data MUST have controlled ownership and access.

Customer records SHOULD be traceable to:

- identity
- business relationship
- services
- bookings
- communication
- audit history

---

## 60. Business Data

Business-related data MAY include:

- business profile
- branches
- employees
- services
- pricing
- customers
- operations

Business data ownership MUST remain clear.

---

## 61. Booking Data

**Conditional capability:** This section defines controls only if booking is later approved by an explicit BI-BUGS requirement. It does not authorize booking in the first release.

Booking data SHOULD preserve:

- customer
- service
- schedule
- status
- location
- assignment
- timestamps
- relevant audit history

Booking state transitions MUST be controlled.

---

## 62. Payment Data

**Conditional capability:** This section defines controls only if online payment is later approved by an explicit BI-BUGS requirement and security review. It does not authorize payment collection or payment storage in the first release.

Payment-related persistence MUST be highly controlled.

The system SHOULD minimize storage of sensitive payment information.

Payment records SHOULD preserve:

- transaction reference
- amount
- currency
- status
- timestamps
- provider reference

Sensitive payment credentials MUST NOT be stored unnecessarily.

---

## 63. Invoice Data

Invoice data SHOULD preserve required business history.

Important invoice properties MAY include:

- invoice identifier
- customer
- items
- amounts
- taxes
- status
- issue date
- payment status

Issued invoices SHOULD have controlled modification rules.

---

## 64. Inventory Data

Inventory architecture SHOULD track:

- item
- quantity
- location
- movement
- adjustment
- timestamp
- responsible actor

Inventory changes SHOULD be auditable.

---

## 65. Device Data

Hardware and device data SHOULD identify:

- device
- type
- owner
- location
- status
- configuration
- telemetry
- lifecycle

Device data MUST remain separated from sensitive credentials.

---

## 66. AI Knowledge Data

AI knowledge persistence MAY include:

- documents
- facts
- sources
- embeddings
- metadata
- verification status
- timestamps

AI knowledge MUST preserve source traceability where required.

Unverified information MUST NOT automatically become authoritative knowledge.

---

## 67. AI Memory Data

AI memory MAY include:

- short-term context
- working memory
- long-term memory
- user-approved persistent information
- system memory
- task history

Memory MUST follow privacy, authorization, retention, and deletion rules.

---

## 68. AI Training Data

Training or learning data MUST be distinguished from ordinary operational
data.

Training datasets SHOULD identify:

- source
- consent or authorization status
- provenance
- processing state
- version
- validation

Operational data MUST NOT automatically become training data.

---

## 69. Audit Data Model

Audit records SHOULD use a consistent structure.

Recommended fields MAY include:

- audit_id
- actor_id
- action
- target_type
- target_id
- timestamp
- result
- metadata

Audit schema MUST support investigation without unnecessarily exposing
sensitive information.

---

## 70. Analytics Data

Analytics data MAY be stored separately from transactional data when
workload requires it.

Analytics architecture MAY use:

- replicas
- warehouses
- materialized views
- aggregates
- event streams

Analytics workloads MUST NOT unnecessarily degrade transactional systems.

---

## 71. Reporting Data

Reporting systems SHOULD distinguish operational records from reporting
representations.

Reports MUST identify their data freshness expectations.

Generated reports MUST remain traceable to their source data.

---

## 72. Search Data

Search indexes MAY contain derived representations of database records.

Search indexes MUST identify their authoritative source.

Index rebuilding MUST be possible.

Search data MUST respect source authorization.

---

## 73. Full-Text Data

Full-text indexing MAY be used where required.

Architecture MUST consider:

- language
- tokenization
- indexing cost
- freshness
- privacy
- authorization

---

## 74. Data Import

Imports MUST validate incoming data before persistence.

Import processes SHOULD provide:

- source identification
- validation
- duplicate detection
- error reporting
- transaction handling
- auditability

Invalid records MUST NOT silently corrupt persistent data.

---

## 75. Data Export

Exports MUST respect authorization and privacy rules.

Export operations SHOULD identify:

- requester
- dataset
- format
- time
- purpose
- result

Large exports SHOULD use controlled asynchronous processing.

---

## 76. Data Synchronization

Synchronization between systems MUST define:

- source
- target
- direction
- frequency
- conflict resolution
- failure recovery
- consistency expectation

Conflicting data MUST NOT be resolved silently without defined rules.

---

## 77. Conflict Resolution

When multiple sources provide conflicting values, the system SHOULD consider:

- source authority
- timestamp
- verification
- confidence
- provenance
- business rules

The chosen value MUST remain explainable.

---

## 78. Data Provenance

Important data SHOULD preserve provenance.

Provenance MAY include:

- source
- collector
- timestamp
- transformation
- verification
- version

Provenance MUST be preserved where it is required for trust or audit.

---

## 79. Data Quality

Database systems SHOULD monitor data quality.

Quality checks MAY include:

- completeness
- uniqueness
- validity
- consistency
- freshness
- referential integrity

Critical quality failures SHOULD generate alerts or controlled remediation.

---

## 80. Database Monitoring

Critical databases SHOULD be monitored for:

- availability
- latency
- errors
- connection usage
- storage
- replication lag
- query performance
- backup status

Monitoring data MUST remain protected.

---

## 81. Database Security Testing

Database architecture MUST be included in security testing.

Testing SHOULD consider:

- unauthorized access
- injection
- privilege escalation
- credential exposure
- data leakage
- insecure configuration
- backup exposure

---

## 82. Database Testing

Database changes SHOULD have automated verification where practical.

Testing MAY include:

- schema validation
- migration tests
- constraint tests
- repository tests
- integration tests
- transaction tests
- recovery tests
- performance tests

---

## 83. Production Database Rules

Production databases MUST be treated as protected infrastructure.

Production changes MUST use controlled processes.

Direct manual production modification SHOULD be avoided.

When manual intervention is unavoidable, it MUST be authorized, documented,
and auditable.

---

## 84. Database Change Management

Database changes MUST follow the project's engineering change process.

A significant change SHOULD document:

- reason
- affected schema
- affected services
- migration
- compatibility
- security
- testing
- rollback
- deployment order

---

## 85. Database Documentation

Important database architecture MUST be documented.

Documentation SHOULD cover:

- schemas
- tables
- relationships
- ownership
- migrations
- security
- backup
- recovery
- performance
- lifecycle

Documentation MUST remain synchronized with verified database state.

---

## 86. Definition of Done

The Database Architecture Specification is DONE when:

1. all planned sections are present
2. data ownership is defined
3. schema boundaries are defined
4. integrity rules are defined
5. security boundaries are defined
6. access rules are defined
7. migration architecture is defined
8. backup and recovery are defined
9. performance architecture is defined
10. scalability architecture is defined
11. AI data boundaries are defined
12. audit architecture is defined
13. testing requirements are defined
14. documentation requirements are defined
15. Git validation passes
16. the specification is committed
17. the specification is pushed
18. project progress is updated

---

## 87. Current Status

Specification:

09_DATABASE_ARCHITECTURE.md

Status:

DRAFT FOR REVIEW — OWNER REVIEW AND CROSS-DOCUMENT CONSISTENCY CHECK PENDING

Documentation:

DRAFT FOR REVIEW — OWNER REVIEW AND CROSS-DOCUMENT CONSISTENCY CHECK PENDING

Implementation:

NOT STARTED

Testing:

NOT STARTED

Deployment:

NOT STARTED

Production:

NOT STARTED

This status MUST be updated after the specification passes verification
and is committed.

---

## 88. Final Database Principle

The database is not merely a place to store information.

It is a controlled system of record whose architecture must preserve:

- correctness
- ownership
- integrity
- security
- traceability
- recoverability
- performance
- scalability
- privacy
- long-term maintainability

Every important dataset MUST have a reason to exist.

Every important relationship MUST be understandable.

Every schema change MUST be controlled.

Every sensitive record MUST be protected.

Every critical database MUST be recoverable.

BI-BUGS EMPIRE OS X database architecture MUST evolve deliberately without
allowing persistent data to become uncontrolled, duplicated, insecure, or
architecturally ownerless.

## 89. M-127 — BI-BUGS owner-only customer and enquiry logical data model proposal

**Status:** PROPOSED CONCEPTUAL MODEL — OWNER/PRIVACY/SECURITY REVIEW PENDING. No database vendor, schema migration, application table, customer import or live processing is approved or implemented.

### 89.1 Domain separation

Keep the following domains separate:
- **Enquiry:** a visitor-submitted request. It does not automatically become a Customer.
- **Customer:** a prior or established customer record created only from an approved source and lawful purpose, or after an owner-confirmed business relationship.
- **Customer interaction:** a minimal dated business event linked to a Customer only when the event is necessary and its purpose is approved.
- **Owner identity/session:** the sole owner account and its server-side authenticated sessions.
- **Reference location catalogue:** versioned administrative source records, not customer data and not service-coverage data.
- **Audit/security event:** minimal security/accountability metadata, never a copy of personal-data content.

No booking, payment, invoice, inventory, staff, public customer account, marketing, analytics or AI-training table is included in this Release-1 proposal.

### 89.2 Proposed logical entities (not physical tables)

| Proposed ID | Logical entity | Minimum conceptual purpose | State |
|---|---|---|---|
| DATA-0001 | OwnerAccount | Exactly one owner identity; adaptive password hash and account security metadata | PROPOSED |
| DATA-0002 | OwnerSession | Server-side session with hashed token, issue/expiry/revocation timestamps | PROPOSED |
| DATA-0003 | Enquiry | Six approved enquiry concepts and receipt metadata, only after WREQ-DATA-001 gates | PROPOSED / PROCESSING BLOCKED |
| DATA-0004 | Customer | Name, mobile and address lookup record; optional email only where justified | PROPOSED / SOURCE AND LAWFUL BASIS OPEN |
| DATA-0005 | CustomerInteraction | Minimal dated event/reference; no free-text case notes unless separately approved | CONDITIONAL PROPOSAL |
| DATA-0006 | EnquiryCustomerLink | Explicit owner-confirmed link between an enquiry and a customer; never automatic | CONDITIONAL PROPOSAL |
| DATA-0007 | EnquiryDeliveryAttempt | Provider reference, attempt time and delivery outcome only; no message payload or PII in diagnostics | PROPOSED / PROVIDER OPEN |
| DATA-0008 | LocationCatalogueVersion | Source, version, checksum, import time, source-updated date and licensing/review state | PROPOSED |
| DATA-0009 | LocationReferenceRow | State/District/Sub-District/Ward source codes, parent codes and verified labels | PROPOSED / WARD SOURCE OPEN |
| DATA-0010 | AuditEvent | Actor, action, target type/id, timestamp, outcome and correlation ID without personal content | PROPOSED |
| DATA-0011 | PrivacyRequest | Minimal record of access/correction/export/restriction/deletion request and handling state | CONDITIONAL PROPOSAL |
| DATA-0012 | CustomerLookupProjection | Optional derived search structure; disabled until leakage/performance review | NOT SELECTED |

These IDs are proposed registry identifiers only. They do not mean a table or collection exists.

### 89.3 Enquiry and Customer field boundaries

**Enquiry** may conceptually contain only the six approved field concepts: Name (required), Mobile (required), Email (optional), City/locality (optional), Pest-control problem (required selection), and Message (optional). DEC-BBE-017 validation direction controls Name 2–80, Indian 10-digit mobile with common +91/space/hyphen formatting and no OTP, optional Email syntax validation, optional Message maximum 2,000, and selectable problem choices. Exact final taxonomy, Other detail and residual normalization remain open. Add only the minimum receipt metadata needed to support delivery and accountability after an approved data flow exists.

**Customer** is not a copy of every Enquiry. It is a separate, owner-controlled record with name, mobile, address components and optional email only where necessary. A Customer source, lawful basis, notice, purpose, field inventory and lifecycle must be approved before creation/import. Do not invent customer history or infer a customer from an enquiry.

**CustomerInteraction** must not become an unbounded notes store. Initially model only a date, controlled event type and a source reference if a documented owner need requires it. Free-text notes, attachments, job outcomes and service details require separate approval and evidence.

### 89.4 Identity, sessions and owner-only access

- Exactly one owner account; no public registration, staff account, shared login or customer login.
- Store a salted adaptive password hash (Argon2id preferred; scrypt alternative); never plaintext or reversible password encryption.
- Store only a hash of session tokens; rotate on login and privilege change; expire and revoke server-side.
- Every customer/enquiry read and mutation is authorized server-side for the owner on every request.
- No direct database access from the browser; no PII in URLs, localStorage, analytics or ordinary logs.
- MFA and recovery remain design decisions; do not invent email-only recovery or an insecure bypass.
- Owner lookup is bounded and paginated; ambiguous matches require explicit owner selection and are never merged automatically.

### 89.5 Search and index privacy

For an initial low-volume dataset, prefer application-layer matching over a broad plaintext search index: after owner authorization, fetch a bounded candidate set, decrypt only fields required for the search in protected server memory, compare normalized values, return minimal results and clear transient buffers. Mobile exact lookup may use a keyed HMAC blind index if the key is stored outside the database and threat review accepts equality leakage. Do not use unsalted hashes of phone numbers or addresses. Partial name/address token indexes are not selected; they can reveal sensitive search patterns and require a separate leakage/performance analysis. Do not log search strings or result content.

### 89.6 Encryption, audit and backup

Use TLS in transit and database/storage encryption at rest. Sensitive fields should receive application-level authenticated encryption where the selected deployment supports safe key management; keys must be stored outside the database and rotated under a documented process. Audit only actor/action/target/outcome/time/correlation metadata. No password, session token, enquiry body, full phone, full address, precise coordinates or search term in audit logs.

Backups must be encrypted and access-controlled. Define deployment-specific RPO/RTO, retention and restore drills only after a hosting/provider choice; do not invent numeric targets. A correction/deletion must account for replicas, exports, search projections and backup restoration so removed data is not silently reintroduced.

### 89.7 Import and lifecycle gates

No existing customer list, phone book, spreadsheet, email inbox or third-party CRM is imported until the source, lawful basis, purpose, notice, data quality, rights, matching and retention are approved. Preserve provenance for every imported record. Duplicate detection produces review candidates only; no automatic merge. DEC-BBE-010's long-retention preference remains subject to law, minimization, customer rights and security review.

### 89.8 Implementation readiness checklist

Before physical schema/migrations:
1. Approve WREQ-DATA-001 purpose, lawful basis, privacy notice and data-rights route after qualified review.
2. Confirm exact Customer source and whether a Customer record may be created from an enquiry.
3. Confirm required Customer fields and whether CustomerInteraction is needed.
4. Select database/hosting/data region and encryption/key-management model.
5. Approve owner MFA/recovery and session policy.
6. Define retention, backup, RPO/RTO, restore and deletion propagation.
7. Approve search semantics and leakage trade-off for name/mobile/address lookup.
8. Pass synthetic schema, access-denial, IDOR, audit-redaction, migration and backup/restore tests.

Until these gates pass, this remains a conceptual data model only. No application database, migration, persistent customer record or live data path is implemented.
