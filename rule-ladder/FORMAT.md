# How a rule machine is stored and run

A machine file (machines/*.json) has: `states` (the first is where every file starts), `hold` (name of the hold state), `money` (which event number is added up), `rules` (per state, a list read from top to bottom), `moves` (per state, the different moves its rules can make).

A rule has `if` (all checks must be true; an empty list is always true), `unless` (a list, see below) and `do` (`to`, marks to `set`, marks to `clear`).

`unless` is nested: with [E1, E2, E3] the rule is blocked if E1 is true, but E1 doesn't count if E2 is true, and E2 doesn't count if E3 is true. An empty list blocks nothing.

Checks, by `t`:
- num: the number `f` from the file (`src` rec) or the event (`src` ev); `op` ">" means more than `v`, "<=" means `v` or less
- enum: the file's field `f` equals `v`
- kind: the event's kind equals `v`
- mark: the file has mark `m` (`on` true) or doesn't (`on` false)
- fact: the event's fact `f` is true
- nofact: the event's fact `f` is false
- total: the running total of the `money` number over all events so far, this one included, is more than `v`
- holds: how often a move has led into the hold state before this event, staying there included, is at least `v`

Per event: add the event's money to the total, find the first rule of the current state that applies, then remove the marks in `clear`, add the marks in `set`, go to `to`, and if `to` is the hold state add one to the hold count. Checks see the marks and the hold count as they were before this event.

A data file (data/*.json) has `test` and `practice` lists. Each record has `fields`, `events` (with `kind`, numbers, `facts`, and a `note` where the machine uses notes), and the reference `path` (per event: `at`, `rule`, `move`) and `end` (`state`, `marks` sorted).
