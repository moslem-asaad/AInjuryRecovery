# Requirements and issue seed

Use these stable keys to create or locate GitHub Issues. GitHub owns status, assignment and discussion once imported. These keys are not GitHub numbers. No item is certified by appearing here. Page numbers refer to the supplied ARD and ADD. Every change needs a linked PR, independent review and passing checks. Track each defect separately with its own reproduction, impact and regression test.

## M1 Foundation

### AR-01 Bootstrap repository and CI

User workflow, ARD pp. 16–19, ADD pp. 49–63.

- [ ] Preserve existing code, exclude local Firebase files, credentials, personal data and private recordings. Maintain README, AGENTS and architecture decisions.
- [ ] Create milestones, issues and a project board. Use an isolated worktree and branch per issue, Conventional Commits and PRs linked by issue number. Require green CI and independent review before merging.
- [ ] Establish the QA plan before feature work. Run analysis, tests, build checks and privacy checks only on confirmed free capacity. Record skips and avoid paid overage.

### AR-02 Provision Firebase and protect access

ARD pp. 12, 15, 18–19, ADD pp. 8–18. Depends on AR-01.

- [ ] Check project ainjuryrecovery on Spark. Match Android com.moslem.AInjuryRecovery, iOS bundle and Web registration. Never enable a trial or billing. Configure Auth, Firestore, indexes and isolated emulators.
- [ ] Deny unknown paths, unverified users, role changes and access across patients, including queries and nested documents. Only one trusted manager UID may administer all patients. Test denied and allowed operations.
- [ ] Verify session changes detach listeners, discard sensitive state and prevent offline reads by another user. Keep sensitive values out of telemetry and error output.

### AR-03 Implement localized interface and navigation

ARD pp. 4–5, 11, 15–17, ADD pp. 28–36, 54–59. Depends on AR-01.

- [ ] Deliver Flutter/Dart Android, iOS and Web entry points, Hebrew RTL by default and extensible message resources. Verify mixed direction email, numbers, dates and validation text.
- [ ] Route guests to login/register, managers to categories with patients, treatment creation and feedback, patients to plans with reports and profile. Block unauthorized deep links.
- [ ] Verify narrow and wide layouts, enlarged text, keyboard navigation, screen reader labels, focus, contrast, loading, empty, failure and retry states with representative users including older adults.

### AR-04 Verify identity and manage profiles

ARD pp. 6, 12–14, 20, ADD pp. 7, 12, 26–28, 33, 41–43, 60–61. Depends on AR-02, AR-03.

- [ ] Require unique identity, valid email and at least eight password characters. Verify email and require login after registration. Cover duplicate, invalid, unverified and incorrect credentials without account disclosure.
- [ ] Handle logout and exit, retain committed progress and require fresh authentication on relaunch. Never persist the password in app data.
- [ ] Let patients view and edit validated name, contact and optional birth date. Let the manager select a patient and open details, treatments and both reports. Resolve glossary meeting information scope before closing.

## M2 Exercise library

### AR-05 Manage categories and video metadata

ARD pp. 6–8, 13, ADD pp. 3, 6, 10–11, 19, 25, 34–39, 49–50, 52, 55–57, 61–63. Depends on AR-04.

- [ ] Manager creates, renames, describes and deletes categories. Validate unique names, optional description and category membership. Reject invalid or missing IDs and collisions including concurrent creates.
- [ ] Add, list, inspect, edit and delete exercises with category, unique name, summary, optional description, creation time and media reference. Reject excessive lengths and wholly numeric descriptions and summaries.
- [ ] Remove deleted exercises from categories and affected plans, revoke playback and preserve historical reports. Test deletion of the last item and changes during a stage.

### AR-06 Curate and approve demonstrations

User exercise agents, ARD pp. 3–5, 11, 13, 16. Depends on AR-02.

- [ ] Record source, creator, reuse or linking permission evidence, attribution, language and category for each candidate. Seed only draft metadata into an authorized isolated Firestore environment. Prevent draft assignment and patient access.
- [ ] Identify gaps, produce original demonstrations using free tools and document provenance. Require recorded physiotherapist approval per version before publication. Withdraw approval when content changes.

### AR-07 Secure media ingestion and playback

ARD pp. 3–8, 10–11, 13–16, 18–19, ADD pp. 3, 5, 8, 19, 23, 35–36, 46, 61–62. Depends on AR-02, AR-05, AR-06.

