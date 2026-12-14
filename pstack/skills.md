# pstack — Skill Map & Engineering Playbooks

A source-linked guide to 60 pstack skills, 22 playbooks and three Benny automation skills: when to use each, how they compose, and what the design can and cannot guarantee.

Source: https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack

Updated: 2026-12-14

## Start here: the mental model

pstack is Lauren Tan (poteto)'s opinionated engineering workflow for agents, not 60 unrelated commands. poteto-mode is the dispatcher: classify the task, open a playbook, apply relevant principles, delegate capabilities as needed, and verify. Playbooks are internal step lists, not slash commands. Principles are leaf skills that guide decisions across workflows; most users rarely invoke them directly. The labels on this page are editorial categories, not an official taxonomy.

## Install and invoke

Cursor: /add-plugin pstack, then /setup-pstack. Start a substantial task with /poteto-mode plus a goal and a measurable definition of done. Use /poteto-help for discovery. Cursor Custom Modes can keep the mode active across turns; ordinary skill invocation is attached to a turn. Claude Code: /plugin marketplace add cursor/plugins, then /plugin install pstack@cursor-plugins; invoke /pstack:poteto-mode or /pstack:setup-pstack. The upstream Claude adapter maps Cursor-specific tools and skips unsupported features. Other harnesses may read Agent Skills files, but reading them is not equivalent to reproducing the orchestration. The backnotprop/pstack mirror is separate and not part of these counts.

## Names that are easy to confuse

how = present implementation; why = rationale or history; teach = understandable synthesis. arena = competing solutions to the same brief; swarm = parallel slices or a race; interrogate = adversarial review of a diff. blast-radius looks outside the diff. recall = recent cross-chat context; ketchup = changes in the current chat; session-pickup = resume a specific branch or chat. reflect learns from a completed task; correct prevents recurring mistakes structurally; no-prose removes redundant instructions through testing; automate-me captures personal working habits. figure-it-out designs an unusual run; autonomous-run executes toward a checkable finish condition. bro and ketchup are memorable shorthand for plain-language explanation and catching up.

## Example: retry creates duplicate records

Prompt: /poteto-mode — Reproduce duplicate delivery after a failed outbound request; isolate the cause; preserve API behavior; prove that retrying the original request produces no extra record. The bug-fix playbook starts with reproduction and runtime evidence, may use why for regression history, architect for a boundary change and tdd for a cheap failing test. The idempotency and root-cause principles guide the design. Verify on the same surface; do not confuse passing unit tests with an actual reproduction passing. Use blast-radius when downstream effects are unclear, and reflect after the session if a durable lesson emerged. This is illustrative, not a recorded execution.

## Example: evaluate a skill, not a vibe

Prompt: /poteto-mode — Run the eval playbook on a proposed change to our review skill. Compare against the unchanged control on representative tasks. Freeze the rubric, models, inputs and promotion threshold; isolate workspaces and conceal experiment membership; repeat trials, grade deterministically where possible, and inspect transcripts for adherence and contamination. Measure correctness, regressions, human interventions, elapsed time and token use. Compare vanilla, selected skills and full mode before adopting everything.

## Practical adoption (editorial assessment)

Start with poteto-mode for expensive mistakes, teach for understanding, interrogate for review, and reflect/correct/no-prose for improvement. The greatest design strength is turning recurring mistakes into enforceable structure and verifying real behavior. The biggest limitations are probabilistic Markdown orchestration, duplicated work and token cost in multi-agent runs, and Cursor-specific dependencies. More agents do not automatically mean independent evidence or higher quality. Use lightweight direct execution for trivial edits and stronger workflows for irreversible or complex changes. No controlled effectiveness benchmark was run for this page; these are design judgments, not measured productivity claims.

## Scope and evidence

Inventory pinned to cursor/plugins commit 0a7e681e52d45436846fd182ca728e7d5b5f7435. Counts include 36 ordinary top-level skills and 24 principle skills, plus 22 internal playbooks and three skills in the separate Benny pack. Names were enumerated from the Git tree. Descriptions are editorial summaries based on the upstream help, mode rules, representative leaf definitions and all playbooks; not verbatim prompts or a claim that every leaf was executed. No harness installation, runtime test, token measurement or comparative benchmark was performed. Model defaults and adapters can change; consult the pinned sources and current upstream before using them. Cursor-team-kit provides deslop/control-ui/control-cli; Cursor supplies loop/create-skill; these are not pstack skills.

## Start and configure

- [poteto-mode](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/SKILL.md): **When:** Nontrivial engineering task with a goal and a pass/fail check. **Result:** Selects a playbook, delegates work, applies principles and verifies outcomes.
- [poteto-help](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-help/SKILL.md): **When:** You do not know which command or workflow fits. **Result:** Explains the appropriate workflow and supplies a prompt without starting the work.
- [setup-pstack](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/setup-pstack/SKILL.md): **When:** First install or change model roles and reasoning budget. **Result:** Writes harness-specific model configuration; offers project verification setup.

