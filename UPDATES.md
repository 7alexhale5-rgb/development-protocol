# Update log

Every re-port, source baseline, and public maintenance change, newest first.

## 2026-12-29T06:49:39-06:00

Re-ported what changed in the source skills since the last port of each. Release 2.12.0.

- skill:closeout-stack: task cards for work that someone else picks up, with
  `scripts/cards_check.py`; approvals travel word for word; Step 10 checks its own files first.
  Dropped: the source's team roles and message formats, which belong to a private setup.
- skill:simplify: repeat the four tests until a pass finds nothing, at most 3 passes.
- skill:build-stack: a Full Verify row for the repo's own app proof, and a simplicity read before the table.
- skill:planning-stack: an eighth completeness question, is this the simplest full plan.
- skill:design-stack: the treatments step compares ideas, shows motion interrupted and reduced,
  and keeps an earlier pick for a scoped correction; new `references/screen-checklist.md`.
  Dropped: a private pattern library and one paid image vendor's request format.
- skill:1pct: the hook reads a chat log from its end instead of whole.
- Looked at, nothing to port: audit-setup, brainstorm-stack, compound, devilsadvocate, icm,
  karpathy, pathway, relentless, review-stack, ship, visual-spec (model names, private paths or
  no change); development-protocol (no change). skill:commit: the source stopped asking before a
  commit because its owner gave standing approval. That is a personal rule, so this copy still asks.
- Lock unchanged: this port was made by hand, not by the maintainer's drift check.

## 2026-12-26T09:45:42-06:00

Ported the source research-stack change that adds public Claude artifacts. Release 2.11.0.

- skill:research-stack: new `scripts/explore.py` and `references/made-already.md`, registry tool
  `claude-explore`, ui-ux lens row, validator tag `EXPLORE`. `focus/tags.json` is unchanged.
- skill:planning-stack, skill:design-stack, skill:build-stack, skill:brainstorm-stack: one
  paragraph each that points to that page.
- Lock unchanged: this port was made by hand, not by the maintainer's drift check.

## 2026-12-25T13:51:17-06:00

Ported the maintainer's new planning rule. Release 2.10.0.

- skill:karpathy: the spec layer's ladder cadence (one thing per phase, a hard gate between
  phases, a throwaway v1, stop at the threshold) is replaced by "plan the full version the user
  asked for, test as you go, hold a feature back only for a named legal, privacy or money risk".
  The explicit acceptance criteria and the failing acceptance check stay.
- Lock unchanged: this port was made by hand, not by the maintainer's drift check.

## 2026-12-02T10:00:00-06:00

Re-ported the source research-stack change that added two seo tools. Release 2.9.1.

- skill:research-stack: `references/focus/tags.json` adds `SER` and `WIN` to the seo lens;
  `references/tool-registry.json` adds the `seranking` and `windsor` entries; the seo lens's tool
  table gains their two rows. The manifest now matches its source byte for byte.
- The source's page-set question was already ported (generalized) in an earlier release.
- Lock unchanged: this port was made from the source commit, not by the maintainer's drift check.
- Port differs from the source on purpose (outside review): Windsor.ai falls back to web search,
  not Search Console, and the two rows sit in the lens's paid block with a `--free` skip.

## 2026-11-20T11:32:46-05:00

Ported the "process is a toolbox" rule that the 2.8.0 re-sync skipped. The maintainer chose to
make it public. Release 2.9.0.

- doc:STANDARD: new "The process is a toolbox, not a chain" section under the spine; the working
  plan gate now reads "when the task calls for one". The fixed items (plan approval, the four
  ask-first stops, proof on the real artifact) are written in public terms.
- skill:development-protocol: the reference's working-plan section and the skill header say a
  working plan is the agent's call per task. An enrolled checklist keeps its required rows.
- skill:build-stack, skill:planning-stack, skill:design-stack: the header line "This applies to
  every work task" now reads "Whether to make one is your call per task", as in the source.
