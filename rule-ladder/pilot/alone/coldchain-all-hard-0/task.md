# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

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

### State OFFER
1. If this event is a 'call', stay in OFFER and remove the mark 'capped'. Exception: this rule does not apply if the file has the mark 'repeat claimant'. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the number of pallets is 30 or less.
2. If the declared value of the load is more than 25,000 EUR and the number of pallets is more than 30, stay in OFFER and remove the mark 'capped'.
3. If the file has the mark 'shared fault', move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the file has been moved into ON HOLD at least 1 time before this event.
4. If the number of pallets is more than 12 and the file has the mark 'capped', move to EVIDENCE and add the mark 'late notice'.
5. If the file does not have the mark 'late notice', move to EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if the file has been moved into ON HOLD at least 1 time before this event. That exception itself does not count if the declared value of the load is 10,000 EUR or less. And that last point is ignored if the number of pallets is 20 or less.
6. If the transport lane is 'road', move to RECOVERY.
7. If the number of pallets is 5 or less and the file has the mark 'late notice', stay in OFFER and remove the mark 'capped'. Exception: this rule does not apply if the days since the previous event is 14 or less. That exception itself does not count if the cover type is 'basic'.
8. If the file has the mark 'late notice' and the file has the mark 'shared fault', move to EVIDENCE and add the mark 'late notice'.
9. If the cover type is 'named-peril' and another company handled the goods on the way, move to EVIDENCE and add the mark 'late notice'.
10. If the file has the mark 'late notice' and the months the shipper has been under contract is more than 24, move to EVIDENCE and add the mark 'late notice'.
11. If another company handled the goods on the way, stay in OFFER and remove the mark 'capped'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the file has the mark 'late notice'.
12. If this event is a 'call' and the file has the mark 'logger gap' and the door seal was found broken or cut on arrival, move to COLD CHECK and add the mark 'shared fault'.
13. If the file has the mark 'logger gap', stay in OFFER and remove the mark 'capped'. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if the cover type is 'extended'.
14. If the driver was told about the cold problem before unloading and the number of pallets is 30 or less, move to EVIDENCE and add the mark 'late notice'.
15. In every other case, move to RECOVERY.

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

# FILES

## File 1
- declared value of the load: 55,775 EUR
- number of pallets: 24
- months the shipper has been under contract: 8
- transport lane: air
- cover type: basic
- cargo group: dairy

EVENT 1
- kind of event: report
- amount named in this event: 12,000 EUR
- days since the previous event: 4
- note: "Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Paperwork came in one bundle."

EVENT 2
- kind of event: inspection
- amount named in this event: 8,945 EUR
- days since the previous event: 6
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. we only did the first bit, some other lot picked it up from the lay-by and carried on. Dock was busy, sorry for the short note."

EVENT 3
- kind of event: report
- amount named in this event: 19,003 EUR
- days since the previous event: 12
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Called back, no answer first time. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 4
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 17
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. Weather was fine all day. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 5
- kind of event: inspection
- amount named in this event: 11,432 EUR
- days since the previous event: 6
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Photos are on the shared drive. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 6
- kind of event: report
- amount named in this event: 4,001 EUR
- days since the previous event: 7
- note: "Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. File checked against the booking. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 7
- kind of event: call
- amount named in this event: 5,864 EUR
- days since the previous event: 32
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Photos are on the shared drive. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left."

EVENT 8
- kind of event: inspection
- amount named in this event: 4,000 EUR
- days since the previous event: 39
- note: "Photos are on the shared drive. sl brkn o/a, wrote it on the pod, driver shrugged. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer."

EVENT 9
- kind of event: document
- amount named in this event: 13,810 EUR
- days since the previous event: 22
- note: "Photos are on the shared drive. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 10
- kind of event: report
- amount named in this event: 18,316 EUR
- days since the previous event: 7
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Photos are on the shared drive. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 11
- kind of event: report
- amount named in this event: 15,099 EUR
- days since the previous event: 8
- note: "Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. Paperwork came in one bundle. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers."

EVENT 12
- kind of event: document
- amount named in this event: 1,501 EUR
- days since the previous event: 8
- note: "The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Weather was fine all day. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead."

## File 2
- declared value of the load: 63,949 EUR
- number of pallets: 37
- months the shipper has been under contract: 36
- transport lane: rail
- cover type: named-peril
- cargo group: fish

EVENT 1
- kind of event: report
- amount named in this event: 5,149 EUR
- days since the previous event: 7
- note: "File checked against the booking. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 2
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 11
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Called back, no answer first time. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no."

EVENT 3
- kind of event: call
- amount named in this event: 5,445 EUR
- days since the previous event: 29
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Paperwork came in one bundle. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 4
- kind of event: call
- amount named in this event: 3,366 EUR
- days since the previous event: 15
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Only half a bolt left in the door when she got here. Other half nowhere to be seen. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Called back, no answer first time."

EVENT 5
- kind of event: document
- amount named in this event: 1,499 EUR
- days since the previous event: 38
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Photos are on the shared drive. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 6
- kind of event: report
- amount named in this event: 18,641 EUR
- days since the previous event: 19
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Only half a bolt left in the door when she got here. Other half nowhere to be seen. Copy of the CMR attached. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 7
- kind of event: inspection
- amount named in this event: 11,892 EUR
- days since the previous event: 16
- note: "Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Weather was fine all day. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point."

EVENT 8
- kind of event: document
- amount named in this event: 14,411 EUR
- days since the previous event: 14
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Paperwork came in one bundle."

EVENT 9
- kind of event: inspection
- amount named in this event: 11,909 EUR
- days since the previous event: 31
- note: "Only half a bolt left in the door when she got here. Other half nowhere to be seen. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Copy of the CMR attached."

EVENT 10
- kind of event: report
- amount named in this event: 14,830 EUR
- days since the previous event: 3
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Photos are on the shared drive."

EVENT 11
- kind of event: call
- amount named in this event: 202 EUR
- days since the previous event: 26
- note: "Called back, no answer first time. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. we only did the first bit, some other lot picked it up from the lay-by and carried on. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point."