## Define and understand

- [sharpen](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/sharpen/SKILL.md): **When:** Your task description needs more substance before execution. **Result:** A refined prompt with methods, inputs and verification; does not execute it.
- [reframe](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/reframe/SKILL.md): **When:** You lack the technical vocabulary for an idea. **Result:** Researches expert concepts and rewrites the description.
- [in-your-own-words](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/in-your-own-words/SKILL.md): **When:** You need to check whether the agent understood your goal. **Result:** Restates the task in its own words.
- [how](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/how/SKILL.md): **When:** You need to understand implementation or where a change belongs. **Result:** A grounded account of current code.
- [why](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/why/SKILL.md): **When:** You need the historical reason for a design or the origin of a number. **Result:** Investigates rationale and evidence rather than only current behavior.
- [teach](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/teach/SKILL.md): **When:** You want to learn a subsystem or change. **Result:** An accessible explanation of how and/or why.
- [recall](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/recall/SKILL.md): **When:** You need to recover context from recent work across chats. **Result:** Reconstructs relevant prior work.
- [blast-radius](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/blast-radius/SKILL.md): **When:** You suspect an apparently small change could break other consumers. **Result:** Investigates affected paths beyond the diff and tests the key safety assumption.

## Design and execution

- [architect](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/architect/SKILL.md): **When:** A change crosses function boundaries or risks committing to the wrong shape. **Result:** Sketches data types, signatures and module boundaries before implementation.
- [arena](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/arena/SKILL.md): **When:** You need genuinely different attempts at the same problem. **Result:** Parallel candidates, cross-judgment, selected base, synthesis and verification.
- [swarm](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/swarm/SKILL.md): **When:** Independent slices or a race can be delegated in parallel. **Result:** Aggregates worker findings; cloud-agent support depends on harness.
- [figure-it-out](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/figure-it-out/SKILL.md): **When:** A large or unusual task does not fit the standard playbooks. **Result:** Constructs a custom rigorous run.
- [typescript-best-practices](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/typescript-best-practices/SKILL.md): **When:** You are editing TypeScript or TSX. **Result:** Applies language-specific design and coding standards.

## Verification and review

- [interrogate](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/interrogate/SKILL.md): **When:** You want a diff or contested design challenged. **Result:** Independent model review panel and adjudicated findings.
- [tdd](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/tdd/SKILL.md): **When:** A bug has a practical, inexpensive local regression test. **Result:** Failing test, fix and passing regression; not mandatory for every bug.
- [benchmark-checklist](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/benchmark-checklist/SKILL.md): **When:** A measured speedup or regression will influence a decision. **Result:** Checks workload, limiter, repeatability, errors and actual work performed.
- [create-verification-skill](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/create-verification-skill/SKILL.md): **When:** Agents cannot yet drive the real app or service programmatically. **Result:** Project-local verification skill and feature map, exercised before handoff.
- [maintain-verification-skill](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/maintain-verification-skill/SKILL.md): **When:** Existing app verification has drifted. **Result:** Updates verification and feature map to current behavior.
- [create-formal-verification-skill](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/create-formal-verification-skill/SKILL.md): **When:** Concurrency, retries or other invariants exceed ordinary test coverage. **Result:** Project-local formal model/checker suited to the property.
- [maintain-formal-verification-skill](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/maintain-formal-verification-skill/SKILL.md): **When:** The implementation covered by a formal model changes. **Result:** Synchronizes model and distinguishes drift from genuine failures.
- [statechart](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/statechart/SKILL.md): **When:** You need to understand a TLA+ model or Lean proof. **Result:** Mermaid representations and paths to violated or unproved properties.

## Communication and continuity

- [bro](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/bro/SKILL.md): **When:** The last explanation was too technical. **Result:** Restates the previous answer in plain language.
- [ketchup](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/ketchup/SKILL.md): **When:** You need to catch up on the current chat since your last message. **Result:** Concise progress, decisions and outstanding calls.
- [ketchup-video](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/ketchup-video/SKILL.md): **When:** You prefer a video recap of the current chat. **Result:** Short subtitled slide video and text decisions.
- [unslop](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/unslop/SKILL.md): **When:** Prose is generic, verbose or recognizably AI-styled. **Result:** Rewrites for direct, specific communication.
- [no-comments](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/no-comments/SKILL.md): **When:** A diff needs a review of unnecessary comments. **Result:** Independent review of code comments before review.
- [technical-writing](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/technical-writing/SKILL.md): **When:** You need an RFC, README, PR description or commit message. **Result:** Applies a technical-writing standard.
- [show-me-your-work](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/show-me-your-work/SKILL.md): **When:** A long run needs auditable decisions. **Result:** Maintains an execution decision log.
- [make-bot-ui](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/make-bot-ui/SKILL.md): **When:** You specifically need a page triggering Grok bots via webhooks. **Result:** A specialized bot-trigger interface, not a general engineering workflow.

