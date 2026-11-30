# Test plan: Restful-Booker API

- **Objective:** verify the main user flows and error handling.
- **In scope:** health, auth, booking create/read/update/delete, validation
- **Out of scope:** load testing and XML payloads
- **Approach:** automated functional tests with PyTest; smoke and regression markers; positive and negative cases.
- **Entry criteria:** application reachable, dependencies installed.
- **Exit criteria:** all smoke tests pass; every failure is either fixed or logged as a defect.
- **Defect handling:** known defects are marked `xfail(strict=True)`, so the run alerts when behaviour changes.
- **Risks:** public demo site can be slow, down, or changed without notice.
