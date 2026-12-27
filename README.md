<p align="center">
  <a href="paper/read-rewrite-rule.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/title-dark.svg"><img src="assets/title-light.svg" width="100%" alt="Read, Rewrite, Rule: Dividing Business Logic between Models and Code. Shubham Prakash, Independent Researcher, Bengaluru, India."></picture></a>
</p>

<p align="center">
  <a href="paper/read-rewrite-rule.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-paper-dark.svg"><img src="assets/btn-paper-light.svg" height="30" alt="Read the paper"></picture></a>
  <a href="#results"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-results-dark.svg"><img src="assets/btn-results-light.svg" height="30" alt="Results"></picture></a>
  <a href="#runs"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-runs-dark.svg"><img src="assets/btn-runs-light.svg" height="30" alt="Runs"></picture></a>
  <a href="#reproduce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-reproduce-dark.svg"><img src="assets/btn-reproduce-light.svg" height="30" alt="Reproduce"></picture></a>
  <a href="rule-ladder/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-kit-dark.svg"><img src="assets/btn-kit-light.svg" height="30" alt="Test kit"></picture></a>
  <a href="#citation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-cite-dark.svg"><img src="assets/btn-cite-light.svg" height="30" alt="Cite"></picture></a>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/abstract-dark.svg"><img src="assets/abstract-light.svg" width="100%" alt="The paper's abstract and keywords. The same text follows below."></picture>
</p>

<details>
<summary><b>Abstract as text</b></summary>
<br>

Business software is full of chained rules. Each event moves a record to a new state, and one wrong move spoils the rest. Some of the facts these rules need are hidden in free-text notes, so it is tempting to let a language model decide. We ask who should do what: read, decide, or both. We generated 82 rule programs and wrote one by hand, from 9 rules and 3 steps to about 240 rules and 30 steps, and scored whole records, not single answers, over 15 runs. With facts in clean fields, code needs no model. With messy notes, a hosted decision model that only reads the facts, while code decides, gets 88% of records right. The same model deciding by itself gets 76%, and word lists with code 28%. An ordinary language model reads about as well. What breaks a deciding model is not a long chain but an exception inside an exception (58% of records). A small program that rewrites such rules as plain and/or conditions brings this to 89%, and an open 8B model from 40% to 97%. On the hardest rules a right record costs ten times less when the model only reads. Limits remain: the best design reaches 70% on the hardest rules and 40% on our hand-written program. We turn the findings into a design, Read, Rewrite, Rule, and take a first look at its missing step, choosing the records that a person must see: sending 30% of the messy records to a person would leave 98% of the rest right. We report our failed guesses and will release the kit, the notes and the raw answers.

</details>

## Results

**Let a model read, and let code decide.** We gave the same records, with messy notes, to three designs:

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/fig-ways-dark.svg"><img src="assets/fig-ways-light.svg" width="100%" alt="Three pipelines and their scores on messy notes. Word lists read and code decides: 34 of 120 records right. The model reads and decides: 91 of 120. The model reads and code decides: 106 of 120."></picture>
</p>

The gap grows as the rules get harder, and a model that only reads is also cheaper: on the hardest rules, a right record costs ten times less.

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/fig-levels-dark.svg"><img src="assets/fig-levels-light.svg" width="100%" alt="Bar chart of whole records right on eight levels. Model reads and code decides: 100, 98, 100, 99, 98, 88, 70 and 61 percent. Model decides: 94, 94, 99, 85, 58, 76 and 28 percent. Word lists with code: 69, 48, 73, 55, 66, 28, 22 and 18 percent."></picture>
</p>

<p align="center"><sub>Whole records right with the hosted model. The five groups on the left use clear notes, the three on the right messy notes. "Largest" was not run with the model deciding.</sub></p>

**Exceptions inside exceptions break a model that decides.** Long chains alone did no visible harm. A small program, [`rewrite.py`](rule-ladder/fix/rewrite.py), turns such rules into plain and/or conditions and repairs most of the loss:

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/fig-rewrite-dark.svg"><img src="assets/fig-rewrite-light.svg" width="100%" alt="Records right of 120 when the model decides, before and after the rewrite. Nested exceptions: 70 to 107. Hardest rules with facts given: 52 to 105. Hardest rules with messy notes: 33 to 58."></picture>
</p>