## Improve the agent

- [reflect](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/reflect/SKILL.md): **When:** A completed task produced lessons worth retaining. **Result:** Proposes durable skill changes from session evidence.
- [correct](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/correct/SKILL.md): **When:** Agents repeatedly make the same mistake in a repository. **Result:** Moves enforcement into architecture, types, lint or tests before documentation; tests against real past failures.
- [no-prose](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/no-prose/SKILL.md): **When:** Agent-facing rules and skills are bloated or redundant. **Result:** Replaces enforceable instructions with checks and prunes the remainder via blinded ablation.
- [automate-me](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/automate-me/SKILL.md): **When:** Your working habits should become a reusable personal mode. **Result:** Drafts or updates a mode skill from preferences and session evidence.

## Principles: core

- [principle-laziness-protocol](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-laziness-protocol/SKILL.md): **When:** A diff or abstraction is growing. **Result:** Prefer deletion and the least change that meets the goal.
- [principle-foundational-thinking](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-foundational-thinking/SKILL.md): **When:** Before writing logic. **Result:** Settle data structures and shared state first.
- [principle-redesign-from-first-principles](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-redesign-from-first-principles/SKILL.md): **When:** A new requirement changes an existing design. **Result:** Reconsider the design as if the requirement had always existed.
- [principle-attack-the-premise](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-attack-the-premise/SKILL.md): **When:** Repeated fixes share a failed assumption. **Result:** Test the assumption directly.
- [principle-subtract-before-you-add](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-subtract-before-you-add/SKILL.md): **When:** An addition or rewrite is planned. **Result:** Remove obsolete complexity before building.
- [principle-minimize-reader-load](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-minimize-reader-load/SKILL.md): **When:** Code is difficult to trace. **Result:** Reduce layers, hidden state and unnecessary indirection.
- [principle-outcome-oriented-execution](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-outcome-oriented-execution/SKILL.md): **When:** A phased migration has a target architecture. **Result:** Converge on the target rather than preserving temporary designs.
- [principle-experience-first](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-experience-first/SKILL.md): **When:** Product scope and implementation convenience conflict. **Result:** Prioritize user experience.
- [principle-exhaust-the-design-space](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-exhaust-the-design-space/SKILL.md): **When:** A novel design has no clear precedent. **Result:** Compare competing prototypes before committing.
- [principle-build-the-lever](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-build-the-lever/SKILL.md): **When:** Nontrivial work could benefit from reusable tooling. **Result:** Build a repeatable tool or proof rather than performing it manually.

## Principles: architecture

- [principle-model-the-domain](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-model-the-domain/SKILL.md): **When:** Stateful or branching logic repeats assumptions. **Result:** Represent the domain with explicit structures.
- [principle-boundary-discipline](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-boundary-discipline/SKILL.md): **When:** Validation, error handling or adapters are involved. **Result:** Validate at boundaries and keep core logic clean.
- [principle-type-system-discipline](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-type-system-discipline/SKILL.md): **When:** Designing types and signatures. **Result:** Make illegal states difficult or impossible to represent.
- [principle-make-operations-idempotent](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-make-operations-idempotent/SKILL.md): **When:** Commands may retry or crash. **Result:** Ensure repeated operations converge safely.
- [principle-migrate-callers-then-delete-legacy-apis](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md): **When:** Replacing an internal API. **Result:** Migrate callers and remove obsolete APIs together.
- [principle-separate-before-serializing-shared-state](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md): **When:** Concurrent actors could mutate the same resource. **Result:** Remove unnecessary sharing before coordinating access.

## Principles: evidence and execution

- [principle-prove-it-works](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-prove-it-works/SKILL.md): **When:** Before declaring a task complete. **Result:** Verify the real behavior, not merely code inspection.
- [principle-fix-root-causes](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-fix-root-causes/SKILL.md): **When:** A symptom has an underlying cause. **Result:** Repair the mechanism rather than masking symptoms.
- [principle-explain-the-number](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-explain-the-number/SKILL.md): **When:** A quantitative result is reported. **Result:** Explain what the measurement represents and its limitations.
- [principle-test-behavior-not-implementation](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-test-behavior-not-implementation/SKILL.md): **When:** Writing tests. **Result:** Assert observable contracts rather than incidental internal structure.
- [principle-sequence-verifiable-units](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-sequence-verifiable-units/SKILL.md): **When:** A multi-step change is planned. **Result:** Verify each independently meaningful step.
- [principle-guard-the-context-window](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-guard-the-context-window/SKILL.md): **When:** Large transcripts or artifacts consume context. **Result:** Reduce bulky evidence before bringing it into the main thread.
- [principle-never-block-on-the-human](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-never-block-on-the-human/SKILL.md): **When:** A question can be answered by available evidence. **Result:** Investigate independently; preserve human decisions and permission boundaries.
- [principle-encode-lessons-in-structure](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-encode-lessons-in-structure/SKILL.md): **When:** A failure teaches a durable lesson. **Result:** Embed the prevention in the system rather than repeating a reminder.

