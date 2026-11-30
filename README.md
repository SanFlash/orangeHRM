<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=230&color=0:101827,35:2563eb,70:7c3aed,100:06b6d4&text=ORANGEHRM%20AUTOMATION&fontSize=38&fontColor=ffffff&fontAlignY=38&desc=Enterprise%20UI%20%2B%20API%20Quality%20Engineering&descAlignY=59&animation=fadeIn" width="100%" />

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://python.org)
[![Playwright](https://img.shields.io/badge/Playwright-Python-2EAD33?logo=playwright&logoColor=white)](https://playwright.dev/python/)
[![Pytest](https://img.shields.io/badge/Pytest-Test%20Runner-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org)
[![Allure](https://img.shields.io/badge/Allure-Reporting-FF6A00)](https://allurereport.org/)
[![CI](https://github.com/SanFlash/orangeHRM/actions/workflows/ci.yml/badge.svg)](https://github.com/SanFlash/orangeHRM/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**An evidence-driven, extensible automation framework for OrangeHRM.**

[Architecture](#architecture) · [Coverage](#coverage-strategy) · [Quick start](#quick-start) · [Allure](#allure-reporting)

</div>

---

## Mission

A production-minded QA automation platform combining Playwright Python, pytest, Page Object Model, business workflows, reusable API utilities, isolated test data, failure diagnostics, and Allure reporting.

> **Scope note:** OrangeHRM deployments differ by version, edition, enabled modules, permissions, and customizations. This framework targets the public demo by default. Calibrate selectors and workflows against your authorized tenant before using this as a release gate.

## Framework at a glance

<div align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=18&pause=900&color=22D3EE&center=true&vCenter=true&width=760&lines=Page+Object+Model+%2B+Workflow+Layer;UI+and+API+Quality+Checks;Allure+Steps%2C+Evidence+and+History;CI+Ready+%7C+Configurable+%7C+Extensible" alt="Animated framework capabilities" />
</div>

| Capability | Implementation |
|---|---|
| Browser | Playwright Python; Chromium by default |
| Test runner | pytest, markers, fixtures, parametrization |
| Design | Page objects + business workflow layer |
| Reporting | Allure steps, labels, attachments |
| Diagnostics | Screenshot on failure; trace/video extension points |
| Configuration | Environment variables + .env |
| CI | GitHub Actions |

## Architecture

```mermaid
flowchart TD
    A[pytest suites] --> B[Business workflows]
    B --> C[Page objects]
    C --> D[Playwright browser]
    B --> E[API client]
    D --> F[OrangeHRM UI]
    E --> G[OrangeHRM API]
    H[Environment config] --> A
    I[Test data factories] --> B
    A --> J[Allure metadata and steps]
    D --> K[Screenshots / traces]
    J --> L[Allure results]
    K --> L
    L --> M[HTML report]
```

### Layer ownership

- **Tests:** business intent, scenario orchestration, assertions, severity.
- **Workflows:** multi-page journeys such as employee creation or leave submission.
- **Pages:** locators and page mechanics; no hidden business logic.
- **Core:** configuration, browser lifecycle, logging, waits, shared assertions.
- **API:** HTTP operations and response contracts, independent of UI selectors.
- **Data:** unique disposable records, no shared mutable data.
- **Reporting:** meaningful metadata, screenshots, trace, and logs on failure.

## Repository structure

```text
orangeHRM/
├── config/                  # Typed environment configuration and logging
├── framework/
│   ├── core/                # Base page and shared behavior
│   ├── pages/               # Login, Dashboard, PIM, Leave page objects
│   ├── workflows/           # Reusable user journeys
│   ├── api/                 # API client
│   └── data/                # Unique test data builders
├── tests/
│   ├── smoke/               # Critical quick checks
│   ├── regression/          # Functional regression backlog
│   ├── negative/            # Invalid and boundary paths
│   ├── api/                 # API contract tests
│   └── workflows/           # End-to-end journeys
├── .github/workflows/       # CI pipeline
├── .env.example
├── pytest.ini
├── pyproject.toml
└── requirements.txt
```

## Coverage strategy

This matrix is a **test design backlog**, not a claim that every scenario is already automated. Implemented tests live in `tests/`; tenant-specific cases must be verified before being enabled.

| Domain | Major paths | Minor / negative paths |
|---|---|---|
| Authentication | valid login, logout, session | invalid credentials, empty fields, refresh, protected routes |
| Dashboard | landing, widgets, navigation | role-specific visibility, widget failures |
| Admin / access | users, roles, status | duplicate username, invalid role, least privilege |
| PIM | employee create, search, edit, details | required fields, duplicate ID, cancel, filters, pagination |
| Leave | apply, list, approve/reject, cancel | invalid dates, overlap, entitlement, comments, permissions |
| Time | attendance, timesheets | boundary values, invalid ranges, missing data |
| Recruitment | vacancies, candidates, hiring stages | required fields, invalid email, duplicates |
| Performance | reviews, KPIs | thresholds, missing ratings, access controls |
| Directory | search, employee details | no results, special characters, pagination |
| Cross-cutting | navigation, responsive checks | console errors, broken links, accessibility spot checks |

### Release tiers

1. **PR smoke:** critical read-only checks, fast feedback.
2. **Commit regression:** stable CRUD and workflows with isolated data.
3. **Nightly extended:** negative paths, module breadth, cross-browser/API.
4. **Pre-release:** tenant-specific full regression and exploratory sign-off.

## Quick start

### Requirements

- Python 3.11+
- Git
- Access to an OrangeHRM environment
- Allure CLI to render HTML reports (and its Java runtime requirement)

### Install

```bash
git clone https://github.com/SanFlash/orangeHRM.git
cd orangeHRM
python -m venv .venv

# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

### Configure

Copy `.env.example` to `.env` and set credentials for your authorized test tenant. Never commit `.env` or production credentials.

```env
ORANGEHRM_BASE_URL=https://opensource-demo.orangehrmlive.com
ORANGEHRM_USERNAME=Admin
ORANGEHRM_PASSWORD=replace-me
BROWSER=chromium
HEADLESS=true
SLOW_MO=0
DEFAULT_TIMEOUT_MS=10000
```

The public demo is shared and mutable. Avoid destructive tests and parallel CRUD there; use a dedicated sandbox for full workflows.

### Run

```bash
# All tests
pytest

# Smoke and negative checks
pytest -m "smoke or negative" -v

# One test module
pytest tests/smoke/test_authentication.py -v

# Visible browser (PowerShell)
$env:HEADLESS="false"
pytest -m smoke -s

# macOS / Linux
HEADLESS=false pytest -m smoke -s
```

## Allure reporting

The pytest plugin writes raw result files into `allure-results/`.

```bash
pytest --alluredir=allure-results --clean-alluredir
allure serve allure-results

# Persistent HTML report
allure generate allure-results --clean -o allure-report
allure open allure-report
```

Allure steps explain the journey; labels classify the risk and feature. Screenshots are attached automatically for failures where a page is available. A meaningful report requires tests to run against a configured tenant—never publish fabricated pass counts or placeholder evidence.

## Diagnostics

- **Screenshot:** attached on test failure.
- **Trace:** configure Playwright tracing for retained-on-failure diagnostics; inspect with `playwright show-trace trace.zip`.
- **Video:** enable browser-context recording for suites where video justifies the storage cost.
- **Logs:** include test node ID and context; never log passwords, cookies, or authorization headers.

## Markers

| Marker | Purpose |
|---|---|
| `smoke` | Critical fast validation |
| `regression` | Functional regression coverage |
| `negative` | Invalid and boundary scenarios |
| `api` | API-level checks |
| `slow` | Long-running workflows |
| `destructive` | Mutates/deletes data; opt-in only |

## Engineering standards

- Prefer accessible roles and labels; use CSS/XPath only when needed.
- Avoid fixed sleeps; use Playwright auto-waiting and state assertions.
- Keep page objects focused on UI mechanics and workflows focused on intent.
- Generate unique data and perform cleanup where supported.
- Tests must not depend on execution order.
- Isolate browser contexts per test; parallelize only with safe data isolation.
- Retries are diagnostic, not a cure for flaky tests.
- Keep secrets in environment variables or GitHub Actions secrets.
- Verify tenant-specific behavior before making it a blocking pipeline gate.

## CI pipeline

GitHub Actions installs Python dependencies and Chromium, runs smoke and negative checks, then uploads Allure raw results and diagnostic artifacts. Configure repository secrets `ORANGEHRM_BASE_URL`, `ORANGEHRM_USERNAME`, and `ORANGEHRM_PASSWORD` for authenticated CI. Authenticated tests skip safely when credentials are absent.

## Roadmap

- [x] Framework skeleton and environment configuration
- [x] Playwright + pytest fixtures
- [x] Page objects for login, dashboard, PIM, Leave navigation
- [x] Allure integration and GitHub Actions
- [x] Authentication and navigation smoke coverage
- [ ] Tenant-verified PIM CRUD and validation matrix
- [ ] Leave lifecycle and role-based authorization
- [ ] Recruitment, Time, Performance, Directory modules
- [ ] API contracts and UI/API consistency checks
- [ ] Cross-browser, accessibility, and performance baselines
- [ ] Publish real execution history from controlled test environment

## Troubleshooting

| Symptom | Action |
|---|---|
| Browser executable missing | Run `playwright install chromium` |
| Auth test skipped | Set username and password |
| Selector timeout | Confirm tenant version, module permission, current labels |
| Empty Allure report | Run pytest with `--alluredir=allure-results` |
| Allure command missing | Install Allure CLI and add it to PATH |
| Intermittent failures | Inspect trace and network before adding retries |

## References

- [Playwright for Python](https://playwright.dev/python/docs/intro)
- [pytest](https://docs.pytest.org/)
- [Allure pytest integration](https://allurereport.org/docs/pytest/)
- [OrangeHRM](https://www.orangehrm.com/)

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&height=90&color=0:06b6d4,50:2563eb,100:7c3aed&text=QUALITY%20IS%20ENGINEERED&fontColor=ffffff&fontSize=22&animation=twinkling" width="100%" />
  <sub>Built for maintainability, observability, and trustworthy test evidence.</sub>
</div>