**It is not safe to run alone.** On the one program we wrote by hand, every design got 9 of 20 records or fewer. So the design we propose keeps a person in it:

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/fig-design-dark.svg"><img src="assets/fig-design-light.svg" width="100%" alt="A model reads the messy note into facts. A program rewrites the rule text. Code applies the rules to the facts and gives the next state. Fragile records go to a person for a recheck."></picture>
</p>

<details>
<summary><b>All main scores</b></summary>
<br>

| Records | Who does what | Right | Share | 95% interval |
|:--|:--|--:|--:|:-:|
| Messy notes | **Hosted model reads, code decides** | **106 of 120** | **88%** | 81 to 93% |
| | Ordinary language model reads, code decides | 100 of 120 | 83% | 76 to 89% |
| | Hosted model decides | 91 of 120 | 76% | 67 to 83% |
| | Open 8B model reads, code decides | 83 of 120 | 69% | 60 to 77% |
| | Word lists, code decides | 34 of 120 | 28% | 21 to 37% |
| Nested exceptions | Hosted model decides | 70 of 120 | 58% | 49 to 67% |
| | **Hosted model decides, rules rewritten** | **107 of 120** | **89%** | 82 to 94% |
| | Open 8B model decides | 24 of 60 | 40% | 29 to 53% |
| | **Open 8B model decides, rules rewritten** | **58 of 60** | **97%** | 89 to 99% |
| Hardest | **Hosted model reads, code decides** | **84 of 120** | **70%** | 61 to 77% |
| | Hosted model decides | 33 of 120 | 28% | 20 to 36% |
| Written by hand | Hosted model reads, code decides | 8 of 20 | 40% | 22 to 61% |

</details>

<details>
<summary><b>How the rewrite works</b></summary>
<br>

```math
\neg\bigl(E_1\wedge\neg(E_2\wedge\neg E_3)\bigr)\;\equiv\;\neg E_1\vee(E_2\wedge\neg E_3)
```

| Before | After |
|:--|:--|
| *If* the shipper has been under contract for more than 6 months and the file has the mark 'late notice', *move to EVIDENCE*. **Exception:** not if the temperature logger was restarted. **That exception itself does not count** if the file does not have the mark 'repeat claimant'. **And that last point is ignored** if this event is a 'report'. | *If* the shipper has been under contract for more than 6 months and the file has the mark 'late notice', **and at least one of (a) and (b) is true**, *move to EVIDENCE*. **(a)** The temperature logger was not restarted. **(b)** The file does not have the mark 'repeat claimant' and this event is not a 'report'. |

</details>

<details>
<summary><b>Which records should a person see?</b></summary>
<br>

Flip each doubtful fact, run the rules again, and send the record to a person only if its end changes. We call such records *fragile*. We thought of this after seeing the data, so it still needs a fresh test.

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/fig-fragile-dark.svg"><img src="assets/fig-fragile-light.svg" width="100%" alt="Share of records right among the rest, against the share sent to a person. For messy notes, sending the 30 percent that are fragile leaves 98 percent of the rest right. Sending every record with a doubtful fact needs far more checks."></picture>
</p>

</details>

<details>
<summary><b>Which design for which case?</b></summary>
<br>

| Your case | Use |
|:--|:--|
| Facts in clean fields | Code alone |
| Facts in notes | A model reads, code decides |
| Nested exceptions, and a model must decide | Rewrite the rules first |
| Long chains of simple rules | A strong model can decide, but reading is cheaper |
| Many facts per record, messy notes | A model reads, code decides, *and a person checks* |

</details>

## Runs

15 runs on 26 and 27 December 2026, each prompted by the answer before it. The hosted runs took 30,642 calls and cost about $1.32. The [lab book](rule-ladder/LAB_BOOK.md) has every run with its verdict, and [`RULES_H.md`](rule-ladder/RULES_H.md) the pass marks we set.

<details>
<summary><b>All 15 runs</b></summary>
<br>

"Reads" means that the model reads and code decides.

