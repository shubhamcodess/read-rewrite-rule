# Read, Rewrite, Rule
Dividing business logic between models and code. Paper, test kit and results by Shubham Prakash.

**The question:** business software is full of chained rules, and some facts they need are hidden in messy notes. Who should read the notes and who should decide: a model or the code?

**What we found**
- Let a model read the note and let code decide. On messy notes this got 106 of 120 records right. The same model deciding by itself got 91, word lists with code 34.
- Exceptions inside exceptions break a model that decides: 70 of 120. A small program that rewrites them as plain and/or conditions brings it to 107. On a second, open model: 24 to 58 of 60.
- It is not safe to run alone yet. On a program written by hand, every way got 9 of 20 or fewer.

**What is here**
- `paper/read-rewrite-rule.pdf`: the paper. `paper/latex/`: its source.
- `rule-ladder/`: 83 invented rule programs, records, notes, raw answers, scoring code and lab book. Start with its `README.md`.
- `rule-ladder/fix/rewrite.py`: the program that rewrites the rules.
- `groundwork/`: how we looked at real projects before the study.

**Check the numbers without any model** (Python 3.10 or newer, no other packages)

    cd rule-ladder
    python3 run.py --score
    python3 last/report.py

All rules, records and notes are invented. They hold no company or personal data. The notes were written by a language model, and no person has checked them yet.

Licence: MIT. To cite this work, see `CITATION.cff`.
