# How a nested rule machine is stored and run

Read `FORMAT.md` (one level up) first. Everything there holds. This page only adds findings.

A nested machine file has two more parts:
- `defs`: named findings. Each has `level` (1 or 2), `how` ("all" or "any") and `checks` (a list of checks).
- `shown`: the order in which the findings are listed in the text. It has no effect on the answer.

A finding is true at an event if all of its checks are true (`how` "all"), or if at least one is (`how` "any").

One new kind of check, by `t`:
- finding: the finding named `n` has the value `on` at this event (`on` true: it must be true; `on` false: it must be false)

This check can stand in a rule's `if`, in a rule's `unless`, or in a finding's own `checks`. A level 2 finding may use level 1 findings. A level 1 finding uses no findings.

Findings are worked out again at every event, with the same marks, running total and hold count that the rules see at that event. They are never saved.

Data files are as before. Each entry of the reference `path` also has `findings`: the value of every finding at that event.
