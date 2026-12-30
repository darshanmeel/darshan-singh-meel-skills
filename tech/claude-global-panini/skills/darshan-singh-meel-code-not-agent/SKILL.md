---
name: darshan-singh-meel-code-not-agent
description: Checks whether work that an AI agent does could be plain software instead - a script, SQL, rule, test, hook or tool that gives the same result every time, runs locally, costs no tokens and can be read, tested and reviewed. Splits a task into steps and says for each one code, agent or agent once then code; names what the code would look like, what stays with the agent, and what makes sure the agent uses the tool instead of doing it by hand. Use when planning a feature with AI in it, an agent, workflow, skill, prompt or scheduled AI job, when an agent does the same step again and again, or to look over an existing AI feature for cost and reliability. Triggers - "does this need an agent", "can this be software", "why pay tokens for this", "could this be deterministic", "should this be a tool", "code instead of AI", "geht das ohne KI", "braucht das einen Agenten". Judges and suggests, builds nothing; an order to build goes to darshan-singh-meel-code.
argument-hint: [task, feature, prompt, skill or folder; nothing = the current task]
---

# Code, not agent

Agent = same thinking paid each time, answer may differ. Code = paid once, same answer, change reviewable. AI finds out how; code does it, locally wherever possible.

## Hard rules
- **Judge and suggest only:** nothing built, changed or deleted.
- **Per step, never per task:** split until one line fits (which CV line belongs to which job = judgment · copying it = code).
- **Evidence for "code":** inputs · rule in one sentence · one case with its right answer. Cannot be written down → not ready for code.
- **No code for its own sake:** done once + mistake cheap and visible, or rule changes each time → agent. One-time sums · dates · money that matter → throwaway script, not kept.

## Verdict per step (first line that fits)
| Step | Verdict |
|---|---|
| Nobody uses its result | **drop** |
| Arithmetic · counting · dates · sorting · comparing · formats · copying · retries · permissions · limits · money | **code** |
| Rule can be written down, or a fixed template would do | **code**; two versions of the rule → owner picks one first |
| Rule unknown, answer follows from data, needed again | **agent once, then code**: agent finds the rule + says how; tested on cases with known answers; then no AI |
| Most cases follow a rule, some need judgment | **code first, agent for the rest** |
| Free text · pictures · new unclear case · wording · weighing reasons | **agent**; code before (choose input) and after (form, limits, sums). No tools needed → one model call inside a script; two calls in a row are often one |

Code cannot decide → "not known" to a person or agent, never a guess. Their share says when to look for a new rule.

## Local first (first that does the job)
1. Program or library already here · database function
2. Own script · SQL · function, no network
3. Small local model for text or pictures no rule can read; code checks its result
4. Hosted model or service → only the rest, least data that is enough

Report: what leaves the machine today → afterwards.

## Worth it?
Runs often, or mistake expensive. From logs or schedule: runs per month · tokens or cost per run, only when measured · what a wrong result does. Not measured → say so, no invented saving.

## Agent skips the tool? (strongest that fits)
Prompt sentence = wish.
1. **No agent in the path:** schedule · button · hook calls the code.
2. **Only way:** agent has no other right or tool for it; code checks its input.
3. **Checked afterwards:** test or hook refuses a result without the tool's output or run number.
4. **Line in the instructions:** only where skipping does no harm.

Business decisions → code, not prompt or tool description.

## Process
1. **Steps as they really run** - prompts · skills · scripts · schedules · logs. Current task → steps still to come.
2. **Verdict** per step + reason in a few words.
3. **Form** for every verdict with code in it - smallest that fits: SQL · function · script · test · hook; tool server only when several agents need it. Input, output, one test case.
4. **What exists** first - project's scripts · library in use · platform feature.
5. **Order** - reaches a result somebody relies on · real mistake known · runs per month.
6. **Existing results change** → compare old and new on saved cases before switching, say so.

## Report
**During another task:** no report, no question; steps with verdict code → script where the task allows it; lasting tool → one line at the end.
**Asked for a check · whole feature:** form below in the reply; repo → also `reviews/code-not-agent-<YYYY-MM-DD-HHMM>.md` (git-ignored). Subagent returns it without asking.
```
<N> of <M> steps that an agent does today can be code, <K> of them after an agent has found the rule once. First: <the one that gains most, and why>

| Step | Today | Verdict | As code: input, rule, one test case | Makes sure it is used | Gain |
|---|---|---|---|---|---|

Code already: <short>
Drop: <steps whose result nobody uses>
Stays with the agent: <steps, and why>
Leaves the machine: <today> → <afterwards>
Not measured: <what is missing to judge the gain>
```
Nothing to change → one line with the reason. Then ask which one to build.

## Example
Matching supplier invoices to orders:
| Step | Today | Verdict | As code: input, rule, one test case | Makes sure it is used | Gain |
|---|---|---|---|---|---|
| Add up lines and tax | agent | code | lines and tax rate; sum rounded per rate; 2 × 10.00 at 19 % = 23.80 | the invoice can only be saved through it | no wrong amount |
| Send again after an error | agent | code | error; at most 3 tries, then a person; third error = message | the mail queue does it | no mail twice |
| Read a scanned invoice | agent | agent | after it: sums must match, else a person looks | the check stands in the save function | - |
| Supplier writes order numbers in an odd way | agent, each time | agent once, then code | text; one pattern per supplier; "PO/77-A" = 77A | runs before the agent, which gets only the rest | runs per month not measured |
