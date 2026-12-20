# Project Backlog: Mobile Chess and Learning Engine

This backlog translates [ROADMAP.md](ROADMAP.md) into small, verifiable tasks. Check an item only after implementation and its acceptance criteria are verified. Items are proposals, not statements that a feature already exists.

## Progress baseline

- **Implementation progress for this initiative:** 0%.
- **Completed development iterations for this initiative:** 0.
- Planning/documentation work, including this roadmap and backlog, is not an implementation iteration and does not change the baseline.

## M0 — Reliable chess-game foundation

- [ ] Inventory current chess rules, UI/game-loop responsibilities, known gaps, and the existing `unittest` coverage; record an explicit supported-rules checklist.
- [ ] Run the existing test suite on a documented Python/Pygame environment and record the baseline failures or passing result.
- [ ] Add regression tests for legal move generation and applying a move, including turn ownership and board-state consistency.
- [ ] Add targeted tests for king safety, check/checkmate/stalemate, castling, promotion, and en passant; fix any uncovered rules defects before engine work depends on them.
- [ ] Add tests for draws and move-history behavior that the game supports; explicitly defer any rule not implemented rather than silently treating it as supported.
- [ ] Define a rendering-independent game/position interface for current position, side to move, legal moves, move application, result, and serialization.
- [ ] Define and test reliable position round-tripping; reject malformed positions clearly. Preserve required state (including castling/en-passant rights and move counters) rather than relying only on piece placement.
- [ ] Separate engine-facing rules/state operations from Pygame event handling and drawing without regressing the current two-player desktop game.
- [ ] Document how to create the development environment, launch the game, and run all tests; add a repeatable test command or lightweight test runner configuration.

**Acceptance:** M0 exit criteria in `ROADMAP.md` are met; tests are automated and repeatable; engine code can consume/apply legal moves without importing rendering code.

## M1 — On-device engine v1 and strength controls

- [ ] Choose a small engine API (position in, legal move out, limits/config in) and define error handling for terminal positions and time/resource limits.
- [ ] Implement a legal-move baseline engine using the project's rules interface; provide deterministic tie-breaking for tests.
- [ ] Add a position evaluator with documented features/weights and unit tests for material balance, side-to-move perspective, and terminal outcomes.
- [ ] Add bounded search with a configurable depth or time/node budget; ensure cancellation/limit handling returns a legal move when one exists.
- [ ] Add search optimizations only behind regression tests and benchmark comparisons (for example move ordering and alpha-beta pruning).
- [ ] Define named initial difficulty profiles using search limits and/or controlled evaluation settings; avoid representing arbitrary depth labels as calibrated player ratings.
- [ ] Add tests for legal engine moves across opening, tactical, check, and terminal positions, plus repeatability for fixed position/configuration.
- [ ] Add an engine-vs-engine match runner that records settings, seeds, results, and game termination reasons without requiring the UI.
- [ ] Benchmark response time and memory on a representative low-resource/mobile-class target; choose documented default limits from measurements.

**Acceptance:** the engine completes legal games against itself and humans, obeys configured bounds, and has reproducible tests and target-device measurements.

## M2 — Integrated mobile play experience

- [ ] Decide the first supported mobile platform, minimum OS/device requirements, Python/runtime strategy, and distribution route; document limitations and rationale before promising support.
- [ ] Verify whether the current Pygame UI is viable on that target. If not, select a mobile UI approach while preserving the rendering-independent chess and engine APIs.
- [ ] Create the smallest installable mobile shell and a documented local development/build workflow.
- [ ] Connect the mobile board UI to the shared position/move interface; preserve legal-move validation and game-end status.
- [ ] Add human-vs-engine game flow, including side selection/new game and a responsive engine-turn lifecycle.
- [ ] Add an in-game strength-profile selector for a new game and show the selected profile during play.
- [ ] Present check, checkmate, stalemate/draw, and engine errors clearly; keep the board recoverable if the engine reaches a failure or limit.
- [ ] Add UI/integration tests for starting games, human moves, engine replies, profile changes, and terminal positions.
- [ ] Test installation and complete games on the chosen device(s); record startup time, engine response time, memory, and known compatibility issues.

