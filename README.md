<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=260&color=0:070B1A,20:111C3A,45:155E75,70:4F46E5,100:9333EA&text=ORANGEHRM%20QUALITY%20ENGINEERING&fontSize=34&fontColor=FFFFFF&fontAlignY=37&desc=PLAYWRIGHT%20%E2%80%A2%20PYTHON%20%E2%80%A2%20PYTEST%20%E2%80%A2%20ALLURE&descSize=16&descAlignY=58&animation=fadeIn" width="100%" alt="Animated OrangeHRM Quality Engineering banner"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=19&duration=2600&pause=850&color=67E8F9&center=true&vCenter=true&width=900&height=55&lines=Engineering+reliable+HRMS+test+automation.;From+business+workflow+to+browser+evidence.;Playwright+Python+%7C+Page+Objects+%7C+Allure.;Designed+for+maintainability%2C+traceability+and+scale." alt="Animated project tagline"/>

<p>
<a href="https://github.com/SanFlash/orangeHRM/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/SanFlash/orangeHRM/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI%20PIPELINE" alt="CI status"/></a>
<img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/Playwright-Python-2EAD33?style=for-the-badge&logo=playwright&logoColor=white" alt="Playwright"/>
<img src="https://img.shields.io/badge/pytest-Test%20Orchestration-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest"/>
<img src="https://img.shields.io/badge/Allure-Evidence%20Reporting-FF6A00?style=for-the-badge" alt="Allure"/>
</p>

**An extensible, business-oriented UI automation foundation for OrangeHRM.**

