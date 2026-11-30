# Graph Report - Atlas-iOS_Dev_center  (2026-11-30)

## Corpus Check
- 333 files · ~299,292 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 35 file(s) not represented in the graph (top: .css 20, (none) 10, .csv 1)

## Summary
- 4293 nodes · 11111 edges · 204 communities (160 shown, 44 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 1381 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fefbda37`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .worker
- build_prompt
- Reason
- answer
- Downloader
- server.py
- Button
- 7. What Phase 2 needs from the engine
- ServerTestCase
- OllamaClient
- re
- export_csv
- App.tsx
- Worker
- .downloader
- Progress
- ref_react
- api_models.py
- create_app
- Results.tsx
- session.ts
- csv_loader.py
- api-types.ts
- load_csv
- Settings.tsx
- Engine
- github/client.ts
- app/page.tsx
- electron-builder.yml
- .new_run
- downloads/page.tsx
- src/package.json
- next
- ipc.ts
- ref_node_path
- Button
- HealthProbe
- main/index.ts
- Atlas — Architecture
- Database
- RunWatcher
- bridge.ts
- _Cli
- CliTests
- EngineProcess
- load_table
- Files
- CutoffDemo.tsx
- check_licenses.py
- test_api_support.py
- stubs.ts
- _Listed
- limits.ts
- menus.ts
- compilerOptions
- ResultsMockup.tsx
- compilerOptions
- compilerOptions
- harness.py
- Reason
- Atlas: private, on-device résumé screening for campus hiring
- Progress.tsx
- compilerOptions
- hardware.py
- main
- EasyOcrEngine
- precheck
- When a student needs attention
- Branding: Swift app icon and hello splash
- demo.mjs
- Downloaded
- Troubleshooting
- ClientTests
- OllamaInstall
- AGENTS.md — Atlas
- gen-api-types.mjs
- compilerOptions
- scripts
- Step 1.0 — Baseline on Windows
- estimate
- 2. Steps
- devDependencies
- configure_logging
- Atlas website
- Starting Atlas: commands
- contrast.test.ts
- Files
- hardware.py
- FakeResponse
- Files
- README.md
- app/package.json
- clean_text
- Phase 3 Summary — Atlas made shippable
- StubServer
- test
- render-icons.mjs
- Smoke test 1: the Phase 1 engine on real student data
- .list_models
- input_columns
- Step 2.3 — The design system (`app/renderer/design/`)
- Installing and using Atlas
- plan_download
- steps
- Deploying the Atlas website on Vercel: final checklist
- .close
- followEvents
- Third-party notices
- Findings
- Delivery check: Atlas 0.2.0
- Step 2.6 — Screen: Progress
- DownloaderTestCase
- Step 3.2 — Scoring quality: anchored rubric and eval harness
- RunTests
- SystemUnavailable
- Step 3.5 — Packaging: the engine binary, the installers, signing by secrets
- Step 3.6 — CI on Windows and macOS
- .estimate
- split_sections
- release
- installed.spec.ts
- Phase 2 Summary — the Atlas desktop app
- 1. Build the real set
- The demo flake: a student failed during an outage (rule 5)
- README, LICENSE, START_CMDS and a third-party licence check
- Step 1.10 — Stub servers and end-to-end tests
- TransientError
- Step 2.1 — The local API (`engine/server.py`)
- Step 2.2 — The Electron shell (`app/main`, `app/preload`)
- Step 2.4 — Screens, part 1: Welcome, then Upload and Model
- Step 2.5 — Screens, part 2: Criteria, then Cutoffs, then Review and Timeline
- Step 2.7 — Screen: Results
- Step 2.9 — End-to-end flows, keyboard, performance
- Step 3.1 — Required before real use
- Step 3.4 — Native-feel quick wins
- Step 3.7 — Docs for the firm
- wait_for_gate
- ._handler
- placements
- ci.yml
- env
- with
- OcrUnavailable
- schema.py
- Code signing: what to buy and how to add it
- _read_rows
- .system
- .read
- Any
- electron.vite.config.ts
- How Atlas handles student data
- smoke_engine.py
- open_checked
- Step 1.8 — CSV export
- LicenceCheckTests
- Atlas 0.2.0
- clean_text
- Step 3.0 — The graph: privacy check, ignore rules and CLAUDE.md
- _FormScanner
- control_server
- ConstraintsTests
- build
- on
- Atlas — Build Plan
- .prettierrc.json
- ._handler
- When a screening pauses
- LaunchTests
- assets.d.ts
- Files
- app/tsconfig.json
- _Sortable
- Atlas service capacity
- electron-builder@^26.15.3
- @fontsource-variable/inter
- react@^19.3.0
- @types/node@^24.19.0
- @types/react@^19.3.0
- @types/react-dom@^19.3.0
- typescript@^7.0.2
- .extract
- report.md
- Public_assets/README.md
- src/AGENTS.md
- Stubs
- json
- NetworkErrorTests
- 13. LLM scoring
- GraphAuditTests
- ExportError
- exploding_writer

## God Nodes (most connected - your core abstractions)
1. `Database` - 138 edges
2. `Engine` - 82 edges
3. `OllamaClient` - 72 edges
4. `create_app()` - 72 edges
5. `Worker` - 72 edges
6. `Button` - 57 edges
7. `Progress` - 51 edges
8. `Reason` - 50 edges
9. `TransientError` - 50 edges
10. `Pause` - 49 edges

## Surprising Connections (you probably didn't know these)
- `Failure handling` --references--> `InvalidArgument`  [INFERRED]
  docs/summaries/phase3/step-3.4-native-feel.md → app/main/validate.ts
- `How it works` --references--> `useRunEvents()`  [INFERRED]
  docs/summaries/phase2/step-2.6-progress.md → app/renderer/api/events.ts
- `What was built` --references--> `ScoreBand()`  [INFERRED]
  docs/summaries/phase2/step-2.7-results.md → app/renderer/design/band.tsx
- `4. Steps` --references--> `ScoreBand()`  [INFERRED]
  docs/summaries/PHASE2_SUMMARY.md → app/renderer/design/band.tsx
- `Key decisions and why` --references--> `Stepper()`  [INFERRED]
  docs/summaries/phase2/step-2.9-e2e-performance.md → app/renderer/design/controls.tsx

## Import Cycles
- 2-file cycle: `app/renderer/screens/setup/Review.tsx -> app/renderer/screens/setup/SetupFlow.tsx -> app/renderer/screens/setup/Review.tsx`
- 2-file cycle: `app/renderer/screens/setup/Criteria.tsx -> app/renderer/screens/setup/SetupFlow.tsx -> app/renderer/screens/setup/Criteria.tsx`
- 2-file cycle: `app/renderer/screens/setup/Cutoffs.tsx -> app/renderer/screens/setup/SetupFlow.tsx -> app/renderer/screens/setup/Cutoffs.tsx`
- 2-file cycle: `app/renderer/screens/setup/SetupFlow.tsx -> app/renderer/screens/setup/UploadModel.tsx -> app/renderer/screens/setup/SetupFlow.tsx`

## Communities (204 total, 44 thin omitted)

### Community 0 - ".worker"
Cohesion: 0.05
Nodes (34): 6. Run state machine, How it works, Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations (+26 more)

### Community 1 - "build_prompt"
Cohesion: 0.09
Nodes (18): Tests, 4. Definition of done: evidence, a. Identity leak, _allocate(), build_prompt(), _claims_lines(), _context_lines(), _defang() (+10 more)

### Community 2 - "Reason"
Cohesion: 0.06
Nodes (31): Files, Files, control_server(), link(), main(), make_file(), serve(), serve_files() (+23 more)

### Community 3 - "answer"
Cohesion: 0.14
Nodes (9): ChatResult, Scorer, LiveOllamaTest, answer(), FakeClient, MismatchAndCapTests, ScorerTests, TenPageTests (+1 more)

### Community 4 - "Downloader"
Cohesion: 0.14
Nodes (6): Downloader, _fsync_dir(), _is_signin(), _looks_like_html(), _prepend(), _read_head()

### Community 5 - "server.py"
Cohesion: 0.05
Nodes (11): How TROUBLESHOOTING.md can't drift, criteria_hash(), DatabaseError, InvalidTransitionError, RecoveryReport, RunLockedError, Flag, Pause (+3 more)

### Community 6 - "Button"
Cohesion: 0.11
Nodes (40): Chip(), defaultRunName(), formatDate(), formatPerResume(), formatRange(), greeting(), plural(), Criteria() (+32 more)

### Community 7 - "7. What Phase 2 needs from the engine"
Cohesion: 0.08
Nodes (8): Headless CLI (Built, Phase 1), Changelog, 1. Overview, 3. Steps, 6. Known weaknesses and risks (most severe first), 7. What Phase 2 needs from the engine, Phase 1 Summary — the Atlas engine, _dict()

### Community 8 - "ServerTestCase"
Cohesion: 0.06
Nodes (13): AuthTests, BootTests, CancelTests, CaptivePortalTests, ConfigLockTests, ErrorBodyTests, FlowTests, ResultsPagingTests (+5 more)

### Community 9 - "OllamaClient"
Cohesion: 0.06
Nodes (21): Files, A hardening found on the way: Ollama must be on this computer, Files, Graph usefulness (this step), How to try it yourself, Known limitations, Leaving the laptop as it was, Step 3.8 — Verification (+13 more)

### Community 10 - "re"
Cohesion: 0.09
Nodes (24): Files, _lookup(), _match(), _norm(), apply(), build_lexicon(), common_words(), Lexicon (+16 more)

### Community 11 - "export_csv"
Cohesion: 0.24
Nodes (7): Files, How it works, _cells(), _escape(), export_csv(), PlacementLike, _select()

### Community 12 - "App.tsx"
Cohesion: 0.06
Nodes (37): App(), queries, Screens(), Shell(), useEngineState(), useHashRoute(), usePlatform(), copies (+29 more)

### Community 13 - "Worker"
Cohesion: 0.06
Nodes (18): Concepts to learn, Failure handling, Files, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 1.7 — The resumable job loop (+10 more)

### Community 14 - ".downloader"
Cohesion: 0.28
Nodes (4): confirm_page(), html(), HtmlTrapTests, SizeTests

### Community 15 - "Progress"
Cohesion: 0.11
Nodes (26): open(), screenshots(), Detail, open(), opened, Row, Run, close() (+18 more)

### Community 16 - "ref_react"
Cohesion: 0.05
Nodes (50): Band, ChipProps, Handle, HANDLE_LABEL, ScoreBand(), ScoreBandProps, Harness(), ButtonProps (+42 more)

### Community 17 - "api_models.py"
Cohesion: 0.06
Nodes (56): ActivityOut, BucketCountsOut, BucketDeltaOut, CandidateInfoOut, CandidateOut, ClearFiltersOut, ConfirmOut, CountsOut (+48 more)

### Community 18 - "create_app"
Cohesion: 0.06
Nodes (53): DeletedOut, create_app(), _api_error(), app_events(), _busy(), data_delete(), _db(), _db_invalid() (+45 more)

### Community 19 - "Results.tsx"
Cohesion: 0.09
Nodes (40): PillBucket, CandidateSheet(), CutoffPopover(), CutoffPopoverProps, describeDelta(), NAMES, Failure, isMoveTarget() (+32 more)

### Community 20 - "session.ts"
Cohesion: 0.11
Nodes (35): login(), LoginState, logout(), AuthConfig, readAuthConfig(), warnAuthMisconfigured(), COMPARE_KEY, constantTimeEqual() (+27 more)

### Community 21 - "csv_loader.py"
Cohesion: 0.09
Nodes (25): How it works, _build_report(), _cell_text(), _claim(), _clean_cell(), _decode(), _fail(), _find_header() (+17 more)

### Community 22 - "api-types.ts"
Cohesion: 0.05
Nodes (44): ExportSheetProps, VIEWS, ActivityOut, BucketCountsOut, CandidateInfoOut, ClearFiltersOut, ConfirmOut, CountsOut (+36 more)

### Community 23 - "load_csv"
Cohesion: 0.12
Nodes (12): _join_limited(), load_csv(), render_report(), ContractTests, CsvTestCase, drive(), EncodingAndDelimiterTests, FileLevelTests (+4 more)

### Community 24 - "Settings.tsx"
Cohesion: 0.14
Nodes (43): Harness(), Linked(), Segments(), SheetHarness(), SegmentedControl(), Select(), Slider(), Stepper() (+35 more)

### Community 25 - "Engine"
Cohesion: 0.07
Nodes (8): How it works, ApiError, _clear_logs(), _empty_folder(), Engine, PendingTable, _safe_filename(), _unlink()

### Community 26 - "github/client.ts"
Cohesion: 0.12
Nodes (24): checkDownloadUrl(), createReleaseClient(), classify(), fetchLatest(), getDownloadUrl(), getLatestRelease(), getSummary(), lookUpLatest() (+16 more)

### Community 27 - "app/page.tsx"
Cohesion: 0.16
Nodes (16): HomePage(), SECTIONS, Cutoffs(), Details, Evidence(), HowItWorks(), STEPS, FACTS (+8 more)

### Community 28 - "electron-builder.yml"
Cohesion: 0.05
Nodes (41): appId, asar, copyright, directories, buildResources, output, dmg, sign (+33 more)

### Community 29 - ".new_run"
Cohesion: 0.08
Nodes (9): ClearFiltersTests, DbTestCase, MigrationTests, OverrideAndSettingsTests, RecoveryTests, ScoringDurationTests, StateMachineTests, claim() (+1 more)

### Community 30 - "downloads/page.tsx"
Cohesion: 0.07
Nodes (48): What was built, server-only, Context, dynamic, GET(), NO_STORE, STATUS, unauthorized() (+40 more)

### Community 31 - "src/package.json"
Cohesion: 0.06
Nodes (37): eslint-config-next, dependencies, next@16.4.5, react@19.3.1, react-dom@19.3.1, description, devDependencies, eslint@^9.0.0 (+29 more)

### Community 32 - "next"
Cohesion: 0.09
Nodes (19): next, DownloadsLoading(), LoginPage(), metadata, Props, NotFound(), LoginForm(), FinalCta() (+11 more)

### Community 33 - "ipc.ts"
Cohesion: 0.13
Nodes (34): IpcContext, OLLAMA_DOWNLOAD_URL, registerIpc(), handle(), TOO_LARGE, CheckedRequest, compile(), copy() (+26 more)

### Community 34 - "ref_node_path"
Cohesion: 0.10
Nodes (21): builtInstaller(), executable, expectMacBundleIcon(), macShowsTheIcon(), orangeShare(), pngColourShare(), pngOrangeShare(), IconName (+13 more)

### Community 35 - "Button"
Cohesion: 0.14
Nodes (38): api(), ApiFailure, ApiResponse, buildPath(), CallOptions, messageOf(), Part, isPullEvent() (+30 more)

### Community 36 - "HealthProbe"
Cohesion: 0.12
Nodes (6): 8. Failure classification, HealthProbe, FakeSocket, HealthTests, probe(), connect()

### Community 37 - "main/index.ts"
Cohesion: 0.10
Nodes (35): buildMenu(), confirmAndQuit(), createWindow(), engine, iconPlace, isAppUrl(), navigate(), overlayColors() (+27 more)

### Community 38 - "Atlas — Architecture"
Cohesion: 0.12
Nodes (16): 10. CSV ingest and pre-flight, 11. Downloading résumés, 12. Text and section extraction, 14. Buckets, cutoffs and minimum fill, 18. UI screens and flow, 19. Security and privacy, 1. System context, 20. Filesystem layout (+8 more)

### Community 39 - "Database"
Cohesion: 0.08
Nodes (18): Hard rules (never break these), bucket(), 5. Candidate state machine, 7. The worker pipeline, 9. Crash recovery, Hard rules (never break these), 2. One candidate, from CSV row to exported line, 5. Deviations from ARCHITECTURE.md (all reflected in it now) (+10 more)

### Community 40 - "RunWatcher"
Cohesion: 0.10
Nodes (16): notificationFor(), Preferences, QUIET_REASONS, RunStatus, RunWatcher, RunWatcherDeps, watcher(), Concepts to learn (+8 more)

### Community 41 - "bridge.ts"
Cohesion: 0.08
Nodes (15): atlas, listeners, Window, ExportOut, ApiErrorBody, AtlasBridge, Channels, ExportView (+7 more)

### Community 42 - "_Cli"
Cohesion: 0.12
Nodes (12): Concepts to learn, Failure handling, Files, How to try it yourself, Key decisions and why, Known limitations, Step 1.9 — The headless CLI, Tests (+4 more)

### Community 43 - "CliTests"
Cohesion: 0.14
Nodes (5): Failure handling, run_event_lines(), CliTests, paused(), wait_past_pauses()

### Community 44 - "EngineProcess"
Cohesion: 0.10
Nodes (11): engineCommand, EngineOptions, EngineProcess, EXIT_LOCKED, findRepo(), lockedMessage(), watcher, ReadyLineParser (+3 more)

### Community 45 - "load_table"
Cohesion: 0.15
Nodes (6): load_table(), CellTextTests, CsvStillWorksTests, TableTestCase, XlsTests, XlsxTests

### Community 46 - "Files"
Cohesion: 0.12
Nodes (13): Files, Evaluation, ScoreResult, _compact(), detect_injection(), names_a_claim(), normalise(), quote_found() (+5 more)

### Community 47 - "CutoffDemo.tsx"
Cohesion: 0.12
Nodes (17): CutoffDemo(), DEFAULTS, describe(), Dot, GROUPS, Slider(), SliderProps, clamp() (+9 more)

### Community 48 - "check_licenses.py"
Cohesion: 0.16
Nodes (14): _app_imports(), brand_assets(), brand_problems(), main(), _manifest(), _marker_applies(), _npm_licence(), npm_packages() (+6 more)

### Community 49 - "test_api_support.py"
Cohesion: 0.08
Nodes (19): Files, Failure handling, How it works, How to try it yourself, Key decisions and why, Release 0.3.0 — Input fields box and typed department filter, Tests, What was built (+11 more)

### Community 50 - "stubs.ts"
Cohesion: 0.13
Nodes (25): Hooks, Request, DemoLib, DemoStubs, SetupOptions, startScreening(), waitForStatus(), APP_DIR (+17 more)

### Community 51 - "_Listed"
Cohesion: 0.09
Nodes (6): ResultRowOut, publish(), _Listed, sort_rows(), ras(), row()

### Community 52 - "limits.ts"
Cohesion: 0.14
Nodes (10): addressFromHeaders(), Entry, FailureLimiter, LimitDecision, LimiterOptions, globalForLimits, limiters, LIMITS (+2 more)

### Community 53 - "menus.ts"
Cohesion: 0.21
Nodes (11): BUCKET_LABEL, copyFailedMessage(), menuLabel(), MINOR, rowMenuTemplate(), build(), Item, RowMenuChoice (+3 more)

### Community 54 - "compilerOptions"
Cohesion: 0.10
Nodes (20): compilerOptions, esModuleInterop, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+12 more)

### Community 55 - "ResultsMockup.tsx"
Cohesion: 0.11
Nodes (27): metadata, viewport, Hero(), Overnight(), Alert(), Ban(), ChevronLeft(), CircleCheck() (+19 more)

### Community 56 - "compilerOptions"
Cohesion: 0.10
Nodes (20): compilerOptions, allowImportingTsExtensions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib (+12 more)

### Community 57 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, esModuleInterop, exactOptionalPropertyTypes, isolatedModules, lib, module, moduleResolution, noEmit (+11 more)

### Community 58 - "harness.py"
Cohesion: 0.06
Nodes (26): Files, BucketResult, compute_buckets(), Placement, write_set(), evaluate(), _leaks(), _ranks() (+18 more)

### Community 59 - "Reason"
Cohesion: 0.07
Nodes (13): CandidateError, Reason, Sample, Extraction, PdfExtractor, make_pdf(), make_ten_page_resume(), ExtractTestCase (+5 more)

### Community 60 - "Atlas: private, on-device résumé screening for campus hiring"
Cohesion: 0.10
Nodes (20): 1. System context, 2. Process model, 3. The résumé pipeline, 5. Run states, 6. Data model (schema version 3), 7. One screening, from the click to the export, 8. How a score becomes a bucket, Atlas: private, on-device résumé screening for campus hiring (+12 more)

### Community 61 - "Progress.tsx"
Cohesion: 0.13
Nodes (26): PullEvent, useAppEvents(), useRunEvents(), useSubscription(), EmptyState(), Spinner(), formatClock(), formatDuration() (+18 more)

### Community 62 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, esModuleInterop, isolatedModules, jsx, lib, module, moduleResolution (+10 more)

### Community 63 - "hardware.py"
Cohesion: 0.21
Nodes (3): FakePs, HardwareTests, mac_sysctl()

### Community 64 - "main"
Cohesion: 0.07
Nodes (9): main(), DataDirLock, _lock(), _unlock(), build_parser(), export_openapi(), main(), LockTests (+1 more)

### Community 66 - "precheck"
Cohesion: 0.11
Nodes (12): 1 · The estimate on Windows, 2 · The window size on a small screen, 4 · "Copy RA number" on macOS, CI fixes: four failures on the first full CI run (2026-10-02), Open (not changed), Tests, precheck(), result() (+4 more)

### Community 67 - "When a student needs attention"
Cohesion: 0.11
Nodes (19): Google Drive is limiting downloads. Retry later., Link is private. Ask the student to set sharing to "Anyone with the link"., No readable text was found in the résumé., Something went wrong while processing this résumé., The download timed out., The file host refused the download., The file host returned an error., The file is larger than 20 MB. (+11 more)

### Community 68 - "Branding: Swift app icon and hello splash"
Cohesion: 0.22
Nodes (8): Branding: Swift app icon and hello splash, Step 0: a clean branch, Step 1: what the SVGs contain, and the clean copies, Step 2: the app icon, Step 4: licence and notices, Step 6: everything locally, and the packaged app, The "hello" drawing (after review), The release pipeline

### Community 69 - "demo.mjs"
Cohesion: 0.17
Nodes (14): app, args, build, dataDir, electron, fast, APP_DIR, DEMO_FILE (+6 more)

### Community 70 - "Downloaded"
Cohesion: 0.13
Nodes (6): Downloaded, FakeDownloader, FakeExtractor, FakeHealth, _files_in(), ManualClock

### Community 71 - "Troubleshooting"
Cohesion: 0.15
Nodes (13): Another copy of Atlas is already open on this computer. Quit it, then open Atlas again., Atlas's database was damaged and there was no backup, so Atlas started with an empty one. The damaged copy was kept in the “damaged” folder of Atlas's data folder., Atlas's database was damaged, so it was restored from the backup made on qwen3:8b. Screenings after that need to be run again. The damaged copy was kept in the “damaged” folder of Atlas's data folder., Downloading a model, High score without supporting evidence, Notes on a screened student (flags), Possible instructions to the AI found in résumé, Résumé longer than 10 pages; pages 11+ not read (+5 more)

### Community 72 - "ClientTests"
Cohesion: 0.15
Nodes (5): ClientTests, FakeHttp, FakeHttpResponse, prepared(), stream_lines()

### Community 73 - "OllamaInstall"
Cohesion: 0.22
Nodes (5): find_ollama(), OllamaInstall, start_ollama(), FindTests, StartTests

### Community 74 - "AGENTS.md — Atlas"
Cohesion: 0.12
Nodes (16): AGENTS.md — Atlas, Commands, Design rules (Phase 2 UI), Glossary, How to work in this repo, Navigating the codebase (graphify), Repo layout, The one promise (+8 more)

### Community 75 - "gen-api-types.mjs"
Cohesion: 0.26
Nodes (15): bodyType(), byKey(), field(), generate(), here, inlineObject(), namedType(), OUT_PATH (+7 more)

### Community 76 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, esModuleInterop, isolatedModules, lib, module, moduleResolution, noEmit, noUncheckedIndexedAccess (+8 more)

### Community 77 - "scripts"
Cohesion: 0.12
Nodes (16): scripts, build, demo, demo:fast, demo:reset, dev, dist, e2e (+8 more)

### Community 78 - "Step 1.0 — Baseline on Windows"
Cohesion: 0.15
Nodes (11): Concepts to learn, Failure handling, Files, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 1.0 — Baseline on Windows (+3 more)

### Community 79 - "estimate"
Cohesion: 0.16
Nodes (4): estimate(), ewma(), remember(), EstimateTests

### Community 80 - "2. Steps"
Cohesion: 0.12
Nodes (15): 0.0 Setup check (do this before anything else), 0. Read first, in this order, 1.10 Stub servers and end-to-end tests, 1.3 `engine/ingest/csv_loader.py`: CSV loading and the pre-flight report, 1.4 `engine/ingest/downloader.py`: downloading résumés, 1.5 `engine/extract/`: text and section extraction, 1.8 `engine/export.py`: CSV export, 1.9 `engine/cli.py`: headless proof of Phase 1 (+7 more)

### Community 81 - "devDependencies"
Cohesion: 0.13
Nodes (15): devDependencies, electron@^44.4.5, jsdom@^30.1.1, lucide-react@^1.48.0, motion@^13.4.4, @playwright/test@^1.63.0, prettier@^3.9.9, @tanstack/react-query@^5.104.0 (+7 more)

### Community 82 - "configure_logging"
Cohesion: 0.12
Nodes (5): configure_logging(), remove_logging(), scrub(), ScrubPII, LogTests

### Community 83 - "Atlas website"
Cohesion: 0.13
Nodes (14): Atlas website, Changing the words, Deploying on Vercel, Design notes, Environment variables, Hosting elsewhere, How a download works, How releases must look (+6 more)

### Community 84 - "Starting Atlas: commands"
Cohesion: 0.13
Nodes (15): 10. Where data lives, 11. Troubleshooting top 10, 1. Prerequisites, 2. First-time setup, 3. Start Ollama, 4. Run the app (development), 5. Demo mode: every screen, no real data, 6. The engine on its own (+7 more)

### Community 85 - "contrast.test.ts"
Cohesion: 0.18
Nodes (12): BACKGROUNDS, contrast(), css, DARK_MEDIA, luminance(), over(), parse(), resolve() (+4 more)

### Community 86 - "Files"
Cohesion: 0.18
Nodes (6): 15. Time estimate, Files, Estimate, options_from_env(), stub_ollama_finder(), stub_ollama_starter()

### Community 87 - "hardware.py"
Cohesion: 0.18
Nodes (8): _cpu_name(), Hardware, _ollama_gpu(), _OllamaPs, _os_name(), profile(), _ram_gb(), _run()

### Community 88 - "FakeResponse"
Cohesion: 0.17
Nodes (5): FakeResponse, FakeSession, HappyPathTests, pdf(), StatusTests

### Community 91 - "app/package.json"
Cohesion: 0.15
Nodes (12): author, description, eslint@^10.11.0, react-dom@^19.3.0, eslint, react-dom, license, main (+4 more)

### Community 92 - "clean_text"
Cohesion: 0.29
Nodes (7): Concepts to learn, Failure handling, How to try it yourself, Key decisions and why, Known limitations, Step 1.5 — Text and section extraction, What was built

### Community 93 - "Phase 3 Summary — Atlas made shippable"
Cohesion: 0.15
Nodes (13): 1. Overview, 2. Steps, 3. Definition of done: evidence, 4. Numbers the owner asked for, 5. Design changes vs ARCHITECTURE (all reflected in it now), 6. Did graphify help? (honest finding), 7. Known weaknesses (most severe first), 8. Ready for real use? (+5 more)

### Community 94 - "StubServer"
Cohesion: 0.10
Nodes (3): How it works, _QuietServer, StubServer

### Community 95 - "test"
Cohesion: 0.17
Nodes (13): strategy, name, os, target, test, include, os, fail-fast (+5 more)

### Community 96 - "render-icons.mjs"
Cohesion: 0.11
Nodes (15): decodeRgba(), ICONS, pngSize(), sums, bitmap(), { _electron: electron }, HERE, ico() (+7 more)

### Community 97 - "Smoke test 1: the Phase 1 engine on real student data"
Cohesion: 0.17
Nodes (11): b. Downloads, c. Extraction, d. Scoring, e. Cleanup, How to reproduce (on the owner's machine), Result at a glance, Smoke test 1: the Phase 1 engine on real student data, Step 6: checks on the real data (+3 more)

### Community 99 - "input_columns"
Cohesion: 0.50
Nodes (3): 17. Local API, Files, input_columns()

### Community 100 - "Step 2.3 — The design system (`app/renderer/design/`)"
Cohesion: 0.18
Nodes (10): info(), Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 2.3 — The design system (`app/renderer/design/`) (+2 more)

### Community 101 - "Installing and using Atlas"
Cohesion: 0.18
Nodes (11): 1. Install Ollama, 2. Install Atlas, 3. The first run, 4. Your first screening, 5. Overnight checklist, 6. Where your data lives, 7. Updating and uninstalling, Installing and using Atlas (+3 more)

### Community 102 - "plan_download"
Cohesion: 0.11
Nodes (10): Before and after on this laptop (`perf.spec`, 3 runs each, standalone), CI, Live cutoffs: the first key press was close to its limit, The fix (engine only; the screen didn't change), What the profile showed, DownloadPlan, link_kind(), plan_download() (+2 more)

### Community 103 - "steps"
Cohesion: 0.33
Nodes (11): steps, steps, continue-on-error, id, if, name, run, shell (+3 more)

### Community 104 - "Deploying the Atlas website on Vercel: final checklist"
Cohesion: 0.18
Nodes (10): Deploying the Atlas website on Vercel: final checklist, Good habits, If something goes wrong, Publishing a new version later, Step 1: Put the code on GitHub, Step 2: Set the environment variables in Vercel, Step 3: Deploy, Step 4: Open the right address (+2 more)

### Community 105 - ".close"
Cohesion: 0.14
Nodes (3): CompletedRunCutoffTests, DbTestCase, SchemaTests

### Community 106 - "followEvents"
Cohesion: 0.31
Nodes (6): followRunStatuses(), followEvents(), FollowOptions, sleep(), SseMessage, SseParser

### Community 107 - "Third-party notices"
Cohesion: 0.20
Nodes (10): click(), Brand assets, Bundled packages, Copyleft, restrictive or notable licences (read first), JavaScript packages (bundled into the app by vite, plus the Electron runtime), Needs a decision: PyMuPDF, Not shipped, but used by Atlas, Python packages (bundled into the engine by PyInstaller) (+2 more)

### Community 108 - "Findings"
Cohesion: 0.20
Nodes (9): CI audit: what can behave differently on Windows, macOS and the development laptop, Failures in the last five runs, Files that exist only on the development laptop, Findings, Packaging, signing, macOS security, Processes, ports, file locks, Still risky after this branch, Temporary, home and user-data folders (+1 more)

### Community 109 - "Delivery check: Atlas 0.2.0"
Cohesion: 0.20
Nodes (9): Blocker: GitHub Actions billing, Brand (as you asked), Delivery check: Atlas 0.2.0, In CI (GitHub Actions), On this laptop (Windows 11, at `0ed034c`), Verdict, What's left, in order, What was checked, and the results (+1 more)

### Community 110 - "Step 2.6 — Screen: Progress"
Cohesion: 0.20
Nodes (9): Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 2.6 — Screen: Progress, Tests (+1 more)

### Community 111 - "DownloaderTestCase"
Cohesion: 0.14
Nodes (4): is_disk_full(), DiskAndThrottleTests, DownloaderTestCase, FakeClock

### Community 112 - "Step 3.2 — Scoring quality: anchored rubric and eval harness"
Cohesion: 0.20
Nodes (10): Concepts to learn, Failure handling, Graph usefulness (this step), How to try it yourself, Key decisions and why, Known limitations, Results on the fictional set (real `qwen3:8b`, this laptop, CPU only), Step 3.2 — Scoring quality: anchored rubric and eval harness (+2 more)

### Community 113 - "RunTests"
Cohesion: 0.15
Nodes (3): CandidateInputTests, _rows(), RunTests

### Community 114 - "SystemUnavailable"
Cohesion: 0.06
Nodes (23): Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 1.6 — LLM scoring, What was built (+15 more)

### Community 115 - "Step 3.5 — Packaging: the engine binary, the installers, signing by secrets"
Cohesion: 0.20
Nodes (10): Concepts to learn, Failure handling, Graph usefulness (this step), How to try it yourself, Key decisions and why, Known limitations, Numbers (Windows x64, this laptop), Step 3.5 — Packaging: the engine binary, the installers, signing by secrets (+2 more)

### Community 116 - "Step 3.6 — CI on Windows and macOS"
Cohesion: 0.20
Nodes (10): Concepts to learn, Failure handling, Graph usefulness (this step), How it was validated (no push), How to try it yourself, Key decisions and why, Known limitations, Step 3.6 — CI on Windows and macOS (+2 more)

### Community 118 - "split_sections"
Cohesion: 0.13
Nodes (4): match_heading(), split_sections(), SectionTests, LexiconTests

### Community 119 - "release"
Cohesion: 0.20
Nodes (10): release, permissions, actions, contents, if, name, needs, permissions (+2 more)

### Community 121 - "Phase 2 Summary — the Atlas desktop app"
Cohesion: 0.20
Nodes (10): engineState(), 1. Overview, 3. Screen by screen, 4. Steps, 5. Definition of done: evidence, 6. Design changes vs ARCHITECTURE (all reflected in it now), 7. What still feels un-Apple-like, 8. Known weaknesses (most severe first) (+2 more)

### Community 122 - "1. Build the real set"
Cohesion: 0.22
Nodes (8): 1. Build the real set, 2. Run it, 3. Read the report, Choose 20–30 résumés, Get consent first, Label them (`labels.csv`), Measuring how well Atlas scores (the eval set), Put them in `local/eval/`

### Community 123 - "The demo flake: a student failed during an outage (rule 5)"
Cohesion: 0.22
Nodes (8): Proving it in the app, Reproducing it, Tests, The demo flake: a student failed during an outage (rule 5), The fix (`engine/worker.py`), The mirror case: an Ollama outage that is over before the probe looks, The slow demo runs (a separate thing, not a bug), Why the probe said "online"

### Community 124 - "README, LICENSE, START_CMDS and a third-party licence check"
Cohesion: 0.22
Nodes (8): Docs that disagreed with the code (code wins), Found and fixed while verifying, Graph usefulness, Licence findings, Mermaid, README, LICENSE, START_CMDS and a third-party licence check, Tests, What was built

### Community 125 - "Step 1.10 — Stub servers and end-to-end tests"
Cohesion: 0.25
Nodes (8): Concepts to learn, Failure handling, How to try it yourself, Key decisions and why, Known limitations, Step 1.10 — Stub servers and end-to-end tests, Tests, What was built

### Community 126 - "TransientError"
Cohesion: 0.11
Nodes (14): Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 1.4 — Downloading résumés, Tests (+6 more)

### Community 127 - "Step 2.1 — The local API (`engine/server.py`)"
Cohesion: 0.22
Nodes (8): Concepts to learn, Failure handling, How to try it yourself, Key decisions and why, Known limitations, Step 2.1 — The local API (`engine/server.py`), Tests, What was built

### Community 128 - "Step 2.2 — The Electron shell (`app/main`, `app/preload`)"
Cohesion: 0.22
Nodes (8): Concepts to learn, Failure handling, How it works, How to try it yourself, Known limitations, Step 2.2 — The Electron shell (`app/main`, `app/preload`), Tests, What was built

### Community 129 - "Step 2.4 — Screens, part 1: Welcome, then Upload and Model"
Cohesion: 0.22
Nodes (9): Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 2.4 — Screens, part 1: Welcome, then Upload and Model, Tests (+1 more)

### Community 130 - "Step 2.5 — Screens, part 2: Criteria, then Cutoffs, then Review and Timeline"
Cohesion: 0.22
Nodes (9): Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 2.5 — Screens, part 2: Criteria, then Cutoffs, then Review and Timeline, Tests (+1 more)

### Community 131 - "Step 2.7 — Screen: Results"
Cohesion: 0.22
Nodes (9): Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 2.7 — Screen: Results, Tests (+1 more)

### Community 132 - "Step 2.9 — End-to-end flows, keyboard, performance"
Cohesion: 0.22
Nodes (9): Concepts to learn, Failure handling, How it works, How to try it yourself, Key decisions and why, Known limitations, Step 2.9 — End-to-end flows, keyboard, performance, Tests (+1 more)

### Community 133 - "Step 3.1 — Required before real use"
Cohesion: 0.22
Nodes (9): Concepts to learn, Failure handling, Graph usefulness (this step), How to try it yourself, Key decisions and why, Known limitations, Speed: before and after (report only, no target), Step 3.1 — Required before real use (+1 more)

### Community 134 - "Step 3.4 — Native-feel quick wins"
Cohesion: 0.22
Nodes (8): Concepts to learn, Failure handling, Graph usefulness (this step), How to try it yourself, Key decisions and why, Known limitations, Step 3.4 — Native-feel quick wins, What was built

### Community 135 - "Step 3.7 — Docs for the firm"
Cohesion: 0.22
Nodes (8): Concepts to learn, Graph usefulness (this step), How to try it yourself, Key decisions and why, Known limitations, Step 3.7 — Docs for the firm, Tests, What was built

### Community 137 - "._handler"
Cohesion: 0.27
Nodes (7): evaluation_for(), _body(), _chat(), do_GET(), do_POST(), _json(), _pull()

### Community 138 - "placements"
Cohesion: 0.38
Nodes (4): AtomicWriteTests, FormatTests, placements(), row()

### Community 139 - "ci.yml"
Cohesion: 0.22
Nodes (8): concurrency, cancel-in-progress, group, env, PYTHONIOENCODING, PYTHONUTF8, jobs, name

### Community 140 - "env"
Cohesion: 0.22
Nodes (9): APPLE_APP_SPECIFIC_PASSWORD, APPLE_ID, APPLE_TEAM_ID, CSC_KEY_PASSWORD, CSC_LINK, GH_TOKEN, WIN_CSC_KEY_PASSWORD, WIN_CSC_LINK (+1 more)

### Community 141 - "with"
Cohesion: 0.22
Nodes (9): with, cache, cache-dependency-path, if-no-files-found, name, node-version, path, python-version-file (+1 more)

### Community 143 - "schema.py"
Cohesion: 0.09
Nodes (13): overall_from(), _clip(), evaluation_json_schema(), inline(), EvaluationParseError, Evidence, _load_json_object(), ModelAnswer (+5 more)

### Community 144 - "Code signing: what to buy and how to add it"
Cohesion: 0.25
Nodes (8): Before any distribution: replace the logo, Checking a build, Code signing: what to buy and how to add it, How to add the secrets, macOS: the Apple Developer Program, What recruiters see without signing, What to buy, Windows: a code-signing certificate

### Community 145 - "_read_rows"
Cohesion: 0.13
Nodes (13): Concepts to learn, Failure handling, Files, How to try it yourself, Key decisions and why, Known limitations, Step 1.3 — CSV loading and the pre-flight report, Tests (+5 more)

### Community 148 - "Any"
Cohesion: 0.12
Nodes (7): _app_event_stream(), AppEvents, _departments(), _event_fields(), _events_after(), _issue(), _run_event_stream()

### Community 149 - "electron.vite.config.ts"
Cohesion: 0.29
Nodes (5): shared, electron-vite@^5.0.0, vite@^7.3.6, electron-vite, vite

### Community 150 - "How Atlas handles student data"
Cohesion: 0.29
Nodes (7): 1. What stays on the computer, 2. What leaves the computer, and only this, 3. What the AI is and isn't shown, 4. Deleting data, 5. Points for your legal team (India's DPDP Act and similar), How Atlas handles student data, In one paragraph

### Community 152 - "smoke_engine.py"
Cohesion: 0.10
Nodes (9): build_parser(), data(), _Parser, folder_size(), main(), main(), _ready_line(), _request() (+1 more)

### Community 153 - "open_checked"
Cohesion: 0.08
Nodes (24): Files, How it works, How to try it yourself, Key decisions and why, Limits test fixes — six weak spots, and the capacity sheet, Tests, What was built, backup_time() (+16 more)

### Community 154 - "Step 1.8 — CSV export"
Cohesion: 0.25
Nodes (8): Concepts to learn, Failure handling, How to try it yourself, Key decisions and why, Known limitations, Step 1.8 — CSV export, Tests, What was built

### Community 156 - "Atlas 0.2.0"
Cohesion: 0.29
Nodes (6): Atlas 0.3.0, Downloads, Everything in Atlas, Installing, Known limitations, New in 0.3.0

### Community 157 - "clean_text"
Cohesion: 0.33
Nodes (4): Files, How it works, clean_text(), CleanTextTests

### Community 158 - "Step 3.0 — The graph: privacy check, ignore rules and CLAUDE.md"
Cohesion: 0.29
Nodes (6): Concepts to learn, Graph usefulness (this step), Key decisions and why, Known limitations, Step 3.0 — The graph: privacy check, ignore rules and CLAUDE.md, Tests

### Community 160 - "control_server"
Cohesion: 0.47
Nodes (4): control_server(), do_GET(), do_POST(), reply()

### Community 161 - "ConstraintsTests"
Cohesion: 0.20
Nodes (4): Unpinned versions, ConstraintsTests, LeakCheckTests, _names()

### Community 162 - "build"
Cohesion: 0.33
Nodes (6): if, name, needs, runs-on, timeout-minutes, build

### Community 163 - "on"
Cohesion: 0.33
Nodes (6): on, pull_request, push, workflow_dispatch, branches, tags

### Community 164 - "Atlas — Build Plan"
Cohesion: 0.40
Nodes (5): Atlas — Build Plan, Deferred (must finish before real use), Design system — Apple-inspired, Phase 2 — App (local API + Electron UI), Phase 3 — Hardening & shipping

### Community 165 - ".prettierrc.json"
Cohesion: 0.40
Nodes (4): printWidth, semi, singleQuote, trailingComma

### Community 167 - "._handler"
Cohesion: 0.52
Nodes (4): do_GET(), _head(), _send(), _serve()

### Community 168 - "When a screening pauses"
Cohesion: 0.18
Nodes (11): Atlas hit repeated errors. See logs., Atlas was closed, Connected to Wi-Fi that needs a sign-in page, Disk is full, No internet connection, Ollama isn't running, Paused by you, Résumé downloads keep timing out. The internet may be too slow. Press Resume to try again. (+3 more)

### Community 170 - "assets.d.ts"
Cohesion: 0.50
Nodes (3): *.css, @fontsource-variable/inter, *.svg

### Community 171 - "Files"
Cohesion: 0.25
Nodes (8): parseCsv(), check(), everyScreen(), Layout, tabTo(), SCREENS_DIR, Files, layout()

### Community 174 - "Atlas service capacity"
Cohesion: 0.18
Nodes (10): At a glance, Atlas service capacity, Disk space and storage, How long a screening takes, Not tested yet, Re-running the measurements, Résumés, The AI model (+2 more)

### Community 197 - "json"
Cohesion: 0.07
Nodes (22): Files, main(), GraphQueryTests, TroubleshootingTests, audit(), count(), Count, indexed_files() (+14 more)

### Community 200 - "13. LLM scoring"
Cohesion: 0.33
Nodes (6): 13. LLM scoring, Guardrails, Model pre-check, Output contract (Pydantic, `extra="forbid"`), Prompt shape, Rubric and the overall score *(Phase 3, 3.2a; `engine/llm/rubric.py`)*

## Knowledge Gaps
- **1 isolated node(s):** `RFC-4180`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1609 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Progress` connect `stubs.ts` to `.worker`, `answer`, `server.py`, `Button`, `OllamaClient`, `Progress`, `ref_react`, `_read_rows`, `schema.py`, `Results.tsx`, `load_csv`, `Settings.tsx`, `Engine`, `downloads/page.tsx`, `ipc.ts`, `Button`, `Atlas — Build Plan`, `HealthProbe`, `Database`, `RunWatcher`, `load_table`, `Files`, `Reason`, `precheck`, `ExportError`, `StubServer`, `Step 2.3 — The design system (`app/renderer/design/`)`, `SystemUnavailable`?**
  _High betweenness centrality (0.298) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Database` (e.g. with `Hard rules (never break these)` and `9. Crash recovery`) actually correct?**
  _`Database` has 30 INFERRED edges - model-reasoned connections that need verification._
- **What connects `RFC-4180` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `.worker` be split into smaller, more focused modules?**
  _Cohesion score 0.05096774193548387 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `Database` to `.worker`, `Reason`, `Step 2.9 — End-to-end flows, keyboard, performance`, `server.py`, `7. What Phase 2 needs from the engine`, `Worker`, `load_csv`, `open_checked`, `.new_run`, `ConstraintsTests`, `_Cli`, `Files`, `CliTests`, `test_api_support.py`, `stubs.ts`, `json`, `Downloaded`, `AGENTS.md — Atlas`, `Step 1.0 — Baseline on Windows`, `2. Steps`, `.close`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `Engine` (e.g. with `Files` and `How it works`) actually correct?**
  _`Engine` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Should `build_prompt` be split into smaller, more focused modules?**
  _Cohesion score 0.09175377468060394 - nodes in this community are weakly interconnected._