**Acceptance:** a user can install the app on the stated target, play a complete human-vs-engine game, and change/select strength as documented.

## M3 — Learning loop: self-play and user games

- [ ] Choose and document an initial learning method appropriate to device resources (for example, evaluation-parameter tuning or a compact learned value/policy model); estimate compute, storage, and battery costs before implementation.
- [ ] Define a versioned game-record/training-example schema with result, move/position data, engine/model version, configuration, and seed where applicable.
- [ ] Add self-play data generation that is bounded by game count, time, storage, and device-resource limits; handle repetition and other game termination rules.
- [ ] Build a reproducible evaluation harness with fixed positions/openings, baseline opponent(s), seeds, and statistically interpretable match summaries.
- [ ] Add candidate-vs-baseline gates; retain a candidate only when evidence meets the chosen acceptance threshold or a documented human-approved trade-off.
- [ ] Store training data and model artifacts separately from UI state; handle interrupted or failed training without corrupting the active playable model.
- [ ] Add explicit user consent/settings for including games against the user; default to clear disclosure and user control over retention, reset, and deletion.
- [ ] Add data validation and privacy tests so malformed games or opted-out games do not enter training.
- [ ] Add progress, pause/stop, completion, and failure reporting for training; explain that collecting games alone does not mean the engine improved.
- [ ] Measure a representative learning run on target mobile hardware and revise default resource budgets based on evidence.

**Acceptance:** a bounded and reproducible training/evaluation cycle can produce a candidate, compare it fairly to a baseline, and retain user control over contributed data.

## M4 — Exportable level models and optional Elo estimate

- [ ] Define a versioned portable model/profile artifact including schema version, engine compatibility, weights/configuration, provenance, and integrity check.
- [ ] Add local export and import, with validation, clear errors for incompatible/corrupt files, and no overwrite of the active model until validation succeeds.
- [ ] Add named model/profile management in the game; let users select an artifact as the active opponent and preserve the built-in safe default.
- [ ] Add compatibility and behavior round-trip tests: exported/imported profile produces the same decisions for fixed test positions under fixed engine settings.
- [ ] Define rating methodology before showing Elo: opponent calibration, time/control settings, game count, color balance, result handling, uncertainty interval, and update cadence.
- [ ] Implement rating estimation only if enough controlled results can be collected; label it as an estimate, show uncertainty/sample size, and make clear it is not an official FIDE or online-platform rating.
- [ ] Otherwise omit Elo from the UI and show a strength/profile label until rating evidence meets the documented threshold.
- [ ] Add tests for rating updates and uncertainty reporting if the feature proceeds; test that small samples are identified as provisional or suppressed.

**Acceptance:** multiple portable profiles can be used in-game, import/export is verified, and any rating displayed is appropriately qualified and evidence-based.

## M5 — Release hardening

- [ ] Add a release test matrix for supported OS/device versions, orientation/screen sizes, memory pressure, and offline play.
- [ ] Test long self-play/training sessions, app background/termination, restart, and recovery of active games and models.
- [ ] Add model/data migration tests and a safe fallback path for unsupported or damaged saved artifacts.
- [ ] Review accessibility, touch targets, contrast, readable game status, and mobile performance.
- [ ] Document local data storage, user-game learning opt-in, export/reset/deletion behavior, and limitations.
- [ ] Prepare a release checklist with clean-install verification, dependency/license review, build reproducibility, and smoke-tested gameplay.

**Acceptance:** the documented release checklist passes on supported devices; game/model state is recoverable or fails safely; users understand and control their retained data.

## Deferred until evidence or need exists

- Large neural networks or prolonged unattended on-device training before the lightweight learning loop is measured.
- Cloud training, remote engine services, online accounts, multiplayer, and automatic uploads of games/models.
- Claims of professional, tournament, or official Elo strength without a validated calibration dataset and protocol.
- Platform expansion beyond the first documented mobile target until the initial mobile release is stable.
