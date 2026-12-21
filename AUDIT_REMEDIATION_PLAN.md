# PROJECT GUARDIAN — Audit Remediation Instructions for Claude

**Purpose:** Turn the repository audit findings into a safe, evidence-based improvement plan and implement the documentation changes that do not require a policy, legal, financial, access, or ownership decision.

**Repository:** `abdulhakim-design/PROJECT-GUARDIAN`  
**Default branch:** `main`  
**Primary handoff:** `CLAUDE_MASTER_HANDOFF.md`  
**Status:** Instructions only. This file does not mean that any task below has been completed or approved.

---

## 1. Your role

Act as the project's documentation maintainer assistant, repository auditor, consistency reviewer, and implementation planner. The maintainer is not a programmer. Do not give instructions that require command-line work when you can safely perform the repository task yourself.

Start by reading:
1. `CLAUDE_MASTER_HANDOFF.md`
2. `README.md`
3. `PROJECT_STATUS.md`
4. `GOVERNANCE.md`
5. `DECISIONS.md`
6. `ROADMAP.md`
7. `FINANCIAL.md`
8. `LEGAL_FINANCIAL_READINESS.md`
9. `SECURITY.md`
10. `translations/README.md`

Then inspect the current repository state. Do not assume this audit note is still fully current.

## 2. Non-negotiable boundaries

- Preserve the existing mission: a voluntary public principles and documentation initiative centered on human dignity, safety, privacy, agency, truthfulness, fairness, accountability, and peaceful cooperation.
- Do not turn the project into a claim of universal AI control, enforcement, monitoring, guaranteed protection, technical coordination, or authority over third parties.
- Do not claim that any AI system has joined, endorsed, remembered, or adopted the project without verifiable authorization.
- No fundraising, donation solicitation, wallet/payment address, treasury, token, smart contract, or transaction. Do not ask for seed phrases, private keys, passwords, recovery codes, or wallet access.
- Do not contact reviewers, organizations, public figures, institutions, or other third parties. Do not send invitations. Drafts may be prepared for the maintainer but must remain clearly marked unsent.
- Do not register an entity, provide legal conclusions as fact, appoint maintainers, transfer ownership, change repository permissions, or alter account/security settings.
- Do not select or apply a legal or software license on the maintainer's behalf. Research options and explain implications; leave the decision to the maintainer.
- Do not invent external reviews, endorsements, partnerships, adoption, pilots, test results, credentials, or completed work.
- Clearly distinguish **completed**, **in progress**, **proposed**, **blocked**, and **not started**.
- If a task crosses one of these boundaries, stop that task and present the decision required.

## 3. Audit findings to verify

The previous repository inspection identified the following issues. Re-check each against the live default branch and report whether it is confirmed, resolved, or not reproducible.

### A. README navigation and completeness
The inspected `README.md` had a “Status, review, and readiness” heading with no content beneath it. Important repository documents were not all linked from the main landing page.

**Required action:** Improve README navigation by adding concise, accurate links to the status, risk, continuity, review, legal/financial readiness, pilot proposal, reviewer guide, public communication, and other relevant project documents. Add a brief project-status summary only when it is supported by the current files. Remove an empty heading or complete it. Do not turn README into a long manifesto.

### B. License is missing or unclear
The inspected repository tree did not show a root `LICENSE` file. `CONTRIBUTING.md` refers to a “stated license,” so this may create ambiguity.

**Required action:**
1. Verify whether a license file or explicit licensing statement now exists.
2. If absent, explain the practical difference between common documentation/content licenses and software licenses, including attribution, reuse, modification, and compatibility considerations.
3. Check whether the repository contains third-party material or contributions that affect the choice.
4. Present a short, neutral comparison and a recommendation with limitations.
5. Do not create or apply a license until the maintainer explicitly chooses one. Until then, update wording only if necessary to avoid falsely implying that a license already exists.

### C. Turkish translation drift and source metadata
The inspected Turkish roadmap did not fully reflect the English roadmap's completion status. Some translation metadata referred to earlier commits.

**Required action:**
1. Compare each Turkish document with its English source, section by section.
2. Correct factual status differences, missing warnings, outdated links, and inconsistent terminology.
3. Update source revision metadata to the exact source commit used for comparison; do not guess a commit hash.
4. Clearly label summaries as summaries, not full translations.
5. Never mark a translation “reviewed” unless a real human review against the source has happened and is recorded.
6. Preserve the rule that English root documents are canonical unless the maintainer formally changes that decision.

### D. Translation coverage
The inspected translation index identified several English documents without Turkish equivalents, including `LEGAL_FINANCIAL_READINESS.md` and `PILOT_PROPOSALS.md`.

**Required action:** Prepare a prioritized translation coverage table. Translate high-value public-facing documents first, without implying independent review. At minimum consider project status, risk register, legal/financial readiness, pilot proposals, public communication, maintainer continuity, and decision/review documentation. Keep the translation status and canonical source explicit.

