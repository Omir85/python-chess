# Project Roadmap: Mobile Chess and Learning Engine

## Purpose

Evolve this Python/Pygame chess game into a mobile-friendly chess application with an on-device engine that can improve through self-play and games against the user. The engine should offer selectable, exportable playing-strength profiles that work inside the game. Display an Elo estimate only when the project has enough controlled match data to support a defensible estimate.

## Baseline and progress

- **Starting implementation progress:** 0% for this engine/mobile initiative.
- **Development iterations completed for this initiative:** 0.
- Existing chessboard/game code and its tests are the starting point, not completed work toward the new engine/mobile goal. Planning and documentation do not count as an implementation iteration; progress remains **0% / 0 iterations** until implementation begins.
- Progress should be updated against the completion criteria below, not inferred from the existence of this plan.

## Current project evidence and constraints

The default branch currently contains a Python/Pygame application (`main.py`, `chessboard.py`, `board.py`, drawing/UI helpers), a `move.py` model, and `test/test_chessboard.py`. `requirements.txt` currently lists Pygame only. The current interaction loop is for two local players; no chess engine, training/self-play pipeline, model format, model-level selector, Elo tracking, or mobile packaging is present. The README supplied with the repository describes a desktop launch/test flow and future game ideas; it does not claim mobile or engine support.

The work should build on and test the existing rules implementation before relying on it for search or training. Choose the mobile target/runtime and packaging approach early: Pygame is the current UI, but mobile distribution/runtime support has not been established. Keep engine/search and model code independent of rendering so that the existing game and a mobile presentation can share it. Training should run locally with explicit resource limits; do not assume that a full-scale neural-network training stack is suitable for a phone.

## Milestones

### M0 — Reliable chess-game foundation

Audit and close correctness gaps in the existing rules and state handling; establish repeatable tests and a stable position/move interface for an engine. Preserve current playable Pygame behavior while preparing a clean boundary between rules, game flow, rendering, and future engine code.

**Exit criteria:** the supported rules have documented, automated regression coverage; legal-move/state transitions are reliable for the covered cases; a game can be represented and replayed without depending on drawing; and test instructions pass on the supported development environment.

### M1 — On-device engine v1 and strength controls

Implement a practical, deterministic CPU engine behind a small interface, including legal move selection, position evaluation, bounded search, and repeatable difficulty controls. Prefer a transparent, testable baseline before introducing learned weights. Establish latency and memory budgets on the intended mobile-class device.

**Exit criteria:** engine-vs-engine and engine-vs-human games complete legally; fixed positions produce reproducible decisions under fixed settings; difficulty settings demonstrably change search/playing strength without illegal moves; and measured resource use is acceptable for the target device.

### M2 — Integrated mobile play experience

Select and document the mobile platform/runtime, build or package a usable mobile game shell, and connect it to the same engine interface. Add human-vs-engine play, controls for engine strength, and clear game status while retaining a workable desktop development/test path where practical.

**Exit criteria:** install/launch and complete a game on the chosen mobile target; choose a strength profile before or during a new game; engine turns and game-end status are correctly reflected in the UI; and the supported install/test workflow is documented.

### M3 — Learning loop: self-play and user games

Add a locally runnable, bounded learning pipeline that can generate self-play games and optionally learn from user games with the user's consent. Start with a validated, low-cost approach (for example, tuning evaluation parameters or training a compact value/policy model) and compare candidates against a fixed baseline. Keep training data, evaluation, and playing inference separate from the game UI.

**Exit criteria:** training/evaluation runs are reproducible from recorded settings and seeds; self-play and opted-in user games can contribute examples; candidate updates are accepted only when a defined match suite shows improvement or a deliberate trade-off; users can pause/reset learning and see what data is retained; and phone CPU, storage, battery, and privacy constraints are documented.

### M4 — Exportable level models and optional Elo estimate

Package compatible learned weights/configuration as versioned, exportable local artifacts. Integrate model/profile selection into the game and validate that import/export preserves behavior. Add an Elo-style estimate only after establishing a controlled rating protocol and enough games; otherwise show a clearly labelled provisional estimate or omit it.

**Exit criteria:** multiple named strength profiles can be selected and played in-app; artifacts include schema/version, training provenance/settings, and compatibility checks; export/import is verified on a clean install or supported device; and any displayed rating states its protocol, confidence/uncertainty, and provisional nature. No rating is presented as official FIDE/online Elo.

### M5 — Release hardening

Harden mobile performance, persistence, accessibility, error handling, upgrade compatibility, and release packaging. Test long self-play runs, app interruption/restart, model migration, and user-data controls.

**Exit criteria:** the documented release checklist passes on supported devices; failures do not corrupt the active game or saved models; and users can inspect, export, or delete locally retained games/models as documented.

## Delivery principles

- Ship a correct, playable baseline before attempting learning; training cannot repair incorrect chess rules.
- Keep engine decisions and evaluation deterministic in tests, and cap search/training resources on mobile.
- Treat self-play or user-game training as measured improvement, not a claim that the program learns merely because games are recorded.
- Make the model artifact format versioned and portable; do not bind saved models to Pygame widgets or transient app state.
- Collect user games for learning only with clear disclosure and user control.
- Elo estimation is optional and evidence-gated; do not claim a precise rating from a handful of uncalibrated games.
