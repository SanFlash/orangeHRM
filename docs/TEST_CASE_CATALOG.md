# OrangeHRM Test Case Catalog

This is a planning catalog. IDs are stable references for implementation and traceability; status remains **Planned** until an automated test is added and executed against a named tenant/version.

| ID | Module | Scenario | Priority | Type |
|---|---|---|---|---|
| AUTH-001 | Auth | Login page renders controls | P1 | Smoke |
| AUTH-002 | Auth | Valid user login | P0 | Positive |
| AUTH-003 | Auth | Invalid username | P1 | Negative |
| AUTH-004 | Auth | Invalid password | P1 | Negative |
| AUTH-005 | Auth | Empty username/password | P1 | Negative |
| AUTH-006 | Auth | Logout invalidates session | P0 | Security |
| AUTH-007 | Auth | Direct URL after logout redirects | P0 | Security |
| AUTH-008 | Auth | Refresh preserves valid session | P2 | Regression |
| PIM-001 | PIM | PIM menu opens employee list | P1 | Smoke |
| PIM-002 | PIM | Add employee with valid required fields | P0 | E2E |
| PIM-003 | PIM | Required name validation | P1 | Negative |
| PIM-004 | PIM | Duplicate employee ID rejected | P1 | Negative |
| PIM-005 | PIM | Search by employee name | P1 | Functional |
| PIM-006 | PIM | Search by employee ID | P1 | Functional |
| PIM-007 | PIM | Edit employee and verify persistence | P0 | E2E |
| PIM-008 | PIM | Cancel add/edit without persistence | P2 | Negative |
| PIM-009 | PIM | Filter and reset filters | P2 | Functional |
| PIM-010 | PIM | Pagination and empty results | P2 | Boundary |
| PIM-011 | PIM | Optional fields and special characters | P2 | Boundary |
| PIM-012 | PIM | Delete employee in isolated tenant | P1 | Destructive |
| LEAVE-001 | Leave | Open leave module | P1 | Smoke |
| LEAVE-002 | Leave | Apply valid leave request | P0 | E2E |
| LEAVE-003 | Leave | Reject start date after end date | P1 | Negative |
| LEAVE-004 | Leave | Reject or flag overlapping request | P1 | Boundary |
| LEAVE-005 | Leave | Validate entitlement boundary | P0 | Business rule |
| LEAVE-006 | Leave | Manager approves request | P0 | E2E |
| LEAVE-007 | Leave | Manager rejects with reason | P1 | E2E |
| LEAVE-008 | Leave | Employee sees final status and balance | P0 | E2E |
| LEAVE-009 | Leave | Cancel pending request | P1 | Functional |
| LEAVE-010 | Leave | Employee cannot approve own request | P0 | Authorization |
| TIME-001 | Time | View attendance records | P2 | Functional |
| TIME-002 | Time | Clock-in/out validation | P1 | Business rule |
| TIME-003 | Time | Invalid time range handling | P1 | Negative |
| TIME-004 | Time | Timesheet submission and approval | P1 | E2E |
| REC-001 | Recruitment | Create and publish vacancy | P1 | E2E |
| REC-002 | Recruitment | Add candidate with valid data | P1 | E2E |
| REC-003 | Recruitment | Validate required/invalid candidate fields | P2 | Negative |
| REC-004 | Recruitment | Candidate stage transition | P1 | Workflow |
| PERF-001 | Performance | Create or view configured review | P2 | Functional |
| PERF-002 | Performance | Validate rating and comments | P2 | Boundary |
| DIR-001 | Directory | Search employee | P2 | Functional |
| DIR-002 | Directory | Empty results and pagination | P3 | Boundary |
| RBAC-001 | Access | Employee cannot open admin route | P0 | Security |
| RBAC-002 | Access | Supervisor sees authorized team only | P0 | Security |
| RBAC-003 | Access | Disabled user cannot authenticate | P0 | Security |

## Execution record template
For each implemented case capture: tenant + build/version, role, test data key, preconditions, steps, expected result, actual result, evidence links, defect ID, run timestamp, browser, and final status. Do not record passwords, tokens, or sensitive employee data.
