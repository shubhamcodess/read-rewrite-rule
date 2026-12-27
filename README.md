<p align="center">
  <a href="paper/read-rewrite-rule.pdf"><img src="assets/title.svg" width="100%" alt="Read, Rewrite, Rule: Dividing Business Logic between Models and Code. Shubham Prakash, Independent Researcher, Bengaluru, India."></a>
</p>

<p align="center">
  <a href="paper/read-rewrite-rule.pdf"><b>Paper (PDF)</b></a> &nbsp;·&nbsp;
  <a href="#results">Results</a> &nbsp;·&nbsp;
  <a href="#the-15-runs">Runs</a> &nbsp;·&nbsp;
  <a href="#reproduce-the-numbers">Reproduce</a> &nbsp;·&nbsp;
  <a href="rule-ladder/">Test kit</a> &nbsp;·&nbsp;
  <a href="rule-ladder/LAB_BOOK.md">Lab book</a> &nbsp;·&nbsp;
  <a href="#citation">Cite</a>
</p>

<p align="center">
  <img src="assets/abstract.svg" width="100%" alt="The paper's abstract and keywords. The same text follows below.">
</p>

<details>
<summary>Abstract as text</summary>
<br>

Business software is full of chained rules. Each event moves a record to a new state, and one wrong move spoils the rest. Some of the facts these rules need are hidden in free-text notes, so it is tempting to let a language model decide. We ask who should do what: read, decide, or both. We generated 82 rule programs and wrote one by hand, from 9 rules and 3 steps to about 240 rules and 30 steps, and scored whole records, not single answers, over 15 runs. With facts in clean fields, code needs no model. With messy notes, a hosted decision model that only reads the facts, while code decides, gets 88% of records right. The same model deciding by itself gets 76%, and word lists with code 28%. An ordinary language model reads about as well. What breaks a deciding model is not a long chain but an exception inside an exception (58% of records). A small program that rewrites such rules as plain and/or conditions brings this to 89%, and an open 8B model from 40% to 97%. On the hardest rules a right record costs ten times less when the model only reads. Limits remain: the best design reaches 70% on the hardest rules and 40% on our hand-written program. We turn the findings into a design, Read, Rewrite, Rule, and take a first look at its missing step, choosing the records that a person must see: sending 30% of the messy records to a person would leave 98% of the rest right. We report our failed guesses and will release the kit, the notes and the raw answers.

</details>

## The question

Business software is full of chained rules, and some of the facts they need are hidden in notes that somebody typed in a hurry. A language model can read such a note. Should it also make the decision? We compared three ways to divide the work, on the same records:

<p align="center">
  <img src="assets/fig-ways.svg" width="100%" alt="Three pipelines and their scores on messy notes. Word lists read and code decides: 34 of 120 records right. The model reads and decides: 91 of 120. The model reads and code decides: 106 of 120.">
</p>

A record counts as right only if it ends in the right state with all its marks (notes that earlier moves left on it) right. One wrong move can spoil the rest.

## Results

### 1. Let a model read, and let code decide

<p align="center">
  <img src="assets/fig-levels.svg" width="100%" alt="Bar chart of whole records right on eight levels. Model reads and code decides: 100, 98, 100, 99, 98, 88, 70 and 61 percent. Model decides: 94, 94, 99, 85, 58, 76 and 28 percent. Word lists with code: 69, 48, 73, 55, 66, 28, 22 and 18 percent.">
</p>

<p align="center"><sub><b>Whole records right with the hosted decision model.</b> The five groups on the left use clear notes, the three on the right messy notes. "Largest" was not run with the model deciding.</sub></p>

When the model only reads, it never sees the rules, so harder rules cannot confuse it. It is also cheaper: on the hardest rules, 1,000 right records cost $0.26, against $2.61 when the model decides. If the facts already sit in clean fields, code needs no model at all.

### 2. Exceptions inside exceptions break a model that decides

Twice as many steps did no visible harm (113 of 120 records either way). Exceptions three levels deep took the score from 113 to 70. A small program, [`rewrite.py`](rule-ladder/fix/rewrite.py), repairs most of this by turning each chain of exceptions into plain and/or conditions with the same meaning:

```math
\neg\bigl(E_1\wedge\neg(E_2\wedge\neg E_3)\bigr)\;\equiv\;\neg E_1\vee(E_2\wedge\neg E_3)
```

| Before | After |
|:--|:--|
| *If* the shipper has been under contract for more than 6 months and the file has the mark 'late notice', *move to EVIDENCE*. **Exception:** not if the temperature logger was restarted. **That exception itself does not count** if the file does not have the mark 'repeat claimant'. **And that last point is ignored** if this event is a 'report'. | *If* the shipper has been under contract for more than 6 months and the file has the mark 'late notice', **and at least one of (a) and (b) is true**, *move to EVIDENCE*. **(a)** The temperature logger was not restarted. **(b)** The file does not have the mark 'repeat claimant' and this event is not a 'report'. |

