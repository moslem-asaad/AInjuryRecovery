# Verification plan

Prepared before implementation from ARD §§1–5 and ADD §§1, 5.3, 6, 7. This is a plan. No case is considered passed without a recorded run against the reviewed revision.

## Isolation and gates

Use synthetic profiles, reserved example addresses, disposable generated clips and a demo project on loopback Auth and Firestore emulators. Refuse production endpoints in test harnesses. Reset fixtures between cases. Use a single designated manager, two unrelated patients, one unverified account and an anonymous session. Deny by default. Never record secrets, contact details, health data, video bytes or identifying URLs in artifacts. Use no metered runners, cloud device farms, live load tests, paid storage, trials or billing changes.

Each feature PR links its issue and lists covered IDs, commands, target, revision and outcomes including skips. Run formatting, analyzer, unit, widget and relevant integration suites. Require independent review and passing CI before merge. Open a separate issue for each defect and add a failing regression before fixing. Block release for unresolved access, integrity, clinical approval, retention or privacy failures. Repeat the full suite after integration.

## Unit coverage

| ADD §5.3 IDs | Cases and expected observations |
| --- | --- |
| 1–12 | For get, delete, edit summary and edit description, exercise a member ID, absent ID and malformed ID. Only the first succeeds. Check the exact changed field and unchanged neighbors. |
| 13–20 | Update category description, exercise description, summary and treatment description with meaningful Hebrew and reject digits alone. Preserve optional empty fields where specified. |
| 21–23 | Create treatment with existing exercise IDs. Reject missing or malformed IDs without partial writes. |
| 24–26, 31–33 | Get and delete assigned treatment by valid, unrelated and malformed ID. Only authorized operations succeed. |
| 27–30 | Completion emits one dated progress entry. Reject exercise outside plan, malformed exercise and malformed treatment. |
| 34–42 | Get, create and delete categories. Check existing, absent and invalid names. Creation requires absence. |
| 43–45 | Respond to existing request. Reject unrelated, missing or malformed request IDs with no report changes. |

Expand every text limit with empty, whitespace, boundary, boundary plus one and mixed RTL input. Check case and whitespace normalization, duplicate names, invalid phone and future birth date. Test two exercises over two stages in both orders, duplicate taps, retries, simultaneous devices, stale stage writes, editing an active plan, removing the final exercise and terminal read-only state. Verify each stage requires every distinct assigned exercise and only one transition occurs. Inject a clock for retention tests.

## Acceptance and UI

| ADD §7 scenarios | Expected results |
| --- | --- |
| Register 1–4, login 1–3 | Verify unique email, duplicate, 7 vs 8 characters and malformed email. Require email verification and explicit login. Reject wrong password and unknown users without revealing account existence. Check both role destinations, logout, restart and back navigation. |
| Upload 1–4, category 1–5 | Create, rename, edit, delete and detect duplicate names. Reject oversized summaries and descriptions, invalid references, corrupt media and disallowed sources. Verify category membership, deletion propagation and draft isolation. |
| Create treatment 1–3, view 1, report 1 | Pick a patient and approved exercises, name, date, summary, stages and individual instructions. Reject duplicates and oversize input. Verify assigned list, pause, replay, stage transitions, manager visibility and report history. |
| Create request 1–3, respond 1–2 | Require valid private performance clip and assigned exercise. Allow optional question. Reject excessive text and invalid media. Verify manager playback, response, patient reply, report filtering by date and deletion by either party. |

Widget tests cover initial Hebrew RTL, localized errors, field focus, semantics, keyboard navigation, accessible targets, contrast, 200% text, narrow portrait, landscape and desktop. Include loading, empty, error, offline, retry, cancellation and disposal during async work. Check profile edits and manager view, patient switch and unread state.

Use Playwright on Web with isolated browser contexts and Flutter integration_test on Android and iOS. Drive two sessions from registration through assignment, completion, feedback, reply and logout. Expect live updates and exactly one notification per assignment, new request, patient update and response. Verify no sensitive lock-screen content. Repeat on physical Android and iOS devices in opposite roles, covering backgrounding and reconnect. Record unsupported targets explicitly.

## Security, media and reliability

- Exercise Firestore rules directly with emulator clients. Check get, list, query, create, update, delete, batched writes and transaction retries. Reject guests, unverified users, forged roles, a second manager, cross-patient access, owner changes, unknown fields, unassigned media, arbitrary progress and writes after completion. Check allowed paths too. Revoke assignment during playback and verify subsequent access fails. Inspect caches on logout.
- Verify clinician approval and rights evidence before publication. Reject unsupported formats, disguised extensions, invalid metadata, empty files and videos above ten minutes. Check exactly ten minutes, size limits, interruption, integrity, authenticated access and deletion of orphaned media. Verify both clip and request disappear after the configured answered inactivity period, with tests just before and at expiry. Unanswered or reopened requests must survive.
- Measure cold initialization, registration and login individually against the ARD under-six-second target. Record sample count, p50, p95, max, failures and hardware. Increase local load to 50 simultaneous synthetic users and check lost or duplicate events. Compare upload times over increasing file sizes, startup latency and buffering. Emulator measurements cannot establish production availability. Rehearse disconnect, database failure, rollback and recovery with synthetic data.