EVENT 12
- kind of event: report
- amount named in this event: 17,065 EUR
- days since the previous event: 33
- note: "spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Dock was busy, sorry for the short note. Told the fella it was reading way over, he said just get it off me anyway, so we did."

## File 3
- declared value of the load: 85,041 EUR
- number of pallets: 36
- months the shipper has been under contract: 51
- transport lane: sea
- cover type: basic
- cargo group: flowers

EVENT 1
- kind of event: inspection
- amount named in this event: 18,611 EUR
- days since the previous event: 15
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. Contact person is on leave until Monday. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers."

EVENT 2
- kind of event: document
- amount named in this event: 18,443 EUR
- days since the previous event: 14
- note: "Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Copy of the CMR attached. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 3
- kind of event: document
- amount named in this event: 11,388 EUR
- days since the previous event: 36
- note: "Dock was busy, sorry for the short note."

EVENT 4
- kind of event: report
- amount named in this event: 17,449 EUR
- days since the previous event: 36
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Dock was busy, sorry for the short note. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point."

EVENT 5
- kind of event: report
- amount named in this event: 18,498 EUR
- days since the previous event: 26
- note: "Dock was busy, sorry for the short note. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 6
- kind of event: call
- amount named in this event: 8,339 EUR
- days since the previous event: 22
- note: "File checked against the booking. Only half a bolt left in the door when she got here. Other half nowhere to be seen. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 7
- kind of event: call
- amount named in this event: 1,835 EUR
- days since the previous event: 7
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Called back, no answer first time. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 8
- kind of event: inspection
- amount named in this event: 10,780 EUR
- days since the previous event: 35
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. File checked against the booking. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 9
- kind of event: call
- amount named in this event: 8,000 EUR
- days since the previous event: 23
- note: "Trailer is rented so it has another firm's logo on it, the transport was all done by us. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Contact person is on leave until Monday."

EVENT 10
- kind of event: call
- amount named in this event: 17,052 EUR
- days since the previous event: 29
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. we only did the first bit, some other lot picked it up from the lay-by and carried on. Contact person is on leave until Monday. Only half a bolt left in the door when she got here. Other half nowhere to be seen. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone."

EVENT 11
- kind of event: document
- amount named in this event: 13,044 EUR
- days since the previous event: 7
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. we only did the first bit, some other lot picked it up from the lay-by and carried on. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. Photos are on the shared drive. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left."

EVENT 12
- kind of event: call
- amount named in this event: 19,657 EUR
- days since the previous event: 14
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Copy of the CMR attached. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer."

## File 4
- declared value of the load: 10,631 EUR
- number of pallets: 19
- months the shipper has been under contract: 14
- transport lane: rail
- cover type: named-peril
- cargo group: dairy

EVENT 1
- kind of event: document
- amount named in this event: 14,535 EUR
- days since the previous event: 27
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Called back, no answer first time. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

EVENT 2
- kind of event: document
- amount named in this event: 7,693 EUR
- days since the previous event: 11
- note: "spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Dock was busy, sorry for the short note. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 3
- kind of event: inspection
- amount named in this event: 9,293 EUR
- days since the previous event: 7
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Only half a bolt left in the door when she got here. Other half nowhere to be seen. Photos are on the shared drive. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 4
- kind of event: call
- amount named in this event: 6,833 EUR
- days since the previous event: 25
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Dock was busy, sorry for the short note. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 5
- kind of event: document
- amount named in this event: 10,126 EUR
- days since the previous event: 36
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Paperwork came in one bundle. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 6
- kind of event: inspection
- amount named in this event: 8,087 EUR
- days since the previous event: 25
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Called back, no answer first time. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 7
- kind of event: report
- amount named in this event: 12,000 EUR
- days since the previous event: 23
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Called back, no answer first time. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 8
- kind of event: document
- amount named in this event: 175 EUR
- days since the previous event: 11
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. Weather was fine all day. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 9
- kind of event: report
- amount named in this event: 10,785 EUR
- days since the previous event: 21
- note: "Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. we only did the first bit, some other lot picked it up from the lay-by and carried on. Told the fella it was reading way over, he said just get it off me anyway, so we did. Contact person is on leave until Monday."

EVENT 10
- kind of event: document
- amount named in this event: 8,349 EUR
- days since the previous event: 6
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Contact person is on leave until Monday. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers."

EVENT 11
- kind of event: report
- amount named in this event: 5,934 EUR
- days since the previous event: 2
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Dock was busy, sorry for the short note. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left."

EVENT 12
- kind of event: report
- amount named in this event: 18,370 EUR
- days since the previous event: 21
- note: "Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Paperwork came in one bundle."

## File 5
- declared value of the load: 58,710 EUR
- number of pallets: 7
- months the shipper has been under contract: 23
- transport lane: sea
- cover type: extended
- cargo group: flowers

EVENT 1
- kind of event: document
- amount named in this event: 1,500 EUR
- days since the previous event: 26
- note: "Contact person is on leave until Monday."

EVENT 2
- kind of event: inspection
- amount named in this event: 12,345 EUR
- days since the previous event: 12
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. Only half a bolt left in the door when she got here. Other half nowhere to be seen. Paperwork came in one bundle."

EVENT 3
- kind of event: call
- amount named in this event: 3,383 EUR
- days since the previous event: 2
- note: "Paperwork came in one bundle. Told the fella it was reading way over, he said just get it off me anyway, so we did. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 4
- kind of event: inspection
- amount named in this event: 17,646 EUR
- days since the previous event: 36
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Called back, no answer first time. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 5
- kind of event: call
- amount named in this event: 1,196 EUR
- days since the previous event: 26
- note: "We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. sl brkn o/a, wrote it on the pod, driver shrugged. Weather was fine all day. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser."

EVENT 6
- kind of event: call
- amount named in this event: 5,630 EUR
- days since the previous event: 28
- note: "Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. we only did the first bit, some other lot picked it up from the lay-by and carried on. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Contact person is on leave until Monday."