- Not ported: the source's companion rule against open-ended "wait and see" periods. It is a
  separate personal rule, not part of the toolbox rule. No source fingerprint changed, so the
  drift lock is unchanged.

## 2026-11-19T18:51:28-06:00

Full re-sync of the 11 items the drift check flagged. Each private change since its recorded
fingerprint was found by hashing the source history against `sync/sources.lock.json`, then read
and either ported or skipped with the reason below. Release 2.8.0. The drift check re-recorded
all 11 fingerprints after the suite and the private scan passed.

- doc:STANDARD, skill:development-protocol: ported the risky-change routine (billing, prices,
  defaults, thresholds, data filters) with its 2026-11-08 lesson, in full in the protocol
  reference and summarized in `docs/STANDARD.md`. Skipped: the source's "working plan and
  checklist are your call per task" wording, a personal process rule of the maintainer (the
  public standard keeps its gate); a proposed factory blueprint that is not turned on and cites
  private sources; an uncommitted re-apply of a lane-scope change to the private checklist script
  that was reverted in its history (the public tool already handles lanes with `--optional`).
- skill:design-stack: ported "treatments before tokens" with its 2026-11-10 lesson, the
  client-site motion workflow as `references/client-motion-workflow.md` (method, brief fields and
  acceptance checks), and the Step 5, 6 and 7 product and motion lines. Skipped: the source's
  render templates (npm with native canvas binaries breaks the standard-library-only rule), pilot
  file paths, brand names and private research notes.
- skill:pathway: ported "continue only if checklist enrollment succeeds".
- skill:research-stack: ported the `seo` lens question on page-set demand and doorway risk,
  without its pointer to a private skill. The canonical research-stack repo does not have it yet.
- skill:1pct: nothing to port. The change is a note that the maintainer's own hook runs log-only;
  the public hook already defaults to log-only.
- skill:build-stack, skill:karpathy, skill:planning-stack, skill:review-stack: nothing new to
  port. Their product UI pointer was ported in 2.7.0; the working-plan wording is the personal
  rule skipped above.
- skill:relentless: nothing new to port. The source's one-page rewrite shipped in 2.7.1.

## 2026-10-28T12:10:53-05:00

- skill:design-stack: selectively ported the product-interface and craft/performance
  sections into the existing canonical quality floor. Updated critique and pipeline
  guidance. Split the existing verification row into separate visual, accessibility,
  performance and type-check results with regression fixtures. Private examples, home
  paths, tool wrappers and provider names were omitted.
- skill:build-stack, skill:review-stack, skill:development-protocol, skill:visual-spec,
  skill:karpathy, skill:planning-stack, skill:pathway: added the canonical installed
  contract link. The protocol reference routes to the same source.
- Public maintenance: added seeded routing-drift tests and bumped the plugin to 2.7.0.
  Source fingerprints remain unchanged: this is a selective section port, not a full
  re-port of each private skill. Existing drift remains visible for the next full port.

## 2026-10-26T19:59:10-05:00

- skill:relentless: fingerprint re-recorded, not a re-port. The source did not change. The drift
  check now skips tool caches (`.ruff_cache`, `.pytest_cache`, `.mypy_cache`), and the old
  fingerprint had a `.ruff_cache` folder inside it, so it would have read as drift.

## 2026-10-26T09:36:14-05:00

- skill:development-protocol: added the "Chief of staff and multi-stream work" subsection to
  `reference.md`, a matching line in "How to run it" step 4, and a read-only vault and archive
  search in "Before the first row: prepare" step 1. Public maintenance change, not a re-port:
  the source fingerprint is left unchanged.

## 2026-10-20T16:05:01-05:00

- skill:design-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:research-stack: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-20T15:12:12-05:00

- skill:1pct: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:planning-stack: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-20T14:59:24-05:00

- skill:1pct: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-20T14:46:21-05:00

- skill:planning-stack: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-20T13:47:28-05:00

- skill:1pct: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:audit-setup: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-20T12:37:45-05:00

- skill:design-stack: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-20T12:00:17-05:00