<p align="center">
  <img src="assets/fig-rewrite.svg" width="100%" alt="Records right of 120 when the model decides, before and after the rewrite. Nested exceptions: 70 to 107. Hardest rules with facts given: 52 to 105. Hardest rules with messy notes: 33 to 58.">
</p>

<p align="center"><sub><b>The hosted model decides, before and after the rewrite.</b> The open 8B model goes from 24 to 58 of 60 records with nested exceptions.</sub></p>

### 3. It is not safe to run alone

On the one program we wrote by hand, with 12 steps and six facts to find in every note, every design broke: 9 of 20 records or fewer. Some records need a person. A cheap way to choose them is to flip each doubtful fact, run the rules again, and send the record on only if its end changes. We call such records *fragile*.

<p align="center">
  <img src="assets/fig-fragile.svg" width="100%" alt="Share of records right among the rest, against the share sent to a person. For messy notes, sending the 30 percent that are fragile leaves 98 percent of the rest right. Sending every record with a doubtful fact needs far more checks.">
</p>

<p align="center"><sub><b>Which records should a person see?</b> We thought of this after seeing the data, so it still needs a fresh test.</sub></p>

### Main scores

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

## The design

<p align="center">
  <img src="assets/fig-design.svg" width="100%" alt="A model reads the messy note into facts. A program rewrites the rule text. Code applies the rules to the facts and gives the next state. Fragile records go to a person for a recheck.">
</p>

| Your case | Use |
|:--|:--|
| Facts in clean fields | Code alone |
| Facts in notes | A model reads, code decides |
| Nested exceptions, and a model must decide | Rewrite the rules first |
| Long chains of simple rules | A strong model can decide, but reading is cheaper |
| Many facts per record, messy notes | A model reads, code decides, *and a person checks* |

## The 15 runs

Each answer raised the next question. Before almost every run we wrote down what would count as success. "Reads" means that the model reads and code decides.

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

The hosted runs took 30,642 calls and cost about $1.32 at list price. All runs took place on 26 and 27 December 2026. The [lab book](rule-ladder/LAB_BOOK.md) has every run with its cost and verdict, and [`RULES_H.md`](rule-ladder/RULES_H.md) has the pass marks.

<details>
<summary>Models and settings</summary>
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
<summary>What we guessed wrong</summary>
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

## Reproduce the numbers

You need Python 3.10 or newer and nothing else. These commands score the saved answers and call no model:

```bash
git clone https://github.com/shubhamcodess/read-rewrite-rule.git
cd read-rewrite-rule/rule-ladder

python3 run.py --score      # scores by level and design
python3 last/report.py      # second model, ordinary model as reader, hand-written program
python3 fragile.py          # which records a person should see
```

To test a decision model of your own through [Ollama](https://ollama.com) 0.35 or newer, start with a few records:

```bash
python3 run.py --model tev1:4b --arm facts --cells text-messy --limit 5   # the model reads, code decides
python3 run.py --model tev1:4b --arm next  --cells text-messy --limit 5   # the model decides
```

The [kit's README](rule-ladder/README.md) covers the full run and the hosted models.

## What is in this repository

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

<p align="center">
  <a href="paper/read-rewrite-rule.pdf"><img src="assets/pages.png" width="100%" alt="Pages 1, 4, 5 and 6 of the paper."></a>
</p>

## Limits

- **Invented rules.** The rules are random by design, and real rules have more structure. The one program written to make business sense was much harder for the model.
- **Notes written by a language model.** No person has checked them yet, and the messy test notes reuse at most 80 different sentences about facts.
- **Mostly one model.** The hosted model did most runs. It can change, and its size is not published. The open 8B model confirms the main findings on fewer records, but on messy notes it showed no gain from only reading.
- **Few programs.** Each level has six, and records from one program are not independent.

Rules like these can decide about people's claims, money or work. Nothing here shows that such decisions are safe without a person. Section 9 of the paper has the full list of threats to validity.

## Citation

```bibtex
@misc{prakash2026readrewriterule,
  title  = {Read, Rewrite, Rule: Dividing Business Logic between Models and Code},
  author = {Prakash, Shubham},
  year   = {2026},
  url    = {https://github.com/shubhamcodess/read-rewrite-rule}
}
```

## Licence

[MIT](LICENSE). All rules, records and notes are invented and hold no company or personal data. This is independent research with no outside funding. The paper states how generative AI was used.