EVENT 7
- kind of event: call
- amount named in this event: 16,551 EUR
- days since the previous event: 37
- note: "Copy of the CMR attached. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left."

EVENT 8
- kind of event: call
- amount named in this event: 4,159 EUR
- days since the previous event: 4
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Copy of the CMR attached. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 9
- kind of event: report
- amount named in this event: 15,627 EUR
- days since the previous event: 3
- note: "sl brkn o/a, wrote it on the pod, driver shrugged. Dock was busy, sorry for the short note. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 10
- kind of event: call
- amount named in this event: 2,841 EUR
- days since the previous event: 2
- note: "gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Contact person is on leave until Monday."

EVENT 11
- kind of event: document
- amount named in this event: 16,711 EUR
- days since the previous event: 27
- note: "Photos are on the shared drive. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 12
- kind of event: report
- amount named in this event: 671 EUR
- days since the previous event: 25
- note: "Dock was busy, sorry for the short note. we only did the first bit, some other lot picked it up from the lay-by and carried on. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone."

## File 6
- declared value of the load: 52,288 EUR
- number of pallets: 18
- months the shipper has been under contract: 37
- transport lane: road
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: inspection
- amount named in this event: 13,442 EUR
- days since the previous event: 11
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Dock was busy, sorry for the short note. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 2
- kind of event: inspection
- amount named in this event: 13,783 EUR
- days since the previous event: 32
- note: "Only half a bolt left in the door when she got here. Other half nowhere to be seen. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. File checked against the booking."

EVENT 3
- kind of event: document
- amount named in this event: 4,488 EUR
- days since the previous event: 25
- note: "Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Weather was fine all day. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Only half a bolt left in the door when she got here. Other half nowhere to be seen."

EVENT 4
- kind of event: document
- amount named in this event: 2,225 EUR
- days since the previous event: 4
- note: "Called back, no answer first time. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

EVENT 5
- kind of event: document
- amount named in this event: 17,659 EUR
- days since the previous event: 19
- note: "left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. File checked against the booking. sl brkn o/a, wrote it on the pod, driver shrugged. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 6
- kind of event: inspection
- amount named in this event: 6,567 EUR
- days since the previous event: 7
- note: "Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. File checked against the booking."

EVENT 7
- kind of event: inspection
- amount named in this event: 12,001 EUR
- days since the previous event: 30
- note: "boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. File checked against the booking. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

EVENT 8
- kind of event: inspection
- amount named in this event: 12,836 EUR
- days since the previous event: 23
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Called back, no answer first time."

EVENT 9
- kind of event: document
- amount named in this event: 18,375 EUR
- days since the previous event: 15
- note: "Paperwork came in one bundle. Only half a bolt left in the door when she got here. Other half nowhere to be seen. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 10
- kind of event: report
- amount named in this event: 4,001 EUR
- days since the previous event: 39
- note: "boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Contact person is on leave until Monday. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor."

EVENT 11
- kind of event: document
- amount named in this event: 7,450 EUR
- days since the previous event: 7
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. sl brkn o/a, wrote it on the pod, driver shrugged. Contact person is on leave until Monday. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 12
- kind of event: report
- amount named in this event: 9,147 EUR
- days since the previous event: 12
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Weather was fine all day. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point."

## File 7
- declared value of the load: 24,999 EUR
- number of pallets: 25
- months the shipper has been under contract: 41
- transport lane: rail
- cover type: basic
- cargo group: vaccines

EVENT 1
- kind of event: inspection
- amount named in this event: 9,053 EUR
- days since the previous event: 14
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Weather was fine all day. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands."

EVENT 2
- kind of event: report
- amount named in this event: 17,040 EUR
- days since the previous event: 24
- note: "Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. Dock was busy, sorry for the short note. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left."

EVENT 3
- kind of event: call
- amount named in this event: 9,326 EUR
- days since the previous event: 16
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. Dock was busy, sorry for the short note. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Only half a bolt left in the door when she got here. Other half nowhere to be seen."

EVENT 4
- kind of event: report
- amount named in this event: 13,119 EUR
- days since the previous event: 17
- note: "Paperwork came in one bundle. sl brkn o/a, wrote it on the pod, driver shrugged. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 5
- kind of event: call
- amount named in this event: 12,237 EUR
- days since the previous event: 11
- note: "We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Copy of the CMR attached. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers."

EVENT 6
- kind of event: call
- amount named in this event: 12,000 EUR
- days since the previous event: 4
- note: "Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. Contact person is on leave until Monday. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 7
- kind of event: document
- amount named in this event: 5,165 EUR
- days since the previous event: 15
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Contact person is on leave until Monday. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands."

EVENT 8
- kind of event: document
- amount named in this event: 4,264 EUR
- days since the previous event: 38
- note: "gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. we only did the first bit, some other lot picked it up from the lay-by and carried on. Contact person is on leave until Monday. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 9
- kind of event: call
- amount named in this event: 18,616 EUR
- days since the previous event: 7
- note: "Paperwork came in one bundle. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 10
- kind of event: call
- amount named in this event: 13,932 EUR
- days since the previous event: 39
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Told the fella it was reading way over, he said just get it off me anyway, so we did. Only half a bolt left in the door when she got here. Other half nowhere to be seen. Called back, no answer first time. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 11
- kind of event: document
- amount named in this event: 9,558 EUR
- days since the previous event: 21
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Told the fella it was reading way over, he said just get it off me anyway, so we did. Contact person is on leave until Monday."

EVENT 12
- kind of event: call
- amount named in this event: 8,386 EUR
- days since the previous event: 7
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Weather was fine all day. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

## File 8
- declared value of the load: 71,701 EUR
- number of pallets: 11
- months the shipper has been under contract: 39
- transport lane: road
- cover type: named-peril
- cargo group: fish