- doc:STANDARD: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:build-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:compound: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:design-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:development-protocol: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:devilsadvocate: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:icm: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:karpathy: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:relentless: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:research-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:review-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:simplify: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:visual-spec: source fingerprint recorded for drift monitoring; this is not a re-port


## 2026-10-20

Sixteen mapped sources compared and ported at the recorded private source snapshot. This is
release 2.6.0. The source fingerprints are deliberately left unchanged until full verification
and exact-candidate release review. No private installation, model default or permission changes.

- doc:STANDARD: every task has a compact or full rendered working plan in the active app;
  preserve edits and check them at phase boundaries. The existing row order remains.
- skill:development-protocol: canonical working-plan and source-currency contracts, shared by
  its consumers; all 15 optional Superpowers methods, proof gates and bounded lineage retained.
  Replaced the historical vendor-version recommendation with a current-version check.
- skill:planning-stack: mandatory rendered review, meaningful walkthrough and next action,
  safe task-only preview boundaries and truthful gaps. Private renderer and host/cache helpers
  are not bundled. Existing exact-byte approval and amendment checks remain.
- skill:build-stack: consumes the shared working-plan rule; the handoff no longer calls a build
  complete with open verification defects. Existing test-first paths and missing-proof gates stay.
- skill:visual-spec: visual-first host delivery and source-date provenance, loaded assets,
  narrow pane, useful interaction, keyboard and reload checks. Structural hashes are not UI proof.
- skill:design-stack: shared plan delivery, optional scoped connected-reference research,
  membership versus API/transport proof, rights, credits and editable production inputs. Private
  client study corpus, host account records and private media helpers remain outside the package.
- skill:icm: explicit task/input/skip/output routing, fresh-task positive and negative controls,
  large-input ranges and source naming. Public checker read-error and directory-link repairs
  are stronger than source and retained; private project-family discovery and hooks are omitted.
- skill:karpathy: both best-available families on the same full diff, explicit fallback gap,
  route/account/data checks and actual enforced fence scope. Private routes/model pins are omitted.
- skill:review-stack: requested rendered findings stay incomplete when preview fails. Existing
  independent review, empty-verdict refusal, runtime proof and no-findings validity remain.
- skill:devilsadvocate: source delta already present: visual prototyping routes to the bundled
  design skill. The full triage, hallucination taxonomy and premortem remain faithful. No duplicate
  rule is added. Private model routing is not imported.
- skill:1pct: reject future-dated or stale failures before replanning. Ported the additional
  stalling phrases, human-only next-step control and single Stop-hook retry, with observed
  red/green tests. The portable hook stays nonblocking by default; private global strict-mode
  settings, approval grants and local pain-log implementation are omitted.
- skill:simplify: bind material post-review changes to renewed independent review; keep the
  existing review, simplify, commit, ship sequence and pre-existing-work restraint.
- skill:compound: immutable enrollment, eight instrument bindings, raw worker/grade/cost
  reconciliation, matching semantic calibration and executed rollback/restoration. Private
  measurement validator and ledger helpers are not shipped. Adoption stays unproved without a
  separately reviewed compatible adapter; a structural report cannot prove an improvement.
- skill:relentless: source requirements already present and tested: missing target/transcript,
  changed session, removed opt-in, explicit non-file items and unverified legacy evidence. No
  duplicate rule is added. Public successful-result checks and portable storage are stronger
  than source and retained; private global storage and host hooks are not imported.
- skill:research-stack: dated primary release/activity/channel tracking, scoped authenticated
  research and downloaded-instruction boundaries. Existing public parser and stronger citation
  classification/aggregation remain. Focus manifests and lenses keep their current public shape;
  private overlays, provider credentials and local routing stay excluded. A full-suite stress
  failure was reproduced on the unchanged baseline and candidate at the same 10-second cap.
  The metadata entrypoint now proves its immutable root once and shares that result internally;
  standalone consumers retain their validation. The existing large-input acceptance cap is unchanged.