- [ ] Document zero-billing capacity, privacy, storage and deletion controls. Show a clear unavailable state until a tested secure service exists. Never substitute public URLs for private uploads.
- [ ] Validate actual format, byte size, integrity and duration through ten minutes for both video types. Reject malformed, oversized, overlong and corrupt inputs. Support cancel, interruption cleanup, retry and success confirmation.
- [ ] Support approved external sources including YouTube via validated links or embeds. Confirm playback, pause and replay on all platforms. Restrict private media to authorized roles and current assignments with encrypted transport and storage.

## M3 Treatment and progress

### AR-08 Assign and maintain treatments

ARD pp. 7, 9, 13–14, ADD pp. 4, 10–12, 17–18, 20–21, 40–42, 50–52, 57, 59, 61–62. Depends on AR-04, AR-05, AR-06.

- [ ] Manager selects an existing patient and creates a uniquely named treatment with date, summary, positive stage count, nonempty approved exercise set and individual instructions. Reject invalid references, duplicates and excessive text.
- [ ] Manager updates summary, instructions and exercise membership or deletes a plan. Check concurrent changes and revoke removed access. Preserve read-only completed plans against edits.
- [ ] Patient sees own plans only. Both participants see current stage, total, summary, exercises, instructions and live updates. Exercise media access depends on AR-07.

### AR-09 Record completion and show progress

ARD pp. 3–6, 10, 13–14, ADD pp. 5, 14, 22, 29, 42, 46, 51, 59, 62. Depends on AR-08.

- [ ] A single patient action records a dated exercise acknowledgement visible to patient and manager. Reject wrong owner, unassigned video, duplicate, stale and invalid identifiers.
- [ ] Advance only after all distinct exercises in the current round are complete, reset the round and lock after the last. Verify one-item, repeated, out-of-order and concurrent completions.
- [ ] Show a shared chronological progress report with stage context. Confirm atomic updates, no lost history, explicit handling of offline or failed commits and live synchronization on two devices.

## M4 Feedback and follow-up

### AR-10 Exchange performance feedback

ARD pp. 3–6, 10–14, ADD pp. 5–6, 13–14, 23–24, 29–30, 44–46, 52–53, 58–59, 62. Depends on AR-07, AR-08.

- [ ] Patient uploads a private performance recording against a specific assigned exercise and treatment with optional question. Reject invalid video references, missing media and overlong text.
- [ ] Manager can filter requests by date and patient, open the recording and send feedback to the patient. Patient can view the response and reply textually. Reject unauthorized authors and invalid requests.
- [ ] Show each patient's performance report and the manager's combined queue, including replies, status and live changes. Test both roles and isolation from another patient.

### AR-11 Remove requests and expired media

ARD pp. 12–14, ADD pp. 8, 13–14, 45–46. Depends on AR-10.

- [ ] Allow either participant to delete a request. Revoke access promptly and verify deletion of associated video, messages and references even after partial failure.
- [ ] Automatically remove answered requests after the agreed inactivity window. Test the boundary, a patient follow-up, outstanding requests, concurrency, retries and long periods with no clients online. Record scheduling limitations explicitly.

### AR-12 Notify the correct participant

ARD p. 12. Depends on AR-08, AR-10.

- [ ] Notify the manager on request creation and patient updates. Notify the patient on a response and new treatment.
- [ ] Verify reconnect, duplicate suppression, recipient-only access, background delivery scope, safe notification text and revoked targets. Document which delivery modes are supported.

## M5 Verification and release

### AR-13 Automate regression and independent security review

ARD pp. 7–16, ADD pp. 19–30, 49–53, 60–63. Depends on AR-01. Extend with every feature.

- [ ] Map all 45 ADD unit cases and every acceptance row to executable tests or a named outstanding check. Include valid, invalid and absent IDs, lengths, uniqueness and conflicting updates.
- [ ] Exercise widget, Firebase Rules, emulator integration, Playwright Web and Flutter Android/iOS integration suites. Record platform, command, result and unexecuted checks.
- [ ] Independently review each feature's architecture, maintainability, correctness, performance, privacy and authorization. Link each bug and regression test before closure.

### AR-14 Verify resilience, capacity and delivery

ARD pp. 5, 15–19, ADD p. 60. Depends on AR-02 through AR-13.

- [ ] Measure initialization, registration and login separately against the strict six-second bounds. Test 50 simultaneous synthetic users locally. Measure upload time versus size, buffering and sustained capacity through ten minutes.
- [ ] Exercise interrupted network, database failure, corrupt media, exhausted free quota, restoration and deletion after recovery. Document availability, library growth limits and any unsatisfied continuous-service expectations.
- [ ] Run full regression on Web and physical Android and iOS phones, including two-device manager and patient flows. Use approved original demonstrations and consented synthetic scenarios. Obtain clinical, accessibility and privacy review before real-world use.