EVENT 1
- kind of event: report
- amount named in this event: 4,938 EUR
- days since the previous event: 29
- note: "Contact person is on leave until Monday. Told the fella it was reading way over, he said just get it off me anyway, so we did. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 2
- kind of event: call
- amount named in this event: 4,000 EUR
- days since the previous event: 32
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Paperwork came in one bundle. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 3
- kind of event: call
- amount named in this event: 841 EUR
- days since the previous event: 14
- note: "Called back, no answer first time. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 4
- kind of event: inspection
- amount named in this event: 6,122 EUR
- days since the previous event: 1
- note: "File checked against the booking. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer."

EVENT 5
- kind of event: document
- amount named in this event: 15,899 EUR
- days since the previous event: 32
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. we only did the first bit, some other lot picked it up from the lay-by and carried on. Paperwork came in one bundle."

EVENT 6
- kind of event: call
- amount named in this event: 2,395 EUR
- days since the previous event: 11
- note: "The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. File checked against the booking. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 7
- kind of event: inspection
- amount named in this event: 11,682 EUR
- days since the previous event: 24
- note: "Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Photos are on the shared drive."

EVENT 8
- kind of event: report
- amount named in this event: 12,000 EUR
- days since the previous event: 13
- note: "Weather was fine all day."

EVENT 9
- kind of event: report
- amount named in this event: 18,171 EUR
- days since the previous event: 10
- note: "Copy of the CMR attached. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later."

EVENT 10
- kind of event: inspection
- amount named in this event: 16,654 EUR
- days since the previous event: 39
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Copy of the CMR attached. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. sl brkn o/a, wrote it on the pod, driver shrugged. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 11
- kind of event: call
- amount named in this event: 13,124 EUR
- days since the previous event: 0
- note: "Contact person is on leave until Monday. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 12
- kind of event: document
- amount named in this event: 12,530 EUR
- days since the previous event: 20
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Contact person is on leave until Monday. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser."

## File 9
- declared value of the load: 80,936 EUR
- number of pallets: 19
- months the shipper has been under contract: 22
- transport lane: rail
- cover type: named-peril
- cargo group: vaccines

EVENT 1
- kind of event: inspection
- amount named in this event: 13,209 EUR
- days since the previous event: 13
- note: "Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Contact person is on leave until Monday. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 2
- kind of event: document
- amount named in this event: 1,306 EUR
- days since the previous event: 34
- note: "Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Paperwork came in one bundle. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 3
- kind of event: document
- amount named in this event: 14,574 EUR
- days since the previous event: 19
- note: "boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Dock was busy, sorry for the short note."

EVENT 4
- kind of event: report
- amount named in this event: 18,092 EUR
- days since the previous event: 12
- note: "Photos are on the shared drive. sl brkn o/a, wrote it on the pod, driver shrugged."

EVENT 5
- kind of event: call
- amount named in this event: 3,999 EUR
- days since the previous event: 26
- note: "Paperwork came in one bundle. Trailer is rented so it has another firm's logo on it, the transport was all done by us. Told the fella it was reading way over, he said just get it off me anyway, so we did. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Only half a bolt left in the door when she got here. Other half nowhere to be seen."

EVENT 6
- kind of event: inspection
- amount named in this event: 18,259 EUR
- days since the previous event: 32
- note: "chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Paperwork came in one bundle."

EVENT 7
- kind of event: call
- amount named in this event: 16,144 EUR
- days since the previous event: 8
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Copy of the CMR attached."

EVENT 8
- kind of event: call
- amount named in this event: 11,699 EUR
- days since the previous event: 28
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Paperwork came in one bundle."

EVENT 9
- kind of event: document
- amount named in this event: 6,813 EUR
- days since the previous event: 19
- note: "Paperwork came in one bundle. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Only half a bolt left in the door when she got here. Other half nowhere to be seen."

EVENT 10
- kind of event: inspection
- amount named in this event: 7,985 EUR
- days since the previous event: 38
- note: "Copy of the CMR attached. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 11
- kind of event: inspection
- amount named in this event: 8,303 EUR
- days since the previous event: 7
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Weather was fine all day. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 12
- kind of event: document
- amount named in this event: 5,948 EUR
- days since the previous event: 14
- note: "Contact person is on leave until Monday. Trailer is rented so it has another firm's logo on it, the transport was all done by us. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

## File 10
- declared value of the load: 25,000 EUR
- number of pallets: 10
- months the shipper has been under contract: 17
- transport lane: air
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 13,296 EUR
- days since the previous event: 18
- note: "Weather was fine all day. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us."

EVENT 2
- kind of event: call
- amount named in this event: 7,936 EUR
- days since the previous event: 32
- note: "Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Dock was busy, sorry for the short note. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 3
- kind of event: report
- amount named in this event: 16,413 EUR
- days since the previous event: 21
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Photos are on the shared drive. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 4
- kind of event: report
- amount named in this event: 7,693 EUR
- days since the previous event: 21
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Copy of the CMR attached. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 5
- kind of event: inspection
- amount named in this event: 2,742 EUR
- days since the previous event: 19
- note: "Paperwork came in one bundle. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 6
- kind of event: call
- amount named in this event: 12,297 EUR
- days since the previous event: 18
- note: "sl brkn o/a, wrote it on the pod, driver shrugged. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Paperwork came in one bundle."

EVENT 7
- kind of event: call
- amount named in this event: 6,405 EUR
- days since the previous event: 15
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Contact person is on leave until Monday. sl brkn o/a, wrote it on the pod, driver shrugged. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 8
- kind of event: document
- amount named in this event: 5,930 EUR
- days since the previous event: 2
- note: "Trailer is rented so it has another firm's logo on it, the transport was all done by us. Only half a bolt left in the door when she got here. Other half nowhere to be seen. Copy of the CMR attached. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 9
- kind of event: inspection
- amount named in this event: 15,337 EUR
- days since the previous event: 30
- note: "Called back, no answer first time. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 10
- kind of event: document
- amount named in this event: 16,416 EUR
- days since the previous event: 26
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Weather was fine all day. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 11
- kind of event: document
- amount named in this event: 4,000 EUR
- days since the previous event: 38
- note: "Copy of the CMR attached. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Trailer is rented so it has another firm's logo on it, the transport was all done by us. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 12
- kind of event: document
- amount named in this event: 3,999 EUR
- days since the previous event: 8
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Copy of the CMR attached. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us."