- skill:audit-setup: observed red tests proved that preserved baselines returned success and
  that an available testing browser lost to interactive Chrome. The capture command now exits 2
  when preserving prior proof, and both initial and standalone capture prefer Chrome for Testing.
  Explicit browser overrides still win. Existing Bun detection, raw-output validation,
  publication locks, rollback and custom CI configuration preservation stay. Private shell/Node
  helpers are represented by the already bundled Python standard-library kit, not copied in.

- Reconciled the recovered metadata fixes with current main. Preserved valid scalar support and added raw newline preservation, distinct diagnostic escaping, separator-before-comment checks and complete custom-tag boundaries from the public upstream PR. Known-tag punctuation remains reserved so malformed declarations cannot silently erase focus. Duplicate continuation-property rejection was already implemented on main.

## 2026-10-13

- skill:research-stack: stop refusing two valid metadata forms. A dash before a comma or closing bracket is now special only inside flow collections, so `title: -,5` is accepted. A quoted value containing an escaped quote followed by a colon, such as `- "a\": b"`, is no longer read as an escaped key. Complete escaped keys remain refused.

## 2026-10-12

- skill:research-stack: ported the metadata repair from the released public research-stack revision 6ee443f. Added its regression cases without replacing existing package tests. Kept the bundled citation classification and aggregation rules, public layout, and focus manifest note. Only the public validator and metadata-format guidance changed. Private local overlays, host-specific instructions and configuration are outside this port. No whole-skill source fingerprint is recorded: remaining source differences are still open. Local Protocol188–198 repairs extend that port: reject inline sequence indicators, invalid block-scalar indentation, dedents to unopened levels, orphan standalone properties, children under completed scalars, malformed flow entries or separators, repeated colons before flow delimiters, malformed block-scalar headers, literal quoted-key identity, reserved node-start characters, backslashes in nested mapping keys, malformed quoted escapes and out-of-range Unicode escapes. Malformed properties, raw control characters, foreign dash indicators and escaped flow keys are rejected before authority or fetching. One shared YAML decoder preserves supported focus/depth identity and inherited paired Unicode escapes. Alias nodes are explicitly unsupported, including aliases to earlier anchors. Custom manifest tags and bundles now govern comment ambiguity as well as focus expansion; empty manifests retain the default registry. These are local additions beyond revision 6ee443f, backed by separate regression cases and exact-diff reviews. Two existing positive fixtures used that invalid shape and were corrected to empty parents with every assertion preserved; corrected fixtures pass the original and repaired validators.

## 2026-10-07T20:56:19-05:00

- skill:icm: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-07

- skill:icm: ported the current exact-spelling project-boundary rule into the portable checker. The new case-insensitive disk control failed before the repair; all 46 checker tests then passed. A review-found directory-link regression was reproduced and fixed; explicitly routed room checks and unreadable traversed-directory failures remain. Public read-error handling and proof manifests are retained. Private host hooks and filesystem monitors stay outside this package. No source fingerprint is recorded before exact release verification.

- skill:audit-setup: template-only edit, not a re-port. `quality-ci.yml.tmpl` and
  `dependabot-auto-merge.yml.tmpl` use a `CI_RUNNER` runner expression with an `ubuntu-latest`
  fallback; `lighthouse-ci.yml.tmpl` keeps `ubuntu-latest` with a comment; `ci-readme.md.tmpl`
  explains both. The lock is not updated from here (the drift check records hashes), so the next
  drift check will show this item as drifted until it re-records it.

## 2026-10-04T13:52:09-05:00

- skill:brainstorm-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:planning-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:research-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:icm: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-04T13:50:51-05:00

Release 2.5.0. Each drifted item was compared with the committed source version its lock hash
matches, then re-ported from the committed changes since. A source with uncommitted edits that
this port did not make is ported from its committed version only, and its lock is not updated.

