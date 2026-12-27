# Plan for a nested rung (not built, waits for the hardest scores)

**What it asks:** can a model use a rule whose answer depends on another rule's answer, several levels deep?

**How it works.** A machine gets a list of named findings, like "high exposure" or "late but excused".
- A level 1 finding uses only the file, the event and the marks. A level 2 finding uses at least one level 1 finding, sometimes "is not". And so on, to level 1, 2 or 4.
- The rules of a state then use findings as checks: "If the file counts as high exposure and this event is a report, move to REVIEW."
- Findings are worked out again at every event and are never saved. That keeps them apart from marks, which code already remembers.
- In the text the findings stand in one list, in mixed order, away from the rules that use them.
- Size stays at the middle rung (5 states, 6 steps, 8 checks) and facts come as plain fields, so only depth changes. A messy-notes version can follow.
- About 18 machines (2 domains, 3 depths, 3 each) and 360 test files.

**The control, the most important part.** Every machine is asked in two forms with the same files and the same right answers:
1. nested: the model gets the findings as text and must work them out itself;
2. findings given: code works out the findings and hands them over as yes or no.
If the model does well on 2 and badly on 1, depth is the cause and nothing else. Form 2 is also the practical advice: let code do the levels.
"rules" (yes or no per rule) is asked on form 1 too. A third way asks the findings level by level and code passes each answer up.

**How the two checkers verify it.**
- FORMAT.md gets a new part for findings. A fresh reader who hasn't seen the generator writes a second evaluator from it. Both must agree on every event, and on every finding at every event, not only on the move.
- Third check: write each finding out in full until only plain checks are left, run that flat machine, and get the same path.
- No circles: a finding may only use findings of a lower level.
- Every finding must matter: turning it to its opposite changes at least one move in the pool of 3,000 files. Every level must change some outcome, or the machine is thrown out.
- The commonest move stays under 60%. Report what a model gets if it ignores findings altogether (every finding "no"), as the floor.
- AI-written code from the text alone must reach 98%, or the text is unclear.

**How it differs from "extreme".** Extreme is more of the same: 32 checks a state and 30 steps, but each rule can be judged alone from the file, with its exceptions in the same sentence. Nested is small but deep: the model must work out answers that aren't written anywhere and use them in the same moment. A decision model gives its answer without writing steps down, so depth may hurt it where size doesn't. It also looks more like real business code, where one method calls another.

**Risks.** Some findings may be always true or always false, so the generator needs a 15% to 85% band for each. A model may be helped by a finding's name ("high exposure" and a big amount), so half the machines use names that say nothing. Machines with 4 levels may be hard to fill without rules that never decide.

**Marks** are written after the hardest scores and before any answer on this rung.
