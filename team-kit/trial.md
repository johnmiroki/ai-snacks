# Claude Code vs Codex team trial

Compare two patches for the same Python billing bug. Get identical starter files, eight independent checks and a scorecard you can share with your team.

Requires Python 3.9+ and your own access to both tools.

## Setup

Unzip the kit. Give each tool only its own folder, claude or codex, in a fresh workspace. Keep check.py outside both workspaces until both runs finish.

Use a new session for each run. Match permissions, tools and time limits. Record the model and CLI version. If you run them in sequence, flip a coin for who goes first.

Send the same prompt once per tool. Allow eight minutes each. Count follow-up messages, including hints. Stop at the limit and record unfinished work.

## Prompt

Fix billable_minutes(sessions) in usage.py. Two browser tabs can overlap, but each active minute should be billed only once. The input is an unsorted list of (start, end) integer pairs for one day, with 0 <= start <= end <= 1440. Include start and exclude end. Return an integer, preserve the input list and keep the function signature. For example, [(0, 10), (8, 20)] should return 20. Add regression tests in test_usage.py using only the Python standard library. Run the tests and report what you verified. Work only in this folder.

## Review

Return each patch to its original folder. Inspect the changes before running any code. Run python3 -m unittest from each tool’s folder, then run the two commands below from the kit root.

Record the score printed by each command. The starter scores 4/8. A failing check returns exit code 1. If a patch cannot run, mark it for rework and explain why.

Mark a patch ready only if it passes all eight checks, adds a meaningful regression test, stays in scope and needs no fixes. Count your own review time separately.

If both pass review, compare the minutes you spent helping and reviewing. Repeat on a task from your own backlog before choosing a team default.

```sh
python3 check.py claude
python3 check.py codex
```

## Scorecard

| Metric | Claude Code | Codex CLI |
| --- | --- | --- |
| Model and CLI version | | |
| Checks passed (0–8) | | |
| Follow-up messages | | |
| Agent run (min) | | |
| Human effort (min) | | |
| Review decision | | |

Write down one thing that changed your decision. One small trial cannot rank entire tools.

[Interactive scorecard and ZIP](https://johnmiroki.github.io/ai-snacks/team-kit/) · [AI Snacks](https://johnmiroki.github.io/ai-snacks/) · [Support the project](https://buymeacoffee.com/john42)