- skill:icm (new): ported from the private ICM folder standard and its checker. Files:
  `skills/icm/SKILL.md`, `skills/icm/scripts/icm_check.py` (standard library, exit 0 holds,
  1 broken, 2 could not measure), `tests/test_icm.py` (43 tests, including the seeded broken
  fixture `tests/fixtures/icm-broken/`) and a test that this repo passes its own walk test.
  Dropped: private corpus and rollout-ledger paths, the home-folder project finder and owner
  family names that only private hooks used, private hook names (now "enforcement, if your team
  wants it"), private examples in the forms table, and personal approval wording ("the owner's
  approval"). Kept: every rule, the 13 conventions, the six forms, the walk test, the dated
  2026-09-30 project-boundary lessons and the paper's own limits. Lock recorded.
- skill:brainstorm-stack: full re-port. The focus-tag line was already in the port. Added the
  committed ICM rule that `--for-plan` writes `.planning/BRAINSTORM.md`, never
  `.planning/CONTEXT.md` (it was in the recorded source but missing here). Lock recorded.
- skill:planning-stack: full re-port. Depth table passes focus tags; the interview names the
  room for every file the plan creates or moves. The source's visual-pack path change does not
  apply: `/visual-spec` owns the pack here. Lock recorded.
- skill:research-stack: no content change needed. Drift cause: the source folder is its own git
  repository, ignored by the parent repository, so its two commits since the lock never showed
  in the parent's history. One replaced the private copy with public research-stack
  3.3.0 plus a private `local/` add-on; the other changed only that add-on. The lock also still
  held the pre-v3 fingerprint from before the 2.2.0 and 2.3.0 re-ports. The public files equal
  upstream 3.3.0 byte for byte, and the only SKILL.md change since the 3.2.1 port is the optional
  `config/` and `local/` overlay lines, left out on purpose (this port has neither). The
  maintainer's drift check now skips private-only add-ons inside a mapped folder (`local/`,
  `config/config.md`, per-machine agent memory), so an add-on edit no longer counts as drift.
  Lock recorded.
- Focus tags: `references/focus/tags.json` still differs from upstream only in its metadata
  note, the allowed public divergence (upstream names a private implementation). Triggers,
  addenda, bundles and `FOCUS_HINTS` match.
- skill:1pct: partial. Added the `/research-stack` composition row; the external-unknowns rule
  and its examples were already ported. Lock not updated: the source has uncommitted edits.
- skill:design-stack: partial. The `/research-stack` row passes focus tags (`ui-ux`, `a11y`,
  `market`), and a project-filing note points to `/icm`. Lock not updated: the source has
  uncommitted edits.
- skill:karpathy: partial. The committed focus-tag change was already in the port; nothing new.
  Lock not updated: the source has uncommitted edits.
- skill:build-stack: partial. No committed change since the lock; added the project-filing note
  that was in the recorded source. Lock not updated: the source has uncommitted edits.
- skill:compound: partial. No committed change since the lock; nothing to port. Lock not
  updated: the source has uncommitted edits.
- skill:development-protocol: partial. `reference.md` gains the three risk lanes, generalized
  permission-mode rules and the ICM walk test at close; `SKILL.md` applies the lane at `start`
  and adds the auto-mode config check. Lock not updated: the source has uncommitted edits.
- doc:STANDARD: partial. The irreversible class (checked first), the risk-lane table, the
  file-by-the-map gate, and the cloud-thread note for desktop Projects. Lock not updated: one
  source file has uncommitted edits.
- Intentional divergence: the source's Small lane omits review and closeout. Here they stay,
  because the checklist always requires pathway, build, review, commit, ship and closeout.
  `audit-setup` and `review-stack` did not take the source's project-filing note: their ports
  write fixed paths that `/review-stack` and the checklist look for.
- skill:pathway and skill:research-stack: frontmatter descriptions rewritten with no `<` or `>`
  (placeholders spelled out, meaning unchanged). claude.ai's marketplace sync of 478c147 warned
  "SKILL.md description cannot contain XML tags" for both and stored them with the brackets
  removed. `tests/test_package.py` now fails on any angle bracket in a skill description. The
  research-stack description now differs from upstream in that one sentence; upstream should
  take the same wording.