## Playbooks inside poteto-mode

- [investigation](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/investigation.md): **When:** Read-only explanation or recommendation. **Result:** Trace sources, explain with evidence; no code changes.
- [bug-fix](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/bug-fix.md): **When:** Incorrect behavior or regression. **Result:** Reproduce, isolate cause, fix minimally and replay original reproduction.
- [feature](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/feature.md): **When:** New behavior. **Result:** Trace, architect, delegate, verify and prepare PR.
- [refactoring](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/refactoring.md): **When:** Change structure without changing behavior. **Result:** Pin contract, simplify, migrate and prove equivalence.
- [perf-issue](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/perf-issue.md): **When:** One-off performance problem. **Result:** Measure baseline, ground fix in trace, remeasure.
- [hillclimb](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/hillclimb.md): **When:** Repeated improvement of a measurable objective. **Result:** Freeze sensitive harness; one hypothesis, measurement and keep/revert per iteration.
- [runtime-forensics](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/runtime-forensics.md): **When:** Diagnose a live process. **Result:** Capture and instrument runtime evidence; deliver diagnosis, not fix.
- [trace-forensics](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/trace-forensics.md): **When:** A capture already exists. **Result:** Analyze fixed artifact and map findings to source.
- [prototype](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/prototype.md): **When:** An empirical or design decision is unsettled. **Result:** Isolated throwaway alternatives, evidence and recommendation; feature build follows.
- [visual-parity](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/visual-parity.md): **When:** A migration must look identical. **Result:** Freeze screenshots and use pixel comparison without baseline tampering.
- [authoring-a-skill](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md): **When:** Create or modify an agent skill. **Result:** Use authoring tool, validate references and test structural cases.
- [eval](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/eval.md): **When:** A workflow or skill change needs empirical comparison. **Result:** Preregister, isolate conditions, blind candidates and judges, check adherence.
- [multi-phase-plan](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md): **When:** A multi-PR or phased plan is requested. **Result:** Dependency graph, scoped PRs and verification gates; stop before implementation.
- [opening-a-pr](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/opening-a-pr.md): **When:** Prepare a change for review. **Result:** Isolated worktree, clean commits and PR conventions.
- [babysit](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/babysit.md): **When:** Drive or inspect PR status. **Result:** Handle conflicts, review threads and CI; stop at merge-ready without merge authorization.
- [shipping](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/shipping.md): **When:** Land a verified stack. **Result:** Independent real-artifact verification and bottom-up merges of eligible PRs.
- [autonomous-run](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/autonomous-run.md): **When:** Drive one task to a checkable finish condition. **Result:** Repeat evidence-driven changes and checkpoint progress; depends on wake support.
- [autopilot-full](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/autopilot-full.md): **When:** Authorized queue of PRs may be built and merged. **Result:** Parallel owners, independent review and explicit merge gates.
- [autopilot-stack](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/autopilot-stack.md): **When:** Queue of PRs must not be merged. **Result:** Verified green PRs handed back; explicit no-merge gate.
- [session-pickup](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/session-pickup.md): **When:** Resume a specific branch or chat. **Result:** Reconstruct state, identify pending work and verify inherited claims.
- [pause-safely](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/pause-safely.md): **When:** User explicitly asks to pause. **Result:** Safe boundary, durable checkpoint and resume note.
- [worktree-cleanup](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md): **When:** Audit old worktrees or simulators. **Result:** Identify candidates, protect active/pinned work and obtain decisions before destructive loss.

## Benny automation pack (separate)

- [setup-benny](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/automations/benny/skills/setup-benny/SKILL.md): **When:** Install or reconfigure the Benny pack. **Result:** Configure routing, Slack, tracker, repository and control adapter.
- [triage-issue-reports](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/automations/benny/skills/triage-issue-reports/SKILL.md): **When:** Configured Benny triage receives a Slack issue report. **Result:** Evidence review, classification, routing and deduplicated ticket handling.
- [reproduce-and-fix-issues](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL.md): **When:** Configured Benny repro receives a triaged issue. **Result:** Reproduce through app adapter and open bounded draft PR only after proof.