[Overview](#-executive-overview) · [Architecture](#-solution-architecture) · [Coverage](#-functional-coverage-model) · [Setup](#-getting-started) · [Allure](#-allure-reporting--test-observability) · [Engineering](#-engineering-governance)

</div>

---

## ✦ Executive overview

OrangeHRM is a modular Human Resource Management System. Testing it well requires more than validating that a page opens or a button can be clicked. Employee records, permissions, leave balances, approval chains, recruitment states, attendance rules, and audit-sensitive actions must behave consistently across roles and workflows.

This repository establishes a **Python + Playwright + pytest automation platform** around those business capabilities. It is structured to grow into a full regression system while keeping tests readable, isolated, diagnosable, and suitable for CI execution.

### Engineering objectives

| Objective | Engineering approach |
|---|---|
| Business-readable tests | Tests express business intent; workflows orchestrate user journeys |
| Maintainable UI automation | Page Object Model, reusable components, semantic locators |
| Deterministic execution | Per-test browser contexts, generated test data, explicit preconditions |
| Actionable failures | Allure steps, screenshots, Playwright traces, useful logs |
| Environment portability | Typed environment configuration; no credentials in source |
| Controlled delivery | Test markers, risk-based suites, GitHub Actions |
| Future extensibility | API client, data factories, documented module coverage strategy |

### Current implementation versus target scope

This is an important distinction for trustworthy QA reporting:

- **Implemented foundation:** configuration, Playwright browser fixtures, login/dashboard/PIM/Leave page objects, authentication workflow, basic smoke/negative checks, Allure pytest integration, screenshot and trace failure hooks, API client utility, Faker data factory, GitHub Actions smoke workflow, test strategy and case catalog.
- **Planned expansion:** full CRUD and lifecycle automation across every OrangeHRM module, complete role matrix, API contract suite, cross-browser suite, accessibility/performance baselines, and production-grade test data cleanup.
- A scenario listed in the coverage matrix is **not automatically an implemented or passing test**. Only actual test code and recorded execution results establish that.

> **Target environment:** the public OrangeHRM demo URL is the default. OrangeHRM versions, editions, enabled modules, permissions, and customizations differ. Verify every workflow against the target tenant before making it a release gate. Shared public demo data is not a safe environment for destructive or parallel CRUD testing.

---

## ◈ Framework capability map

<div align="center">
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=16&duration=2200&pause=700&color=A5B4FC&center=true&vCenter=true&width=850&height=45&lines=TEST+DESIGN+%E2%86%92+WORKFLOW+%E2%86%92+PAGE+OBJECT;BROWSER+EXECUTION+%E2%86%92+ASSERTIONS+%E2%86%92+EVIDENCE;ALLURE+RESULTS+%E2%86%92+REPORT+%E2%86%92+ENGINEERING+DECISION" alt="Animated test lifecycle"/>
</div>

| Layer | Responsibility | Current status |
|---|---|---|
| Test layer | Scenario intent, preconditions, assertions, severity | Foundation |
| Workflow layer | Reusable business journeys | Authentication workflow |
| Page layer | Locators and UI interactions | Login, Dashboard, PIM, Leave |
| Core layer | Browser lifecycle, configuration, shared behavior | Base page and fixtures |
| Data layer | Unique test data creation | Faker employee data factory |
| API layer | HTTP client foundation | Basic requests session client |
| Reporting layer | Allure metadata, steps and failure evidence | Configured |
| CI layer | Automated installation, smoke execution, artifacts | GitHub Actions workflow |

---

## 🏛️ Solution architecture

The framework follows a layered design. Each layer has a defined contract, which prevents test cases from becoming a large collection of selectors and repeated browser commands.

```mermaid
flowchart TB
    subgraph ENTRY["QUALITY GATES"]
      PR["Pull Request"] --> PY["pytest + markers"]
      NIGHT["Nightly / Scheduled"] --> PY
      LOCAL["Local Engineer Run"] --> PY
    end

    subgraph CONFIG["CONFIGURATION & TEST DATA"]
      ENV["Environment Settings"]
      FACTORY["Faker / Data Factories"]
      LOG["Logging Configuration"]
    end

    subgraph AUTOMATION["AUTOMATION PLATFORM"]
      TEST["Test Scenarios"]
      FLOW["Business Workflow Layer"]
      PAGE["Page Object Layer"]
      CORE["Core / Shared Components"]
      API["API Client"]
      TEST --> FLOW
      FLOW --> PAGE
      FLOW --> API
      PAGE --> CORE
    end

    subgraph TARGET["SYSTEM UNDER TEST"]
      WEB["OrangeHRM Web UI"]
      SERVICE["OrangeHRM APIs"]
      PAGE --> WEB
      API --> SERVICE
    end

    subgraph EVIDENCE["OBSERVABILITY"]
      ALLURE["Allure Results"]
      SCREEN["Failure Screenshots"]
      TRACE["Playwright Traces"]
      HTML["Allure HTML Report"]
      TEST --> ALLURE
      WEB --> SCREEN
      WEB --> TRACE
      ALLURE --> HTML
      SCREEN --> ALLURE
      TRACE --> ALLURE
    end

    CONFIG --> TEST
    PY --> TEST
    LOG --> TEST
```

### 1. Test layer — business intent

A test should explain *what business behavior is being verified*, not how every locator is found.

**Good test responsibilities**
- Declare a scenario and its risk classification.
- Set up or request the required user and data.
- Call the appropriate workflow.
- Assert observable business outcomes.
- Attach meaningful Allure labels and links.

**Avoid**
- Repeating login steps in every test.
- Writing long locator chains in test functions.
- Mixing test data creation with UI navigation.
- Depending on another test having run first.
- Using a broad assertion that passes even when the wrong record is displayed.

### 2. Workflow layer — business process orchestration

Workflows coordinate multiple pages and services into a user journey. Examples for the planned suite:

- Authenticate as an HR administrator.
- Create an employee, search for the new record, edit it, and verify persistence.
- Submit leave as an employee, approve it as a supervisor, then verify the employee's final status and balance.
- Create a recruitment vacancy and move a candidate through configured stages.
- Submit a timesheet and verify the manager approval state.

A workflow should be reusable across multiple test scenarios. For example, employee creation can support positive, validation, duplicate-ID, and permission tests.

### 3. Page Object layer — UI contract

Page objects own:
- Locators based on roles, labels, placeholders, and stable test IDs.
- Page-level actions such as opening a module or submitting a form.
- Page readiness checks.
- Small, reusable UI component behavior.

Page objects should not own:
- Test case severity.
- Business test data policy.
- Cross-role business decisions.
- Assertions that belong to the complete workflow outcome.

### 4. Core layer — execution infrastructure

The core layer is responsible for browser configuration, timeout policy, reusable page behavior, safe logging, and diagnostics. It should remain independent of OrangeHRM business rules.

### 5. API layer — service-level validation

The API client is a foundation, not a claim that OrangeHRM API coverage is complete. API tests must be built from the API contracts available for the target version and tenant. Do not guess endpoints, payloads, authentication mechanisms, or undocumented internal routes.

### 6. Data layer — isolation and repeatability

Test data should be:
- Unique per test or run.
- Clearly identified by a run/test namespace.
- Disposable in non-production environments.
- Created through factories/builders rather than scattered literals.
- Cleaned up when the application and test environment support reliable cleanup.

Never use real employee, applicant, payroll, or other sensitive personal data in test automation.

---

## 🗂️ Repository structure

```text
orangeHRM/
│
├── .github/
│   └── workflows/
│       └── ci.yml                    # GitHub Actions pipeline
│
├── config/
│   ├── __init__.py
│   ├── settings.py                   # Typed environment configuration
│   └── logging_config.py             # Logging defaults
│
├── framework/
│   ├── core/
│   │   └── base_page.py              # Shared page behavior
│   │
│   ├── pages/
│   │   ├── login_page.py             # Authentication UI
│   │   ├── dashboard_page.py         # Dashboard UI
│   │   ├── pim_page.py               # PIM navigation primitives
│   │   └── leave_page.py             # Leave navigation primitives
│   │
│   ├── workflows/
│   │   └── authentication.py         # Login business workflow
│   │
│   ├── data/
│   │   └── factories.py              # Faker-based test data
│   │
│   └── api/
│       └── client.py                  # HTTP client foundation
│
├── tests/
│   ├── conftest.py                    # Browser/context/page fixtures
│   └── smoke/
│       ├── test_authentication.py     # Login page and auth checks
│       └── test_navigation.py         # Read-only module navigation
│
├── docs/
│   ├── TEST_STRATEGY.md               # Risk, roles, lifecycle strategy
│   └── TEST_CASE_CATALOG.md            # Planned scenario catalog
│
├── .env.example                       # Safe configuration template
├── .gitignore
├── pytest.ini                         # Test discovery and markers
├── pyproject.toml                     # Project and pytest configuration
├── requirements.txt                   # Python dependencies
├── LICENSE
└── README.md
```

---

## 🧭 Functional coverage model

The matrix below is the functional test design target. It intentionally separates **coverage intent** from automated implementation status. Use the detailed [Test Case Catalog](docs/TEST_CASE_CATALOG.md) and [Test Strategy](docs/TEST_STRATEGY.md) as the traceability baseline.

### Coverage by OrangeHRM module

| Module | Primary business flows | Important edge / negative flows |
|---|---|---|
| Authentication | Login, logout, authenticated session | Invalid credentials, empty fields, refresh, expired session, protected routes |
| Dashboard | Landing page, widgets, module navigation | Role-specific visibility, unavailable widgets, loading failures |
| Admin | User creation, search, edit, status and role assignment | Duplicate username, invalid role, disabled account, unauthorized action |
| PIM | Employee creation, search, edit, employee details | Required fields, duplicate employee ID, invalid values, cancel, filters, pagination |
| Leave | Apply, view, approve, reject, cancel | Invalid date range, overlap, entitlement, partial day, permission boundaries |
| Time | Attendance, clock events, timesheets | Duplicate/missing punches, invalid time, boundary dates, approval state |
| Recruitment | Vacancies, candidates, stage transitions | Required fields, duplicate candidate, invalid email, attachment constraints |
| Performance | Reviews, KPIs, goals, ratings | Missing rating, invalid values, workflow transition and access restrictions |
| Directory | Employee search and profile view | No results, special characters, pagination, role visibility |
| Cross-module | Navigation and connected workflows | Stale session, inconsistent state, responsive behavior, access leakage |

### Authentication — target scenarios

1. Login page loads and required controls are visible.
2. Valid credentials route to the expected dashboard.
3. Invalid username and invalid password produce safe validation feedback.
4. Empty and whitespace-only input is handled correctly.
5. Logout returns the user to an unauthenticated state.
6. A protected route cannot be accessed after logout.
7. Refresh behavior is consistent with the configured session policy.
8. User permissions and visible modules match the assigned role.
9. Session expiry and account lockout follow the tenant's documented policy.
10. Password recovery is tested only where enabled and safe test mailboxes exist.

### PIM — target employee lifecycle

```mermaid
flowchart LR
    A["HR Admin Login"] --> B["Open PIM"]
    B --> C["Add Employee"]
    C --> D["Validate Required Data"]
    D --> E["Save Employee"]
    E --> F["Search Employee"]
    F --> G["Open Employee Record"]
    G --> H["Edit Details"]
    H --> I["Reload and Verify"]
    I --> J["Cleanup in Test Tenant"]
```

Detailed test dimensions:
- Required and optional fields.
- Duplicate employee ID and uniqueness rules.
- Search by employee name and employee ID.
- Edit and persistence after page reload.
- Leading/trailing spaces and supported special characters.
- Maximum field lengths and invalid input.
- Cancel/back behavior without unintended persistence.
- Filters, reset filters, sorting, pagination and no-result states.
- Role restrictions on viewing and editing employee details.
- Delete confirmation and cleanup only in isolated test tenants.

### Leave — target approval lifecycle

```mermaid
sequenceDiagram
    actor Employee
    participant UI as OrangeHRM
    actor Supervisor
    Employee->>UI: Submit leave request
    UI->>UI: Validate dates and entitlement
    UI-->>Employee: Request submitted / pending
    Supervisor->>UI: Review request
    alt Approved
        Supervisor->>UI: Approve request
        UI-->>Employee: Approved status
        UI->>UI: Recalculate leave balance
    else Rejected
        Supervisor->>UI: Reject with reason
        UI-->>Employee: Rejected status
    end
    Employee->>UI: Review final request state
```

Detailed test dimensions:
- Valid date range and leave type.
- Start date after end date.
- Past dates, holidays and non-working days according to policy.
- Partial-day and half-day options where configured.
- Overlapping pending/approved requests.
- Available entitlement and boundary values.
- Approver queue visibility and correct employee association.
- Approve/reject state transitions and comments.
- Employee cannot perform manager-only actions unless explicitly allowed.
- Final status and leave balance consistency.
- Cancellation and cancellation approval rules.

### Admin, roles and access control

A robust role-based access test is more than checking whether a menu is hidden.

For every persona, verify:
- Navigation visibility.
- Direct URL access.
- Allowed read/write actions.
- Forbidden create/update/delete actions.
- Access to records outside the user's permitted scope.
- Behavior after role changes or account disablement.
- Session invalidation where the tenant's policy requires it.

Recommended personas: System Administrator, HR Administrator, Supervisor, Employee, Recruiter, and Hiring Manager. Actual role names and permissions must be confirmed from the tenant.

### Time, Recruitment, Performance and Directory

The extended module plan includes time boundaries and timesheet approval, candidate and vacancy lifecycle transitions, performance review completion rules, and directory search behavior. These tests depend on enabled modules, configured policies, and tenant data. Do not hard-code business rules such as working days, leave accrual, or review thresholds without confirming the environment configuration.

---

## 🧪 Test design, prioritization and execution strategy

### Test pyramid

```mermaid
flowchart TB
    E2E["E2E Business Journeys — Small, High Value"]
    UI["UI Component / Page Tests — Focused"]
    API["API / Service Tests — Broad Contract Coverage"]
    UNIT["Unit / Data Validation — Fast Feedback"]
    E2E --> UI --> API --> UNIT
```

The automation suite should not make every business rule an end-to-end browser test. Validate pure data transformations at unit level, service contracts at API level, page behavior at UI level, and a deliberately small set of critical cross-role journeys end to end.

### Risk and priority model

| Priority | Meaning | Examples |
|---|---|---|
| P0 / Critical | Data integrity, access control or core business workflow failure | Login, employee integrity, leave approval/balance, privilege escalation |
| P1 / High | Major user capability broken | Employee CRUD, leave request submission, recruitment transitions |
| P2 / Medium | Secondary workflow or edge behavior | Filters, pagination, optional fields, dashboard widgets |
| P3 / Low | Cosmetic or low-impact behavior | Non-blocking display inconsistencies |

### Execution layers

| Suite | Trigger | Intent |
|---|---|---|
| Smoke | Pull request / deployment | Very fast, critical paths |
| Regression | Main branch / release candidate | Stable business functionality |
| Negative | PR and nightly | Invalid input and boundary validation |
| API | PR and nightly | Contract and service behavior |
| Extended E2E | Nightly / pre-release | Multi-role, multi-module workflows |
| Destructive | Explicit opt-in only | Delete/cleanup validation in isolated tenants |

### Marker conventions

| Marker | Meaning |
|---|---|
| `smoke` | Critical fast validation |
| `regression` | Functional regression |
| `negative` | Invalid and boundary scenarios |
| `api` | API-level tests |
| `slow` | Long-running scenarios |
| `destructive` | Mutates or deletes data; never default PR execution |

---

## ⚙️ Technology stack

<div align="center">
<img src="https://skillicons.dev/icons?i=python,github,githubactions,git,vscode&theme=dark" alt="Technology icons"/>
</div>

| Technology | Why it is used |
|---|---|
| Python 3.11+ | Readable automation code and ecosystem |
| Playwright Python | Browser automation, contexts, tracing and robust locators |
| pytest | Fixtures, markers, parametrization and test lifecycle |
| Allure Pytest | Structured reporting, metadata, steps and attachments |
| Pydantic Settings | Typed environment configuration |
| python-dotenv | Local environment file loading |
| Requests | API client foundation |
| Faker | Unique synthetic test data |
| GitHub Actions | CI execution and artifact retention |

---

## 🚀 Getting started

### Prerequisites

Install:
- Python 3.11 or newer.
- Git.
- A browser supported by Playwright.
- Access to an authorized OrangeHRM environment.
- Allure Commandline for rendering HTML reports. The Allure CLI requires a compatible Java runtime; follow the current Allure installation documentation for your operating system.

### Step 1 — Clone the repository

```bash
git clone https://github.com/SanFlash/orangeHRM.git
cd orangeHRM
```

### Step 2 — Create a virtual environment

**Windows PowerShell**
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies and browser

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

### Step 4 — Configure the environment

Copy the template:

```powershell
# Windows PowerShell
Copy-Item .env.example .env
```

```bash
# macOS / Linux
cp .env.example .env
```

Set values in your local `.env`:

```env
ORANGEHRM_BASE_URL=https://opensource-demo.orangehrmlive.com
ORANGEHRM_USERNAME=your_test_username
ORANGEHRM_PASSWORD=your_test_password

BROWSER=chromium
HEADLESS=true
SLOW_MO=0
DEFAULT_TIMEOUT_MS=10000
NAVIGATION_TIMEOUT_MS=30000
```

**Security requirements**
- Never commit `.env`.
- Never put passwords, cookies, tokens, or employee data in source code.
- Use dedicated test identities and role-specific accounts.
- Use GitHub Actions repository secrets for CI.
- Do not run destructive tests against a shared public demo or production tenant.

### Step 5 — Execute the suite

```bash
# Discover and run all tests
pytest

# Run smoke checks
pytest -m smoke -v

# Run negative tests
pytest -m negative -v

# Run a specific module
pytest tests/smoke/test_authentication.py -v

# Run with detailed output
pytest -vv -s
```

### Step 6 — Run headed for debugging

**PowerShell**
```powershell
$env:HEADLESS="false"
pytest -m smoke -vv -s
```

**macOS / Linux**
```bash
HEADLESS=false pytest -m smoke -vv -s
```

---

## 📊 Allure reporting & test observability

Allure is the reporting layer for test outcomes, business labels, execution steps, and diagnostic attachments. It does not create test coverage by itself: tests must contain meaningful metadata and the run must produce real result files.

### Generate raw results

```bash
pytest --alluredir=allure-results --clean-alluredir
```

### Open a live report

```bash
allure serve allure-results
```

### Generate a persistent HTML report

```bash
allure generate allure-results --clean -o allure-report
allure open allure-report
```

### Recommended Allure metadata

Every production-grade test should aim to include:
- Epic: OrangeHRM.
- Feature: module such as PIM, Leave, Admin or Recruitment.
- Story: user story or business workflow.
- Severity: critical, blocker, normal, minor or trivial.
- Description: business purpose and preconditions.
- Parameters: safe test data identifiers (never secrets).
- Steps: concise, human-readable user actions.
- Links: defect ID, test management ID, requirement ID where available.

### Evidence policy

| Evidence | When | Why |
|---|---|---|
| Screenshot | Test failure | Visual state at failure |
| Playwright trace | Failure / selected diagnostic runs | DOM snapshots, actions, network and timing investigation |
| Video | Selected E2E suites | Visual replay of long workflows |
| Logs | Every run | Correlation and technical context |
| Allure metadata | Every test | Searchable quality history |

**Current state:** screenshot and trace-on-failure hooks are included in the pytest fixture layer. Video recording is a planned enhancement and should be enabled selectively after balancing artifact size and execution cost. CI currently uploads raw Allure results; an HTML report is generated locally with the commands above. A CI-published HTML report/history workflow remains a future enhancement.

### Understanding the report

A useful Allure report should let an engineer answer:
1. Which module and business story failed?
2. Which step failed?
3. Which browser, environment and build were used?
4. Was the failure reproducible?
5. Is it a product defect, test defect, data issue or environment issue?
6. What screenshot/trace/log evidence supports the conclusion?
7. What changed from the previous run?

Never claim a test passed because it was skipped. Track skipped, flaky, retried and quarantined tests distinctly.

---

## 🔬 Engineering standards & quality gates

### Locator strategy

Preferred order:
1. `get_by_role()` with accessible name.
2. `get_by_label()` for form controls.
3. `get_by_placeholder()` when stable and meaningful.
4. `get_by_test_id()` where the application provides stable test IDs.
5. CSS selectors for stable structural hooks only when semantic locators are unavailable.
6. XPath only as a last resort.

Avoid selectors based on generated CSS classes, volatile indexes, layout position, or long DOM ancestry.

### Synchronization and waits

- Prefer Playwright auto-waiting.
- Assert a specific state such as visible, enabled, URL, or expected text.
- Wait for the business-relevant response or UI state when appropriate.
- Do not use fixed sleeps as a default synchronization strategy.
- Treat network-idle as a tool, not a universal readiness condition; applications with polling may never become idle.

### Test independence

- Each test owns its browser context.
- Tests create or reserve their own data.
- Tests do not depend on ordering or shared global state.
- Parallel execution is enabled only after data collisions are controlled.
- Cleanup is safe, idempotent, and limited to records created by that test.

### Flaky test management

1. Capture trace and screenshot.
2. Classify root cause: product, test code, environment, data, timing, or dependency.
3. Reproduce locally and in CI.
4. Fix the underlying synchronization or isolation problem.
5. If quarantined, add an owner, defect link, reason and expiry.
6. Report first-attempt failures even when a retry passes.

Retries must never conceal product instability.

### Security and privacy

- Use synthetic data only.
- Store secrets in environment variables or CI secret storage.
- Never attach authentication headers, tokens, passwords, or sensitive records to Allure.
- Test authorization with approved accounts and explicitly permitted environments.
- Do not run security probes or destructive scenarios against systems without authorization.

---

## 🔁 CI/CD execution model

The current GitHub Actions workflow:
1. Checks out the repository.
2. Installs Python 3.11.
3. Installs Python requirements.
4. Installs Chromium and OS dependencies.
5. Runs smoke and negative tests.
6. Uploads raw Allure results and available diagnostics, even when tests fail.

### Configure GitHub Actions secrets

In repository Settings → Secrets and variables → Actions, add:

| Secret | Purpose |
|---|---|
| `ORANGEHRM_BASE_URL` | Target tenant URL |
| `ORANGEHRM_USERNAME` | Dedicated CI account |
| `ORANGEHRM_PASSWORD` | Dedicated CI account password |

Without credentials, authenticated tests skip safely. The login page availability check and invalid-credential check can still run against the configured base URL.

### Recommended pipeline evolution

```mermaid
flowchart TD
    A["Pull Request"] --> B["Lint + Static Checks"]
    B --> C["Smoke + Negative"]
    C --> D{"Quality Gate"}
    D -->|Pass| E["Merge"]
    D -->|Fail| F["Evidence + Defect Triage"]
    E --> G["Regression Suite"]
    G --> H["Allure Report + Artifacts"]
    H --> I["Nightly Extended / Cross Browser"]
    I --> J["Release Readiness Review"]
```

Future pipeline improvements:
- Add Ruff and static typing checks.
- Publish Allure HTML as a workflow artifact or Pages site.
- Preserve report history between runs.
- Add a separate nightly regression job.
- Add a controlled Firefox/WebKit matrix.
- Add concurrency controls and unique run-level data.
- Add explicit opt-in workflow inputs for destructive suites.
- Gate release promotion on critical test outcomes and reviewed exceptions.

---

## 📈 Test governance and release criteria

A release-quality automation suite should have measurable governance rather than a raw test count.

### Suggested release exit criteria

- No open P0/Critical defects in core HR workflows.
- Critical smoke suite passes on the target build.
- High-risk access-control checks pass for all configured personas.
- Leave state and entitlement calculations are verified against configured rules.
- Employee create/edit/search behavior is verified with isolated data.
- Failed, skipped, flaky and quarantined tests are reviewed.
- Allure report and diagnostic artifacts are retained.
- Known environment limitations are documented.
- Manual exploratory testing is completed for high-risk changes.

### Quality metrics to track

| Metric | What it tells engineering |
|---|---|
| Pass rate | Stability of executed tests; show skipped separately |
| First-attempt pass rate | Flakiness hidden by retries |
| Automation coverage | Automated cases against approved case catalog |
| Defect leakage | Issues found after release |
| Mean time to diagnose | Quality of evidence and observability |
| Flaky test rate | Reliability of the test platform |
| Execution duration | Feedback speed and pipeline efficiency |
| Critical path coverage | Confidence in core business journeys |

Do not publish target percentages until the team has a trustworthy baseline and agreed measurement rules.

---

## 🧰 Troubleshooting

| Symptom | Investigation / action |
|---|---|
| Browser executable missing | Run `playwright install chromium` |
| Module import error | Activate the virtual environment and install requirements |
| Authentication test skipped | Configure both username and password |
| Login selector timeout | Confirm target URL, current UI labels and tenant version |
| Module navigation fails | Confirm account permissions and module availability |
| Empty Allure report | Confirm pytest used `--alluredir=allure-results` |
| Allure CLI not found | Install Allure Commandline and configure PATH |
| Trace missing | Confirm the failure occurred during call phase and inspect test-results/traces |
| CI auth tests skipped | Verify GitHub Actions secret names and repository scope |
| Intermittent failure | Inspect trace, network, test data isolation and app response timing |

---

## 🗺️ Engineering roadmap

### Phase 1 — Foundation
- [x] Repository and layered project structure.
- [x] Environment-based settings.
- [x] Playwright browser/context/page fixtures.
- [x] Login, Dashboard, PIM and Leave page object foundations.
- [x] Authentication workflow.
- [x] Initial authentication and navigation checks.
- [x] Allure pytest integration.
- [x] Screenshot and trace failure hooks.
- [x] API client and Faker data factory foundations.
- [x] GitHub Actions smoke pipeline.
- [x] Detailed test strategy and case catalog.

### Phase 2 — Core HR workflows
- [ ] Complete PIM create/read/update/delete in an isolated tenant.
- [ ] Field-level validations and boundary matrix.
- [ ] Employee search, filters, sorting and pagination.
- [ ] Complete Leave request, approval, rejection and cancellation lifecycle.
- [ ] Verify entitlement and balance behavior from tenant policy.
- [ ] Add admin user and role management workflows.
- [ ] Add role-based access-control tests for each persona.

### Phase 3 — Extended modules
- [ ] Time and attendance workflows.
- [ ] Recruitment vacancy and candidate lifecycle.
- [ ] Performance review and KPI workflows.
- [ ] Directory search and role visibility.
- [ ] Cross-module data consistency scenarios.

### Phase 4 — Enterprise observability
- [ ] API contract tests based on documented tenant endpoints.
- [ ] UI/API state consistency checks.
- [ ] Allure environment metadata and executor metadata.
- [ ] CI HTML report publishing and history retention.
- [ ] Structured logs and run correlation IDs.
- [ ] Video capture for selected end-to-end scenarios.

### Phase 5 — Scale and release confidence
- [ ] Firefox and WebKit validation.
- [ ] Parallel execution after data isolation.
- [ ] Responsive viewport suite.
- [ ] Accessibility baseline.
- [ ] Performance baseline and trend analysis.
- [ ] Release quality gates and defect traceability.

---

## 📚 Engineering references

- [Playwright Python documentation](https://playwright.dev/python/docs/intro)
- [Playwright best practices](https://playwright.dev/docs/best-practices)
- [pytest documentation](https://docs.pytest.org/)
- [Allure pytest documentation](https://allurereport.org/docs/pytest/)
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [OrangeHRM official website](https://www.orangehrm.com/)
- [OrangeHRM public demo](https://opensource-demo.orangehrmlive.com/)

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&height=115&color=0:071426,35:0E7490,70:4338CA,100:7E22CE&text=QUALITY%20IS%20ENGINEERED&fontColor=FFFFFF&fontSize=25&animation=twinkling" width="100%" alt="Animated quality engineering footer"/>

**Build for trust. Automate for scale. Diagnose with evidence.**

<sub>OrangeHRM Quality Engineering · Playwright Python · pytest · Allure</sub>

</div>


---

## 🧱 Expanded enterprise repository layout

The repository now includes dedicated locations for additional automation disciplines. A folder being present means the architecture is prepared for that capability; it does **not** mean the corresponding tests or integrations are already implemented.

```text
orangeHRM/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
├── config/                         # Environment and logging configuration
├── framework/
│   ├── api/                         # HTTP client and API adapters
│   ├── assertions/                  # Domain-level reusable assertions
│   ├── components/                  # Reusable UI widgets
│   ├── core/                        # Base page and framework primitives
│   ├── data/                        # Data factories
│   ├── drivers/                     # Browser and context policies
│   ├── observability/               # Logs, traces and diagnostics
│   ├── pages/
│   │   └── modules/                 # Module-specific page object expansion
│   ├── reporting/                   # Allure metadata and attachments
│   ├── security/                    # Safe security test helpers
│   ├── services/                    # Service and integration clients
│   ├── utils/                       # Shared utilities
│   └── workflows/                   # Business journey orchestration
├── tests/
│   ├── accessibility/
│   ├── api/
│   ├── contract/
│   ├── e2e/
│   │   └── modules/
│   ├── integration/
│   ├── performance/
│   ├── security/
│   ├── smoke/
│   ├── unit/
│   └── visual/
├── test_data/
│   ├── factories/
│   ├── files/
│   └── schemas/
├── fixtures/                        # Shared static fixtures
├── scripts/                         # Local and CI helper scripts
├── docker/                          # Container execution assets
├── docs/
│   ├── architecture/
│   ├── decisions/
│   ├── runbooks/
│   └── test-plans/
├── artifacts/                       # Runtime evidence (not source-controlled)
├── logs/                            # Runtime logs (not source-controlled)
└── reports/                         # Generated reports (not source-controlled)
```

### Folder ownership rules

| Area | Owns | Must not own |
|---|---|---|
| `tests/` | Scenario intent, test assertions and markers | Reusable low-level selectors |
| `framework/pages/` | Page locators and page interactions | Cross-module business orchestration |
| `framework/workflows/` | Multi-page business journeys | Browser lifecycle configuration |
| `framework/services/` and `api/` | HTTP and service integration | UI selectors |
| `framework/components/` | Reusable UI widgets | Test-specific assertions |
| `framework/assertions/` | Shared domain expectations | Test data creation |
| `test_data/` | Synthetic data, schemas and upload fixtures | Secrets or real employee records |
| `framework/reporting/` and `observability/` | Diagnostics and evidence | Business test scenarios |
| `docs/` | Architecture, runbooks, plans and decisions | Runtime output |

**Important:** `artifacts/`, `logs/`, and `reports/` are runtime output locations. Keep generated files out of Git unless a specific small baseline or reference artifact is intentionally reviewed and versioned.