- Version 2.5.0. `version` lives only in `.claude-plugin/plugin.json`;
  `scripts/check_version_bump.py` and CI's `version` job fail a pull request that changes
  `skills/` or `.claude-plugin/` without a bump. New `scripts/` room with its contract.
- Review follow-up on the pull request: the version check also fails when the version still
  matches the branch point after the base released (new tests seeded red first); the filing
  notes name both map files (`CLAUDE.md` or `AGENTS.md`); the lane goes in the goal text because
  `start` has no lane option; the `/icm` router wording now matches what the walk test accepts.

## 2026-10-02T16:42:05-05:00

- Ship and closeout now block outward release when required review or verification is missing.
  Intake captures the work baseline before planning commits; review binds the complete candidate.
- Version 2.4.0: integrate all 15 Superpowers methods within the existing protocol.
  Behavior changes require red-green evidence, every class needs independent review, and
  skipped required checks end with a blocked record. Bounded improvement reports distinguish
  truthful learning from measured adoption; this package requires a reviewed measurement adapter.
- Align canonical skeptic briefs and brainstorm, planning, research and review consumers with
  evidence-backed clean results. Retain full baseline-to-head scope and coverage gaps.
- Intentional note-only public divergence in `skills/research-stack/references/focus/tags.json`:
  the metadata note uses a generic workflow-consumer description. Triggers, lenses and
  `FOCUS_HINTS` are unchanged. This removes a private implementation pointer from current
  public files; the earlier published history retains it and is not rewritten.
- Source fingerprints are not reset merely to hide drift. Installation and review receipts
  must bind this candidate before its release. No vendor package or measured gain is claimed.

## 2026-10-02T13:26:41-05:00

- skill:research-stack: re-ported from upstream research-stack 3.2.1 (`3af6987`). New: hunter/gatherer
  mode (SKILL.md Step 3H and the `--hunt` / `--no-hunt` flags), `scripts/gather.py` (rubric
  scorer, keep/drop/requote/escalate router, agreement and eval commands, optional Jev scorer in
  shadow mode), `references/hunter-gatherer.md` and `references/jev-question-design.md`, with the
  gather tests and fixtures under `tests/`. Fixes carried over: `validate_report.py` warns when a
  `--deep` report does not record perspectives, attribution or the internal round, ranks only the
  active lenses' authorities as official, and reads `focus: none` as no focus; `focus_check.py`
  walks fallback chains and plans from a given lens folder; the `claude-subagent` and `jev`
  registry entries; the dashboard Gatherer line; the perf and seo lens wording. `tags.json` is
  now byte-equal to upstream. `FOCUS_HINTS` in `devproto.py` already matched the upstream
  triggers, which did not change.
- Left out on purpose: `references/power-tier.md` (local extras: Gemini CLI, Groq, NotebookLM,
  last30days, vault notes), as in the earlier port. The upstream research dossier and its run
  data (`docs/research/`) are not bundled; vendor prices, vendor speed claims and the reseller's
  company name are stripped from the Jev text. Jev stays optional, paid and in shadow mode.
- Source lock: `sync/sources.lock.json` is left unchanged. The recorded hashes come from the
  maintainer's drift check, which cannot run from this repo, so the next drift check should
  re-record `skill:research-stack` after confirming this port.
- Version 2.3.0.

## 2026-10-02T11:59:38-05:00

- skill:relentless: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-02T11:50:35-05:00

- skill:relentless: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-02T11:32:52-05:00

- skill:relentless: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-02T10:53:05-05:00

- skill:relentless: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-10-01T18:46:20-05:00

- skill:research-stack: re-ported the upstream comms lens (voice, SMS and dialers; CPaaS versus
  UCaaS). New `references/focus/comms.md` and a 12th tag in `references/focus/tags.json` (between
  `data-infra` and `legal`, addendum "Telephony and messaging plan"), plus 7 registry tools:
  RingCentral, Twilio, Telnyx, Aircall, Dialpad, CallRail and FCC, eCFR and CTIA rules (83 tools).
  `data-infra` authorities gain vercel.com, supabase.com and opentelemetry.io; `devtools`
  triggers also match api, sdk, integration and webhook. The lens's pathway line points to
  `/pathway`, as in the other lenses. Nothing dropped: the new entries hold no private material.