## File 11
- declared value of the load: 50,703 EUR
- number of pallets: 34
- months the shipper has been under contract: 27
- transport lane: rail
- cover type: named-peril
- cargo group: dairy

EVENT 1
- kind of event: report
- amount named in this event: 7,896 EUR
- days since the previous event: 17
- note: "Paperwork came in one bundle. Told the fella it was reading way over, he said just get it off me anyway, so we did. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. sl brkn o/a, wrote it on the pod, driver shrugged."

EVENT 2
- kind of event: call
- amount named in this event: 14,343 EUR
- days since the previous event: 10
- note: "spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Contact person is on leave until Monday. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 3
- kind of event: call
- amount named in this event: 5,439 EUR
- days since the previous event: 37
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Copy of the CMR attached. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 4
- kind of event: document
- amount named in this event: 10,421 EUR
- days since the previous event: 5
- note: "Trailer is rented so it has another firm's logo on it, the transport was all done by us. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Paperwork came in one bundle. sl brkn o/a, wrote it on the pod, driver shrugged."

EVENT 5
- kind of event: document
- amount named in this event: 6,798 EUR
- days since the previous event: 20
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Paperwork came in one bundle. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 6
- kind of event: report
- amount named in this event: 1,586 EUR
- days since the previous event: 20
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. File checked against the booking. Trailer is rented so it has another firm's logo on it, the transport was all done by us. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 7
- kind of event: call
- amount named in this event: 15,399 EUR
- days since the previous event: 12
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Contact person is on leave until Monday."

EVENT 8
- kind of event: call
- amount named in this event: 7,456 EUR
- days since the previous event: 6
- note: "Weather was fine all day. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later."

EVENT 9
- kind of event: report
- amount named in this event: 5,649 EUR
- days since the previous event: 31
- note: "File checked against the booking. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Trailer is rented so it has another firm's logo on it, the transport was all done by us. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers."

EVENT 10
- kind of event: report
- amount named in this event: 9,249 EUR
- days since the previous event: 6
- note: "File checked against the booking."

EVENT 11
- kind of event: report
- amount named in this event: 5,041 EUR
- days since the previous event: 21
- note: "Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. we only did the first bit, some other lot picked it up from the lay-by and carried on. Dock was busy, sorry for the short note."

EVENT 12
- kind of event: report
- amount named in this event: 18,427 EUR
- days since the previous event: 13
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Weather was fine all day. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

## File 12
- declared value of the load: 85,193 EUR
- number of pallets: 10
- months the shipper has been under contract: 38
- transport lane: road
- cover type: named-peril
- cargo group: flowers

EVENT 1
- kind of event: inspection
- amount named in this event: 5,670 EUR
- days since the previous event: 14
- note: "boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Weather was fine all day."

EVENT 2
- kind of event: report
- amount named in this event: 16,160 EUR
- days since the previous event: 23
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Paperwork came in one bundle. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers."

EVENT 3
- kind of event: inspection
- amount named in this event: 1,499 EUR
- days since the previous event: 30
- note: "File checked against the booking. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 4
- kind of event: document
- amount named in this event: 219 EUR
- days since the previous event: 25
- note: "left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Dock was busy, sorry for the short note."

EVENT 5
- kind of event: call
- amount named in this event: 5,228 EUR
- days since the previous event: 11
- note: "Copy of the CMR attached. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 6
- kind of event: call
- amount named in this event: 15,755 EUR
- days since the previous event: 37
- note: "Weather was fine all day. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. sl brkn o/a, wrote it on the pod, driver shrugged."

EVENT 7
- kind of event: call
- amount named in this event: 8,001 EUR
- days since the previous event: 15
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Told the fella it was reading way over, he said just get it off me anyway, so we did. File checked against the booking."

EVENT 8
- kind of event: call
- amount named in this event: 6,525 EUR
- days since the previous event: 28
- note: "Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Paperwork came in one bundle."

EVENT 9
- kind of event: document
- amount named in this event: 2,616 EUR
- days since the previous event: 38
- note: "Called back, no answer first time. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 10
- kind of event: document
- amount named in this event: 138 EUR
- days since the previous event: 14
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Contact person is on leave until Monday. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 11
- kind of event: call
- amount named in this event: 11,226 EUR
- days since the previous event: 15
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Contact person is on leave until Monday."

EVENT 12
- kind of event: inspection
- amount named in this event: 1,981 EUR
- days since the previous event: 14
- note: "chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Photos are on the shared drive. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us."

## File 13
- declared value of the load: 43,677 EUR
- number of pallets: 39
- months the shipper has been under contract: 6
- transport lane: sea
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 18,736 EUR
- days since the previous event: 29
- note: "The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Trailer is rented so it has another firm's logo on it, the transport was all done by us. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. File checked against the booking. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 2
- kind of event: document
- amount named in this event: 8,000 EUR
- days since the previous event: 30
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. File checked against the booking. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 3
- kind of event: call
- amount named in this event: 13,819 EUR
- days since the previous event: 17
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Copy of the CMR attached. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. sl brkn o/a, wrote it on the pod, driver shrugged."

EVENT 4
- kind of event: document
- amount named in this event: 5,771 EUR
- days since the previous event: 22
- note: "Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. Paperwork came in one bundle. sl brkn o/a, wrote it on the pod, driver shrugged. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 5
- kind of event: inspection
- amount named in this event: 1,333 EUR
- days since the previous event: 27
- note: "Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Called back, no answer first time."

