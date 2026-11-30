# OrangeHRM Quality Engineering Test Strategy

## 1. Purpose and boundaries
This strategy defines a risk-based verification model for an OrangeHRM tenant. Feature names and workflows vary by release, edition, module configuration, and user role. Confirm actual tenant behavior before implementing assertions. Do not interpret the planned scenarios below as executed or passed tests.

## 2. Personas and access matrix
Validate the minimum privilege model using approved test accounts:
- System administrator: configuration and access administration.
- HR administrator: employee lifecycle and HR operations.
- Supervisor: team visibility and approval workflows.
- Employee: self-service operations only.
- Recruiter / hiring manager: recruitment functions, where licensed.
For each role, assert allowed actions, denied actions, direct-URL protection, and visibility of navigation entries. A hidden menu item is not sufficient authorization evidence; verify server-side denial too.

## 3. End-to-end business flows
### Authentication
1. Open login page and validate required controls.
2. Submit valid credentials and verify the landing dashboard.
3. Submit invalid username and invalid password independently.
4. Submit empty fields and whitespace-only values.
5. Logout and verify protected routes redirect to authentication.
6. Refresh an authenticated route; verify session behavior.
7. Validate session expiry and concurrent-session behavior only where tenant policy specifies it.
8. Verify password-reset and account-lockout paths only in a controlled environment.

### PIM / employee lifecycle
1. Navigate to PIM and open Add Employee.
2. Validate required name fields and employee identifier behavior.
3. Create a uniquely identified employee in a disposable tenant.
4. Search by employee name and identifier; verify exact record.
5. Edit permitted personal/job fields and validate persistence after reload.
6. Exercise optional fields, special characters, long values, leading/trailing whitespace, and supported date boundaries.
7. Verify duplicate identifier rejection and required-field messages.
8. Validate filters, reset filters, pagination, empty results, and sort order.
9. Verify cancel/back behavior does not persist partial data.
10. Delete only in an isolated tenant; verify confirmation and absence after search.

### Leave lifecycle
1. Verify leave types, entitlement, holiday calendar, and work-week assumptions.
2. Apply for a valid date range.
3. Validate date ordering, past dates, non-working days, partial days, overlap, and entitlement boundaries according to tenant policy.
4. Verify submission status and request details.
5. Approver reviews request and approves or rejects with comments when required.
6. Employee sees final status and recalculated balance.
7. Verify cancellation and cancellation approval rules.
8. Verify employee cannot approve own request unless explicitly permitted.

### Time / attendance
Validate clock-in/out, missing punches, duplicate punches, timezone and daylight-saving assumptions, breaks, overnight shifts, timesheet periods, invalid time ranges, submission, approval, and correction audit history. Execute only for configured attendance rules.

### Recruitment
Validate vacancy creation, activation/deactivation, candidate application, duplicate candidate handling, required fields, resume upload constraints, stage transitions, interview scheduling, rejection/offer outcomes, and role permissions. Never use real candidate personal data in test environments.

### Performance
Validate review-cycle setup, participant assignment, KPI/goal creation, ratings, comments, save/submit/complete transitions, incomplete data, permissions, and history. Respect configured review-cycle rules.

### Directory and dashboard
Validate search by supported attributes, no-result states, pagination, role visibility, widget loading, empty widgets, and navigation consistency.

## 4. Cross-cutting test dimensions
- Browser: Chromium, Firefox, WebKit (when supported by deployment).
- Viewport: desktop, tablet, mobile responsive breakpoints.
- Accessibility: keyboard navigation, accessible names, focus visibility, contrast review, form errors.
- Reliability: network interruption, slow responses, stale session, refresh, retry safety.
- Security: authorization boundaries, direct-route access, input validation, upload restrictions. Security tests must be authorized and non-destructive.
- Data: uniqueness, persistence, cleanup, auditability, timezone and locale.

## 5. Test data and isolation
Use a unique data namespace per CI run. Keep credentials and tenant identifiers in secret stores. Use dedicated tenant accounts per role. Destructive tests must carry the destructive marker and must never run in the default PR workflow. Implement cleanup in finalizers and record generated identifiers as Allure parameters, never secrets.

## 6. Severity and exit criteria
- Critical: authentication, authorization, employee records integrity, leave approval and balance integrity.
- High: primary CRUD, workflow state transitions, recruitment outcomes.
- Medium: filters, pagination, optional fields, display and responsive behavior.
- Low: cosmetic behavior without functional impact.

A release candidate should have no open critical defects, all critical smoke tests passing, a reviewed regression report, known flaky tests triaged, and a tenant/version-specific coverage record. A skipped test is not a pass.

## 7. Flakiness policy
Do not add fixed sleeps to mask synchronization problems. Prefer role/name locators and state-based assertions. Capture trace and screenshot on failure. Retries may be used to collect evidence, but report first-attempt failures and retry outcomes distinctly. Quarantine only with owner, defect link, reason, and expiry date.
