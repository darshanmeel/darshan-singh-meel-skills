---
name: darshan-singh-meel-code-not-agent
description: Checks whether work that an AI agent does could be plain software instead - a script, SQL, rule, test, hook or tool that gives the same result every time, runs locally, costs no tokens and can be read, tested and reviewed. Splits a task into steps and says for each one code, agent or agent once then code; names what the code would look like, what stays with the agent, and what makes sure the agent uses the tool instead of doing it by hand. Use when planning a feature with AI in it, an agent, workflow, skill, prompt or scheduled AI job, when an agent does the same step again and again, or to look over an existing AI feature for cost and reliability. Triggers - "does this need an agent", "can this be software", "why pay tokens for this", "could this be deterministic", "should this be a tool", "code instead of AI", "geht das ohne KI", "braucht das einen Agenten". Judges and suggests, builds nothing; an order to build goes to darshan-singh-meel-code.
argument-hint: [task, feature, prompt, skill or folder; nothing = the current task]
---

# Code, not agent

An agent pays for the same thinking each time and may answer differently. Code is paid for once, answers the same way, and a change to it can be reviewed. So: AI to find out how, code to do it, on this machine wherever that is possible.

## Hard rules
- **Judge and suggest only.** Nothing is built, changed or deleted here.
- **Per step, never per task.** Most tasks are mixed. Split a step until one line of the table fits: "which CV line belongs to which job" is judgment, copying that line is not.
- **Evidence for "code":** name the inputs, the rule in one sentence and one case with its right answer. Cannot be written down → it is not ready to be code.
- **Never code for its own sake.** A step done once where a mistake is cheap and easy to see, or whose rule changes each time, stays with the agent. One-time sums, dates and money that matter: a throwaway script, not kept.

## The question for each step
Take the first line that fits.

| The step | Verdict |
|---|---|
| Nobody uses its result | **drop** |
| Arithmetic, counting, dates, sorting, comparing, formats, copying, retries, permissions, limits, money | **code** |
| The rule can be written down, or a fixed template would do | **code**. Two versions of the rule exist: the owner picks one first |
| The rule is unknown, but the answer follows from the data and will be needed again | **agent once, then code**: the agent finds the rule and says how it found it; the rule is tested on cases with known answers; from then on it runs without AI |
| Most cases follow a rule, some need judgment | **code first, agent for the rest** |
| Free text, pictures, a new unclear case, wording, weighing reasons | **agent**, with code before it (choose the input) and after it (check form, limits, sums). One model call inside a script is enough when it needs no tools; two calls in a row are often one |

Cases the code cannot decide go to a person or an agent as "not known", never as a guess. Their share says when to look for a new rule.

## Local first
Take the first one that does the job:
1. A program or library that is already here, or a function of the database.
2. An own script, SQL or function that runs on this machine without network.
3. A small local model, for text or pictures that no rule can read. Its result is checked by code.
4. A hosted model or service, only for what is left, with the least data that is enough.

Say in the report what leaves the machine today and what would still leave it afterwards.

## Worth it?
Build when it runs often, or when a mistake is expensive. Count from logs or the schedule: runs per month · tokens or cost per run, only when measured · what a wrong result does. Not measured → say so, no invented saving.

## What if the agent skips the tool?
A sentence in a prompt is a wish. Use the strongest one that fits:
1. **No agent in the path:** a schedule, button or hook calls the code.
2. **The only way:** the agent has no other right or tool for this action, and the code checks its input.
3. **Checked afterwards:** a test or hook refuses a result without the tool's output or run number.
4. **A line in the instructions**, only where skipping does no harm.

Business decisions stand in the code, not in the prompt or the tool's description.

## Process
1. List the steps as they really run: prompts, skills, scripts, schedules, logs. For the current task: the steps still to come.
2. Verdict per step from the table, with the reason in a few words.
3. For every verdict with code in it: the smallest form that fits (SQL, a function, a script, a test, a hook; a tool server only when several agents need it), its input and output, one test case.
4. Look for what exists before suggesting something new: the project's scripts, a library it already uses, a feature of the platform.
5. Order by gain: does it reach a result somebody relies on, is a real mistake known, then runs per month.
6. Moving a step into code changes existing results → compare old and new on saved cases before switching, and say so.

## Report
**During another task:** no report, no question. Do the steps with the verdict code by script, where the task allows it, and name a lasting tool in one line at the end.
**Asked for a check, or a whole feature:** the form below in the reply; for a repo also as `reviews/code-not-agent-<YYYY-MM-DD-HHMM>.md` (git-ignored). A subagent returns it without asking.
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