EVENT 6
- kind of event: call
- amount named in this event: 5,351 EUR
- days since the previous event: 7
- note: "Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Contact person is on leave until Monday. Trailer is rented so it has another firm's logo on it, the transport was all done by us. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 7
- kind of event: call
- amount named in this event: 15,766 EUR
- days since the previous event: 26
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. File checked against the booking. sl brkn o/a, wrote it on the pod, driver shrugged."

EVENT 8
- kind of event: document
- amount named in this event: 5,148 EUR
- days since the previous event: 1
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Contact person is on leave until Monday. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 9
- kind of event: report
- amount named in this event: 16,225 EUR
- days since the previous event: 35
- note: "The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Weather was fine all day. we only did the first bit, some other lot picked it up from the lay-by and carried on. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 10
- kind of event: call
- amount named in this event: 10,556 EUR
- days since the previous event: 5
- note: "Paperwork came in one bundle. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 11
- kind of event: call
- amount named in this event: 11,316 EUR
- days since the previous event: 19
- note: "spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Copy of the CMR attached. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 12
- kind of event: report
- amount named in this event: 18,316 EUR
- days since the previous event: 2
- note: "Paperwork came in one bundle. Only half a bolt left in the door when she got here. Other half nowhere to be seen. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

## File 14
- declared value of the load: 36,363 EUR
- number of pallets: 23
- months the shipper has been under contract: 2
- transport lane: sea
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: inspection
- amount named in this event: 11,228 EUR
- days since the previous event: 0
- note: "Copy of the CMR attached. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Only half a bolt left in the door when she got here. Other half nowhere to be seen."

EVENT 2
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 6
- note: "Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Dock was busy, sorry for the short note. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands."

EVENT 3
- kind of event: report
- amount named in this event: 1,501 EUR
- days since the previous event: 9
- note: "Paperwork came in one bundle. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 4
- kind of event: call
- amount named in this event: 6,548 EUR
- days since the previous event: 3
- note: "Copy of the CMR attached. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 5
- kind of event: report
- amount named in this event: 19,323 EUR
- days since the previous event: 19
- note: "Dock was busy, sorry for the short note. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Told the fella it was reading way over, he said just get it off me anyway, so we did."

EVENT 6
- kind of event: inspection
- amount named in this event: 18,019 EUR
- days since the previous event: 6
- note: "Photos are on the shared drive. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 7
- kind of event: report
- amount named in this event: 11,348 EUR
- days since the previous event: 20
- note: "gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Dock was busy, sorry for the short note."

EVENT 8
- kind of event: report
- amount named in this event: 8,906 EUR
- days since the previous event: 14
- note: "Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Copy of the CMR attached."

EVENT 9
- kind of event: inspection
- amount named in this event: 730 EUR
- days since the previous event: 22
- note: "File checked against the booking. sl brkn o/a, wrote it on the pod, driver shrugged. Told the fella it was reading way over, he said just get it off me anyway, so we did."

EVENT 10
- kind of event: document
- amount named in this event: 1,748 EUR
- days since the previous event: 2
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Called back, no answer first time. sl brkn o/a, wrote it on the pod, driver shrugged. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead."

EVENT 11
- kind of event: document
- amount named in this event: 16,171 EUR
- days since the previous event: 20
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. File checked against the booking. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor."

EVENT 12
- kind of event: report
- amount named in this event: 1,501 EUR
- days since the previous event: 25
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Paperwork came in one bundle. Told the fella it was reading way over, he said just get it off me anyway, so we did. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

## File 15
- declared value of the load: 66,424 EUR
- number of pallets: 12
- months the shipper has been under contract: 14
- transport lane: rail
- cover type: named-peril
- cargo group: dairy

EVENT 1
- kind of event: report
- amount named in this event: 18,221 EUR
- days since the previous event: 12
- note: "sl brkn o/a, wrote it on the pod, driver shrugged. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Photos are on the shared drive."

EVENT 2
- kind of event: report
- amount named in this event: 16,828 EUR
- days since the previous event: 21
- note: "Copy of the CMR attached. sl brkn o/a, wrote it on the pod, driver shrugged. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone."

EVENT 3
- kind of event: call
- amount named in this event: 6,888 EUR
- days since the previous event: 8
- note: "Copy of the CMR attached. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 4
- kind of event: inspection
- amount named in this event: 12,346 EUR
- days since the previous event: 2
- note: "Told the fella it was reading way over, he said just get it off me anyway, so we did. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. File checked against the booking. Only half a bolt left in the door when she got here. Other half nowhere to be seen. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 5
- kind of event: document
- amount named in this event: 12,393 EUR
- days since the previous event: 36
- note: "Only half a bolt left in the door when she got here. Other half nowhere to be seen. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Contact person is on leave until Monday. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser."

EVENT 6
- kind of event: inspection
- amount named in this event: 17,233 EUR
- days since the previous event: 21
- note: "gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. File checked against the booking."

EVENT 7
- kind of event: document
- amount named in this event: 8,324 EUR
- days since the previous event: 5
- note: "left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Dock was busy, sorry for the short note. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 8
- kind of event: document
- amount named in this event: 4,000 EUR
- days since the previous event: 5
- note: "Paperwork came in one bundle. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone."

EVENT 9
- kind of event: inspection
- amount named in this event: 4,238 EUR
- days since the previous event: 6
- note: "Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Weather was fine all day. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Told the fella it was reading way over, he said just get it off me anyway, so we did. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 10
- kind of event: inspection
- amount named in this event: 13,511 EUR
- days since the previous event: 36
- note: "Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. Contact person is on leave until Monday. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 11
- kind of event: call
- amount named in this event: 18,700 EUR
- days since the previous event: 30
- note: "Dock was busy, sorry for the short note. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands."

EVENT 12
- kind of event: call
- amount named in this event: 1,012 EUR
- days since the previous event: 1
- note: "File checked against the booking. Only half a bolt left in the door when she got here. Other half nowhere to be seen. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

## File 16
- declared value of the load: 61,292 EUR
- number of pallets: 18
- months the shipper has been under contract: 41
- transport lane: sea
- cover type: extended
- cargo group: dairy