| Run | Model | Question | Result |
|--:|:--|:--|:--|
| 1 | tev1:4b | Can a small model on a laptop decide? | 14% on middle, against 69% for word lists. Reads clear notes well (86%), messy notes badly (33%) |
| 2 | Nemotron 8B | Does an open 8B model do better? | 40, 37 and 31 of 40 on easy, middle and messy |
| 3, 4 | Hosted | Does a hosted model? | 40, 38 and 32 of 40. Reads 36 of 40 messy |
| 5 | Hosted | Where does it break? | Middle 113 of 120, hardest 33. Reads 84 on hardest |
| 6 | Hosted | Is it the notes or the rules? | Hardest rules with facts given: 52 of 120. Mostly the rules |
| 7 | Hosted | Do rules that use other rules' findings hurt? | 38 of 40 one level deep, 36 two levels deep. No clear harm |
| 8 | Hosted | Which single hard thing hurts? | Nested exceptions stand out: 70 of 120 |
| 9 | Hosted | Can a program repair the wording? | 107 of 120 |
| 10 | Hosted | Does reading hold on more levels? | 98% or more with clear notes, 106 of 120 messy |
| 11 | Hosted | Does the rewrite carry over to the hardest rules? | Facts given 52 to 105, messy notes 33 to 58 |
| 12 | Nemotron 8B | Does it hold on a second model? | Nested 24 of 60, rewritten 58, reads 57. Messy, reads 83 of 120 |
| 13 | Hosted | What about a program written by hand? | Every design breaks: 9 of 20 or fewer |
| 14 | Ordinary LLM | Must the reader be a decision model? | No: 100 of 120 messy, against 106 |
| 15 | No large model | Is a small text classifier enough? | Not with this little training text: 31 of 120 messy |

</details>

<details>
<summary><b>Models and settings</b></summary>
<br>

| In this README | Name in the call | Where and how |
|:--|:--|:--|
| Hosted | `subq-snap-1.3` | Hosted decision model, size not published. $0.04 per million tokens in |
| Ordinary LLM | `subq-savant-1.4` | Hosted language model, low reasoning effort. $0.05 per million tokens in, $0.25 out |
| Nemotron 8B | `nemotron-3.5-decision:8b-nvfp4` | Open decision model on a laptop, Ollama, 4-bit |
| tev1:4b | `tev1:4b` | Open decision model on a laptop, Ollama |
| No large model | none | Logistic regression, trained on the practice notes only |

</details>

<details>
<summary><b>What we guessed wrong</b></summary>
<br>

We wrote guesses down before the runs so that they could fail.

| What | Guess | Result |
|:--|:--|:--|
| Intricate rules break a large chat model | yes | no, 136 of 136 |
| Named findings two levels deep, of 40 | 26 | 36 and 35 |
| Rewrite, hardest rules, facts given, of 120 | 74 | 105 |
| Rewrite, hardest rules, messy notes, of 120 | 50 | 58 |
| Reads, nested exceptions, of 120 | near 120 | 118 |
| Open 8B model, nested exceptions, of 60 | 32 | 24 |
| Open 8B model, the same rewritten, of 60 | 50 | 58 |
| Reads, largest level | 50% at most | 61% |
| Ordinary language model as reader, of 120 | 95 | 100 |
| Text classifier as reader, of 120 | 45 | 31 |

</details>

## Reproduce

You need Python 3.10 or newer and nothing else. This scores the saved answers and calls no model:

```bash
git clone https://github.com/shubhamcodess/read-rewrite-rule.git
cd read-rewrite-rule/rule-ladder
python3 run.py --score
python3 last/report.py
```

To test a model of your own, see the [kit's README](rule-ladder/README.md).

<details>
<summary><b>What is in this repository</b></summary>
<br>

```text
paper/
  read-rewrite-rule.pdf    the paper
  latex/                   its source
rule-ladder/               the test kit
  machines/  prose/        83 rule programs, as data and as English
  data/                    test and practice records with the right answers
  runs/  */runs/           raw model answers
  run.py  score.py         runs a model, scores saved answers
  fix/rewrite.py           rewrites nested exceptions as plain and/or
  fragile.py               finds the records that a person should see
  LAB_BOOK.md  RULES_H.md  every run, the pass marks and the verdicts
groundwork/                how we looked at real projects before the study
assets/                    the images on this page and how they are built
```

</details>

## Limits

The rules are invented, a language model wrote the notes, and no person has checked them yet. One hosted model did most of the runs; an open 8B model confirms the main findings on fewer records, but showed no gain from only reading on messy notes. Nothing here shows that decisions about people's claims, money or work are safe without a person. Section 9 of the paper has the full list.

## Citation

```bibtex
@misc{prakash2026readrewriterule,
  title  = {Read, Rewrite, Rule: Dividing Business Logic between Models and Code},
  author = {Prakash, Shubham},
  year   = {2026},
  url    = {https://github.com/shubhamcodess/read-rewrite-rule}
}
```

[MIT licence](LICENSE). Independent research with no outside funding. The paper states how generative AI was used.
