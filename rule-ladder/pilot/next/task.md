# ITEM 1
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (INTAKE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State INTAKE
1. If this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the months the shipper has been under contract is 12 or less.
2. If this event is a 'call' and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped' and this event is a 'report', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the file has the mark 'late notice' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'shared fault'.
5. If this event is a 'document', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
6. If the declared value of the load is more than 10,000 EUR and the file has the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to VALUATION and add the mark 'repeat claimant'.
7. If the cargo group is 'fish', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 5 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
9. If this event is a 'report' and the days since the previous event is more than 3, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
10. If the amount named in this event is more than 12,000 EUR and the months the shipper has been under contract is more than 12, move to VALUATION and add the mark 'repeat claimant'.
11. If this event is a 'report' and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the cover type is 'extended'.
12. If the cargo group is 'fish', move to VALUATION and add the mark 'repeat claimant'.
13. If this event is a 'call' and the file has the mark 'repeat claimant', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the days since the previous event is more than 21.
14. If the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, stay in INTAKE and add the mark 'late notice'.
15. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the transport lane is 'sea'.
16. In every other case, stay in INTAKE and add the mark 'late notice'.

THE FILE NOW
- state: INTAKE
- marks: repeat claimant
- running total of all event amounts so far, this one included: 31,277 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 36,363 EUR
- number of pallets: 23
- months the shipper has been under contract: 2
- transport lane: sea
- cover type: basic
- cargo group: fish

THE EVENT
- kind of event: call
- amount named in this event: 6,548 EUR
- days since the previous event: 3
- note: "Copy of the CMR attached. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

MOVES
m1: move to VALUATION and add the mark 'repeat claimant'
m2: move to EVIDENCE and add the mark 'shared fault'
m3: stay in INTAKE and add the mark 'late notice'

# ITEM 2
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (INTAKE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State INTAKE
1. If this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the months the shipper has been under contract is 12 or less.
2. If this event is a 'call' and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped' and this event is a 'report', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the file has the mark 'late notice' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'shared fault'.
5. If this event is a 'document', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
6. If the declared value of the load is more than 10,000 EUR and the file has the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to VALUATION and add the mark 'repeat claimant'.
7. If the cargo group is 'fish', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 5 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
9. If this event is a 'report' and the days since the previous event is more than 3, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
10. If the amount named in this event is more than 12,000 EUR and the months the shipper has been under contract is more than 12, move to VALUATION and add the mark 'repeat claimant'.
11. If this event is a 'report' and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the cover type is 'extended'.
12. If the cargo group is 'fish', move to VALUATION and add the mark 'repeat claimant'.
13. If this event is a 'call' and the file has the mark 'repeat claimant', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the days since the previous event is more than 21.
14. If the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, stay in INTAKE and add the mark 'late notice'.
15. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the transport lane is 'sea'.
16. In every other case, stay in INTAKE and add the mark 'late notice'.

THE FILE NOW
- state: INTAKE
- marks: late notice, logger gap, repeat claimant
- running total of all event amounts so far, this one included: 58,164 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 52,288 EUR
- number of pallets: 18
- months the shipper has been under contract: 37
- transport lane: road
- cover type: basic
- cargo group: fish

THE EVENT
- kind of event: inspection
- amount named in this event: 6,567 EUR
- days since the previous event: 7
- note: "Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. File checked against the booking."

MOVES
m1: move to VALUATION and add the mark 'repeat claimant'
m2: move to EVIDENCE and add the mark 'shared fault'
m3: stay in INTAKE and add the mark 'late notice'

# ITEM 3
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (LIABILITY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State LIABILITY
1. If the file does not have the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the number of pallets is more than 30.
2. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
3. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the cover type is 'extended'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the driver was told about the cold problem before unloading, stay in LIABILITY and add the mark 'shared fault'.
5. If the file does not have the mark 'late notice' and the file does not have the mark 'repeat claimant', stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
6. If the transport lane is 'air' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'logger gap'.
7. If the cover type is 'named-peril' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if another company handled the goods on the way.
8. If another company handled the goods on the way, move to COLD CHECK and remove the mark 'logger gap'.
9. If this event is a 'document', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
10. If this event is a 'inspection' and the number of pallets is 30 or less, move to VALUATION and add the mark 'logger gap'.
11. If the file has the mark 'capped' and the number of pallets is more than 5, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
12. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'.
13. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the file does not have the mark 'capped'.
14. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to COLD CHECK and remove the mark 'logger gap'.
15. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the days since the previous event is more than 3.
16. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

THE FILE NOW
- state: LIABILITY
- marks: capped, late notice, logger gap, shared fault
- running total of all event amounts so far, this one included: 86,915 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 61,292 EUR
- number of pallets: 18
- months the shipper has been under contract: 41
- transport lane: sea
- cover type: extended
- cargo group: dairy

THE EVENT
- kind of event: document
- amount named in this event: 17,996 EUR
- days since the previous event: 34
- note: "File checked against the booking. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

MOVES
m1: move to SENIOR REVIEW and add the mark 'late notice'
m2: move to VALUATION and add the mark 'logger gap'
m3: move to INTAKE and add the mark 'logger gap'
m4: move to COLD CHECK and remove the mark 'logger gap'
m5: stay in LIABILITY and add the mark 'shared fault'

# ITEM 4
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (EVIDENCE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State EVIDENCE
1. If the file does not have the mark 'capped' and the door seal was found broken or cut on arrival and this event is a 'call', move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'repeat claimant'. That exception itself does not count if the declared value of the load is more than 25,000 EUR. And that last point is ignored if the amount named in this event is more than 8,000 EUR.
2. If the file has the mark 'shared fault' and the file does not have the mark 'logger gap', move to LIABILITY and add the mark 'late notice'.
3. If the file does not have the mark 'repeat claimant' and this event is a 'document', move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'late notice'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 32,000 EUR. And that last point is ignored if the declared value of the load is more than 25,000 EUR.
4. If the number of pallets is 12 or less, move to ON HOLD and remove the mark 'late notice'.
5. If another company handled the goods on the way, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the file does not have the mark 'logger gap'. And that last point is ignored if this event is a 'call'.
6. If the driver was told about the cold problem before unloading, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'.
7. If part of the damaged goods has already been sold on, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if the file does not have the mark 'shared fault'.
8. If the declared value of the load is 25,000 EUR or less, move to ON HOLD and remove the mark 'late notice'.
9. If the file does not have the mark 'shared fault', move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the file has been moved into ON HOLD at least 1 time before this event. That exception itself does not count if the file does not have the mark 'late notice'. And that last point is ignored if the transport lane is 'sea'.
10. If the file does not have the mark 'repeat claimant' and the file has the mark 'logger gap', move to ON HOLD and remove the mark 'late notice'.
11. If part of the damaged goods has already been sold on, move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if this event is a 'report'.
12. If the file does not have the mark 'late notice' and the file has been moved into ON HOLD at least 1 time before this event, move to LIABILITY and add the mark 'late notice'.
13. If the months the shipper has been under contract is 12 or less and the file has the mark 'repeat claimant', move to LIABILITY and add the mark 'late notice'.
14. If the door seal was found broken or cut on arrival, move to ON HOLD and remove the mark 'late notice'.
15. If the number of pallets is more than 30 and another company handled the goods on the way, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the months the shipper has been under contract is more than 36. And that last point is ignored if the days since the previous event is 21 or less.
16. In every other case, stay in EVIDENCE and add the mark 'logger gap'.

THE FILE NOW
- state: EVIDENCE
- marks: capped
- running total of all event amounts so far, this one included: 57,877 EUR
- times moved into ON HOLD before this event: 1
- declared value of the load: 71,701 EUR
- number of pallets: 11
- months the shipper has been under contract: 39
- transport lane: road
- cover type: named-peril
- cargo group: fish

THE EVENT
- kind of event: report
- amount named in this event: 12,000 EUR
- days since the previous event: 13
- note: "Weather was fine all day."

MOVES
m1: move to ON HOLD and remove the mark 'late notice'
m2: move to LIABILITY and add the mark 'late notice'
m3: move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'
m4: stay in EVIDENCE and add the mark 'logger gap'

# ITEM 5
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (EVIDENCE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State EVIDENCE
1. If the file does not have the mark 'capped' and the door seal was found broken or cut on arrival and this event is a 'call', move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'repeat claimant'. That exception itself does not count if the declared value of the load is more than 25,000 EUR. And that last point is ignored if the amount named in this event is more than 8,000 EUR.
2. If the file has the mark 'shared fault' and the file does not have the mark 'logger gap', move to LIABILITY and add the mark 'late notice'.
3. If the file does not have the mark 'repeat claimant' and this event is a 'document', move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'late notice'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 32,000 EUR. And that last point is ignored if the declared value of the load is more than 25,000 EUR.
4. If the number of pallets is 12 or less, move to ON HOLD and remove the mark 'late notice'.
5. If another company handled the goods on the way, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the file does not have the mark 'logger gap'. And that last point is ignored if this event is a 'call'.
6. If the driver was told about the cold problem before unloading, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'.
7. If part of the damaged goods has already been sold on, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if the file does not have the mark 'shared fault'.
8. If the declared value of the load is 25,000 EUR or less, move to ON HOLD and remove the mark 'late notice'.
9. If the file does not have the mark 'shared fault', move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the file has been moved into ON HOLD at least 1 time before this event. That exception itself does not count if the file does not have the mark 'late notice'. And that last point is ignored if the transport lane is 'sea'.
10. If the file does not have the mark 'repeat claimant' and the file has the mark 'logger gap', move to ON HOLD and remove the mark 'late notice'.
11. If part of the damaged goods has already been sold on, move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if this event is a 'report'.
12. If the file does not have the mark 'late notice' and the file has been moved into ON HOLD at least 1 time before this event, move to LIABILITY and add the mark 'late notice'.
13. If the months the shipper has been under contract is 12 or less and the file has the mark 'repeat claimant', move to LIABILITY and add the mark 'late notice'.
14. If the door seal was found broken or cut on arrival, move to ON HOLD and remove the mark 'late notice'.
15. If the number of pallets is more than 30 and another company handled the goods on the way, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the months the shipper has been under contract is more than 36. And that last point is ignored if the days since the previous event is 21 or less.
16. In every other case, stay in EVIDENCE and add the mark 'logger gap'.

THE FILE NOW
- state: EVIDENCE
- marks: capped, late notice, logger gap, repeat claimant, shared fault
- running total of all event amounts so far, this one included: 110,468 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 61,510 EUR
- number of pallets: 25
- months the shipper has been under contract: 57
- transport lane: road
- cover type: extended
- cargo group: vaccines

THE EVENT
- kind of event: document
- amount named in this event: 10,498 EUR
- days since the previous event: 13
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Copy of the CMR attached."

MOVES
m1: move to ON HOLD and remove the mark 'late notice'
m2: move to LIABILITY and add the mark 'late notice'
m3: move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'
m4: stay in EVIDENCE and add the mark 'logger gap'

# ITEM 6
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (ON HOLD). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State ON HOLD
1. If the file has the mark 'late notice' and the cover type is 'named-peril', move to RECOVERY. Exception: this rule does not apply if the amount named in this event is 1,500 EUR or less. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the declared value of the load is 40,000 EUR or less.
2. If this event is a 'inspection', move to EVIDENCE.
3. If the file has the mark 'capped' and the days since the previous event is more than 21 and the file has the mark 'shared fault', stay in ON HOLD and add the mark 'shared fault' and remove the mark 'capped'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the file does not have the mark 'late notice'. And that last point is ignored if the cargo group is 'fish'.
4. If the file does not have the mark 'late notice' and the months the shipper has been under contract is 12 or less, move to EVIDENCE.
5. If the cargo group is 'flowers' and the file has the mark 'capped', move to RECOVERY. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
6. If the amount named in this event is 4,000 EUR or less, move to SENIOR REVIEW and add the mark 'logger gap'.
7. If the file has the mark 'late notice' and the file has the mark 'capped', move to RECOVERY. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if this event is a 'call'.
8. If the months the shipper has been under contract is more than 36, move to RECOVERY.
9. If the file does not have the mark 'capped' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to LIABILITY. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if part of the damaged goods has already been sold on.
10. If the file does not have the mark 'repeat claimant', move to EVIDENCE.
11. If the number of pallets is 30 or less and the file has been moved into ON HOLD at least 1 time before this event, move to RECOVERY. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the file has the mark 'capped'. And that last point is ignored if part of the damaged goods has already been sold on.
12. If the driver was told about the cold problem before unloading, move to SENIOR REVIEW and add the mark 'logger gap'.
13. If the file has the mark 'logger gap', move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the amount named in this event is 8,000 EUR or less.
14. If part of the damaged goods has already been sold on and the file has the mark 'repeat claimant' and the file has the mark 'logger gap', stay in ON HOLD and add the mark 'shared fault' and remove the mark 'capped'.
15. In every other case, move to SENIOR REVIEW and add the mark 'logger gap'.

THE FILE NOW
- state: ON HOLD
- marks: capped, late notice, logger gap, shared fault
- running total of all event amounts so far, this one included: 100,471 EUR
- times moved into ON HOLD before this event: 1
- declared value of the load: 66,424 EUR
- number of pallets: 12
- months the shipper has been under contract: 14
- transport lane: rail
- cover type: named-peril
- cargo group: dairy

THE EVENT
- kind of event: inspection
- amount named in this event: 4,238 EUR
- days since the previous event: 6
- note: "Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Weather was fine all day. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Told the fella it was reading way over, he said just get it off me anyway, so we did. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

MOVES
m1: move to EVIDENCE
m2: move to LIABILITY
m3: move to SENIOR REVIEW and add the mark 'logger gap'
m4: move to RECOVERY
m5: stay in ON HOLD and add the mark 'shared fault' and remove the mark 'capped'

# ITEM 7
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (LIABILITY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State LIABILITY
1. If the file does not have the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the number of pallets is more than 30.
2. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
3. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the cover type is 'extended'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the driver was told about the cold problem before unloading, stay in LIABILITY and add the mark 'shared fault'.
5. If the file does not have the mark 'late notice' and the file does not have the mark 'repeat claimant', stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
6. If the transport lane is 'air' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'logger gap'.
7. If the cover type is 'named-peril' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if another company handled the goods on the way.
8. If another company handled the goods on the way, move to COLD CHECK and remove the mark 'logger gap'.
9. If this event is a 'document', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
10. If this event is a 'inspection' and the number of pallets is 30 or less, move to VALUATION and add the mark 'logger gap'.
11. If the file has the mark 'capped' and the number of pallets is more than 5, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
12. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'.
13. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the file does not have the mark 'capped'.
14. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to COLD CHECK and remove the mark 'logger gap'.
15. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the days since the previous event is more than 3.
16. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

THE FILE NOW
- state: LIABILITY
- marks: capped, late notice, logger gap
- running total of all event amounts so far, this one included: 117,209 EUR
- times moved into ON HOLD before this event: 2
- declared value of the load: 58,423 EUR
- number of pallets: 15
- months the shipper has been under contract: 46
- transport lane: rail
- cover type: named-peril
- cargo group: vaccines

THE EVENT
- kind of event: document
- amount named in this event: 5,746 EUR
- days since the previous event: 17
- note: "Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Paperwork came in one bundle."

MOVES
m1: move to SENIOR REVIEW and add the mark 'late notice'
m2: move to VALUATION and add the mark 'logger gap'
m3: move to INTAKE and add the mark 'logger gap'
m4: move to COLD CHECK and remove the mark 'logger gap'
m5: stay in LIABILITY and add the mark 'shared fault'

# ITEM 8
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (COLD CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State COLD CHECK
1. If this event is a 'document', move to ON HOLD. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the file has the mark 'shared fault'.
2. If the driver was told about the cold problem before unloading, move to RECOVERY.
3. If the cover type is 'extended', move to SENIOR REVIEW and add the mark 'capped' and remove the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if the cargo group is 'flowers'. And that last point is ignored if this event is a 'report'.
4. If the months the shipper has been under contract is 6 or less, move to ON HOLD.
5. If the declared value of the load is more than 60,000 EUR and this event is a 'inspection', move to SENIOR REVIEW and add the mark 'capped' and remove the mark 'late notice'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the file has the mark 'capped'.
6. If part of the damaged goods has already been sold on and the file has the mark 'late notice', move to ON HOLD.
7. If the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to SENIOR REVIEW and add the mark 'capped' and remove the mark 'late notice'. Exception: this rule does not apply if the declared value of the load is more than 40,000 EUR. That exception itself does not count if the months the shipper has been under contract is 12 or less. And that last point is ignored if the days since the previous event is 14 or less.
8. If part of the damaged goods has already been sold on, stay in COLD CHECK and add the mark 'shared fault'.
9. If the amount named in this event is 1,500 EUR or less, move to OFFER and add the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the days since the previous event is more than 7.
10. If the file has the mark 'logger gap' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to OFFER and add the mark 'capped'.
11. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to ON HOLD.
12. If the number of pallets is more than 12, move to OFFER and add the mark 'capped'.
13. If the file does not have the mark 'shared fault' and the days since the previous event is more than 3, stay in COLD CHECK and add the mark 'shared fault'.
14. If the declared value of the load is 60,000 EUR or less and the number of pallets is 30 or less, move to OFFER and add the mark 'capped'.
15. In every other case, stay in COLD CHECK and add the mark 'shared fault'.

THE FILE NOW
- state: COLD CHECK
- marks: late notice, repeat claimant, shared fault
- running total of all event amounts so far, this one included: 124,333 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 24,999 EUR
- number of pallets: 9
- months the shipper has been under contract: 16
- transport lane: road
- cover type: named-peril
- cargo group: dairy

THE EVENT
- kind of event: document
- amount named in this event: 15,187 EUR
- days since the previous event: 14
- note: "Photos are on the shared drive. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. sl brkn o/a, wrote it on the pod, driver shrugged. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later."

MOVES
m1: move to ON HOLD
m2: move to RECOVERY
m3: move to OFFER and add the mark 'capped'
m4: move to SENIOR REVIEW and add the mark 'capped' and remove the mark 'late notice'
m5: stay in COLD CHECK and add the mark 'shared fault'

# ITEM 9
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (INTAKE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State INTAKE
1. If this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the months the shipper has been under contract is 12 or less.
2. If this event is a 'call' and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped' and this event is a 'report', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the file has the mark 'late notice' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'shared fault'.
5. If this event is a 'document', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
6. If the declared value of the load is more than 10,000 EUR and the file has the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to VALUATION and add the mark 'repeat claimant'.
7. If the cargo group is 'fish', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 5 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
9. If this event is a 'report' and the days since the previous event is more than 3, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
10. If the amount named in this event is more than 12,000 EUR and the months the shipper has been under contract is more than 12, move to VALUATION and add the mark 'repeat claimant'.
11. If this event is a 'report' and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the cover type is 'extended'.
12. If the cargo group is 'fish', move to VALUATION and add the mark 'repeat claimant'.
13. If this event is a 'call' and the file has the mark 'repeat claimant', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the days since the previous event is more than 21.
14. If the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, stay in INTAKE and add the mark 'late notice'.
15. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the transport lane is 'sea'.
16. In every other case, stay in INTAKE and add the mark 'late notice'.

THE FILE NOW
- state: INTAKE
- marks: late notice, repeat claimant
- running total of all event amounts so far, this one included: 107,522 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 36,363 EUR
- number of pallets: 23
- months the shipper has been under contract: 2
- transport lane: sea
- cover type: basic
- cargo group: fish

THE EVENT
- kind of event: document
- amount named in this event: 16,171 EUR
- days since the previous event: 20
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. File checked against the booking. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor."

MOVES
m1: move to VALUATION and add the mark 'repeat claimant'
m2: move to EVIDENCE and add the mark 'shared fault'
m3: stay in INTAKE and add the mark 'late notice'

# ITEM 10
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (LIABILITY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State LIABILITY
1. If the file does not have the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the number of pallets is more than 30.
2. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
3. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the cover type is 'extended'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the driver was told about the cold problem before unloading, stay in LIABILITY and add the mark 'shared fault'.
5. If the file does not have the mark 'late notice' and the file does not have the mark 'repeat claimant', stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
6. If the transport lane is 'air' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'logger gap'.
7. If the cover type is 'named-peril' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if another company handled the goods on the way.
8. If another company handled the goods on the way, move to COLD CHECK and remove the mark 'logger gap'.
9. If this event is a 'document', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
10. If this event is a 'inspection' and the number of pallets is 30 or less, move to VALUATION and add the mark 'logger gap'.
11. If the file has the mark 'capped' and the number of pallets is more than 5, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
12. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'.
13. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the file does not have the mark 'capped'.
14. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to COLD CHECK and remove the mark 'logger gap'.
15. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the days since the previous event is more than 3.
16. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

THE FILE NOW
- state: LIABILITY
- marks: late notice, shared fault
- running total of all event amounts so far, this one included: 23,548 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 85,193 EUR
- number of pallets: 10
- months the shipper has been under contract: 38
- transport lane: road
- cover type: named-peril
- cargo group: flowers

THE EVENT
- kind of event: document
- amount named in this event: 219 EUR
- days since the previous event: 25
- note: "left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Dock was busy, sorry for the short note."

MOVES
m1: move to SENIOR REVIEW and add the mark 'late notice'
m2: move to VALUATION and add the mark 'logger gap'
m3: move to INTAKE and add the mark 'logger gap'
m4: move to COLD CHECK and remove the mark 'logger gap'
m5: stay in LIABILITY and add the mark 'shared fault'

# ITEM 11
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (LIABILITY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State LIABILITY
1. If the file does not have the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the number of pallets is more than 30.
2. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
3. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the cover type is 'extended'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the driver was told about the cold problem before unloading, stay in LIABILITY and add the mark 'shared fault'.
5. If the file does not have the mark 'late notice' and the file does not have the mark 'repeat claimant', stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
6. If the transport lane is 'air' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'logger gap'.
7. If the cover type is 'named-peril' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if another company handled the goods on the way.
8. If another company handled the goods on the way, move to COLD CHECK and remove the mark 'logger gap'.
9. If this event is a 'document', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
10. If this event is a 'inspection' and the number of pallets is 30 or less, move to VALUATION and add the mark 'logger gap'.
11. If the file has the mark 'capped' and the number of pallets is more than 5, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
12. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'.
13. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the file does not have the mark 'capped'.
14. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to COLD CHECK and remove the mark 'logger gap'.
15. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the days since the previous event is more than 3.
16. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

THE FILE NOW
- state: LIABILITY
- marks: capped, late notice, repeat claimant
- running total of all event amounts so far, this one included: 77,245 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 55,775 EUR
- number of pallets: 24
- months the shipper has been under contract: 8
- transport lane: air
- cover type: basic
- cargo group: dairy

THE EVENT
- kind of event: inspection
- amount named in this event: 4,000 EUR
- days since the previous event: 39
- note: "Photos are on the shared drive. sl brkn o/a, wrote it on the pod, driver shrugged. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer."

MOVES
m1: move to SENIOR REVIEW and add the mark 'late notice'
m2: move to VALUATION and add the mark 'logger gap'
m3: move to INTAKE and add the mark 'logger gap'
m4: move to COLD CHECK and remove the mark 'logger gap'
m5: stay in LIABILITY and add the mark 'shared fault'

# ITEM 12
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (VALUATION). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State VALUATION
1. If the file has the mark 'logger gap' and the transport lane is 'road', move to RECOVERY. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if this event is a 'call'.
2. If the transport lane is 'air' and the file has the mark 'repeat claimant' and part of the damaged goods has already been sold on, move to RECOVERY.
3. If the amount named in this event is more than 4,000 EUR and the cover type is 'extended' and another company handled the goods on the way, move to RECOVERY. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if the file does not have the mark 'logger gap'.
4. If another company handled the goods on the way and the driver was told about the cold problem before unloading and this event is a 'document', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
5. If part of the damaged goods has already been sold on and the file has the mark 'shared fault', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the declared value of the load is 60,000 EUR or less. That exception itself does not count if this event is a 'call'. And that last point is ignored if the door seal was found broken or cut on arrival.
6. If the door seal was found broken or cut on arrival and the file has the mark 'logger gap', stay in VALUATION and add the mark 'logger gap'.
7. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the number of pallets is more than 30, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the days since the previous event is 14 or less. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if part of the damaged goods has already been sold on.
8. If the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to RECOVERY.
9. If the file has the mark 'logger gap', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if the days since the previous event is 14 or less. And that last point is ignored if the number of pallets is 12 or less.
10. If the amount named in this event is 12,000 EUR or less and the running total of all event amounts so far, this one included, is more than 24,000 EUR and the months the shipper has been under contract is more than 36, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
11. If the cargo group is 'flowers', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the declared value of the load is 25,000 EUR or less. And that last point is ignored if this event is a 'document'.
12. If the cover type is 'basic' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, stay in VALUATION and add the mark 'logger gap'.
13. If the months the shipper has been under contract is more than 6 and the file does not have the mark 'late notice', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the amount named in this event is more than 12,000 EUR. And that last point is ignored if the file has the mark 'logger gap'.
14. If the file does not have the mark 'late notice' and the driver was told about the cold problem before unloading and the file does not have the mark 'capped', stay in VALUATION and add the mark 'logger gap'.
15. If the file has the mark 'repeat claimant' and the declared value of the load is more than 10,000 EUR, move to RECOVERY. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the cover type is 'basic'. And that last point is ignored if the months the shipper has been under contract is 12 or less.
16. In every other case, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.

THE FILE NOW
- state: VALUATION
- marks: late notice, shared fault
- running total of all event amounts so far, this one included: 76,264 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 24,999 EUR
- number of pallets: 9
- months the shipper has been under contract: 16
- transport lane: road
- cover type: named-peril
- cargo group: dairy

THE EVENT
- kind of event: document
- amount named in this event: 7,883 EUR
- days since the previous event: 33
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Called back, no answer first time. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser."

MOVES
m1: move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'
m2: move to RECOVERY
m3: stay in VALUATION and add the mark 'logger gap'

# ITEM 13
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (VALUATION). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State VALUATION
1. If the file has the mark 'logger gap' and the transport lane is 'road', move to RECOVERY. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if this event is a 'call'.
2. If the transport lane is 'air' and the file has the mark 'repeat claimant' and part of the damaged goods has already been sold on, move to RECOVERY.
3. If the amount named in this event is more than 4,000 EUR and the cover type is 'extended' and another company handled the goods on the way, move to RECOVERY. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if the file does not have the mark 'logger gap'.
4. If another company handled the goods on the way and the driver was told about the cold problem before unloading and this event is a 'document', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
5. If part of the damaged goods has already been sold on and the file has the mark 'shared fault', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the declared value of the load is 60,000 EUR or less. That exception itself does not count if this event is a 'call'. And that last point is ignored if the door seal was found broken or cut on arrival.
6. If the door seal was found broken or cut on arrival and the file has the mark 'logger gap', stay in VALUATION and add the mark 'logger gap'.
7. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the number of pallets is more than 30, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the days since the previous event is 14 or less. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if part of the damaged goods has already been sold on.
8. If the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to RECOVERY.
9. If the file has the mark 'logger gap', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if the days since the previous event is 14 or less. And that last point is ignored if the number of pallets is 12 or less.
10. If the amount named in this event is 12,000 EUR or less and the running total of all event amounts so far, this one included, is more than 24,000 EUR and the months the shipper has been under contract is more than 36, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
11. If the cargo group is 'flowers', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the declared value of the load is 25,000 EUR or less. And that last point is ignored if this event is a 'document'.
12. If the cover type is 'basic' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, stay in VALUATION and add the mark 'logger gap'.
13. If the months the shipper has been under contract is more than 6 and the file does not have the mark 'late notice', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the amount named in this event is more than 12,000 EUR. And that last point is ignored if the file has the mark 'logger gap'.
14. If the file does not have the mark 'late notice' and the driver was told about the cold problem before unloading and the file does not have the mark 'capped', stay in VALUATION and add the mark 'logger gap'.
15. If the file has the mark 'repeat claimant' and the declared value of the load is more than 10,000 EUR, move to RECOVERY. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the cover type is 'basic'. And that last point is ignored if the months the shipper has been under contract is 12 or less.
16. In every other case, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.

THE FILE NOW
- state: VALUATION
- marks: capped, late notice, logger gap, shared fault
- running total of all event amounts so far, this one included: 112,464 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 25,000 EUR
- number of pallets: 10
- months the shipper has been under contract: 17
- transport lane: air
- cover type: extended
- cargo group: fish

THE EVENT
- kind of event: document
- amount named in this event: 3,999 EUR
- days since the previous event: 8
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Copy of the CMR attached. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us."

MOVES
m1: move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'
m2: move to RECOVERY
m3: stay in VALUATION and add the mark 'logger gap'

# ITEM 14
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (LIABILITY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State LIABILITY
1. If the file does not have the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the number of pallets is more than 30.
2. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
3. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the cover type is 'extended'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the driver was told about the cold problem before unloading, stay in LIABILITY and add the mark 'shared fault'.
5. If the file does not have the mark 'late notice' and the file does not have the mark 'repeat claimant', stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
6. If the transport lane is 'air' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'logger gap'.
7. If the cover type is 'named-peril' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if another company handled the goods on the way.
8. If another company handled the goods on the way, move to COLD CHECK and remove the mark 'logger gap'.
9. If this event is a 'document', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
10. If this event is a 'inspection' and the number of pallets is 30 or less, move to VALUATION and add the mark 'logger gap'.
11. If the file has the mark 'capped' and the number of pallets is more than 5, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
12. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'.
13. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the file does not have the mark 'capped'.
14. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to COLD CHECK and remove the mark 'logger gap'.
15. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the days since the previous event is more than 3.
16. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

THE FILE NOW
- state: LIABILITY
- marks: capped, late notice, shared fault
- running total of all event amounts so far, this one included: 60,784 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 61,510 EUR
- number of pallets: 25
- months the shipper has been under contract: 57
- transport lane: road
- cover type: extended
- cargo group: vaccines

THE EVENT
- kind of event: report
- amount named in this event: 15,466 EUR
- days since the previous event: 20
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Dock was busy, sorry for the short note. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

MOVES
m1: move to SENIOR REVIEW and add the mark 'late notice'
m2: move to VALUATION and add the mark 'logger gap'
m3: move to INTAKE and add the mark 'logger gap'
m4: move to COLD CHECK and remove the mark 'logger gap'
m5: stay in LIABILITY and add the mark 'shared fault'

# ITEM 15
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (RECOVERY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State RECOVERY
1. If this event is a 'document', move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the door seal was found broken or cut on arrival.
2. If this event is a 'report', move to INTAKE and add the mark 'repeat claimant'.
3. If this event is a 'inspection' and the transport lane is 'road', move to COLD CHECK. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less. That exception itself does not count if the months the shipper has been under contract is more than 24. And that last point is ignored if part of the damaged goods has already been sold on.
4. If this event is a 'document', move to INTAKE and add the mark 'repeat claimant'.
5. If the number of pallets is 20 or less and the file has the mark 'capped', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the file has been moved into ON HOLD at least 1 time before this event. And that last point is ignored if the months the shipper has been under contract is more than 36.
6. If this event is a 'inspection', move to LIABILITY and add the mark 'capped'.
7. If the file does not have the mark 'repeat claimant', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'call'. That exception itself does not count if the months the shipper has been under contract is more than 36. And that last point is ignored if the declared value of the load is more than 60,000 EUR.
8. If the declared value of the load is more than 25,000 EUR and the file has the mark 'capped' and the file has the mark 'late notice', move to INTAKE and add the mark 'repeat claimant'.
9. If the months the shipper has been under contract is more than 24, move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 24,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
10. If the months the shipper has been under contract is 6 or less, move to LIABILITY and add the mark 'capped'.
11. If the number of pallets is more than 12, move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the months the shipper has been under contract is 36 or less. And that last point is ignored if the amount named in this event is more than 8,000 EUR.
12. If the file has the mark 'logger gap' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to COLD CHECK.
13. If the amount named in this event is 8,000 EUR or less and the file does not have the mark 'capped', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the cargo group is 'flowers'.
14. If the file does not have the mark 'logger gap' and the months the shipper has been under contract is 36 or less, move to OFFER and add the mark 'repeat claimant'.
15. If the declared value of the load is more than 10,000 EUR, move to INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the driver was told about the cold problem before unloading.
16. In every other case, move to INTAKE and add the mark 'repeat claimant'.

THE FILE NOW
- state: RECOVERY
- marks: logger gap, repeat claimant
- running total of all event amounts so far, this one included: 33,938 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 52,288 EUR
- number of pallets: 18
- months the shipper has been under contract: 37
- transport lane: road
- cover type: basic
- cargo group: fish

THE EVENT
- kind of event: document
- amount named in this event: 2,225 EUR
- days since the previous event: 4
- note: "Called back, no answer first time. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

MOVES
m1: move to LIABILITY and add the mark 'capped'
m2: move to COLD CHECK
m3: move to INTAKE and add the mark 'repeat claimant'
m4: move to OFFER and add the mark 'repeat claimant'

# ITEM 16
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (LIABILITY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State LIABILITY
1. If the file does not have the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the number of pallets is more than 30.
2. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
3. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the cover type is 'extended'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the driver was told about the cold problem before unloading, stay in LIABILITY and add the mark 'shared fault'.
5. If the file does not have the mark 'late notice' and the file does not have the mark 'repeat claimant', stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
6. If the transport lane is 'air' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'logger gap'.
7. If the cover type is 'named-peril' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if another company handled the goods on the way.
8. If another company handled the goods on the way, move to COLD CHECK and remove the mark 'logger gap'.
9. If this event is a 'document', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
10. If this event is a 'inspection' and the number of pallets is 30 or less, move to VALUATION and add the mark 'logger gap'.
11. If the file has the mark 'capped' and the number of pallets is more than 5, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
12. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'.
13. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the file does not have the mark 'capped'.
14. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to COLD CHECK and remove the mark 'logger gap'.
15. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the days since the previous event is more than 3.
16. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

THE FILE NOW
- state: LIABILITY
- marks: late notice, shared fault
- running total of all event amounts so far, this one included: 51,520 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 24,999 EUR
- number of pallets: 9
- months the shipper has been under contract: 16
- transport lane: road
- cover type: named-peril
- cargo group: dairy

THE EVENT
- kind of event: report
- amount named in this event: 18,276 EUR
- days since the previous event: 34
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Contact person is on leave until Monday. Only half a bolt left in the door when she got here. Other half nowhere to be seen. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

MOVES
m1: move to SENIOR REVIEW and add the mark 'late notice'
m2: move to VALUATION and add the mark 'logger gap'
m3: move to INTAKE and add the mark 'logger gap'
m4: move to COLD CHECK and remove the mark 'logger gap'
m5: stay in LIABILITY and add the mark 'shared fault'

# ITEM 17
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (INTAKE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State INTAKE
1. If this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the months the shipper has been under contract is 12 or less.
2. If this event is a 'call' and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped' and this event is a 'report', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the file has the mark 'late notice' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'shared fault'.
5. If this event is a 'document', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
6. If the declared value of the load is more than 10,000 EUR and the file has the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to VALUATION and add the mark 'repeat claimant'.
7. If the cargo group is 'fish', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 5 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
9. If this event is a 'report' and the days since the previous event is more than 3, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
10. If the amount named in this event is more than 12,000 EUR and the months the shipper has been under contract is more than 12, move to VALUATION and add the mark 'repeat claimant'.
11. If this event is a 'report' and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the cover type is 'extended'.
12. If the cargo group is 'fish', move to VALUATION and add the mark 'repeat claimant'.
13. If this event is a 'call' and the file has the mark 'repeat claimant', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the days since the previous event is more than 21.
14. If the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, stay in INTAKE and add the mark 'late notice'.
15. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the transport lane is 'sea'.
16. In every other case, stay in INTAKE and add the mark 'late notice'.

THE FILE NOW
- state: INTAKE
- marks: late notice
- running total of all event amounts so far, this one included: 17,149 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 63,949 EUR
- number of pallets: 37
- months the shipper has been under contract: 36
- transport lane: rail
- cover type: named-peril
- cargo group: fish

THE EVENT
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 11
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Called back, no answer first time. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no."

MOVES
m1: move to VALUATION and add the mark 'repeat claimant'
m2: move to EVIDENCE and add the mark 'shared fault'
m3: stay in INTAKE and add the mark 'late notice'

# ITEM 18
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (RECOVERY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State RECOVERY
1. If this event is a 'document', move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the door seal was found broken or cut on arrival.
2. If this event is a 'report', move to INTAKE and add the mark 'repeat claimant'.
3. If this event is a 'inspection' and the transport lane is 'road', move to COLD CHECK. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less. That exception itself does not count if the months the shipper has been under contract is more than 24. And that last point is ignored if part of the damaged goods has already been sold on.
4. If this event is a 'document', move to INTAKE and add the mark 'repeat claimant'.
5. If the number of pallets is 20 or less and the file has the mark 'capped', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the file has been moved into ON HOLD at least 1 time before this event. And that last point is ignored if the months the shipper has been under contract is more than 36.
6. If this event is a 'inspection', move to LIABILITY and add the mark 'capped'.
7. If the file does not have the mark 'repeat claimant', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'call'. That exception itself does not count if the months the shipper has been under contract is more than 36. And that last point is ignored if the declared value of the load is more than 60,000 EUR.
8. If the declared value of the load is more than 25,000 EUR and the file has the mark 'capped' and the file has the mark 'late notice', move to INTAKE and add the mark 'repeat claimant'.
9. If the months the shipper has been under contract is more than 24, move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 24,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
10. If the months the shipper has been under contract is 6 or less, move to LIABILITY and add the mark 'capped'.
11. If the number of pallets is more than 12, move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the months the shipper has been under contract is 36 or less. And that last point is ignored if the amount named in this event is more than 8,000 EUR.
12. If the file has the mark 'logger gap' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to COLD CHECK.
13. If the amount named in this event is 8,000 EUR or less and the file does not have the mark 'capped', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the cargo group is 'flowers'.
14. If the file does not have the mark 'logger gap' and the months the shipper has been under contract is 36 or less, move to OFFER and add the mark 'repeat claimant'.
15. If the declared value of the load is more than 10,000 EUR, move to INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the driver was told about the cold problem before unloading.
16. In every other case, move to INTAKE and add the mark 'repeat claimant'.

THE FILE NOW
- state: RECOVERY
- marks: logger gap, repeat claimant
- running total of all event amounts so far, this one included: 48,480 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 10,631 EUR
- number of pallets: 19
- months the shipper has been under contract: 14
- transport lane: rail
- cover type: named-peril
- cargo group: dairy

THE EVENT
- kind of event: document
- amount named in this event: 10,126 EUR
- days since the previous event: 36
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Paperwork came in one bundle. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

MOVES
m1: move to LIABILITY and add the mark 'capped'
m2: move to COLD CHECK
m3: move to INTAKE and add the mark 'repeat claimant'
m4: move to OFFER and add the mark 'repeat claimant'

# ITEM 19
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (VALUATION). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State VALUATION
1. If the file has the mark 'logger gap' and the transport lane is 'road', move to RECOVERY. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if this event is a 'call'.
2. If the transport lane is 'air' and the file has the mark 'repeat claimant' and part of the damaged goods has already been sold on, move to RECOVERY.
3. If the amount named in this event is more than 4,000 EUR and the cover type is 'extended' and another company handled the goods on the way, move to RECOVERY. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if the file does not have the mark 'logger gap'.
4. If another company handled the goods on the way and the driver was told about the cold problem before unloading and this event is a 'document', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
5. If part of the damaged goods has already been sold on and the file has the mark 'shared fault', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the declared value of the load is 60,000 EUR or less. That exception itself does not count if this event is a 'call'. And that last point is ignored if the door seal was found broken or cut on arrival.
6. If the door seal was found broken or cut on arrival and the file has the mark 'logger gap', stay in VALUATION and add the mark 'logger gap'.
7. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the number of pallets is more than 30, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the days since the previous event is 14 or less. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if part of the damaged goods has already been sold on.
8. If the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to RECOVERY.
9. If the file has the mark 'logger gap', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if the days since the previous event is 14 or less. And that last point is ignored if the number of pallets is 12 or less.
10. If the amount named in this event is 12,000 EUR or less and the running total of all event amounts so far, this one included, is more than 24,000 EUR and the months the shipper has been under contract is more than 36, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
11. If the cargo group is 'flowers', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the declared value of the load is 25,000 EUR or less. And that last point is ignored if this event is a 'document'.
12. If the cover type is 'basic' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, stay in VALUATION and add the mark 'logger gap'.
13. If the months the shipper has been under contract is more than 6 and the file does not have the mark 'late notice', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the amount named in this event is more than 12,000 EUR. And that last point is ignored if the file has the mark 'logger gap'.
14. If the file does not have the mark 'late notice' and the driver was told about the cold problem before unloading and the file does not have the mark 'capped', stay in VALUATION and add the mark 'logger gap'.
15. If the file has the mark 'repeat claimant' and the declared value of the load is more than 10,000 EUR, move to RECOVERY. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the cover type is 'basic'. And that last point is ignored if the months the shipper has been under contract is 12 or less.
16. In every other case, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.

THE FILE NOW
- state: VALUATION
- marks: late notice, shared fault
- running total of all event amounts so far, this one included: 84,389 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 85,041 EUR
- number of pallets: 36
- months the shipper has been under contract: 51
- transport lane: sea
- cover type: basic
- cargo group: flowers

THE EVENT
- kind of event: report
- amount named in this event: 18,498 EUR
- days since the previous event: 26
- note: "Dock was busy, sorry for the short note. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

MOVES
m1: move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'
m2: move to RECOVERY
m3: stay in VALUATION and add the mark 'logger gap'

# ITEM 20
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (COLD CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State COLD CHECK
1. If this event is a 'document', move to ON HOLD. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the file has the mark 'shared fault'.
2. If the driver was told about the cold problem before unloading, move to RECOVERY.
3. If the cover type is 'extended', move to SENIOR REVIEW and add the mark 'capped' and remove the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if the cargo group is 'flowers'. And that last point is ignored if this event is a 'report'.
4. If the months the shipper has been under contract is 6 or less, move to ON HOLD.
5. If the declared value of the load is more than 60,000 EUR and this event is a 'inspection', move to SENIOR REVIEW and add the mark 'capped' and remove the mark 'late notice'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the file has the mark 'capped'.
6. If part of the damaged goods has already been sold on and the file has the mark 'late notice', move to ON HOLD.
7. If the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to SENIOR REVIEW and add the mark 'capped' and remove the mark 'late notice'. Exception: this rule does not apply if the declared value of the load is more than 40,000 EUR. That exception itself does not count if the months the shipper has been under contract is 12 or less. And that last point is ignored if the days since the previous event is 14 or less.
8. If part of the damaged goods has already been sold on, stay in COLD CHECK and add the mark 'shared fault'.
9. If the amount named in this event is 1,500 EUR or less, move to OFFER and add the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the days since the previous event is more than 7.
10. If the file has the mark 'logger gap' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to OFFER and add the mark 'capped'.
11. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to ON HOLD.
12. If the number of pallets is more than 12, move to OFFER and add the mark 'capped'.
13. If the file does not have the mark 'shared fault' and the days since the previous event is more than 3, stay in COLD CHECK and add the mark 'shared fault'.
14. If the declared value of the load is 60,000 EUR or less and the number of pallets is 30 or less, move to OFFER and add the mark 'capped'.
15. In every other case, stay in COLD CHECK and add the mark 'shared fault'.

THE FILE NOW
- state: COLD CHECK
- marks: capped, shared fault
- running total of all event amounts so far, this one included: 118,356 EUR
- times moved into ON HOLD before this event: 2
- declared value of the load: 71,701 EUR
- number of pallets: 11
- months the shipper has been under contract: 39
- transport lane: road
- cover type: named-peril
- cargo group: fish

THE EVENT
- kind of event: document
- amount named in this event: 12,530 EUR
- days since the previous event: 20
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Contact person is on leave until Monday. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser."

MOVES
m1: move to ON HOLD
m2: move to RECOVERY
m3: move to OFFER and add the mark 'capped'
m4: move to SENIOR REVIEW and add the mark 'capped' and remove the mark 'late notice'
m5: stay in COLD CHECK and add the mark 'shared fault'

# ITEM 21
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (INTAKE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State INTAKE
1. If this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the months the shipper has been under contract is 12 or less.
2. If this event is a 'call' and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped' and this event is a 'report', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the file has the mark 'late notice' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'shared fault'.
5. If this event is a 'document', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
6. If the declared value of the load is more than 10,000 EUR and the file has the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to VALUATION and add the mark 'repeat claimant'.
7. If the cargo group is 'fish', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 5 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
9. If this event is a 'report' and the days since the previous event is more than 3, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
10. If the amount named in this event is more than 12,000 EUR and the months the shipper has been under contract is more than 12, move to VALUATION and add the mark 'repeat claimant'.
11. If this event is a 'report' and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the cover type is 'extended'.
12. If the cargo group is 'fish', move to VALUATION and add the mark 'repeat claimant'.
13. If this event is a 'call' and the file has the mark 'repeat claimant', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the days since the previous event is more than 21.
14. If the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, stay in INTAKE and add the mark 'late notice'.
15. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the transport lane is 'sea'.
16. In every other case, stay in INTAKE and add the mark 'late notice'.

THE FILE NOW
- state: INTAKE
- marks: none
- running total of all event amounts so far, this one included: 7,896 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 50,703 EUR
- number of pallets: 34
- months the shipper has been under contract: 27
- transport lane: rail
- cover type: named-peril
- cargo group: dairy

THE EVENT
- kind of event: report
- amount named in this event: 7,896 EUR
- days since the previous event: 17
- note: "Paperwork came in one bundle. Told the fella it was reading way over, he said just get it off me anyway, so we did. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. sl brkn o/a, wrote it on the pod, driver shrugged."

MOVES
m1: move to VALUATION and add the mark 'repeat claimant'
m2: move to EVIDENCE and add the mark 'shared fault'
m3: stay in INTAKE and add the mark 'late notice'

# ITEM 22
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (SENIOR REVIEW). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State SENIOR REVIEW
1. If the days since the previous event is 3 or less, move to VALUATION. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the door seal was found broken or cut on arrival.
2. If the door seal was found broken or cut on arrival and the cover type is 'basic' and the transport lane is 'road', stay in SENIOR REVIEW.
3. If the file has the mark 'shared fault' and the cargo group is 'flowers', move to VALUATION. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if part of the damaged goods has already been sold on.
4. If the file has the mark 'capped', move to RECOVERY and add the mark 'logger gap' and remove the mark 'repeat claimant'.
5. If part of the damaged goods has already been sold on and the file has the mark 'logger gap', move to VALUATION. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the number of pallets is more than 30. And that last point is ignored if the file has the mark 'repeat claimant'.
6. If the number of pallets is 20 or less and the file has the mark 'shared fault' and the file has been moved into ON HOLD at least 2 times before this event, stay in SENIOR REVIEW.
7. If the driver was told about the cold problem before unloading, move to VALUATION. Exception: this rule does not apply if the transport lane is 'road'. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if this event is a 'call'.
8. If the cargo group is 'flowers' and another company handled the goods on the way, move to OFFER and add the mark 'shared fault'.
9. If the file has the mark 'shared fault' and the months the shipper has been under contract is more than 24, move to VALUATION. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'. That exception itself does not count if the days since the previous event is more than 7. And that last point is ignored if the transport lane is 'air'.
10. If the file has the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION.
11. If the file has been moved into ON HOLD at least 3 times before this event and the number of pallets is 20 or less and this event is a 'document', move to RECOVERY and add the mark 'logger gap' and remove the mark 'repeat claimant'.
12. If the declared value of the load is more than 25,000 EUR, move to OFFER and add the mark 'shared fault'.
13. If the file has the mark 'logger gap' and the days since the previous event is more than 21, move to VALUATION.
14. If the amount named in this event is more than 12,000 EUR and the file does not have the mark 'shared fault', stay in SENIOR REVIEW.
15. In every other case, move to VALUATION.

THE FILE NOW
- state: SENIOR REVIEW
- marks: capped, logger gap, shared fault
- running total of all event amounts so far, this one included: 91,021 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 7,823 EUR
- number of pallets: 38
- months the shipper has been under contract: 38
- transport lane: road
- cover type: basic
- cargo group: dairy

THE EVENT
- kind of event: document
- amount named in this event: 16,330 EUR
- days since the previous event: 13
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Photos are on the shared drive."

MOVES
m1: move to OFFER and add the mark 'shared fault'
m2: move to VALUATION
m3: move to RECOVERY and add the mark 'logger gap' and remove the mark 'repeat claimant'
m4: stay in SENIOR REVIEW

# ITEM 23
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (VALUATION). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State VALUATION
1. If the file has the mark 'logger gap' and the transport lane is 'road', move to RECOVERY. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if this event is a 'call'.
2. If the transport lane is 'air' and the file has the mark 'repeat claimant' and part of the damaged goods has already been sold on, move to RECOVERY.
3. If the amount named in this event is more than 4,000 EUR and the cover type is 'extended' and another company handled the goods on the way, move to RECOVERY. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if the file does not have the mark 'logger gap'.
4. If another company handled the goods on the way and the driver was told about the cold problem before unloading and this event is a 'document', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
5. If part of the damaged goods has already been sold on and the file has the mark 'shared fault', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the declared value of the load is 60,000 EUR or less. That exception itself does not count if this event is a 'call'. And that last point is ignored if the door seal was found broken or cut on arrival.
6. If the door seal was found broken or cut on arrival and the file has the mark 'logger gap', stay in VALUATION and add the mark 'logger gap'.
7. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the number of pallets is more than 30, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the days since the previous event is 14 or less. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if part of the damaged goods has already been sold on.
8. If the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to RECOVERY.
9. If the file has the mark 'logger gap', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if the days since the previous event is 14 or less. And that last point is ignored if the number of pallets is 12 or less.
10. If the amount named in this event is 12,000 EUR or less and the running total of all event amounts so far, this one included, is more than 24,000 EUR and the months the shipper has been under contract is more than 36, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
11. If the cargo group is 'flowers', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the declared value of the load is 25,000 EUR or less. And that last point is ignored if this event is a 'document'.
12. If the cover type is 'basic' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, stay in VALUATION and add the mark 'logger gap'.
13. If the months the shipper has been under contract is more than 6 and the file does not have the mark 'late notice', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the amount named in this event is more than 12,000 EUR. And that last point is ignored if the file has the mark 'logger gap'.
14. If the file does not have the mark 'late notice' and the driver was told about the cold problem before unloading and the file does not have the mark 'capped', stay in VALUATION and add the mark 'logger gap'.
15. If the file has the mark 'repeat claimant' and the declared value of the load is more than 10,000 EUR, move to RECOVERY. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the cover type is 'basic'. And that last point is ignored if the months the shipper has been under contract is 12 or less.
16. In every other case, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.

THE FILE NOW
- state: VALUATION
- marks: repeat claimant
- running total of all event amounts so far, this one included: 14,515 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 80,936 EUR
- number of pallets: 19
- months the shipper has been under contract: 22
- transport lane: rail
- cover type: named-peril
- cargo group: vaccines

THE EVENT
- kind of event: document
- amount named in this event: 1,306 EUR
- days since the previous event: 34
- note: "Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Paperwork came in one bundle. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

MOVES
m1: move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'
m2: move to RECOVERY
m3: stay in VALUATION and add the mark 'logger gap'

# ITEM 24
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (INTAKE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State INTAKE
1. If this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the months the shipper has been under contract is 12 or less.
2. If this event is a 'call' and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped' and this event is a 'report', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the file has the mark 'late notice' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'shared fault'.
5. If this event is a 'document', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
6. If the declared value of the load is more than 10,000 EUR and the file has the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to VALUATION and add the mark 'repeat claimant'.
7. If the cargo group is 'fish', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 5 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
9. If this event is a 'report' and the days since the previous event is more than 3, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
10. If the amount named in this event is more than 12,000 EUR and the months the shipper has been under contract is more than 12, move to VALUATION and add the mark 'repeat claimant'.
11. If this event is a 'report' and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the cover type is 'extended'.
12. If the cargo group is 'fish', move to VALUATION and add the mark 'repeat claimant'.
13. If this event is a 'call' and the file has the mark 'repeat claimant', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the days since the previous event is more than 21.
14. If the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, stay in INTAKE and add the mark 'late notice'.
15. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the transport lane is 'sea'.
16. In every other case, stay in INTAKE and add the mark 'late notice'.

THE FILE NOW
- state: INTAKE
- marks: late notice, repeat claimant, shared fault
- running total of all event amounts so far, this one included: 59,057 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 85,193 EUR
- number of pallets: 10
- months the shipper has been under contract: 38
- transport lane: road
- cover type: named-peril
- cargo group: flowers

THE EVENT
- kind of event: call
- amount named in this event: 6,525 EUR
- days since the previous event: 28
- note: "Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Paperwork came in one bundle."

MOVES
m1: move to VALUATION and add the mark 'repeat claimant'
m2: move to EVIDENCE and add the mark 'shared fault'
m3: stay in INTAKE and add the mark 'late notice'

# ITEM 25
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (LIABILITY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State LIABILITY
1. If the file does not have the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the number of pallets is more than 30.
2. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
3. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the cover type is 'extended'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the driver was told about the cold problem before unloading, stay in LIABILITY and add the mark 'shared fault'.
5. If the file does not have the mark 'late notice' and the file does not have the mark 'repeat claimant', stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
6. If the transport lane is 'air' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'logger gap'.
7. If the cover type is 'named-peril' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if another company handled the goods on the way.
8. If another company handled the goods on the way, move to COLD CHECK and remove the mark 'logger gap'.
9. If this event is a 'document', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
10. If this event is a 'inspection' and the number of pallets is 30 or less, move to VALUATION and add the mark 'logger gap'.
11. If the file has the mark 'capped' and the number of pallets is more than 5, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
12. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'.
13. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the file does not have the mark 'capped'.
14. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to COLD CHECK and remove the mark 'logger gap'.
15. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the days since the previous event is more than 3.
16. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

THE FILE NOW
- state: LIABILITY
- marks: late notice, shared fault
- running total of all event amounts so far, this one included: 48,442 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 85,041 EUR
- number of pallets: 36
- months the shipper has been under contract: 51
- transport lane: sea
- cover type: basic
- cargo group: flowers

THE EVENT
- kind of event: document
- amount named in this event: 11,388 EUR
- days since the previous event: 36
- note: "Dock was busy, sorry for the short note."

MOVES
m1: move to SENIOR REVIEW and add the mark 'late notice'
m2: move to VALUATION and add the mark 'logger gap'
m3: move to INTAKE and add the mark 'logger gap'
m4: move to COLD CHECK and remove the mark 'logger gap'
m5: stay in LIABILITY and add the mark 'shared fault'

# ITEM 26
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (EVIDENCE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State EVIDENCE
1. If the file does not have the mark 'capped' and the door seal was found broken or cut on arrival and this event is a 'call', move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'repeat claimant'. That exception itself does not count if the declared value of the load is more than 25,000 EUR. And that last point is ignored if the amount named in this event is more than 8,000 EUR.
2. If the file has the mark 'shared fault' and the file does not have the mark 'logger gap', move to LIABILITY and add the mark 'late notice'.
3. If the file does not have the mark 'repeat claimant' and this event is a 'document', move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'late notice'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 32,000 EUR. And that last point is ignored if the declared value of the load is more than 25,000 EUR.
4. If the number of pallets is 12 or less, move to ON HOLD and remove the mark 'late notice'.
5. If another company handled the goods on the way, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the file does not have the mark 'logger gap'. And that last point is ignored if this event is a 'call'.
6. If the driver was told about the cold problem before unloading, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'.
7. If part of the damaged goods has already been sold on, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if the file does not have the mark 'shared fault'.
8. If the declared value of the load is 25,000 EUR or less, move to ON HOLD and remove the mark 'late notice'.
9. If the file does not have the mark 'shared fault', move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the file has been moved into ON HOLD at least 1 time before this event. That exception itself does not count if the file does not have the mark 'late notice'. And that last point is ignored if the transport lane is 'sea'.
10. If the file does not have the mark 'repeat claimant' and the file has the mark 'logger gap', move to ON HOLD and remove the mark 'late notice'.
11. If part of the damaged goods has already been sold on, move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if this event is a 'report'.
12. If the file does not have the mark 'late notice' and the file has been moved into ON HOLD at least 1 time before this event, move to LIABILITY and add the mark 'late notice'.
13. If the months the shipper has been under contract is 12 or less and the file has the mark 'repeat claimant', move to LIABILITY and add the mark 'late notice'.
14. If the door seal was found broken or cut on arrival, move to ON HOLD and remove the mark 'late notice'.
15. If the number of pallets is more than 30 and another company handled the goods on the way, move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the months the shipper has been under contract is more than 36. And that last point is ignored if the days since the previous event is 21 or less.
16. In every other case, stay in EVIDENCE and add the mark 'logger gap'.

THE FILE NOW
- state: EVIDENCE
- marks: late notice, shared fault
- running total of all event amounts so far, this one included: 40,555 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 43,677 EUR
- number of pallets: 39
- months the shipper has been under contract: 6
- transport lane: sea
- cover type: basic
- cargo group: fish

THE EVENT
- kind of event: call
- amount named in this event: 13,819 EUR
- days since the previous event: 17
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Copy of the CMR attached. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. sl brkn o/a, wrote it on the pod, driver shrugged."

MOVES
m1: move to ON HOLD and remove the mark 'late notice'
m2: move to LIABILITY and add the mark 'late notice'
m3: move to COLD CHECK and add the mark 'logger gap' and remove the mark 'repeat claimant'
m4: stay in EVIDENCE and add the mark 'logger gap'

# ITEM 27
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (INTAKE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State INTAKE
1. If this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the months the shipper has been under contract is 12 or less.
2. If this event is a 'call' and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped' and this event is a 'report', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the file has the mark 'late notice' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'shared fault'.
5. If this event is a 'document', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
6. If the declared value of the load is more than 10,000 EUR and the file has the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to VALUATION and add the mark 'repeat claimant'.
7. If the cargo group is 'fish', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 5 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
9. If this event is a 'report' and the days since the previous event is more than 3, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
10. If the amount named in this event is more than 12,000 EUR and the months the shipper has been under contract is more than 12, move to VALUATION and add the mark 'repeat claimant'.
11. If this event is a 'report' and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the cover type is 'extended'.
12. If the cargo group is 'fish', move to VALUATION and add the mark 'repeat claimant'.
13. If this event is a 'call' and the file has the mark 'repeat claimant', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the days since the previous event is more than 21.
14. If the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, stay in INTAKE and add the mark 'late notice'.
15. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the transport lane is 'sea'.
16. In every other case, stay in INTAKE and add the mark 'late notice'.

THE FILE NOW
- state: INTAKE
- marks: late notice
- running total of all event amounts so far, this one included: 28,501 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 7,823 EUR
- number of pallets: 38
- months the shipper has been under contract: 38
- transport lane: road
- cover type: basic
- cargo group: dairy

THE EVENT
- kind of event: report
- amount named in this event: 18,797 EUR
- days since the previous event: 36
- note: "sl brkn o/a, wrote it on the pod, driver shrugged. File checked against the booking. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

MOVES
m1: move to VALUATION and add the mark 'repeat claimant'
m2: move to EVIDENCE and add the mark 'shared fault'
m3: stay in INTAKE and add the mark 'late notice'

# ITEM 28
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (INTAKE). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State INTAKE
1. If this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the months the shipper has been under contract is 12 or less.
2. If this event is a 'call' and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped' and this event is a 'report', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the file has the mark 'late notice' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'shared fault'.
5. If this event is a 'document', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
6. If the declared value of the load is more than 10,000 EUR and the file has the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to VALUATION and add the mark 'repeat claimant'.
7. If the cargo group is 'fish', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 5 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
9. If this event is a 'report' and the days since the previous event is more than 3, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
10. If the amount named in this event is more than 12,000 EUR and the months the shipper has been under contract is more than 12, move to VALUATION and add the mark 'repeat claimant'.
11. If this event is a 'report' and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the cover type is 'extended'.
12. If the cargo group is 'fish', move to VALUATION and add the mark 'repeat claimant'.
13. If this event is a 'call' and the file has the mark 'repeat claimant', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the days since the previous event is more than 21.
14. If the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, stay in INTAKE and add the mark 'late notice'.
15. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the transport lane is 'sea'.
16. In every other case, stay in INTAKE and add the mark 'late notice'.

THE FILE NOW
- state: INTAKE
- marks: repeat claimant
- running total of all event amounts so far, this one included: 51,948 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 55,775 EUR
- number of pallets: 24
- months the shipper has been under contract: 8
- transport lane: air
- cover type: basic
- cargo group: dairy

THE EVENT
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 17
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. Weather was fine all day. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. we only did the first bit, some other lot picked it up from the lay-by and carried on."

MOVES
m1: move to VALUATION and add the mark 'repeat claimant'
m2: move to EVIDENCE and add the mark 'shared fault'
m3: stay in INTAKE and add the mark 'late notice'

# ITEM 29
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (LIABILITY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State LIABILITY
1. If the file does not have the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the number of pallets is more than 30.
2. If the door seal was found broken or cut on arrival and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
3. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the cover type is 'extended'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the driver was told about the cold problem before unloading, stay in LIABILITY and add the mark 'shared fault'.
5. If the file does not have the mark 'late notice' and the file does not have the mark 'repeat claimant', stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
6. If the transport lane is 'air' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'logger gap'.
7. If the cover type is 'named-peril' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if another company handled the goods on the way.
8. If another company handled the goods on the way, move to COLD CHECK and remove the mark 'logger gap'.
9. If this event is a 'document', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
10. If this event is a 'inspection' and the number of pallets is 30 or less, move to VALUATION and add the mark 'logger gap'.
11. If the file has the mark 'capped' and the number of pallets is more than 5, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
12. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'.
13. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the file does not have the mark 'capped'.
14. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to COLD CHECK and remove the mark 'logger gap'.
15. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the days since the previous event is more than 3.
16. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

THE FILE NOW
- state: LIABILITY
- marks: capped, late notice, logger gap, shared fault
- running total of all event amounts so far, this one included: 61,275 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 61,292 EUR
- number of pallets: 18
- months the shipper has been under contract: 41
- transport lane: sea
- cover type: extended
- cargo group: dairy

THE EVENT
- kind of event: report
- amount named in this event: 7,999 EUR
- days since the previous event: 32
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Called back, no answer first time."

MOVES
m1: move to SENIOR REVIEW and add the mark 'late notice'
m2: move to VALUATION and add the mark 'logger gap'
m3: move to INTAKE and add the mark 'logger gap'
m4: move to COLD CHECK and remove the mark 'logger gap'
m5: stay in LIABILITY and add the mark 'shared fault'

# ITEM 30
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

RULES FOR THE STATE THE FILE IS IN NOW (RECOVERY). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State RECOVERY
1. If this event is a 'document', move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the door seal was found broken or cut on arrival.
2. If this event is a 'report', move to INTAKE and add the mark 'repeat claimant'.
3. If this event is a 'inspection' and the transport lane is 'road', move to COLD CHECK. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less. That exception itself does not count if the months the shipper has been under contract is more than 24. And that last point is ignored if part of the damaged goods has already been sold on.
4. If this event is a 'document', move to INTAKE and add the mark 'repeat claimant'.
5. If the number of pallets is 20 or less and the file has the mark 'capped', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the file has been moved into ON HOLD at least 1 time before this event. And that last point is ignored if the months the shipper has been under contract is more than 36.
6. If this event is a 'inspection', move to LIABILITY and add the mark 'capped'.
7. If the file does not have the mark 'repeat claimant', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'call'. That exception itself does not count if the months the shipper has been under contract is more than 36. And that last point is ignored if the declared value of the load is more than 60,000 EUR.
8. If the declared value of the load is more than 25,000 EUR and the file has the mark 'capped' and the file has the mark 'late notice', move to INTAKE and add the mark 'repeat claimant'.
9. If the months the shipper has been under contract is more than 24, move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 24,000 EUR. And that last point is ignored if the cover type is 'named-peril'.
10. If the months the shipper has been under contract is 6 or less, move to LIABILITY and add the mark 'capped'.
11. If the number of pallets is more than 12, move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the months the shipper has been under contract is 36 or less. And that last point is ignored if the amount named in this event is more than 8,000 EUR.
12. If the file has the mark 'logger gap' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to COLD CHECK.
13. If the amount named in this event is 8,000 EUR or less and the file does not have the mark 'capped', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the cargo group is 'flowers'.
14. If the file does not have the mark 'logger gap' and the months the shipper has been under contract is 36 or less, move to OFFER and add the mark 'repeat claimant'.
15. If the declared value of the load is more than 10,000 EUR, move to INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the driver was told about the cold problem before unloading.
16. In every other case, move to INTAKE and add the mark 'repeat claimant'.

THE FILE NOW
- state: RECOVERY
- marks: capped, logger gap
- running total of all event amounts so far, this one included: 62,410 EUR
- times moved into ON HOLD before this event: 0
- declared value of the load: 58,710 EUR
- number of pallets: 7
- months the shipper has been under contract: 23
- transport lane: sea
- cover type: extended
- cargo group: flowers

THE EVENT
- kind of event: call
- amount named in this event: 4,159 EUR
- days since the previous event: 4
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Copy of the CMR attached. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

MOVES
m1: move to LIABILITY and add the mark 'capped'
m2: move to COLD CHECK
m3: move to INTAKE and add the mark 'repeat claimant'
m4: move to OFFER and add the mark 'repeat claimant'

# ITEM 31
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (COST SPLIT). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State COST SPLIT
1. If the extra run hours reported in this event is 40 or less and the file does not have the mark 'deposit kept', stay in COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if this event is a 'workshop note'.
2. If this event is a 'meter reading' and the number of generators on the job is 2 or less, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
3. If the distance to the site in km is 80 or less and the running total of all event amounts so far, this one included, is more than 4,000 EUR, stay in COST SPLIT. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the file has the mark 'deposit kept'.
4. If the file has been moved into PARKED at least 1 time before this event and the generator was moved to another site than agreed, stay in COST SPLIT.
5. If the extra run hours reported in this event is more than 80 and someone on site swapped a part of the machine, stay in COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if the generator was moved to another site than agreed.
6. If the file has the mark 'deposit kept' and the distance to the site in km is more than 150, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
7. If the number of generators on the job is more than 7 and a power cut during the hire caused the customer a loss, move to PARKED. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less. That exception itself does not count if the extra run hours reported in this event is more than 80. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
8. If the agreed value of the hire job is 1,500 EUR or less and the cost named in this event is more than 900 EUR, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
9. If the extra run hours reported in this event is more than 80 and the distance to the site in km is more than 80, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'none'.
10. If someone on site swapped a part of the machine, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
11. If the file does not have the mark 'key customer' and the file does not have the mark 'shared cost', stay in COST SPLIT. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if the customer agrees to pay for the damage.
12. If the agreed value of the hire job is 16,000 EUR or less and the customer agrees to pay for the damage, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
13. If the extra run hours reported in this event is more than 80, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if the customer agrees to pay for the damage.
14. If the customer group is 'festival' and the file does not have the mark 'meter doubt' and the service plan is 'full', stay in COST SPLIT.
15. If the extra run hours reported in this event is 120 or less, move to PARKED. Exception: this rule does not apply if the service plan is 'standard'. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the file does not have the mark 'disputed'.
16. In every other case, stay in COST SPLIT.

THE FILE NOW
- state: COST SPLIT
- marks: disputed, key customer, shared cost
- running total of all event amounts so far, this one included: 22,869 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 1,499 EUR
- number of generators on the job: 9
- distance to the site in km: 369
- customer group: builder
- service plan: none
- fuel type: HVO

THE EVENT
- kind of event: return slip
- cost named in this event: 2,469 EUR
- extra run hours reported in this event: 190
- note: "Keys are on the board. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. hired for the car park job, ended up at some festival field, I loaded it there myself. "our fault, just bill us" - thats word for word off the phone about the smashed door. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin."

MOVES
m1: move to PARKED
m2: move to WRITE-OFF REVIEW and add the mark 'deposit kept'
m3: stay in COST SPLIT

# ITEM 32
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (DAMAGE CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

THE FILE NOW
- state: DAMAGE CHECK
- marks: deposit kept, key customer, shared cost
- running total of all event amounts so far, this one included: 40,506 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 23,328 EUR
- number of generators on the job: 6
- distance to the site in km: 329
- customer group: hospital
- service plan: standard
- fuel type: HVO

THE EVENT
- kind of event: return slip
- cost named in this event: 5,728 EUR
- extra run hours reported in this event: 151
- note: "pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Keys are on the board. breaker is a brand we never stock, their spark grinned n said u can keep that one."

MOVES
m1: move to READY TO BILL and add the mark 'shared cost'
m2: move to COST SPLIT
m3: move to FUEL CHECK
m4: move to METER REVIEW and remove the mark 'shared cost'
m5: stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'

# ITEM 33
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (DAMAGE CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

THE FILE NOW
- state: DAMAGE CHECK
- marks: meter doubt
- running total of all event amounts so far, this one included: 23,987 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 22,862 EUR
- number of generators on the job: 16
- distance to the site in km: 224
- customer group: film crew
- service plan: full
- fuel type: gas

THE EVENT
- kind of event: phone call
- cost named in this event: 4,709 EUR
- extra run hours reported in this event: 122
- note: "Yard was busy, sorry for the short note. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Customer asked if his electrician could change the breaker, in the end he didn't bother. showed him the pics of the canopy, he signed the charge sheet no arguments."

MOVES
m1: move to READY TO BILL and add the mark 'shared cost'
m2: move to COST SPLIT
m3: move to FUEL CHECK
m4: move to METER REVIEW and remove the mark 'shared cost'
m5: stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'

# ITEM 34
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (FUEL CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State FUEL CHECK
1. If the file has been moved into PARKED at least 2 times before this event and the file has the mark 'key customer', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the extra run hours reported in this event is 40 or less.
2. If the file has been moved into PARKED at least 1 time before this event and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the cost named in this event is more than 3,500 EUR, move to PARKED and add the mark 'key customer'.
3. If the file has the mark 'shared cost', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if this event is a 'workshop note'. And that last point is ignored if the distance to the site in km is more than 250.
4. If the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'key customer' and remove the mark 'deposit kept'.
5. If this event is a 'phone call', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if someone on site swapped a part of the machine.
6. If someone on site swapped a part of the machine, stay in FUEL CHECK.
7. If the file does not have the mark 'meter doubt', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR. That exception itself does not count if the agreed value of the hire job is 16,000 EUR or less. And that last point is ignored if the extra run hours reported in this event is more than 80.
8. If this event is a 'meter reading' and the file does not have the mark 'deposit kept', move to PARKED and add the mark 'key customer'.
9. If the service plan is 'none', move to METER REVIEW and add the mark 'key customer' and remove the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the number of generators on the job is more than 11. And that last point is ignored if a power cut during the hire caused the customer a loss.
10. If the agreed value of the hire job is more than 9,000 EUR, stay in FUEL CHECK.
11. If the fuel type is 'diesel' and the file does not have the mark 'shared cost' and the file has the mark 'disputed', stay in FUEL CHECK.
12. If the service plan is 'standard', stay in FUEL CHECK. Exception: this rule does not apply if the agreed value of the hire job is more than 1,500 EUR. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the number of generators on the job is 7 or less.
13. If the fuel type is 'HVO', stay in FUEL CHECK.
14. In every other case, stay in FUEL CHECK.

THE FILE NOW
- state: FUEL CHECK
- marks: disputed, key customer, shared cost
- running total of all event amounts so far, this one included: 25,029 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 4,131 EUR
- number of generators on the job: 11
- distance to the site in km: 22
- customer group: builder
- service plan: none
- fuel type: gas

THE EVENT
- kind of event: meter reading
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 168
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Job card attached. lads stuck it on their own low loader n took it up to the quarry, never told us."

MOVES
m1: move to METER REVIEW and add the mark 'key customer' and remove the mark 'deposit kept'
m2: move to PARKED and add the mark 'key customer'
m3: stay in FUEL CHECK

# ITEM 35
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (DAMAGE CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

THE FILE NOW
- state: DAMAGE CHECK
- marks: deposit kept, disputed
- running total of all event amounts so far, this one included: 17,376 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 9,678 EUR
- number of generators on the job: 4
- distance to the site in km: 215
- customer group: builder
- service plan: none
- fuel type: HVO

THE EVENT
- kind of event: meter reading
- cost named in this event: 2,570 EUR
- extra run hours reported in this event: 123
- note: "del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Keys are on the board. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

MOVES
m1: move to READY TO BILL and add the mark 'shared cost'
m2: move to COST SPLIT
m3: move to FUEL CHECK
m4: move to METER REVIEW and remove the mark 'shared cost'
m5: stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'

# ITEM 36
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (READY TO BILL). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State READY TO BILL
1. If someone on site swapped a part of the machine, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the extra run hours reported in this event is more than 10. And that last point is ignored if the customer group is 'hospital'.
2. If the generator was moved to another site than agreed and the number of generators on the job is 11 or less, move to COST SPLIT.
3. If a power cut during the hire caused the customer a loss and the file has the mark 'deposit kept', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is 4 or less and the customer agrees to pay for the damage and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to MANAGER REVIEW and add the mark 'key customer'.
5. If the service plan is 'none' and the fuel type is 'diesel', move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the file has the mark 'disputed'.
6. If the fuel type is 'HVO' and the cost named in this event is 2,000 EUR or less, move to COST SPLIT.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the generator was moved to another site than agreed, move to COST SPLIT. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the agreed value of the hire job is more than 16,000 EUR.
8. If the extra run hours reported in this event is 10 or less, move to WRITE-OFF REVIEW.
9. If the file has the mark 'disputed' and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR. That exception itself does not count if the fuel type is 'gas'. And that last point is ignored if the number of generators on the job is 4 or less.
10. If the generator was moved to another site than agreed, move to MANAGER REVIEW and add the mark 'key customer'.
11. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the file does not have the mark 'meter doubt' and the customer agrees to pay for the damage, move to COST SPLIT. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if the file does not have the mark 'key customer'.
12. If the distance to the site in km is 80 or less and the extra run hours reported in this event is more than 40, move to WRITE-OFF REVIEW.
13. If this event is a 'phone call', move to COST SPLIT. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the service plan is 'none'. And that last point is ignored if the file has the mark 'shared cost'.
14. If this event is a 'return slip', move to COST SPLIT.
15. If the file does not have the mark 'key customer' and a power cut during the hire caused the customer a loss and the agreed value of the hire job is more than 16,000 EUR, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the cost named in this event is more than 3,500 EUR.
16. In every other case, move to MANAGER REVIEW and add the mark 'key customer'.

THE FILE NOW
- state: READY TO BILL
- marks: shared cost
- running total of all event amounts so far, this one included: 14,404 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 9,376 EUR
- number of generators on the job: 13
- distance to the site in km: 149
- customer group: builder
- service plan: full
- fuel type: diesel

THE EVENT
- kind of event: workshop note
- cost named in this event: 3,959 EUR
- extra run hours reported in this event: 89
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Customer asked if his electrician could change the breaker, in the end he didn't bother. Keys are on the board."

MOVES
m1: move to COST SPLIT
m2: move to WRITE-OFF REVIEW
m3: move to MANAGER REVIEW and add the mark 'key customer'

# ITEM 37
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (METER REVIEW). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State METER REVIEW
1. If the distance to the site in km is more than 30 and this event is a 'workshop note', move to READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the extra run hours reported in this event is more than 40.
2. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the service plan is 'standard', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
3. If the file has the mark 'deposit kept', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the extra run hours reported in this event is 120 or less. And that last point is ignored if the customer agrees to pay for the damage.
4. If the file has been moved into PARKED at least 1 time before this event and the number of generators on the job is more than 4, move to FUEL CHECK and add the mark 'shared cost'.
5. If the file does not have the mark 'disputed' and the generator was moved to another site than agreed, stay in METER REVIEW and remove the mark 'deposit kept'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'meter reading'.
6. If this event is a 'return slip', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
7. If this event is a 'phone call', move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the generator was moved to another site than agreed. And that last point is ignored if someone on site swapped a part of the machine.
8. If the distance to the site in km is more than 250, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
9. If the customer agrees to pay for the damage and the file has the mark 'key customer', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if the file does not have the mark 'shared cost'.
10. If the customer agrees to pay for the damage and the agreed value of the hire job is more than 5,000 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
11. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the extra run hours reported in this event is more than 120, move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 4 or less. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the distance to the site in km is 80 or less.
12. If the cost named in this event is more than 250 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
13. If the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in METER REVIEW and remove the mark 'deposit kept'.
14. In every other case, move to WRITE-OFF REVIEW and add the mark 'shared cost'.

THE FILE NOW
- state: METER REVIEW
- marks: disputed, key customer
- running total of all event amounts so far, this one included: 10,547 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 1,499 EUR
- number of generators on the job: 9
- distance to the site in km: 369
- customer group: builder
- service plan: none
- fuel type: HVO

THE EVENT
- kind of event: phone call
- cost named in this event: 3,418 EUR
- extra run hours reported in this event: 31
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Yard was busy, sorry for the short note. "our fault, just bill us" - thats word for word off the phone about the smashed door."

MOVES
m1: move to WRITE-OFF REVIEW and add the mark 'shared cost'
m2: move to FUEL CHECK and add the mark 'shared cost'
m3: move to MANAGER REVIEW and add the mark 'disputed'
m4: move to READY TO BILL and add the mark 'disputed'
m5: stay in METER REVIEW and remove the mark 'deposit kept'

# ITEM 38
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (DAMAGE CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

THE FILE NOW
- state: DAMAGE CHECK
- marks: meter doubt
- running total of all event amounts so far, this one included: 7,079 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 22,862 EUR
- number of generators on the job: 16
- distance to the site in km: 224
- customer group: film crew
- service plan: full
- fuel type: gas

THE EVENT
- kind of event: phone call
- cost named in this event: 499 EUR
- extra run hours reported in this event: 157
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. looks like a different belt but its the one we fitted at last service, checked the log. Job card attached."

MOVES
m1: move to READY TO BILL and add the mark 'shared cost'
m2: move to COST SPLIT
m3: move to FUEL CHECK
m4: move to METER REVIEW and remove the mark 'shared cost'
m5: stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'

# ITEM 39
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (DAMAGE CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

THE FILE NOW
- state: DAMAGE CHECK
- marks: shared cost
- running total of all event amounts so far, this one included: 10,445 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 9,376 EUR
- number of generators on the job: 13
- distance to the site in km: 149
- customer group: builder
- service plan: full
- fuel type: diesel

THE EVENT
- kind of event: phone call
- cost named in this event: 1,344 EUR
- extra run hours reported in this event: 129
- note: "Paint scratched on one corner, normal wear. "our fault, just bill us" - thats word for word off the phone about the smashed door. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

MOVES
m1: move to READY TO BILL and add the mark 'shared cost'
m2: move to COST SPLIT
m3: move to FUEL CHECK
m4: move to METER REVIEW and remove the mark 'shared cost'
m5: stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'

# ITEM 40
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (RETURNED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State RETURNED
1. If the agreed value of the hire job is more than 9,000 EUR and a power cut during the hire caused the customer a loss, move to METER REVIEW. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if someone on site swapped a part of the machine.
2. If the file has the mark 'deposit kept' and the number of generators on the job is 4 or less, move to DAMAGE CHECK.
3. If the distance to the site in km is more than 30 and the customer agrees to pay for the damage, stay in RETURNED. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the extra run hours reported in this event is more than 120.
4. If the file has the mark 'key customer', stay in RETURNED.
5. If the distance to the site in km is more than 250, move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the customer group is 'film crew'.
6. If the file does not have the mark 'shared cost' and this event is a 'phone call', move to DAMAGE CHECK.
7. If the extra run hours reported in this event is more than 40 and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file does not have the mark 'key customer', move to METER REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the file does not have the mark 'shared cost'.
8. If the file does not have the mark 'shared cost' and the running total of all event amounts so far, this one included, is more than 6,000 EUR and someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
9. If the generator was moved to another site than agreed and the customer group is 'builder', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 3,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if a power cut during the hire caused the customer a loss.
10. If the file does not have the mark 'meter doubt' and the distance to the site in km is more than 80, move to FUEL CHECK and add the mark 'disputed'.
11. If a power cut during the hire caused the customer a loss and the customer group is 'hospital' and the generator was moved to another site than agreed, stay in RETURNED.
12. If someone on site swapped a part of the machine and the cost named in this event is more than 2,000 EUR, move to DAMAGE CHECK.
13. If the cost named in this event is more than 900 EUR, move to METER REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
15. If the generator was moved to another site than agreed and the customer group is 'festival', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'return slip'.
16. In every other case, move to FUEL CHECK and add the mark 'disputed'.

THE FILE NOW
- state: RETURNED
- marks: none
- running total of all event amounts so far, this one included: 2,349 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 14,704 EUR
- number of generators on the job: 8
- distance to the site in km: 267
- customer group: film crew
- service plan: none
- fuel type: gas

THE EVENT
- kind of event: meter reading
- cost named in this event: 2,349 EUR
- extra run hours reported in this event: 59
- note: "Paint scratched on one corner, normal wear. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

MOVES
m1: move to FUEL CHECK and add the mark 'disputed'
m2: move to DAMAGE CHECK
m3: move to METER REVIEW
m4: stay in RETURNED

# ITEM 41
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (READY TO BILL). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State READY TO BILL
1. If someone on site swapped a part of the machine, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the extra run hours reported in this event is more than 10. And that last point is ignored if the customer group is 'hospital'.
2. If the generator was moved to another site than agreed and the number of generators on the job is 11 or less, move to COST SPLIT.
3. If a power cut during the hire caused the customer a loss and the file has the mark 'deposit kept', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is 4 or less and the customer agrees to pay for the damage and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to MANAGER REVIEW and add the mark 'key customer'.
5. If the service plan is 'none' and the fuel type is 'diesel', move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the file has the mark 'disputed'.
6. If the fuel type is 'HVO' and the cost named in this event is 2,000 EUR or less, move to COST SPLIT.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the generator was moved to another site than agreed, move to COST SPLIT. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the agreed value of the hire job is more than 16,000 EUR.
8. If the extra run hours reported in this event is 10 or less, move to WRITE-OFF REVIEW.
9. If the file has the mark 'disputed' and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR. That exception itself does not count if the fuel type is 'gas'. And that last point is ignored if the number of generators on the job is 4 or less.
10. If the generator was moved to another site than agreed, move to MANAGER REVIEW and add the mark 'key customer'.
11. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the file does not have the mark 'meter doubt' and the customer agrees to pay for the damage, move to COST SPLIT. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if the file does not have the mark 'key customer'.
12. If the distance to the site in km is 80 or less and the extra run hours reported in this event is more than 40, move to WRITE-OFF REVIEW.
13. If this event is a 'phone call', move to COST SPLIT. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the service plan is 'none'. And that last point is ignored if the file has the mark 'shared cost'.
14. If this event is a 'return slip', move to COST SPLIT.
15. If the file does not have the mark 'key customer' and a power cut during the hire caused the customer a loss and the agreed value of the hire job is more than 16,000 EUR, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the cost named in this event is more than 3,500 EUR.
16. In every other case, move to MANAGER REVIEW and add the mark 'key customer'.

THE FILE NOW
- state: READY TO BILL
- marks: deposit kept, disputed, shared cost
- running total of all event amounts so far, this one included: 22,806 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 15,364 EUR
- number of generators on the job: 11
- distance to the site in km: 298
- customer group: builder
- service plan: full
- fuel type: diesel

THE EVENT
- kind of event: meter reading
- cost named in this event: 5,563 EUR
- extra run hours reported in this event: 120
- note: "he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Yard was busy, sorry for the short note."

MOVES
m1: move to COST SPLIT
m2: move to WRITE-OFF REVIEW
m3: move to MANAGER REVIEW and add the mark 'key customer'

# ITEM 42
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (PARKED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State PARKED
1. If the file has the mark 'key customer', stay in PARKED. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR. That exception itself does not count if the extra run hours reported in this event is more than 120. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
2. If the customer agrees to pay for the damage and the generator was moved to another site than agreed, move to MANAGER REVIEW.
3. If the number of generators on the job is more than 4 and the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in PARKED. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is more than 11 and the file does not have the mark 'deposit kept', stay in PARKED.
5. If the cost named in this event is more than 900 EUR, move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'meter reading'.
6. If the number of generators on the job is 11 or less and the file has been moved into PARKED at least 3 times before this event, move to RETURNED and add the mark 'key customer'.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and this event is a 'meter reading', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the distance to the site in km is 80 or less. And that last point is ignored if the file does not have the mark 'disputed'.
8. If the distance to the site in km is 150 or less and someone on site swapped a part of the machine, stay in PARKED.
9. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has been moved into PARKED at least 1 time before this event, move to MANAGER REVIEW. Exception: this rule does not apply if the distance to the site in km is more than 80. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the file has the mark 'disputed'.
10. If the file has been moved into PARKED at least 2 times before this event, stay in PARKED.
11. If the file does not have the mark 'deposit kept', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the service plan is 'none'.
12. If the file has the mark 'shared cost' and the distance to the site in km is 250 or less, stay in PARKED.
13. If the file has the mark 'disputed', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the fuel type is 'diesel'.
14. If the distance to the site in km is 250 or less and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to MANAGER REVIEW.
15. In every other case, move to MANAGER REVIEW.

THE FILE NOW
- state: PARKED
- marks: disputed, key customer
- running total of all event amounts so far, this one included: 34,554 EUR
- times moved into PARKED before this event: 10
- agreed value of the hire job: 4,884 EUR
- number of generators on the job: 5
- distance to the site in km: 151
- customer group: festival
- service plan: none
- fuel type: diesel

THE EVENT
- kind of event: workshop note
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 146
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Called back, no answer first time."

MOVES
m1: move to MANAGER REVIEW
m2: move to RETURNED and add the mark 'key customer'
m3: stay in PARKED

# ITEM 43
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (FUEL CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State FUEL CHECK
1. If the file has been moved into PARKED at least 2 times before this event and the file has the mark 'key customer', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the extra run hours reported in this event is 40 or less.
2. If the file has been moved into PARKED at least 1 time before this event and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the cost named in this event is more than 3,500 EUR, move to PARKED and add the mark 'key customer'.
3. If the file has the mark 'shared cost', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if this event is a 'workshop note'. And that last point is ignored if the distance to the site in km is more than 250.
4. If the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'key customer' and remove the mark 'deposit kept'.
5. If this event is a 'phone call', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if someone on site swapped a part of the machine.
6. If someone on site swapped a part of the machine, stay in FUEL CHECK.
7. If the file does not have the mark 'meter doubt', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR. That exception itself does not count if the agreed value of the hire job is 16,000 EUR or less. And that last point is ignored if the extra run hours reported in this event is more than 80.
8. If this event is a 'meter reading' and the file does not have the mark 'deposit kept', move to PARKED and add the mark 'key customer'.
9. If the service plan is 'none', move to METER REVIEW and add the mark 'key customer' and remove the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the number of generators on the job is more than 11. And that last point is ignored if a power cut during the hire caused the customer a loss.
10. If the agreed value of the hire job is more than 9,000 EUR, stay in FUEL CHECK.
11. If the fuel type is 'diesel' and the file does not have the mark 'shared cost' and the file has the mark 'disputed', stay in FUEL CHECK.
12. If the service plan is 'standard', stay in FUEL CHECK. Exception: this rule does not apply if the agreed value of the hire job is more than 1,500 EUR. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the number of generators on the job is 7 or less.
13. If the fuel type is 'HVO', stay in FUEL CHECK.
14. In every other case, stay in FUEL CHECK.

THE FILE NOW
- state: FUEL CHECK
- marks: shared cost
- running total of all event amounts so far, this one included: 2,249 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 21,248 EUR
- number of generators on the job: 6
- distance to the site in km: 16
- customer group: hospital
- service plan: none
- fuel type: diesel

THE EVENT
- kind of event: return slip
- cost named in this event: 472 EUR
- extra run hours reported in this event: 10
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Called back, no answer first time. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

MOVES
m1: move to METER REVIEW and add the mark 'key customer' and remove the mark 'deposit kept'
m2: move to PARKED and add the mark 'key customer'
m3: stay in FUEL CHECK

# ITEM 44
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (DAMAGE CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

THE FILE NOW
- state: DAMAGE CHECK
- marks: deposit kept, disputed
- running total of all event amounts so far, this one included: 34,037 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 9,678 EUR
- number of generators on the job: 4
- distance to the site in km: 215
- customer group: builder
- service plan: none
- fuel type: HVO

THE EVENT
- kind of event: return slip
- cost named in this event: 4,127 EUR
- extra run hours reported in this event: 178
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Lost a day's trade in the power cut, she said, but that was before they hired our set. lads stuck it on their own low loader n took it up to the quarry, never told us. spoke 2 accts at their end, repair inv is approved n going in next pay run. Called back, no answer first time."

MOVES
m1: move to READY TO BILL and add the mark 'shared cost'
m2: move to COST SPLIT
m3: move to FUEL CHECK
m4: move to METER REVIEW and remove the mark 'shared cost'
m5: stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'

# ITEM 45
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (WRITE-OFF REVIEW). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State WRITE-OFF REVIEW
1. If the file has the mark 'deposit kept' and someone on site swapped a part of the machine, stay in WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'key customer'. That exception itself does not count if the cost named in this event is 2,000 EUR or less. And that last point is ignored if this event is a 'return slip'.
2. If the service plan is 'standard' and the file has the mark 'meter doubt' and the file has the mark 'shared cost', move to DAMAGE CHECK.
3. If someone on site swapped a part of the machine and the distance to the site in km is more than 30, move to COST SPLIT and remove the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'shared cost'. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the service plan is 'none'.
4. If the customer agrees to pay for the damage and the file has the mark 'disputed' and the cost named in this event is 250 EUR or less, move to READY TO BILL.
5. If the file has the mark 'key customer', move to READY TO BILL. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the file has the mark 'shared cost'. And that last point is ignored if the extra run hours reported in this event is more than 120.
6. If the agreed value of the hire job is 9,000 EUR or less, move to COST SPLIT and remove the mark 'disputed'.
7. If the file does not have the mark 'meter doubt' and the extra run hours reported in this event is more than 10, move to DAMAGE CHECK. Exception: this rule does not apply if the cost named in this event is 900 EUR or less. That exception itself does not count if the number of generators on the job is more than 11. And that last point is ignored if the distance to the site in km is 250 or less.
8. If the number of generators on the job is more than 4 and the distance to the site in km is 250 or less, move to READY TO BILL.
9. If someone on site swapped a part of the machine, stay in WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if the customer group is 'hospital'.
10. If the customer agrees to pay for the damage, move to READY TO BILL.
11. If the distance to the site in km is 150 or less and the file does not have the mark 'key customer', move to COST SPLIT and remove the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the extra run hours reported in this event is more than 40. And that last point is ignored if the file does not have the mark 'meter doubt'.
12. If the number of generators on the job is 7 or less and the extra run hours reported in this event is more than 80, move to DAMAGE CHECK.
13. If the file does not have the mark 'shared cost' and a power cut during the hire caused the customer a loss, move to DAMAGE CHECK. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR. That exception itself does not count if this event is a 'return slip'. And that last point is ignored if the file does not have the mark 'deposit kept'.
14. If the file does not have the mark 'meter doubt' and this event is a 'return slip' and a power cut during the hire caused the customer a loss, stay in WRITE-OFF REVIEW and add the mark 'deposit kept'.
15. If the agreed value of the hire job is more than 1,500 EUR and the file does not have the mark 'deposit kept', stay in WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the extra run hours reported in this event is 80 or less. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if the number of generators on the job is 4 or less.
16. In every other case, move to READY TO BILL.

THE FILE NOW
- state: WRITE-OFF REVIEW
- marks: deposit kept, shared cost
- running total of all event amounts so far, this one included: 17,046 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 3,370 EUR
- number of generators on the job: 2
- distance to the site in km: 17
- customer group: builder
- service plan: none
- fuel type: gas

THE EVENT
- kind of event: workshop note
- cost named in this event: 742 EUR
- extra run hours reported in this event: 151
- note: "Keys are on the board. "our fault, just bill us" - thats word for word off the phone about the smashed door. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

MOVES
m1: move to COST SPLIT and remove the mark 'disputed'
m2: move to READY TO BILL
m3: move to DAMAGE CHECK
m4: stay in WRITE-OFF REVIEW and add the mark 'deposit kept'

# ITEM 46
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (PARKED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State PARKED
1. If the file has the mark 'key customer', stay in PARKED. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR. That exception itself does not count if the extra run hours reported in this event is more than 120. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
2. If the customer agrees to pay for the damage and the generator was moved to another site than agreed, move to MANAGER REVIEW.
3. If the number of generators on the job is more than 4 and the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in PARKED. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is more than 11 and the file does not have the mark 'deposit kept', stay in PARKED.
5. If the cost named in this event is more than 900 EUR, move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'meter reading'.
6. If the number of generators on the job is 11 or less and the file has been moved into PARKED at least 3 times before this event, move to RETURNED and add the mark 'key customer'.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and this event is a 'meter reading', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the distance to the site in km is 80 or less. And that last point is ignored if the file does not have the mark 'disputed'.
8. If the distance to the site in km is 150 or less and someone on site swapped a part of the machine, stay in PARKED.
9. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has been moved into PARKED at least 1 time before this event, move to MANAGER REVIEW. Exception: this rule does not apply if the distance to the site in km is more than 80. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the file has the mark 'disputed'.
10. If the file has been moved into PARKED at least 2 times before this event, stay in PARKED.
11. If the file does not have the mark 'deposit kept', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the service plan is 'none'.
12. If the file has the mark 'shared cost' and the distance to the site in km is 250 or less, stay in PARKED.
13. If the file has the mark 'disputed', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the fuel type is 'diesel'.
14. If the distance to the site in km is 250 or less and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to MANAGER REVIEW.
15. In every other case, move to MANAGER REVIEW.

THE FILE NOW
- state: PARKED
- marks: disputed, key customer
- running total of all event amounts so far, this one included: 24,481 EUR
- times moved into PARKED before this event: 7
- agreed value of the hire job: 4,884 EUR
- number of generators on the job: 5
- distance to the site in km: 151
- customer group: festival
- service plan: none
- fuel type: diesel

THE EVENT
- kind of event: return slip
- cost named in this event: 3,845 EUR
- extra run hours reported in this event: 67
- note: "del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Paint scratched on one corner, normal wear. Lost a day's trade in the power cut, she said, but that was before they hired our set. They swapped the whole generator for a bigger one from us, no parts changed on either."

MOVES
m1: move to MANAGER REVIEW
m2: move to RETURNED and add the mark 'key customer'
m3: stay in PARKED

# ITEM 47
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (PARKED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State PARKED
1. If the file has the mark 'key customer', stay in PARKED. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR. That exception itself does not count if the extra run hours reported in this event is more than 120. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
2. If the customer agrees to pay for the damage and the generator was moved to another site than agreed, move to MANAGER REVIEW.
3. If the number of generators on the job is more than 4 and the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in PARKED. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is more than 11 and the file does not have the mark 'deposit kept', stay in PARKED.
5. If the cost named in this event is more than 900 EUR, move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'meter reading'.
6. If the number of generators on the job is 11 or less and the file has been moved into PARKED at least 3 times before this event, move to RETURNED and add the mark 'key customer'.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and this event is a 'meter reading', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the distance to the site in km is 80 or less. And that last point is ignored if the file does not have the mark 'disputed'.
8. If the distance to the site in km is 150 or less and someone on site swapped a part of the machine, stay in PARKED.
9. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has been moved into PARKED at least 1 time before this event, move to MANAGER REVIEW. Exception: this rule does not apply if the distance to the site in km is more than 80. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the file has the mark 'disputed'.
10. If the file has been moved into PARKED at least 2 times before this event, stay in PARKED.
11. If the file does not have the mark 'deposit kept', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the service plan is 'none'.
12. If the file has the mark 'shared cost' and the distance to the site in km is 250 or less, stay in PARKED.
13. If the file has the mark 'disputed', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the fuel type is 'diesel'.
14. If the distance to the site in km is 250 or less and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to MANAGER REVIEW.
15. In every other case, move to MANAGER REVIEW.

THE FILE NOW
- state: PARKED
- marks: disputed, key customer
- running total of all event amounts so far, this one included: 28,778 EUR
- times moved into PARKED before this event: 8
- agreed value of the hire job: 4,884 EUR
- number of generators on the job: 5
- distance to the site in km: 151
- customer group: festival
- service plan: none
- fuel type: diesel

THE EVENT
- kind of event: phone call
- cost named in this event: 4,297 EUR
- extra run hours reported in this event: 50
- note: "Called back, no answer first time. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Customer asked if his electrician could change the breaker, in the end he didn't bother. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

MOVES
m1: move to MANAGER REVIEW
m2: move to RETURNED and add the mark 'key customer'
m3: stay in PARKED

# ITEM 48
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (RETURNED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State RETURNED
1. If the agreed value of the hire job is more than 9,000 EUR and a power cut during the hire caused the customer a loss, move to METER REVIEW. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if someone on site swapped a part of the machine.
2. If the file has the mark 'deposit kept' and the number of generators on the job is 4 or less, move to DAMAGE CHECK.
3. If the distance to the site in km is more than 30 and the customer agrees to pay for the damage, stay in RETURNED. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the extra run hours reported in this event is more than 120.
4. If the file has the mark 'key customer', stay in RETURNED.
5. If the distance to the site in km is more than 250, move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the customer group is 'film crew'.
6. If the file does not have the mark 'shared cost' and this event is a 'phone call', move to DAMAGE CHECK.
7. If the extra run hours reported in this event is more than 40 and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file does not have the mark 'key customer', move to METER REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the file does not have the mark 'shared cost'.
8. If the file does not have the mark 'shared cost' and the running total of all event amounts so far, this one included, is more than 6,000 EUR and someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
9. If the generator was moved to another site than agreed and the customer group is 'builder', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 3,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if a power cut during the hire caused the customer a loss.
10. If the file does not have the mark 'meter doubt' and the distance to the site in km is more than 80, move to FUEL CHECK and add the mark 'disputed'.
11. If a power cut during the hire caused the customer a loss and the customer group is 'hospital' and the generator was moved to another site than agreed, stay in RETURNED.
12. If someone on site swapped a part of the machine and the cost named in this event is more than 2,000 EUR, move to DAMAGE CHECK.
13. If the cost named in this event is more than 900 EUR, move to METER REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
15. If the generator was moved to another site than agreed and the customer group is 'festival', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'return slip'.
16. In every other case, move to FUEL CHECK and add the mark 'disputed'.

THE FILE NOW
- state: RETURNED
- marks: none
- running total of all event amounts so far, this one included: 5,944 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 9,001 EUR
- number of generators on the job: 5
- distance to the site in km: 77
- customer group: hospital
- service plan: standard
- fuel type: HVO

THE EVENT
- kind of event: workshop note
- cost named in this event: 5,944 EUR
- extra run hours reported in this event: 164
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Job card attached. driver went to the wrong site first, generator was at the right address all along. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

MOVES
m1: move to FUEL CHECK and add the mark 'disputed'
m2: move to DAMAGE CHECK
m3: move to METER REVIEW
m4: stay in RETURNED

# ITEM 49
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (DAMAGE CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

THE FILE NOW
- state: DAMAGE CHECK
- marks: none
- running total of all event amounts so far, this one included: 10,049 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 9,001 EUR
- number of generators on the job: 5
- distance to the site in km: 77
- customer group: hospital
- service plan: standard
- fuel type: HVO

THE EVENT
- kind of event: phone call
- cost named in this event: 4,105 EUR
- extra run hours reported in this event: 120
- note: "Yard was busy, sorry for the short note. Customer asked if his electrician could change the breaker, in the end he didn't bother. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually."

MOVES
m1: move to READY TO BILL and add the mark 'shared cost'
m2: move to COST SPLIT
m3: move to FUEL CHECK
m4: move to METER REVIEW and remove the mark 'shared cost'
m5: stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'

# ITEM 50
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (READY TO BILL). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State READY TO BILL
1. If someone on site swapped a part of the machine, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the extra run hours reported in this event is more than 10. And that last point is ignored if the customer group is 'hospital'.
2. If the generator was moved to another site than agreed and the number of generators on the job is 11 or less, move to COST SPLIT.
3. If a power cut during the hire caused the customer a loss and the file has the mark 'deposit kept', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is 4 or less and the customer agrees to pay for the damage and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to MANAGER REVIEW and add the mark 'key customer'.
5. If the service plan is 'none' and the fuel type is 'diesel', move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the file has the mark 'disputed'.
6. If the fuel type is 'HVO' and the cost named in this event is 2,000 EUR or less, move to COST SPLIT.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the generator was moved to another site than agreed, move to COST SPLIT. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the agreed value of the hire job is more than 16,000 EUR.
8. If the extra run hours reported in this event is 10 or less, move to WRITE-OFF REVIEW.
9. If the file has the mark 'disputed' and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR. That exception itself does not count if the fuel type is 'gas'. And that last point is ignored if the number of generators on the job is 4 or less.
10. If the generator was moved to another site than agreed, move to MANAGER REVIEW and add the mark 'key customer'.
11. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the file does not have the mark 'meter doubt' and the customer agrees to pay for the damage, move to COST SPLIT. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if the file does not have the mark 'key customer'.
12. If the distance to the site in km is 80 or less and the extra run hours reported in this event is more than 40, move to WRITE-OFF REVIEW.
13. If this event is a 'phone call', move to COST SPLIT. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the service plan is 'none'. And that last point is ignored if the file has the mark 'shared cost'.
14. If this event is a 'return slip', move to COST SPLIT.
15. If the file does not have the mark 'key customer' and a power cut during the hire caused the customer a loss and the agreed value of the hire job is more than 16,000 EUR, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the cost named in this event is more than 3,500 EUR.
16. In every other case, move to MANAGER REVIEW and add the mark 'key customer'.

THE FILE NOW
- state: READY TO BILL
- marks: shared cost
- running total of all event amounts so far, this one included: 9,510 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 14,692 EUR
- number of generators on the job: 13
- distance to the site in km: 30
- customer group: film crew
- service plan: full
- fuel type: diesel

THE EVENT
- kind of event: meter reading
- cost named in this event: 1,630 EUR
- extra run hours reported in this event: 41
- note: "Checked against the hire sheet. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. part swapped by site = other job number, scrap that note, this set is all original. "our fault, just bill us" - thats word for word off the phone about the smashed door."

MOVES
m1: move to COST SPLIT
m2: move to WRITE-OFF REVIEW
m3: move to MANAGER REVIEW and add the mark 'key customer'

# ITEM 51
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (MANAGER REVIEW). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State MANAGER REVIEW
1. If the cost named in this event is more than 2,000 EUR and someone on site swapped a part of the machine and the customer agrees to pay for the damage, move to RETURNED. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the agreed value of the hire job is more than 16,000 EUR. And that last point is ignored if the number of generators on the job is more than 4.
2. If the customer agrees to pay for the damage and the file does not have the mark 'key customer', move to COST SPLIT and add the mark 'deposit kept'.
3. If the distance to the site in km is 250 or less, stay in MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is more than 900 EUR. That exception itself does not count if the agreed value of the hire job is 9,000 EUR or less. And that last point is ignored if the file has the mark 'disputed'.
4. If the generator was moved to another site than agreed, move to RETURNED.
5. If the agreed value of the hire job is 16,000 EUR or less and the cost named in this event is 3,500 EUR or less, move to RETURNED. Exception: this rule does not apply if someone on site swapped a part of the machine. That exception itself does not count if the file has the mark 'deposit kept'. And that last point is ignored if the fuel type is 'gas'.
6. If the number of generators on the job is more than 2 and the agreed value of the hire job is 5,000 EUR or less, stay in MANAGER REVIEW and add the mark 'meter doubt'.
7. If the file does not have the mark 'deposit kept' and someone on site swapped a part of the machine and the cost named in this event is more than 900 EUR, move to COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the number of generators on the job is more than 7. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the fuel type is 'HVO'.
8. If this event is a 'meter reading' and a power cut during the hire caused the customer a loss, move to DAMAGE CHECK and add the mark 'key customer'.
9. If a power cut during the hire caused the customer a loss, stay in MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the file has been moved into PARKED at least 2 times before this event. That exception itself does not count if the extra run hours reported in this event is more than 10. And that last point is ignored if this event is a 'phone call'.
10. If the file has the mark 'meter doubt', move to DAMAGE CHECK and add the mark 'key customer'.
11. If someone on site swapped a part of the machine and a power cut during the hire caused the customer a loss, move to COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is 250 or less. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'key customer'.
12. If the file has the mark 'key customer' and the cost named in this event is more than 250 EUR, move to COST SPLIT and add the mark 'deposit kept'.
13. If this event is a 'phone call', move to DAMAGE CHECK and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the service plan is 'full'.
14. If the extra run hours reported in this event is more than 80 and the file does not have the mark 'key customer', move to RETURNED.
15. If the file has been moved into PARKED at least 1 time before this event and the file does not have the mark 'meter doubt', stay in MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less.
16. In every other case, move to COST SPLIT and add the mark 'deposit kept'.

THE FILE NOW
- state: MANAGER REVIEW
- marks: key customer, meter doubt, shared cost
- running total of all event amounts so far, this one included: 20,793 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 9,376 EUR
- number of generators on the job: 13
- distance to the site in km: 149
- customer group: builder
- service plan: full
- fuel type: diesel

THE EVENT
- kind of event: return slip
- cost named in this event: 3,986 EUR
- extra run hours reported in this event: 44
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Contact person is on leave until Monday. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. other genny on their account went to the quarry, this one stopped where we dropped it."

MOVES
m1: move to DAMAGE CHECK and add the mark 'key customer'
m2: move to RETURNED
m3: move to COST SPLIT and add the mark 'deposit kept'
m4: stay in MANAGER REVIEW and add the mark 'meter doubt'

# ITEM 52
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (PARKED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State PARKED
1. If the file has the mark 'key customer', stay in PARKED. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR. That exception itself does not count if the extra run hours reported in this event is more than 120. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
2. If the customer agrees to pay for the damage and the generator was moved to another site than agreed, move to MANAGER REVIEW.
3. If the number of generators on the job is more than 4 and the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in PARKED. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is more than 11 and the file does not have the mark 'deposit kept', stay in PARKED.
5. If the cost named in this event is more than 900 EUR, move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'meter reading'.
6. If the number of generators on the job is 11 or less and the file has been moved into PARKED at least 3 times before this event, move to RETURNED and add the mark 'key customer'.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and this event is a 'meter reading', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the distance to the site in km is 80 or less. And that last point is ignored if the file does not have the mark 'disputed'.
8. If the distance to the site in km is 150 or less and someone on site swapped a part of the machine, stay in PARKED.
9. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has been moved into PARKED at least 1 time before this event, move to MANAGER REVIEW. Exception: this rule does not apply if the distance to the site in km is more than 80. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the file has the mark 'disputed'.
10. If the file has been moved into PARKED at least 2 times before this event, stay in PARKED.
11. If the file does not have the mark 'deposit kept', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the service plan is 'none'.
12. If the file has the mark 'shared cost' and the distance to the site in km is 250 or less, stay in PARKED.
13. If the file has the mark 'disputed', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the fuel type is 'diesel'.
14. If the distance to the site in km is 250 or less and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to MANAGER REVIEW.
15. In every other case, move to MANAGER REVIEW.

THE FILE NOW
- state: PARKED
- marks: shared cost
- running total of all event amounts so far, this one included: 10,290 EUR
- times moved into PARKED before this event: 1
- agreed value of the hire job: 14,692 EUR
- number of generators on the job: 13
- distance to the site in km: 30
- customer group: film crew
- service plan: full
- fuel type: diesel

THE EVENT
- kind of event: phone call
- cost named in this event: 766 EUR
- extra run hours reported in this event: 117
- note: "Paint scratched on one corner, normal wear. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. driver went to the wrong site first, generator was at the right address all along."

MOVES
m1: move to MANAGER REVIEW
m2: move to RETURNED and add the mark 'key customer'
m3: stay in PARKED

# ITEM 53
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (DAMAGE CHECK). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

THE FILE NOW
- state: DAMAGE CHECK
- marks: meter doubt
- running total of all event amounts so far, this one included: 10,771 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 22,862 EUR
- number of generators on the job: 16
- distance to the site in km: 224
- customer group: film crew
- service plan: full
- fuel type: gas

THE EVENT
- kind of event: return slip
- cost named in this event: 1,280 EUR
- extra run hours reported in this event: 126
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. showed him the pics of the canopy, he signed the charge sheet no arguments. Checked against the hire sheet."

MOVES
m1: move to READY TO BILL and add the mark 'shared cost'
m2: move to COST SPLIT
m3: move to FUEL CHECK
m4: move to METER REVIEW and remove the mark 'shared cost'
m5: stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'

# ITEM 54
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (METER REVIEW). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State METER REVIEW
1. If the distance to the site in km is more than 30 and this event is a 'workshop note', move to READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the extra run hours reported in this event is more than 40.
2. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the service plan is 'standard', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
3. If the file has the mark 'deposit kept', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the extra run hours reported in this event is 120 or less. And that last point is ignored if the customer agrees to pay for the damage.
4. If the file has been moved into PARKED at least 1 time before this event and the number of generators on the job is more than 4, move to FUEL CHECK and add the mark 'shared cost'.
5. If the file does not have the mark 'disputed' and the generator was moved to another site than agreed, stay in METER REVIEW and remove the mark 'deposit kept'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'meter reading'.
6. If this event is a 'return slip', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
7. If this event is a 'phone call', move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the generator was moved to another site than agreed. And that last point is ignored if someone on site swapped a part of the machine.
8. If the distance to the site in km is more than 250, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
9. If the customer agrees to pay for the damage and the file has the mark 'key customer', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if the file does not have the mark 'shared cost'.
10. If the customer agrees to pay for the damage and the agreed value of the hire job is more than 5,000 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
11. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the extra run hours reported in this event is more than 120, move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 4 or less. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the distance to the site in km is 80 or less.
12. If the cost named in this event is more than 250 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
13. If the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in METER REVIEW and remove the mark 'deposit kept'.
14. In every other case, move to WRITE-OFF REVIEW and add the mark 'shared cost'.

THE FILE NOW
- state: METER REVIEW
- marks: none
- running total of all event amounts so far, this one included: 5,357 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 9,678 EUR
- number of generators on the job: 4
- distance to the site in km: 215
- customer group: builder
- service plan: none
- fuel type: HVO

THE EVENT
- kind of event: workshop note
- cost named in this event: 1,268 EUR
- extra run hours reported in this event: 135
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Yard was busy, sorry for the short note. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job."

MOVES
m1: move to WRITE-OFF REVIEW and add the mark 'shared cost'
m2: move to FUEL CHECK and add the mark 'shared cost'
m3: move to MANAGER REVIEW and add the mark 'disputed'
m4: move to READY TO BILL and add the mark 'disputed'
m5: stay in METER REVIEW and remove the mark 'deposit kept'

# ITEM 55
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (PARKED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State PARKED
1. If the file has the mark 'key customer', stay in PARKED. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR. That exception itself does not count if the extra run hours reported in this event is more than 120. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
2. If the customer agrees to pay for the damage and the generator was moved to another site than agreed, move to MANAGER REVIEW.
3. If the number of generators on the job is more than 4 and the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in PARKED. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is more than 11 and the file does not have the mark 'deposit kept', stay in PARKED.
5. If the cost named in this event is more than 900 EUR, move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'meter reading'.
6. If the number of generators on the job is 11 or less and the file has been moved into PARKED at least 3 times before this event, move to RETURNED and add the mark 'key customer'.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and this event is a 'meter reading', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the distance to the site in km is 80 or less. And that last point is ignored if the file does not have the mark 'disputed'.
8. If the distance to the site in km is 150 or less and someone on site swapped a part of the machine, stay in PARKED.
9. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has been moved into PARKED at least 1 time before this event, move to MANAGER REVIEW. Exception: this rule does not apply if the distance to the site in km is more than 80. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the file has the mark 'disputed'.
10. If the file has been moved into PARKED at least 2 times before this event, stay in PARKED.
11. If the file does not have the mark 'deposit kept', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the service plan is 'none'.
12. If the file has the mark 'shared cost' and the distance to the site in km is 250 or less, stay in PARKED.
13. If the file has the mark 'disputed', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the fuel type is 'diesel'.
14. If the distance to the site in km is 250 or less and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to MANAGER REVIEW.
15. In every other case, move to MANAGER REVIEW.

THE FILE NOW
- state: PARKED
- marks: disputed, key customer
- running total of all event amounts so far, this one included: 12,420 EUR
- times moved into PARKED before this event: 1
- agreed value of the hire job: 19,122 EUR
- number of generators on the job: 6
- distance to the site in km: 30
- customer group: hospital
- service plan: standard
- fuel type: HVO

THE EVENT
- kind of event: phone call
- cost named in this event: 1,917 EUR
- extra run hours reported in this event: 46
- note: "Called back, no answer first time. lads stuck it on their own low loader n took it up to the quarry, never told us. spoke 2 accts at their end, repair inv is approved n going in next pay run."

MOVES
m1: move to MANAGER REVIEW
m2: move to RETURNED and add the mark 'key customer'
m3: stay in PARKED

# ITEM 56
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (RETURNED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State RETURNED
1. If the agreed value of the hire job is more than 9,000 EUR and a power cut during the hire caused the customer a loss, move to METER REVIEW. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if someone on site swapped a part of the machine.
2. If the file has the mark 'deposit kept' and the number of generators on the job is 4 or less, move to DAMAGE CHECK.
3. If the distance to the site in km is more than 30 and the customer agrees to pay for the damage, stay in RETURNED. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the extra run hours reported in this event is more than 120.
4. If the file has the mark 'key customer', stay in RETURNED.
5. If the distance to the site in km is more than 250, move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the customer group is 'film crew'.
6. If the file does not have the mark 'shared cost' and this event is a 'phone call', move to DAMAGE CHECK.
7. If the extra run hours reported in this event is more than 40 and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file does not have the mark 'key customer', move to METER REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the file does not have the mark 'shared cost'.
8. If the file does not have the mark 'shared cost' and the running total of all event amounts so far, this one included, is more than 6,000 EUR and someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
9. If the generator was moved to another site than agreed and the customer group is 'builder', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 3,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if a power cut during the hire caused the customer a loss.
10. If the file does not have the mark 'meter doubt' and the distance to the site in km is more than 80, move to FUEL CHECK and add the mark 'disputed'.
11. If a power cut during the hire caused the customer a loss and the customer group is 'hospital' and the generator was moved to another site than agreed, stay in RETURNED.
12. If someone on site swapped a part of the machine and the cost named in this event is more than 2,000 EUR, move to DAMAGE CHECK.
13. If the cost named in this event is more than 900 EUR, move to METER REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
15. If the generator was moved to another site than agreed and the customer group is 'festival', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'return slip'.
16. In every other case, move to FUEL CHECK and add the mark 'disputed'.

THE FILE NOW
- state: RETURNED
- marks: disputed, key customer, meter doubt
- running total of all event amounts so far, this one included: 28,296 EUR
- times moved into PARKED before this event: 1
- agreed value of the hire job: 19,122 EUR
- number of generators on the job: 6
- distance to the site in km: 30
- customer group: hospital
- service plan: standard
- fuel type: HVO

THE EVENT
- kind of event: return slip
- cost named in this event: 4,229 EUR
- extra run hours reported in this event: 198
- note: "Job card attached."

MOVES
m1: move to FUEL CHECK and add the mark 'disputed'
m2: move to DAMAGE CHECK
m3: move to METER REVIEW
m4: stay in RETURNED

# ITEM 57
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (METER REVIEW). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State METER REVIEW
1. If the distance to the site in km is more than 30 and this event is a 'workshop note', move to READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the extra run hours reported in this event is more than 40.
2. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the service plan is 'standard', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
3. If the file has the mark 'deposit kept', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the extra run hours reported in this event is 120 or less. And that last point is ignored if the customer agrees to pay for the damage.
4. If the file has been moved into PARKED at least 1 time before this event and the number of generators on the job is more than 4, move to FUEL CHECK and add the mark 'shared cost'.
5. If the file does not have the mark 'disputed' and the generator was moved to another site than agreed, stay in METER REVIEW and remove the mark 'deposit kept'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'meter reading'.
6. If this event is a 'return slip', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
7. If this event is a 'phone call', move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the generator was moved to another site than agreed. And that last point is ignored if someone on site swapped a part of the machine.
8. If the distance to the site in km is more than 250, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
9. If the customer agrees to pay for the damage and the file has the mark 'key customer', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if the file does not have the mark 'shared cost'.
10. If the customer agrees to pay for the damage and the agreed value of the hire job is more than 5,000 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
11. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the extra run hours reported in this event is more than 120, move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 4 or less. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the distance to the site in km is 80 or less.
12. If the cost named in this event is more than 250 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
13. If the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in METER REVIEW and remove the mark 'deposit kept'.
14. In every other case, move to WRITE-OFF REVIEW and add the mark 'shared cost'.

THE FILE NOW
- state: METER REVIEW
- marks: none
- running total of all event amounts so far, this one included: 3,695 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 14,692 EUR
- number of generators on the job: 13
- distance to the site in km: 30
- customer group: film crew
- service plan: full
- fuel type: diesel

THE EVENT
- kind of event: return slip
- cost named in this event: 901 EUR
- extra run hours reported in this event: 121
- note: "Called back, no answer first time. lads stuck it on their own low loader n took it up to the quarry, never told us. Customer asked if his electrician could change the breaker, in the end he didn't bother."

MOVES
m1: move to WRITE-OFF REVIEW and add the mark 'shared cost'
m2: move to FUEL CHECK and add the mark 'shared cost'
m3: move to MANAGER REVIEW and add the mark 'disputed'
m4: move to READY TO BILL and add the mark 'disputed'
m5: stay in METER REVIEW and remove the mark 'deposit kept'

# ITEM 58
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (COST SPLIT). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State COST SPLIT
1. If the extra run hours reported in this event is 40 or less and the file does not have the mark 'deposit kept', stay in COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if this event is a 'workshop note'.
2. If this event is a 'meter reading' and the number of generators on the job is 2 or less, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
3. If the distance to the site in km is 80 or less and the running total of all event amounts so far, this one included, is more than 4,000 EUR, stay in COST SPLIT. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the file has the mark 'deposit kept'.
4. If the file has been moved into PARKED at least 1 time before this event and the generator was moved to another site than agreed, stay in COST SPLIT.
5. If the extra run hours reported in this event is more than 80 and someone on site swapped a part of the machine, stay in COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if the generator was moved to another site than agreed.
6. If the file has the mark 'deposit kept' and the distance to the site in km is more than 150, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
7. If the number of generators on the job is more than 7 and a power cut during the hire caused the customer a loss, move to PARKED. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less. That exception itself does not count if the extra run hours reported in this event is more than 80. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
8. If the agreed value of the hire job is 1,500 EUR or less and the cost named in this event is more than 900 EUR, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
9. If the extra run hours reported in this event is more than 80 and the distance to the site in km is more than 80, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'none'.
10. If someone on site swapped a part of the machine, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
11. If the file does not have the mark 'key customer' and the file does not have the mark 'shared cost', stay in COST SPLIT. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if the customer agrees to pay for the damage.
12. If the agreed value of the hire job is 16,000 EUR or less and the customer agrees to pay for the damage, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
13. If the extra run hours reported in this event is more than 80, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if the customer agrees to pay for the damage.
14. If the customer group is 'festival' and the file does not have the mark 'meter doubt' and the service plan is 'full', stay in COST SPLIT.
15. If the extra run hours reported in this event is 120 or less, move to PARKED. Exception: this rule does not apply if the service plan is 'standard'. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the file does not have the mark 'disputed'.
16. In every other case, stay in COST SPLIT.

THE FILE NOW
- state: COST SPLIT
- marks: deposit kept, shared cost
- running total of all event amounts so far, this one included: 24,175 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 14,962 EUR
- number of generators on the job: 15
- distance to the site in km: 135
- customer group: festival
- service plan: standard
- fuel type: HVO

THE EVENT
- kind of event: return slip
- cost named in this event: 4,665 EUR
- extra run hours reported in this event: 21
- note: "Job card attached. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. breaker is a brand we never stock, their spark grinned n said u can keep that one. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. showed him the pics of the canopy, he signed the charge sheet no arguments."

MOVES
m1: move to PARKED
m2: move to WRITE-OFF REVIEW and add the mark 'deposit kept'
m3: stay in COST SPLIT

# ITEM 59
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (COST SPLIT). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State COST SPLIT
1. If the extra run hours reported in this event is 40 or less and the file does not have the mark 'deposit kept', stay in COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if this event is a 'workshop note'.
2. If this event is a 'meter reading' and the number of generators on the job is 2 or less, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
3. If the distance to the site in km is 80 or less and the running total of all event amounts so far, this one included, is more than 4,000 EUR, stay in COST SPLIT. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the file has the mark 'deposit kept'.
4. If the file has been moved into PARKED at least 1 time before this event and the generator was moved to another site than agreed, stay in COST SPLIT.
5. If the extra run hours reported in this event is more than 80 and someone on site swapped a part of the machine, stay in COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if the generator was moved to another site than agreed.
6. If the file has the mark 'deposit kept' and the distance to the site in km is more than 150, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
7. If the number of generators on the job is more than 7 and a power cut during the hire caused the customer a loss, move to PARKED. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less. That exception itself does not count if the extra run hours reported in this event is more than 80. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
8. If the agreed value of the hire job is 1,500 EUR or less and the cost named in this event is more than 900 EUR, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
9. If the extra run hours reported in this event is more than 80 and the distance to the site in km is more than 80, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'none'.
10. If someone on site swapped a part of the machine, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
11. If the file does not have the mark 'key customer' and the file does not have the mark 'shared cost', stay in COST SPLIT. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if the customer agrees to pay for the damage.
12. If the agreed value of the hire job is 16,000 EUR or less and the customer agrees to pay for the damage, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
13. If the extra run hours reported in this event is more than 80, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if the customer agrees to pay for the damage.
14. If the customer group is 'festival' and the file does not have the mark 'meter doubt' and the service plan is 'full', stay in COST SPLIT.
15. If the extra run hours reported in this event is 120 or less, move to PARKED. Exception: this rule does not apply if the service plan is 'standard'. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the file does not have the mark 'disputed'.
16. In every other case, stay in COST SPLIT.

THE FILE NOW
- state: COST SPLIT
- marks: shared cost
- running total of all event amounts so far, this one included: 10,412 EUR
- times moved into PARKED before this event: 0
- agreed value of the hire job: 22,216 EUR
- number of generators on the job: 5
- distance to the site in km: 332
- customer group: hospital
- service plan: standard
- fuel type: gas

THE EVENT
- kind of event: return slip
- cost named in this event: 4,451 EUR
- extra run hours reported in this event: 10
- note: "Paint scratched on one corner, normal wear. Heard it had been taken to a festival, went and looked, still sat at the agreed yard."

MOVES
m1: move to PARKED
m2: move to WRITE-OFF REVIEW and add the mark 'deposit kept'
m3: stay in COST SPLIT

# ITEM 60
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

RULES FOR THE STATE THE FILE IS IN NOW (RETURNED). Read from top to bottom. The first rule that applies decides. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.
### State RETURNED
1. If the agreed value of the hire job is more than 9,000 EUR and a power cut during the hire caused the customer a loss, move to METER REVIEW. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if someone on site swapped a part of the machine.
2. If the file has the mark 'deposit kept' and the number of generators on the job is 4 or less, move to DAMAGE CHECK.
3. If the distance to the site in km is more than 30 and the customer agrees to pay for the damage, stay in RETURNED. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the extra run hours reported in this event is more than 120.
4. If the file has the mark 'key customer', stay in RETURNED.
5. If the distance to the site in km is more than 250, move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the customer group is 'film crew'.
6. If the file does not have the mark 'shared cost' and this event is a 'phone call', move to DAMAGE CHECK.
7. If the extra run hours reported in this event is more than 40 and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file does not have the mark 'key customer', move to METER REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the file does not have the mark 'shared cost'.
8. If the file does not have the mark 'shared cost' and the running total of all event amounts so far, this one included, is more than 6,000 EUR and someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
9. If the generator was moved to another site than agreed and the customer group is 'builder', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 3,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if a power cut during the hire caused the customer a loss.
10. If the file does not have the mark 'meter doubt' and the distance to the site in km is more than 80, move to FUEL CHECK and add the mark 'disputed'.
11. If a power cut during the hire caused the customer a loss and the customer group is 'hospital' and the generator was moved to another site than agreed, stay in RETURNED.
12. If someone on site swapped a part of the machine and the cost named in this event is more than 2,000 EUR, move to DAMAGE CHECK.
13. If the cost named in this event is more than 900 EUR, move to METER REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
15. If the generator was moved to another site than agreed and the customer group is 'festival', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'return slip'.
16. In every other case, move to FUEL CHECK and add the mark 'disputed'.

THE FILE NOW
- state: RETURNED
- marks: key customer, shared cost
- running total of all event amounts so far, this one included: 8,152 EUR
- times moved into PARKED before this event: 1
- agreed value of the hire job: 21,248 EUR
- number of generators on the job: 6
- distance to the site in km: 16
- customer group: hospital
- service plan: none
- fuel type: diesel

THE EVENT
- kind of event: phone call
- cost named in this event: 3,079 EUR
- extra run hours reported in this event: 72
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. lads stuck it on their own low loader n took it up to the quarry, never told us. moaned a bit about the scrapes then said go on then, put it through on our account. Checked against the hire sheet."

MOVES
m1: move to FUEL CHECK and add the mark 'disputed'
m2: move to DAMAGE CHECK
m3: move to METER REVIEW
m4: stay in RETURNED