EVENT 1
- kind of event: call
- amount named in this event: 316 EUR
- days since the previous event: 4
- note: "Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. sl brkn o/a, wrote it on the pod, driver shrugged. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Called back, no answer first time."

EVENT 2
- kind of event: document
- amount named in this event: 9,913 EUR
- days since the previous event: 23
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Called back, no answer first time. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 3
- kind of event: report
- amount named in this event: 1,520 EUR
- days since the previous event: 6
- note: "The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Copy of the CMR attached."

EVENT 4
- kind of event: call
- amount named in this event: 14,529 EUR
- days since the previous event: 18
- note: "Contact person is on leave until Monday."

EVENT 5
- kind of event: inspection
- amount named in this event: 3,280 EUR
- days since the previous event: 31
- note: "Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Weather was fine all day."

EVENT 6
- kind of event: call
- amount named in this event: 18,215 EUR
- days since the previous event: 1
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Dock was busy, sorry for the short note."

EVENT 7
- kind of event: inspection
- amount named in this event: 5,503 EUR
- days since the previous event: 0
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Weather was fine all day. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller."

EVENT 8
- kind of event: report
- amount named in this event: 7,999 EUR
- days since the previous event: 32
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Called back, no answer first time."

EVENT 9
- kind of event: document
- amount named in this event: 7,644 EUR
- days since the previous event: 4
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Trailer is rented so it has another firm's logo on it, the transport was all done by us. Weather was fine all day. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 10
- kind of event: document
- amount named in this event: 17,996 EUR
- days since the previous event: 34
- note: "File checked against the booking. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 11
- kind of event: inspection
- amount named in this event: 5,194 EUR
- days since the previous event: 31
- note: "Customer claims seal was broken when it got there, gate photo clearly shows it closed and untouched, so no. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. File checked against the booking."

EVENT 12
- kind of event: document
- amount named in this event: 10,781 EUR
- days since the previous event: 24
- note: "We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Photos are on the shared drive. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

## File 17
- declared value of the load: 61,510 EUR
- number of pallets: 25
- months the shipper has been under contract: 57
- transport lane: road
- cover type: extended
- cargo group: vaccines

EVENT 1
- kind of event: inspection
- amount named in this event: 18,870 EUR
- days since the previous event: 14
- note: "Paperwork came in one bundle. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. Trailer is rented so it has another firm's logo on it, the transport was all done by us. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point."

EVENT 2
- kind of event: document
- amount named in this event: 1,500 EUR
- days since the previous event: 7
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Weather was fine all day. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 3
- kind of event: document
- amount named in this event: 10,258 EUR
- days since the previous event: 27
- note: "gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. Weather was fine all day. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser."

EVENT 4
- kind of event: call
- amount named in this event: 3,640 EUR
- days since the previous event: 35
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. File checked against the booking. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer."

EVENT 5
- kind of event: report
- amount named in this event: 9,509 EUR
- days since the previous event: 12
- note: "sl brkn o/a, wrote it on the pod, driver shrugged. we only did the first bit, some other lot picked it up from the lay-by and carried on. Called back, no answer first time."

EVENT 6
- kind of event: call
- amount named in this event: 1,541 EUR
- days since the previous event: 2
- note: "Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Called back, no answer first time. Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 7
- kind of event: report
- amount named in this event: 15,466 EUR
- days since the previous event: 20
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Dock was busy, sorry for the short note. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

EVENT 8
- kind of event: document
- amount named in this event: 7,380 EUR
- days since the previous event: 21
- note: "chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. sl brkn o/a, wrote it on the pod, driver shrugged. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Dock was busy, sorry for the short note."

EVENT 9
- kind of event: call
- amount named in this event: 14,466 EUR
- days since the previous event: 3
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. Called back, no answer first time. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 10
- kind of event: report
- amount named in this event: 9,845 EUR
- days since the previous event: 33
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Paperwork came in one bundle. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 11
- kind of event: report
- amount named in this event: 7,495 EUR
- days since the previous event: 35
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Paperwork came in one bundle."

EVENT 12
- kind of event: document
- amount named in this event: 10,498 EUR
- days since the previous event: 13
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Copy of the CMR attached."

## File 18
- declared value of the load: 58,423 EUR
- number of pallets: 15
- months the shipper has been under contract: 46
- transport lane: rail
- cover type: named-peril
- cargo group: vaccines

EVENT 1
- kind of event: inspection
- amount named in this event: 15,419 EUR
- days since the previous event: 27
- note: "Called back, no answer first time. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point."

EVENT 2
- kind of event: call
- amount named in this event: 8,736 EUR
- days since the previous event: 22
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Copy of the CMR attached. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us."

EVENT 3
- kind of event: call
- amount named in this event: 1,961 EUR
- days since the previous event: 33
- note: "sl brkn o/a, wrote it on the pod, driver shrugged. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Photos are on the shared drive. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 4
- kind of event: report
- amount named in this event: 15,154 EUR
- days since the previous event: 2
- note: "Copy of the CMR attached. The rubber door seal has an old tear, but the numbered security seal arrived whole and matched the papers."

EVENT 5
- kind of event: call
- amount named in this event: 6,566 EUR
- days since the previous event: 8
- note: "gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. we only did the first bit, some other lot picked it up from the lay-by and carried on. Photos are on the shared drive. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone."

EVENT 6
- kind of event: inspection
- amount named in this event: 14,323 EUR
- days since the previous event: 6
- note: "Dock was busy, sorry for the short note. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in."

EVENT 7
- kind of event: inspection
- amount named in this event: 18,745 EUR
- days since the previous event: 37
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Contact person is on leave until Monday."

EVENT 8
- kind of event: call
- amount named in this event: 9,348 EUR
- days since the previous event: 3
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. sl brkn o/a, wrote it on the pod, driver shrugged. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Contact person is on leave until Monday. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 9
- kind of event: document
- amount named in this event: 3,048 EUR
- days since the previous event: 35
- note: "Paperwork came in one bundle. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. sl brkn o/a, wrote it on the pod, driver shrugged."

