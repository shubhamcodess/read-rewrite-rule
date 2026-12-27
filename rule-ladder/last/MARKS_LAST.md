# Marks for the last three tests, written 27 Dec 2026, 15:39 IST, before any of these answers exist
Each test answers one objection a reviewer would raise.

## 1. "You mostly tested one model." Nemotron 3.5 Decision 8B, on the laptop
- Deep exceptions, old wording and plain and/or, 60 fixed files: marks Z1 to Z5 in second/MARKS_SECOND.md, unchanged.
- N1. Same 60 files, model reads, code decides, against its own old wording: BETTER if ahead in pairs with chance under 0.025.
- N2. Messy notes, 120 files, model reads, code decides, against word lists: BETTER if ahead with chance under 0.025. Level: HOLDS 108+, BENDS 60 to 107, BREAKS under 60.
- N3. Messy notes, the 40 files where it also picked the move (31 right): BETTER if reading is ahead with chance under 0.05. With 40 files only a big gap shows.
- The framework is SHOWN ON TWO MODELS only if N1 and N2 both say BETTER.

## 2. "Your code baseline is weak." Two readers that are not decision models, code decides in both
- learned: a small text classifier (logistic regression on words, word pairs and triples), trained on the practice notes only. Settings fixed before it saw a test file. No model server.
- chat: an ordinary chat model that is already on the laptop (qwen3.5:9b, no thinking, temperature 0), with the same questions. Messy files, 120.
- C1. Snap as reader against the learned reader on messy, 120 pairs: SNAP STILL AHEAD if chance under 0.025.
- C2. Snap as reader against the chat model as reader on messy, 120 pairs: AHEAD either way with chance under 0.05, else NOT SHOWN. If the chat model is level or ahead, the paper must say that the advice is about models that read, not about decision models.
- Our guess: learned about 45 of 120, chat about 95.

## 3. "Your rules are random." Snap on the one program written by hand so that it makes business sense
- 20 files, 12 steps. A look, not a test: HOLDS at 18 or more, BREAKS under 10. No claim about real rules from one program.

## A limit found while preparing this, true for every run so far
The notes are put together from a fixed stock of sentences: for each of 10 facts, 4 test sentences of each kind (clear or messy, true or false). So the test notes hold at most 80 messy sentences about facts, used many times. The 120 messy files are not 120 fresh pieces of writing. The learned reader saw only 4 other sentences of each kind, which is little to learn from.
The learned reader needs no model, so it was scored here at once: messy 31 of 120 (our guess was 45), word lists 34. Its settings were not changed afterwards.

## Change at 15:40 IST, before any chat-model answer
At the author's ask the chat model is SubQ Savant 1.4 (hosted, ordinary language model, always reasons, effort low, temperature fixed at 1) and not qwen3.5:9b, which would be slow on the laptop. Marks C1 and C2 stay. Savant and Snap come from the same maker, so this compares two kinds of model, not two makers.