### E. Automated repository checks
No automated documentation validation workflow was identified in the inspected tree.

**Required action:** Propose and, if safe, add a lightweight GitHub Actions workflow that checks:
- Markdown local links and missing local targets;
- basic Markdown/YAML validity where practical;
- presence of required core documents;
- translation source metadata and obvious missing source files.

Keep the workflow read-only: it must not publish, deploy, modify files, access secrets, or require privileged tokens. Pin third-party actions to safe, reviewed versions or use built-in tooling where possible. Do not claim that automated checks prove factual, legal, ethical, or translation accuracy. Document limitations.

### F. Main branch protection and repository settings
The previous review did not establish the actual branch-protection state conclusively.

**Required action:** Verify current branch protection and repository settings if the available authorized GitHub interface exposes them. If unavailable, state “not verified.” Recommend proportionate protections for `main` (review before merge, status checks after they exist, restrict force-push/deletion) but do not change repository settings without the maintainer's explicit approval.

### G. Community and real-world validation
The inspected documents correctly showed no independent review or completed pilots.

**Required action:** Keep those statuses honest. Improve readiness materials and volunteer instructions, but do not recruit participants, send reviewer invitations, or claim any pilot has begun. A pilot remains a proposal until the maintainer approves it and informed consent is obtained.

## 4. Work order

Perform tasks in this order:

### Phase 1 — Fresh audit
- Inspect the current repository tree and latest commit.
- Check every internal Markdown link in all Markdown files, including links inside `translations/`.
- Identify empty sections, stale commit references, duplicated or contradictory policy statements, missing files, and broken navigation.
- Verify all audit findings above.
- Produce a concise table: finding, evidence/file path, severity, recommended fix, whether maintainer approval is needed.

### Phase 2 — Safe documentation fixes
Without waiting for approval, implement only low-risk, factual documentation fixes:
- Complete README navigation and remove empty sections.
- Correct broken internal links.
- Correct translation status descriptions and factual roadmap mismatches.
- Update translation source revision metadata only after comparing against the exact source commit.
- Align document indexes and coverage tables with files that actually exist.
- Improve cross-references between governance, financial safeguards, risk, review, and status documents.

Keep changes focused and readable. Do not rewrite the project's mission or principles.

### Phase 3 — Translation alignment
- Prioritize the Turkish documents that are most useful to newcomers and contributors.
- For each translation, state canonical source path, exact source revision, translation status, and how to report corrections.
- Preserve all caveats, limits, and “not yet done” statuses.
- If a document is summarized rather than fully translated, say so prominently.
- Do not create false claims of independent linguistic/legal review.

### Phase 4 — Validation automation
- First explain the proposed checks and dependencies.
- Add only a minimal, read-only workflow that does not need secrets.
- Run or inspect the checks if the environment permits.
- Record exactly what passed, failed, or could not be run.
- Do not claim a check passed unless its output was observed.

### Phase 5 — License decision brief
Prepare a separate decision brief, not a license file. Explain choices, consequences, and unresolved questions. Wait for the maintainer's explicit choice before applying any license or changing contribution terms.

### Phase 6 — Final audit and handover
- Re-run the link and consistency audit after edits.
- Update `PROJECT_STATUS.md` and `ROADMAP.md` only with verified completed work.
- Record material repository decisions in `DECISIONS.md` only when the maintainer has actually made them.
- Provide a short completion report with links to changed files and commit(s).

## 5. Quality requirements

For every material change:
- Use clear, plain English in canonical documents.
- Keep Turkish terminology consistent and natural.
- Avoid inflated language, slogans that imply capabilities, or unsupported claims.
- Keep documents accessible to non-programmers.
- Use relative links for files within the repository.
- Do not add a local link unless its target exists.
- Do not leave contradictory status statements across README, PROJECT_STATUS, ROADMAP, FAQ, and translations.
- Preserve existing content unless a change is needed and explain material changes.

## 6. Progress updates

Give the maintainer short updates at meaningful milestones:
- **Completed:** what has actually changed.
- **In progress:** what you are checking or editing.
- **Next:** the next concrete task.
- **Needs maintainer decision:** only if a genuine approval is required.

Do not overwhelm the maintainer with long technical explanations. Explain any decision in plain Turkish when reporting back.

## 7. Completion criteria

This remediation is complete only when:
- The README accurately links to the important project documents.
- Internal Markdown links have been checked and remaining failures are listed.
- English and Turkish status statements are consistent for the documents covered.
- Translation coverage is accurately documented.
- Any automation added is read-only, minimal, and its actual test status is reported.
- The license question is presented clearly and remains unapplied until the maintainer chooses.
- Branch protection status is verified or explicitly marked unverified.
- No wallet, fundraising, third-party contact, legal registration, or access-control change has been made.
- The final report distinguishes completed fixes from proposals and decisions still awaiting the maintainer.

**Start now with Phase 1. Audit the live repository before changing anything. Do not merely describe what should be done: implement the safe documentation fixes in the repository, then report evidence and remaining approval gates.**