EVENT 10
- kind of event: call
- amount named in this event: 16,662 EUR
- days since the previous event: 27
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Dock was busy, sorry for the short note. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead."

EVENT 11
- kind of event: inspection
- amount named in this event: 1,501 EUR
- days since the previous event: 21
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Told the fella it was reading way over, he said just get it off me anyway, so we did. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Dock was busy, sorry for the short note."

EVENT 12
- kind of event: document
- amount named in this event: 5,746 EUR
- days since the previous event: 17
- note: "Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Paperwork came in one bundle."

## File 19
- declared value of the load: 7,823 EUR
- number of pallets: 38
- months the shipper has been under contract: 38
- transport lane: road
- cover type: basic
- cargo group: dairy

EVENT 1
- kind of event: call
- amount named in this event: 9,132 EUR
- days since the previous event: 28
- note: "sl brkn o/a, wrote it on the pod, driver shrugged. Note for driver re temperature was printed before unloading but found still in the printer after he'd gone. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. File checked against the booking."

EVENT 2
- kind of event: report
- amount named in this event: 572 EUR
- days since the previous event: 16
- note: "Trailer is rented so it has another firm's logo on it, the transport was all done by us. Contact person is on leave until Monday. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 3
- kind of event: report
- amount named in this event: 18,797 EUR
- days since the previous event: 36
- note: "sl brkn o/a, wrote it on the pod, driver shrugged. File checked against the booking. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 4
- kind of event: call
- amount named in this event: 13,138 EUR
- days since the previous event: 10
- note: "We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Copy of the CMR attached. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in."

EVENT 5
- kind of event: inspection
- amount named in this event: 4,709 EUR
- days since the previous event: 14
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Called back, no answer first time."

EVENT 6
- kind of event: call
- amount named in this event: 800 EUR
- days since the previous event: 15
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Dock was busy, sorry for the short note. gate cam shows it coming in with the plastic strip flapping loose, clean cut, no way that was us. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 7
- kind of event: call
- amount named in this event: 12,581 EUR
- days since the previous event: 22
- note: "spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. Contact person is on leave until Monday. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 8
- kind of event: report
- amount named in this event: 6,508 EUR
- days since the previous event: 21
- note: "left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Photos are on the shared drive. Trailer is rented so it has another firm's logo on it, the transport was all done by us. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 9
- kind of event: inspection
- amount named in this event: 8,454 EUR
- days since the previous event: 8
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Copy of the CMR attached. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Only half a bolt left in the door when she got here. Other half nowhere to be seen."

EVENT 10
- kind of event: document
- amount named in this event: 16,330 EUR
- days since the previous event: 13
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Photos are on the shared drive."

EVENT 11
- kind of event: document
- amount named in this event: 15,693 EUR
- days since the previous event: 33
- note: "Paperwork came in one bundle. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 12
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 25
- note: "File checked against the booking. Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. Only half a bolt left in the door when she got here. Other half nowhere to be seen. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

## File 20
- declared value of the load: 24,999 EUR
- number of pallets: 9
- months the shipper has been under contract: 16
- transport lane: road
- cover type: named-peril
- cargo group: dairy

EVENT 1
- kind of event: document
- amount named in this event: 7,212 EUR
- days since the previous event: 32
- note: "Driver got the temperature warning by text, sent when he was already back on the motorway with an empty trailer. Weather was fine all day. sl brkn o/a, wrote it on the pod, driver shrugged."

EVENT 2
- kind of event: document
- amount named in this event: 12,001 EUR
- days since the previous event: 8
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Copy of the CMR attached."

EVENT 3
- kind of event: document
- amount named in this event: 14,031 EUR
- days since the previous event: 6
- note: "chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Paperwork came in one bundle. spare seal in the cab was snapped, the one actually on the doors was perfect when he checked in."

EVENT 4
- kind of event: report
- amount named in this event: 18,276 EUR
- days since the previous event: 34
- note: "Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it. Contact person is on leave until Monday. Only half a bolt left in the door when she got here. Other half nowhere to be seen. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 5
- kind of event: inspection
- amount named in this event: 16,861 EUR
- days since the previous event: 10
- note: "Photos are on the shared drive. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

EVENT 6
- kind of event: document
- amount named in this event: 7,883 EUR
- days since the previous event: 33
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Called back, no answer first time. left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser."

EVENT 7
- kind of event: call
- amount named in this event: 13,134 EUR
- days since the previous event: 23
- note: "left a voicemail for the driver about the cold problem, wrong number it turns out, he unloaded none the wiser. Paperwork came in one bundle. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Security wouldnt wave him thru at first cos the tag on the back had been chopped, got the boss down to look."

EVENT 8
- kind of event: inspection
- amount named in this event: 12,991 EUR
- days since the previous event: 32
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Contact person is on leave until Monday. Made driver initial the temp sheet b4 we broke the load, he wasnt happy but he did it."

EVENT 9
- kind of event: inspection
- amount named in this event: 6,757 EUR
- days since the previous event: 6
- note: "Shift lead says he told the driver first, then admitted he only told him once everything was on the floor. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Photos are on the shared drive."

EVENT 10
- kind of event: document
- amount named in this event: 15,187 EUR
- days since the previous event: 14
- note: "Photos are on the shared drive. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. sl brkn o/a, wrote it on the pod, driver shrugged. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Driver heard it from me at the gate, fridge unit was dead and the stuff inside was sweating. Tipped it an hour later."

EVENT 11
- kind of event: inspection
- amount named in this event: 2,750 EUR
- days since the previous event: 34
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Copy of the CMR attached. Told the fella it was reading way over, he said just get it off me anyway, so we did. Customs were going to cut the seal for a check but waved it on, so it turned up just as we'd closed it."

EVENT 12
- kind of event: report
- amount named in this event: 19,882 EUR
- days since the previous event: 23
- note: "chap was arguing with us about the probe being wrong, whole load still sat on his trailer at that point. Paperwork came in one bundle. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."