- skill:development-protocol: `FOCUS_HINTS` in `devproto.py` mirrors the new and changed triggers.
- tests: `test_focus.py` gains the upstream dialer-topic regression test.
- Version 2.2.0.

## 2026-10-01T18:39:01-05:00

- skill:relentless: source fingerprint recorded for drift monitoring; this is not a re-port

Portable re-port of the tested Codex read-proof parser and opt-in sweep integration.
The Claude successful-result lane stays unchanged. Tests cover complete output, failures,
truncation, conflicting sessions and changed targets. Read proof never grants runtime
coverage. Both outside reviews and new exact-head cloud checks remain required.

## 2026-10-01T13:05:28-05:00

- Repo layout: agent routing by the ICM folder method. A root `CLAUDE.md` router (with an
  `AGENTS.md` symlink for Codex), a `CONTEXT.md` system map, and one `CONTEXT.md` contract each
  for `skills/`, `docs/`, `tests/`, `sync/`, `.claude-plugin/` and `.github/`. No files moved,
  nothing installed changes: `install.sh` copies only `skills/<name>/` folders that hold a
  `SKILL.md`. Not a user-visible change, so no version bump.

## 2026-10-01T12:50:53-05:00

- skill:research-stack: research-stack re-ported from v3 (focus lenses). Eleven lenses and the tag
  manifest now ship under `references/focus/`, with the tool registry, `focus_check.py` and a
  validator that enforces focus addenda. Dropped: the power tier (local extras), config file
  reading, and notes-vault paths. Person-specific connectors became generic "if your team has
  one" entries.
- skill:1pct: re-ported the "External unknowns go to research, not to the user" rule.
- skill:development-protocol: `devproto.py` suggests `/research-stack --focus <tags>` from the
  goal when the research row turns on. Lane docs and callers pass focus tags through.
- Source lock: not updated. The recorded hashes come from the maintainer's drift check, whose
  method could not be reproduced here (no plain SHA-256 of the source SKILL.md or any of its
  committed versions matches). The next drift check should re-record `skill:research-stack` and
  `skill:1pct` after confirming this port.

## 2026-10-01T01:27:20-05:00

Independent review follow-up: the premortem template matches its verifier; Lighthouse
publication locks refuse capture early and retained backup paths are reported. Ad-hoc review
and citation guidance now state their proof requirements. Read-audit guidance also states
its retained-transcript requirement and missing native Codex transcript adapter. These are
portable maintenance changes, not an upstream re-port; source fingerprints remain unchanged.

## 2026-09-30T21:21:38-05:00

- skill:audit-setup: source fingerprint recorded for drift monitoring; this is not a re-port

## 2026-09-29T21:01:33-05:00

Public maintenance release 2.0.1 fixes confirmed release-review findings. These are changes to
the portable package, not a re-port from private sources. The source fingerprint lock remains
unchanged so future drift checks do not hide upstream differences.

- Runtime proof: development-protocol and pathway.
- Safety and recovery: installer, uninstaller, health check, and scanner.
- Validation: audit-setup, research-stack, design-stack, and workflow instructions.
- Reporting: compound metric definitions and local-day grouping.

## 2026-09-29T20:07:41-05:00

- doc:STANDARD: source fingerprint recorded for drift monitoring; this is not a re-port
- doc:WORKFLOW: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:1pct: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:audit-setup: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:brainstorm-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:build-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:closeout-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:commit: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:compound: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:design-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:development-protocol: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:devilsadvocate: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:karpathy: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:pathway: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:planning-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:relentless: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:research-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:review-stack: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:ship: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:simplify: source fingerprint recorded for drift monitoring; this is not a re-port
- skill:visual-spec: source fingerprint recorded for drift monitoring; this is not a re-port
