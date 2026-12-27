# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the months the shipper has been under contract is more than 6 and the cover type is 'named-peril' and the amount named in this event is 12,000 EUR or less, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if the file has been moved into ON HOLD at least 1 time before this event. And that last point is ignored if the receiver refused to take the goods.
2. If another company handled the goods on the way and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to LIABILITY and add the mark 'late notice'.
3. If the file has the mark 'shared fault' and part of the damaged goods has already been sold on and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the number of pallets is 5 or less.
4. If the file does not have the mark 'capped' and the cargo group is 'dairy' and the receiver refused to take the goods, move to OFFER and add the mark 'shared fault'.
5. If this event is a 'document' and the file has the mark 'repeat claimant', move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the receiver refused to take the goods. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the file has been moved into ON HOLD at least 3 times before this event.
6. If the file does not have the mark 'capped' and the amount named in this event is 4,000 EUR or less and the running total of all event amounts so far, this one included, is more than 24,000 EUR, stay in INTAKE and add the mark 'capped'.
7. If the temperature logger was restarted during the trip, stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if part of the damaged goods has already been sold on. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 16,000 EUR.
8. If the receiver refused to take the goods and the file has the mark 'shared fault', move to OFFER and add the mark 'shared fault'.
9. If the file has been moved into ON HOLD at least 3 times before this event and the file has the mark 'repeat claimant', move to LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if this event is a 'inspection'.
10. If the receiver refused to take the goods and the running total of all event amounts so far, this one included, is more than 24,000 EUR, stay in INTAKE and add the mark 'capped'.
11. If part of the damaged goods has already been sold on and the amount named in this event is more than 4,000 EUR, move to LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if the cargo group is 'flowers'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the months the shipper has been under contract is more than 6.
12. If this event is a 'report' and the months the shipper has been under contract is more than 24, move to OFFER and add the mark 'shared fault'.
13. If the days since the previous event is more than 14, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file has been moved into ON HOLD at least 1 time before this event. And that last point is ignored if the cover type is 'named-peril'.
14. If the declared value of the load is more than 10,000 EUR and the file has been moved into ON HOLD at least 2 times before this event, move to OFFER and add the mark 'shared fault'.
15. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the months the shipper has been under contract is 36 or less, stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if the days since the previous event is 3 or less. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the cover type is 'basic'.
16. If this event is a 'call' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to LIABILITY and add the mark 'late notice'.
17. If the cargo group is 'dairy', stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if the declared value of the load is 60,000 EUR or less. That exception itself does not count if the days since the previous event is more than 7. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
18. If the receiver refused to take the goods and the file has the mark 'capped', move to OFFER and add the mark 'shared fault'.
19. If the number of pallets is 12 or less and the transport lane is 'rail', stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
20. If the declared value of the load is 10,000 EUR or less and this event is a 'inspection', move to LIABILITY and add the mark 'late notice'.
21. If the file does not have the mark 'capped' and the cargo group is 'flowers' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'logger gap'. That exception itself does not count if the file has the mark 'shared fault'. And that last point is ignored if the days since the previous event is 21 or less.
22. If the days since the previous event is 7 or less and the file does not have the mark 'capped', stay in INTAKE and add the mark 'capped'.
23. If the declared value of the load is 40,000 EUR or less, move to LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'shared fault'. That exception itself does not count if the transport lane is 'rail'. And that last point is ignored if part of the damaged goods has already been sold on.
24. If this event is a 'document' and the file does not have the mark 'repeat claimant', move to OFFER and add the mark 'shared fault'.
25. If the number of pallets is more than 12 and this event is a 'report', stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'late notice'. That exception itself does not count if the amount named in this event is 12,000 EUR or less. And that last point is ignored if the months the shipper has been under contract is more than 12.
26. If this event is a 'report', move to LIABILITY and add the mark 'late notice'.
27. If the file has been moved into ON HOLD at least 1 time before this event, stay in INTAKE and add the mark 'capped'.
28. If the amount named in this event is more than 1,500 EUR, move to LIABILITY and add the mark 'late notice'.
29. If the file does not have the mark 'capped', move to OFFER and add the mark 'shared fault'.
30. In every other case, stay in INTAKE and add the mark 'capped'.

### State EVIDENCE
1. If this event is a 'inspection' and the cover type is 'named-peril', move to LIABILITY. Exception: this rule does not apply if the file has been moved into ON HOLD at least 2 times before this event. That exception itself does not count if the declared value of the load is more than 25,000 EUR. And that last point is ignored if the days since the previous event is 14 or less.
2. If the file does not have the mark 'late notice' and the days since the previous event is more than 14 and the file has the mark 'shared fault', move to VALUATION.
3. If the transport lane is 'rail' and the temperature logger was restarted during the trip and the months the shipper has been under contract is 36 or less, stay in EVIDENCE. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if the file has the mark 'capped'. And that last point is ignored if another company handled the goods on the way.
4. If the months the shipper has been under contract is 6 or less and the file has the mark 'repeat claimant', move to LIABILITY.
5. If the months the shipper has been under contract is more than 36, stay in EVIDENCE. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the file has the mark 'repeat claimant'.
6. If the cover type is 'basic' and the file has the mark 'capped' and the months the shipper has been under contract is 36 or less, stay in EVIDENCE.
7. If the cargo group is 'vaccines' and this event is a 'inspection' and the file has been moved into ON HOLD at least 2 times before this event, move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the amount named in this event is 8,000 EUR or less. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if another company handled the goods on the way.
8. If the number of pallets is more than 20 and this event is a 'inspection', move to LIABILITY.
9. If the declared value of the load is 25,000 EUR or less, move to VALUATION. Exception: this rule does not apply if the number of pallets is 12 or less. That exception itself does not count if the days since the previous event is 21 or less. And that last point is ignored if the file has the mark 'late notice'.
10. If this event is a 'call', move to ON HOLD and add the mark 'repeat claimant'.
11. If another company handled the goods on the way, move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the file has the mark 'capped'. And that last point is ignored if the months the shipper has been under contract is more than 12.
12. If the cargo group is 'flowers' and the receiver refused to take the goods, move to VALUATION.
13. If the file has the mark 'capped', move to VALUATION. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if this event is a 'document'. And that last point is ignored if the file has the mark 'repeat claimant'.
14. If the file has the mark 'repeat claimant', move to LIABILITY.
15. If part of the damaged goods has already been sold on and the receiver refused to take the goods and the declared value of the load is more than 40,000 EUR, move to LIABILITY. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the file has been moved into ON HOLD at least 1 time before this event.
16. If another company handled the goods on the way, move to SENIOR REVIEW and add the mark 'late notice'.
17. If the number of pallets is 5 or less, stay in EVIDENCE. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 24,000 EUR. And that last point is ignored if this event is a 'report'.
18. If the months the shipper has been under contract is 6 or less, move to LIABILITY.
19. If the file does not have the mark 'late notice', move to LIABILITY. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the receiver refused to take the goods. And that last point is ignored if the file has the mark 'capped'.
20. If the file has the mark 'logger gap' and part of the damaged goods has already been sold on and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION.
21. If the file does not have the mark 'late notice', move to VALUATION. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the file has the mark 'shared fault'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
22. If the file does not have the mark 'shared fault' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to VALUATION.
23. If the temperature logger was restarted during the trip, stay in EVIDENCE. Exception: this rule does not apply if the file does not have the mark 'logger gap'. That exception itself does not count if the number of pallets is 12 or less. And that last point is ignored if the file has the mark 'late notice'.
24. If the file does not have the mark 'repeat claimant' and this event is a 'inspection' and the days since the previous event is more than 7, move to VALUATION.
25. If the receiver refused to take the goods and the days since the previous event is more than 3, move to LIABILITY. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the file does not have the mark 'logger gap'.
26. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and the file does not have the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice'.
27. If the temperature logger was restarted during the trip, move to LIABILITY. Exception: this rule does not apply if this event is a 'report'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 24,000 EUR. And that last point is ignored if the cargo group is 'vaccines'.
28. If the file does not have the mark 'repeat claimant' and the transport lane is 'sea', move to SENIOR REVIEW and add the mark 'late notice'.
29. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and part of the damaged goods has already been sold on, move to VALUATION. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the temperature logger was restarted during the trip.
30. If the transport lane is 'road' and the months the shipper has been under contract is 36 or less and the file does not have the mark 'repeat claimant', move to VALUATION.
31. If the days since the previous event is 14 or less, stay in EVIDENCE.
32. In every other case, stay in EVIDENCE.

### State COLD CHECK
1. If the file does not have the mark 'capped' and the amount named in this event is 1,500 EUR or less and the cargo group is 'vaccines', move to EVIDENCE. Exception: this rule does not apply if the cover type is 'named-peril'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 32,000 EUR. And that last point is ignored if the file has been moved into ON HOLD at least 1 time before this event.
2. If the temperature logger was restarted during the trip and the running total of all event amounts so far, this one included, is more than 24,000 EUR and the file has been moved into ON HOLD at least 3 times before this event, move to EVIDENCE.
3. If part of the damaged goods has already been sold on and the amount named in this event is more than 12,000 EUR, move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'report'. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the file does not have the mark 'capped'.
4. If the declared value of the load is 60,000 EUR or less and the number of pallets is more than 30, move to EVIDENCE.
5. If the transport lane is 'road' and the months the shipper has been under contract is more than 12, move to RECOVERY and add the mark 'late notice' and remove the mark 'logger gap'. Exception: this rule does not apply if the cover type is 'extended'. That exception itself does not count if the declared value of the load is 10,000 EUR or less. And that last point is ignored if the temperature logger was restarted during the trip.
6. If the transport lane is 'air' and the file does not have the mark 'capped' and the days since the previous event is 7 or less, stay in COLD CHECK and add the mark 'shared fault'.
7. If the temperature logger was restarted during the trip and the months the shipper has been under contract is more than 6, move to RECOVERY and add the mark 'late notice' and remove the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the receiver refused to take the goods.
8. If the file does not have the mark 'capped' and the file has the mark 'repeat claimant', move to RECOVERY and add the mark 'late notice' and remove the mark 'logger gap'.
9. If the amount named in this event is 12,000 EUR or less and this event is a 'report', move to INTAKE. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 32,000 EUR. And that last point is ignored if the number of pallets is more than 20.
10. If the temperature logger was restarted during the trip, stay in COLD CHECK and add the mark 'shared fault'.
11. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the cover type is 'basic', stay in COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 12. That exception itself does not count if the declared value of the load is more than 40,000 EUR. And that last point is ignored if the file has the mark 'logger gap'.
12. If the number of pallets is more than 5, move to VALUATION and add the mark 'shared fault'.
13. If the cargo group is 'dairy', move to EVIDENCE. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the days since the previous event is more than 7. And that last point is ignored if the declared value of the load is more than 25,000 EUR.
14. If the declared value of the load is 60,000 EUR or less and the file does not have the mark 'capped' and part of the damaged goods has already been sold on, move to VALUATION and add the mark 'shared fault'.
15. If the number of pallets is 30 or less, move to EVIDENCE. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if this event is a 'call'. And that last point is ignored if the file has the mark 'late notice'.
16. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the transport lane is 'sea', move to INTAKE.
17. If the file has the mark 'shared fault' and this event is a 'inspection', move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is 5 or less. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if another company handled the goods on the way.
18. If another company handled the goods on the way and the file has the mark 'late notice', stay in COLD CHECK and add the mark 'shared fault'.
19. If the file has the mark 'capped', move to EVIDENCE. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the file has the mark 'shared fault'.
20. If the declared value of the load is more than 40,000 EUR and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to EVIDENCE.
21. If the file has the mark 'late notice' and the file has the mark 'capped', move to EVIDENCE.
22. If another company handled the goods on the way, move to VALUATION and add the mark 'shared fault'.
23. If the cargo group is 'vaccines', move to VALUATION and add the mark 'shared fault'.
24. If the declared value of the load is more than 10,000 EUR, move to RECOVERY and add the mark 'late notice' and remove the mark 'logger gap'.
25. In every other case, move to INTAKE.

### State LIABILITY
1. If the temperature logger was restarted during the trip, move to COLD CHECK. Exception: this rule does not apply if the file has the mark 'capped'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the declared value of the load is more than 25,000 EUR.
2. If the file does not have the mark 'capped' and the receiver refused to take the goods and the amount named in this event is 1,500 EUR or less, move to EVIDENCE and add the mark 'repeat claimant'.
3. If the cargo group is 'dairy' and the number of pallets is more than 12 and part of the damaged goods has already been sold on, move to RECOVERY and add the mark 'shared fault'. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR. That exception itself does not count if this event is a 'inspection'. And that last point is ignored if the receiver refused to take the goods.
4. If the file has the mark 'logger gap' and the file has been moved into ON HOLD at least 2 times before this event, stay in LIABILITY.
5. If the declared value of the load is 40,000 EUR or less and the file does not have the mark 'logger gap' and this event is a 'report', stay in LIABILITY. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 32,000 EUR. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the temperature logger was restarted during the trip.
6. If the file has the mark 'repeat claimant' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to COLD CHECK.
7. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has been moved into ON HOLD at least 2 times before this event, stay in LIABILITY. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file does not have the mark 'logger gap'. And that last point is ignored if the file has the mark 'capped'.
8. If the file has the mark 'capped', stay in LIABILITY.
9. If the days since the previous event is 21 or less and the transport lane is 'sea', move to RECOVERY and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is more than 12. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 32,000 EUR. And that last point is ignored if the amount named in this event is more than 4,000 EUR.
10. If the declared value of the load is more than 60,000 EUR, move to RECOVERY and add the mark 'shared fault'.
11. If the running total of all event amounts so far, this one included, is more than 24,000 EUR, stay in LIABILITY. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'. That exception itself does not count if the declared value of the load is more than 40,000 EUR. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
12. If this event is a 'report', move to COLD CHECK.
13. If the file does not have the mark 'capped' and this event is a 'document', move to EVIDENCE and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the amount named in this event is more than 8,000 EUR. And that last point is ignored if the months the shipper has been under contract is more than 36.
14. If the file has the mark 'late notice' and the amount named in this event is more than 1,500 EUR, move to RECOVERY and add the mark 'shared fault'.
15. If the number of pallets is 20 or less and this event is a 'document', move to ON HOLD and add the mark 'shared fault'.
16. If the file has been moved into ON HOLD at least 1 time before this event and this event is a 'call', move to EVIDENCE and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the file has the mark 'late notice'.
17. If the file does not have the mark 'logger gap', move to RECOVERY and add the mark 'shared fault'.
18. If the cargo group is 'fish', move to RECOVERY and add the mark 'shared fault'.
19. If the days since the previous event is more than 14, move to EVIDENCE and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 6. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
20. If the number of pallets is more than 20, move to ON HOLD and add the mark 'shared fault'.
21. If the amount named in this event is 8,000 EUR or less, stay in LIABILITY.
22. If the days since the previous event is more than 21 and the months the shipper has been under contract is more than 36, move to COLD CHECK.
23. If the cargo group is 'dairy' and part of the damaged goods has already been sold on, move to RECOVERY and add the mark 'shared fault'.
24. If another company handled the goods on the way, move to RECOVERY and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is 5 or less.
25. If the file has the mark 'logger gap', stay in LIABILITY.
26. In every other case, move to ON HOLD and add the mark 'shared fault'.

### State VALUATION
1. If the file has the mark 'shared fault' and the declared value of the load is more than 60,000 EUR, move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the receiver refused to take the goods.
2. If the file has the mark 'shared fault' and the days since the previous event is 7 or less and the file does not have the mark 'logger gap', move to RECOVERY.
3. If the transport lane is 'road' and this event is a 'report', stay in VALUATION and add the mark 'late notice'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 32,000 EUR. That exception itself does not count if the temperature logger was restarted during the trip. And that last point is ignored if the file does not have the mark 'late notice'.
4. If the file has the mark 'capped' and another company handled the goods on the way, move to INTAKE and add the mark 'late notice'.
5. If this event is a 'report', move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the declared value of the load is more than 40,000 EUR. And that last point is ignored if part of the damaged goods has already been sold on.
6. If this event is a 'inspection' and the file does not have the mark 'shared fault', move to ON HOLD and add the mark 'capped'.
7. If the file has the mark 'capped' and the file has the mark 'late notice', stay in VALUATION and add the mark 'late notice'. Exception: this rule does not apply if the receiver refused to take the goods. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 32,000 EUR. And that last point is ignored if the months the shipper has been under contract is 6 or less.
8. If the number of pallets is more than 20 and the months the shipper has been under contract is more than 6 and the transport lane is 'air', move to RECOVERY.
9. If the number of pallets is more than 5 and this event is a 'call', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the days since the previous event is more than 3. And that last point is ignored if the file has the mark 'capped'.
10. If the file has been moved into ON HOLD at least 2 times before this event and the file has the mark 'capped', move to SENIOR REVIEW and add the mark 'logger gap'.
11. If the cargo group is 'dairy' and the file has the mark 'repeat claimant' and the number of pallets is 12 or less, move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the file has the mark 'late notice'.
12. If the months the shipper has been under contract is more than 12 and this event is a 'call', move to INTAKE and add the mark 'late notice'.
13. If the file has the mark 'capped' and the file has the mark 'shared fault', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR. That exception itself does not count if this event is a 'inspection'. And that last point is ignored if the file does not have the mark 'late notice'.
14. If the months the shipper has been under contract is 36 or less and the file does not have the mark 'late notice' and the cover type is 'named-peril', move to RECOVERY.
15. If the cargo group is 'dairy' and this event is a 'document', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the number of pallets is 30 or less. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 24,000 EUR. And that last point is ignored if the file does not have the mark 'logger gap'.
16. If the cargo group is 'vaccines' and the file does not have the mark 'shared fault', move to INTAKE and add the mark 'late notice'.
17. If the file does not have the mark 'logger gap' and the running total of all event amounts so far, this one included, is more than 16,000 EUR and the file has the mark 'shared fault', stay in VALUATION and add the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'. That exception itself does not count if this event is a 'inspection'. And that last point is ignored if the days since the previous event is more than 21.
18. If the transport lane is 'air', move to ON HOLD and add the mark 'capped'.
19. If the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if this event is a 'inspection'. And that last point is ignored if the number of pallets is 30 or less.
20. If the file has the mark 'shared fault' and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'logger gap'.
21. If the transport lane is 'road' and part of the damaged goods has already been sold on and the file has the mark 'shared fault', move to RECOVERY. Exception: this rule does not apply if the file has been moved into ON HOLD at least 3 times before this event. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the file does not have the mark 'repeat claimant'.
22. If part of the damaged goods has already been sold on and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to SENIOR REVIEW and add the mark 'logger gap'.
23. If the months the shipper has been under contract is more than 12 and the temperature logger was restarted during the trip, move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if the number of pallets is 12 or less.
24. If the file has the mark 'repeat claimant', stay in VALUATION and add the mark 'late notice'.
25. If the amount named in this event is more than 1,500 EUR and the file does not have the mark 'capped', move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the file has been moved into ON HOLD at least 2 times before this event. And that last point is ignored if the receiver refused to take the goods.
26. If the file does not have the mark 'capped', move to RECOVERY.
27. If the file has the mark 'shared fault', move to ON HOLD and add the mark 'capped'.
28. In every other case, move to ON HOLD and add the mark 'capped'.

### State SENIOR REVIEW
1. If part of the damaged goods has already been sold on and the file does not have the mark 'capped' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the receiver refused to take the goods. That exception itself does not count if the file has been moved into ON HOLD at least 2 times before this event. And that last point is ignored if the number of pallets is 12 or less.
2. If the amount named in this event is 1,500 EUR or less, move to LIABILITY and remove the mark 'capped'.
3. If the file has the mark 'shared fault' and the file has the mark 'capped', move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the receiver refused to take the goods. And that last point is ignored if the months the shipper has been under contract is 12 or less.
4. If this event is a 'call', stay in SENIOR REVIEW and add the mark 'late notice'.
5. If the months the shipper has been under contract is 24 or less and the number of pallets is 30 or less, move to LIABILITY and remove the mark 'capped'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if this event is a 'document'.
6. If part of the damaged goods has already been sold on and the file has the mark 'logger gap' and the transport lane is 'air', move to LIABILITY and remove the mark 'capped'.
7. If the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to LIABILITY and remove the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is more than 6. That exception itself does not count if the file does not have the mark 'logger gap'. And that last point is ignored if the cargo group is 'fish'.
8. If the cover type is 'extended', move to VALUATION and add the mark 'capped'.
9. If the number of pallets is more than 30 and the months the shipper has been under contract is more than 12, move to LIABILITY and remove the mark 'capped'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
10. If the declared value of the load is more than 60,000 EUR and this event is a 'inspection', move to VALUATION and add the mark 'capped'.
11. If the amount named in this event is 8,000 EUR or less, move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the cargo group is 'vaccines'. And that last point is ignored if the transport lane is 'rail'.
12. If the amount named in this event is more than 4,000 EUR and the file has the mark 'late notice' and the file does not have the mark 'shared fault', stay in SENIOR REVIEW and add the mark 'late notice'.
13. If the receiver refused to take the goods and the file has the mark 'late notice' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to LIABILITY and remove the mark 'capped'. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if the file has been moved into ON HOLD at least 2 times before this event. And that last point is ignored if the file does not have the mark 'repeat claimant'.
14. If the file has the mark 'late notice' and the declared value of the load is more than 10,000 EUR, move to LIABILITY and remove the mark 'capped'.
15. If the file has the mark 'late notice' and the amount named in this event is more than 12,000 EUR, move to LIABILITY and remove the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is 24 or less.
16. If the file does not have the mark 'repeat claimant', stay in SENIOR REVIEW and add the mark 'late notice'.
17. If the amount named in this event is more than 1,500 EUR, move to LIABILITY and remove the mark 'capped'. Exception: this rule does not apply if the file has the mark 'repeat claimant'. That exception itself does not count if the file has the mark 'capped'.
18. If the number of pallets is more than 5 and the file has the mark 'logger gap', stay in SENIOR REVIEW and add the mark 'late notice'.
19. If the file has the mark 'repeat claimant', stay in SENIOR REVIEW and add the mark 'late notice'.
20. In every other case, move to LIABILITY and remove the mark 'capped'.

### State OFFER
1. If the amount named in this event is 12,000 EUR or less and the months the shipper has been under contract is more than 24, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the declared value of the load is 10,000 EUR or less. And that last point is ignored if another company handled the goods on the way.
2. If the cover type is 'basic' and the file has the mark 'capped', stay in OFFER.
3. If part of the damaged goods has already been sold on and the receiver refused to take the goods, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'capped'. That exception itself does not count if the file has the mark 'shared fault'. And that last point is ignored if another company handled the goods on the way.
4. If the file does not have the mark 'capped' and part of the damaged goods has already been sold on and the file has the mark 'repeat claimant', stay in OFFER.
5. If the file does not have the mark 'late notice' and the number of pallets is more than 20, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if the declared value of the load is more than 25,000 EUR. And that last point is ignored if the cargo group is 'vaccines'.
6. If the temperature logger was restarted during the trip and the file does not have the mark 'capped' and this event is a 'report', stay in OFFER.
7. If the receiver refused to take the goods and the file does not have the mark 'late notice', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the declared value of the load is more than 25,000 EUR.
8. If the file does not have the mark 'capped' and the receiver refused to take the goods and the declared value of the load is 40,000 EUR or less, stay in OFFER.
9. If this event is a 'report' and the temperature logger was restarted during the trip, move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the amount named in this event is 4,000 EUR or less. And that last point is ignored if the months the shipper has been under contract is more than 36.
10. If this event is a 'call' and the file does not have the mark 'capped' and the cargo group is 'dairy', move to EVIDENCE and add the mark 'shared fault'.
11. If another company handled the goods on the way and the file has the mark 'repeat claimant', move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is more than 12. That exception itself does not count if the file has the mark 'shared fault'. And that last point is ignored if the temperature logger was restarted during the trip.
12. If the file has the mark 'late notice' and the number of pallets is 5 or less and the file has been moved into ON HOLD at least 2 times before this event, stay in OFFER.
13. If the transport lane is 'rail', move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the receiver refused to take the goods. And that last point is ignored if the days since the previous event is more than 7.
14. If the transport lane is 'rail' and the number of pallets is 20 or less and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to LIABILITY and add the mark 'logger gap'.
15. If the days since the previous event is 14 or less and the months the shipper has been under contract is 36 or less and the declared value of the load is more than 25,000 EUR, stay in OFFER. Exception: this rule does not apply if the cargo group is 'vaccines'. That exception itself does not count if the file does not have the mark 'late notice'. And that last point is ignored if this event is a 'report'.
16. If the file has been moved into ON HOLD at least 2 times before this event, move to EVIDENCE and add the mark 'shared fault'.
17. If part of the damaged goods has already been sold on, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if the temperature logger was restarted during the trip.
18. If the number of pallets is 5 or less and the file has the mark 'capped', move to LIABILITY and add the mark 'logger gap'.
19. If the declared value of the load is 25,000 EUR or less, stay in OFFER. Exception: this rule does not apply if the cover type is 'basic'. That exception itself does not count if the file does not have the mark 'late notice'. And that last point is ignored if the months the shipper has been under contract is 24 or less.
20. If the file has the mark 'logger gap' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to EVIDENCE and add the mark 'shared fault'.
21. If the receiver refused to take the goods and the amount named in this event is more than 1,500 EUR and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is more than 5. That exception itself does not count if the file does not have the mark 'late notice'. And that last point is ignored if the temperature logger was restarted during the trip.
22. If the file does not have the mark 'capped' and the file has been moved into ON HOLD at least 1 time before this event, stay in OFFER.
23. If part of the damaged goods has already been sold on, move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less. That exception itself does not count if the number of pallets is more than 5. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 16,000 EUR.
24. If the temperature logger was restarted during the trip and the declared value of the load is 40,000 EUR or less and the file has the mark 'capped', move to LIABILITY and add the mark 'logger gap'.
25. If the number of pallets is more than 5 and the months the shipper has been under contract is more than 6 and part of the damaged goods has already been sold on, move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 32,000 EUR. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if this event is a 'inspection'.
26. If the number of pallets is more than 12, stay in OFFER.
27. If the number of pallets is 30 or less and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR. That exception itself does not count if the months the shipper has been under contract is 24 or less. And that last point is ignored if the receiver refused to take the goods.
28. If the months the shipper has been under contract is more than 24 and the transport lane is 'road' and this event is a 'inspection', move to EVIDENCE and add the mark 'shared fault'.
29. If the file does not have the mark 'logger gap', stay in OFFER. Exception: this rule does not apply if the file has the mark 'late notice'.
30. If the amount named in this event is 12,000 EUR or less, move to EVIDENCE and add the mark 'shared fault'.
31. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and the file does not have the mark 'logger gap' and the declared value of the load is 60,000 EUR or less, stay in OFFER.
32. In every other case, stay in OFFER.

### State RECOVERY
1. If the file does not have the mark 'logger gap' and another company handled the goods on the way, move to EVIDENCE. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR. That exception itself does not count if the file has been moved into ON HOLD at least 1 time before this event. And that last point is ignored if the declared value of the load is 40,000 EUR or less.
2. If the file has the mark 'shared fault' and this event is a 'call' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to ON HOLD and add the mark 'logger gap'.
3. If the transport lane is 'rail', move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is 20 or less. That exception itself does not count if the file has been moved into ON HOLD at least 3 times before this event. And that last point is ignored if the declared value of the load is more than 25,000 EUR.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the amount named in this event is more than 12,000 EUR and this event is a 'inspection', move to EVIDENCE.
5. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and this event is a 'document' and the file has the mark 'logger gap', stay in RECOVERY and add the mark 'repeat claimant'. Exception: this rule does not apply if the number of pallets is 12 or less. That exception itself does not count if the cargo group is 'dairy'. And that last point is ignored if another company handled the goods on the way.
6. If the number of pallets is more than 30 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, stay in RECOVERY and add the mark 'repeat claimant'.
7. If the file does not have the mark 'capped' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to EVIDENCE. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the transport lane is 'road'.
8. If the receiver refused to take the goods, move to EVIDENCE.
9. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the file has the mark 'late notice' and the declared value of the load is 10,000 EUR or less, move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if this event is a 'document'. And that last point is ignored if the file does not have the mark 'repeat claimant'.
10. If another company handled the goods on the way and the file has been moved into ON HOLD at least 2 times before this event, move to EVIDENCE.
11. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and the amount named in this event is more than 8,000 EUR, stay in RECOVERY and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if this event is a 'report'.
12. If the file does not have the mark 'shared fault' and the number of pallets is more than 5, move to EVIDENCE.
13. If the declared value of the load is 60,000 EUR or less, move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is 20 or less. That exception itself does not count if the file has the mark 'capped'. And that last point is ignored if the temperature logger was restarted during the trip.
14. If this event is a 'document', move to EVIDENCE.
15. If this event is a 'report', move to EVIDENCE. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the cargo group is 'fish'. And that last point is ignored if the days since the previous event is 14 or less.
16. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and the transport lane is 'road', move to EVIDENCE.
17. If the file has the mark 'repeat claimant', stay in RECOVERY and add the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'logger gap'. That exception itself does not count if the temperature logger was restarted during the trip. And that last point is ignored if the number of pallets is more than 12.
18. If the declared value of the load is 60,000 EUR or less and the running total of all event amounts so far, this one included, is more than 16,000 EUR, stay in RECOVERY and add the mark 'repeat claimant'.
19. If the days since the previous event is 21 or less and the file has been moved into ON HOLD at least 1 time before this event, move to EVIDENCE.
20. If the file does not have the mark 'logger gap' and part of the damaged goods has already been sold on, move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the file has been moved into ON HOLD at least 2 times before this event.
21. If another company handled the goods on the way and the cargo group is 'vaccines', move to EVIDENCE.
22. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file has the mark 'shared fault', move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'logger gap'. That exception itself does not count if the file has the mark 'capped'.
23. If the months the shipper has been under contract is more than 6 and the days since the previous event is 7 or less and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to EVIDENCE.
24. If this event is a 'inspection', move to EVIDENCE.
25. If the number of pallets is 30 or less and the temperature logger was restarted during the trip, move to ON HOLD and add the mark 'logger gap'.
26. If the file has the mark 'late notice', move to ON HOLD and add the mark 'logger gap'.
27. In every other case, move to ON HOLD and add the mark 'logger gap'.

### State ON HOLD
1. If the days since the previous event is more than 7 and the months the shipper has been under contract is more than 24 and this event is a 'inspection', move to VALUATION and remove the mark 'late notice'. Exception: this rule does not apply if the cover type is 'named-peril'. That exception itself does not count if the file has the mark 'shared fault'. And that last point is ignored if the file has been moved into ON HOLD at least 2 times before this event.
2. If the temperature logger was restarted during the trip and this event is a 'inspection' and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to VALUATION and remove the mark 'late notice'.
3. If the file does not have the mark 'capped' and the temperature logger was restarted during the trip, stay in ON HOLD and add the mark 'shared fault' and remove the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the file has been moved into ON HOLD at least 2 times before this event.
4. If the cargo group is 'flowers' and the file has the mark 'repeat claimant' and the file does not have the mark 'logger gap', move to EVIDENCE.
5. If the file has the mark 'late notice' and the cover type is 'named-peril', move to EVIDENCE. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if part of the damaged goods has already been sold on.
6. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the receiver refused to take the goods, move to EVIDENCE.
7. If the days since the previous event is 3 or less and the file does not have the mark 'shared fault', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
8. If the file has been moved into ON HOLD at least 2 times before this event and the file has the mark 'capped', move to INTAKE and add the mark 'logger gap'.
9. If this event is a 'call' and the months the shipper has been under contract is more than 12, stay in ON HOLD and add the mark 'shared fault' and remove the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'capped'. That exception itself does not count if another company handled the goods on the way. And that last point is ignored if the file does not have the mark 'shared fault'.
10. If the file has the mark 'late notice' and the declared value of the load is 60,000 EUR or less and this event is a 'report', stay in ON HOLD and add the mark 'shared fault' and remove the mark 'late notice'.
11. If the transport lane is 'sea' and this event is a 'call', move to VALUATION and remove the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'repeat claimant'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 16,000 EUR. And that last point is ignored if the file does not have the mark 'late notice'.
12. If the declared value of the load is more than 10,000 EUR and another company handled the goods on the way, move to INTAKE and add the mark 'logger gap'.
13. If another company handled the goods on the way and the days since the previous event is 21 or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'.
14. If the temperature logger was restarted during the trip and the amount named in this event is 8,000 EUR or less and part of the damaged goods has already been sold on, move to VALUATION and remove the mark 'late notice'.
15. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and the number of pallets is 12 or less, stay in ON HOLD and add the mark 'shared fault' and remove the mark 'late notice'. Exception: this rule does not apply if the cargo group is 'dairy'. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the temperature logger was restarted during the trip.
16. If the temperature logger was restarted during the trip and the declared value of the load is 40,000 EUR or less and the days since the previous event is more than 14, move to EVIDENCE.
17. If the file has the mark 'shared fault' and the cargo group is 'flowers', move to VALUATION and remove the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'. That exception itself does not count if the months the shipper has been under contract is 12 or less. And that last point is ignored if the declared value of the load is 60,000 EUR or less.
18. If the file has been moved into ON HOLD at least 2 times before this event, move to EVIDENCE.
19. If the file does not have the mark 'repeat claimant' and this event is a 'document' and the file has the mark 'shared fault', move to VALUATION and remove the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the declared value of the load is more than 10,000 EUR. And that last point is ignored if the temperature logger was restarted during the trip.
20. If the number of pallets is 20 or less, stay in ON HOLD and add the mark 'shared fault' and remove the mark 'late notice'.
21. If the file has the mark 'shared fault' and the file has the mark 'repeat claimant', move to VALUATION and remove the mark 'late notice'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 32,000 EUR. That exception itself does not count if the months the shipper has been under contract is more than 6. And that last point is ignored if the transport lane is 'sea'.
22. If another company handled the goods on the way, stay in ON HOLD and add the mark 'shared fault' and remove the mark 'late notice'.
23. If the file has the mark 'logger gap' and the file does not have the mark 'capped' and the file does not have the mark 'late notice', move to EVIDENCE. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 24,000 EUR. And that last point is ignored if the days since the previous event is 14 or less.
24. If the file has the mark 'logger gap', move to EVIDENCE.
25. If the months the shipper has been under contract is more than 12 and the file has the mark 'late notice', move to INTAKE and add the mark 'logger gap'.
26. If the amount named in this event is more than 4,000 EUR and the file has the mark 'capped', move to EVIDENCE. Exception: this rule does not apply if this event is a 'report'.
27. If the transport lane is 'road' and the file does not have the mark 'repeat claimant', move to VALUATION and remove the mark 'late notice'.
28. In every other case, move to EVIDENCE.

# FILES

## File 1
- declared value of the load: 81,214 EUR
- number of pallets: 34
- months the shipper has been under contract: 31
- transport lane: road
- cover type: extended
- cargo group: vaccines

EVENT 1
- kind of event: inspection
- amount named in this event: 3,494 EUR
- days since the previous event: 31
- note: "They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. Photos are on the shared drive. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 2
- kind of event: report
- amount named in this event: 10,194 EUR
- days since the previous event: 35
- note: "I wrote refused on the sheet by mistake, should say received, they've got the lot. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. File checked against the booking. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 3
- kind of event: report
- amount named in this event: 3,554 EUR
- days since the previous event: 33
- note: "Photos are on the shared drive. Trailer is rented so it has another firm's logo on it, the transport was all done by us. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 4
- kind of event: call
- amount named in this event: 11,052 EUR
- days since the previous event: 7
- note: "Contact person is on leave until Monday. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 5
- kind of event: call
- amount named in this event: 6,470 EUR
- days since the previous event: 3
- note: "Receiver refused to pay the freight bill, but the goods themselves were accepted and used. Called back, no answer first time. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop."

EVENT 6
- kind of event: call
- amount named in this event: 18,790 EUR
- days since the previous event: 22
- note: "goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Called back, no answer first time."

EVENT 7
- kind of event: report
- amount named in this event: 12,453 EUR
- days since the previous event: 23
- note: "Weather was fine all day. we restarted the logger in the office after delivery to get the data off, during the run nobody touched it. I wrote refused on the sheet by mistake, should say received, they've got the lot. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 8
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 31
- note: "Copy of the CMR attached. QA lady at the other end put a big red X on the paperwork and pointed at the exit. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 9
- kind of event: report
- amount named in this event: 1,500 EUR
- days since the previous event: 34
- note: "Trailer is rented so it has another firm's logo on it, the transport was all done by us. Contact person is on leave until Monday."

EVENT 10
- kind of event: report
- amount named in this event: 9,961 EUR
- days since the previous event: 10
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Called back, no answer first time. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 11
- kind of event: call
- amount named in this event: 11,314 EUR
- days since the previous event: 21
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Photos are on the shared drive. Customer said its your chicken not ours, and that was that, nothing came off the truck. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop."

EVENT 12
- kind of event: call
- amount named in this event: 2,036 EUR
- days since the previous event: 12
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Contact person is on leave until Monday. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped."

EVENT 13
- kind of event: inspection
- amount named in this event: 4,000 EUR
- days since the previous event: 19
- note: "tried them twice, second time the manager came out and said no means no, so its heading home. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. Called back, no answer first time. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 14
- kind of event: document
- amount named in this event: 894 EUR
- days since the previous event: 40
- note: "Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Copy of the CMR attached. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 15
- kind of event: report
- amount named in this event: 6,190 EUR
- days since the previous event: 22
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Contact person is on leave until Monday. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 16
- kind of event: inspection
- amount named in this event: 1,200 EUR
- days since the previous event: 1
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. I wrote refused on the sheet by mistake, should say received, they've got the lot. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. Called back, no answer first time."

EVENT 17
- kind of event: document
- amount named in this event: 12,839 EUR
- days since the previous event: 15
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Copy of the CMR attached. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop."

EVENT 18
- kind of event: inspection
- amount named in this event: 17,848 EUR
- days since the previous event: 26
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. we only did the first bit, some other lot picked it up from the lay-by and carried on. Contact person is on leave until Monday."

EVENT 19
- kind of event: document
- amount named in this event: 8,381 EUR
- days since the previous event: 14
- note: "Dock was busy, sorry for the short note. Still got the full load on, they wont have it. Where do you want me to go?? we restarted the logger in the office after delivery to get the data off, during the run nobody touched it. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 20
- kind of event: call
- amount named in this event: 13,542 EUR
- days since the previous event: 27
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Contact person is on leave until Monday."

EVENT 21
- kind of event: document
- amount named in this event: 7,013 EUR
- days since the previous event: 27
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Contact person is on leave until Monday. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up."

EVENT 22
- kind of event: inspection
- amount named in this event: 4,000 EUR
- days since the previous event: 9
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. tried them twice, second time the manager came out and said no means no, so its heading home. Dock was busy, sorry for the short note."

EVENT 23
- kind of event: inspection
- amount named in this event: 18,441 EUR
- days since the previous event: 0
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. I wrote refused on the sheet by mistake, should say received, they've got the lot. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Dock was busy, sorry for the short note."

EVENT 24
- kind of event: call
- amount named in this event: 13,315 EUR
- days since the previous event: 17
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. File checked against the booking."

EVENT 25
- kind of event: document
- amount named in this event: 10,938 EUR
- days since the previous event: 19
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Weather was fine all day. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night."

EVENT 26
- kind of event: inspection
- amount named in this event: 12,291 EUR
- days since the previous event: 39
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Paperwork came in one bundle. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening."

EVENT 27
- kind of event: inspection
- amount named in this event: 18,973 EUR
- days since the previous event: 18
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. File checked against the booking."

EVENT 28
- kind of event: inspection
- amount named in this event: 268 EUR
- days since the previous event: 9
- note: "started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. File checked against the booking. Customer said its your chicken not ours, and that was that, nothing came off the truck. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 29
- kind of event: report
- amount named in this event: 8,000 EUR
- days since the previous event: 32
- note: "Receiver refused to pay the freight bill, but the goods themselves were accepted and used. Weather was fine all day."

EVENT 30
- kind of event: document
- amount named in this event: 2,603 EUR
- days since the previous event: 14
- note: "Customer said its your chicken not ours, and that was that, nothing came off the truck. Contact person is on leave until Monday. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped."

## File 2
- declared value of the load: 51,192 EUR
- number of pallets: 21
- months the shipper has been under contract: 36
- transport lane: sea
- cover type: extended
- cargo group: vaccines

EVENT 1
- kind of event: call
- amount named in this event: 6,909 EUR
- days since the previous event: 2
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Dock was busy, sorry for the short note."

EVENT 2
- kind of event: call
- amount named in this event: 12,000 EUR
- days since the previous event: 14
- note: "Copy of the CMR attached. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. tried them twice, second time the manager came out and said no means no, so its heading home. we restarted the logger in the office after delivery to get the data off, during the run nobody touched it."

EVENT 3
- kind of event: call
- amount named in this event: 12,976 EUR
- days since the previous event: 21
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Dock was busy, sorry for the short note."

EVENT 4
- kind of event: call
- amount named in this event: 14,284 EUR
- days since the previous event: 15
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Still got the full load on, they wont have it. Where do you want me to go?? Paperwork came in one bundle."

EVENT 5
- kind of event: report
- amount named in this event: 17,368 EUR
- days since the previous event: 34
- note: "Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. QA lady at the other end put a big red X on the paperwork and pointed at the exit. Contact person is on leave until Monday. we only did the first bit, some other lot picked it up from the lay-by and carried on. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 6
- kind of event: report
- amount named in this event: 3,388 EUR
- days since the previous event: 19
- note: "File checked against the booking. we only did the first bit, some other lot picked it up from the lay-by and carried on. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. tried them twice, second time the manager came out and said no means no, so its heading home."

EVENT 7
- kind of event: report
- amount named in this event: 12,259 EUR
- days since the previous event: 34
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Dock was busy, sorry for the short note. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening."

EVENT 8
- kind of event: call
- amount named in this event: 8,612 EUR
- days since the previous event: 33
- note: "We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Called back, no answer first time. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop."

EVENT 9
- kind of event: call
- amount named in this event: 14,055 EUR
- days since the previous event: 10
- note: "Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Called back, no answer first time. Customer said its your chicken not ours, and that was that, nothing came off the truck."

EVENT 10
- kind of event: document
- amount named in this event: 6,968 EUR
- days since the previous event: 20
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Photos are on the shared drive. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Customer said its your chicken not ours, and that was that, nothing came off the truck. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night."

EVENT 11
- kind of event: report
- amount named in this event: 8,001 EUR
- days since the previous event: 21
- note: "Receiver refused to pay the freight bill, but the goods themselves were accepted and used. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. Copy of the CMR attached. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 12
- kind of event: inspection
- amount named in this event: 2,034 EUR
- days since the previous event: 6
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Called back, no answer first time. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Still got the full load on, they wont have it. Where do you want me to go?? Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 13
- kind of event: inspection
- amount named in this event: 10,380 EUR
- days since the previous event: 22
- note: "Copy of the CMR attached. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Customer said its your chicken not ours, and that was that, nothing came off the truck."

EVENT 14
- kind of event: document
- amount named in this event: 1,572 EUR
- days since the previous event: 33
- note: "Customer said its your chicken not ours, and that was that, nothing came off the truck. Called back, no answer first time. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 15
- kind of event: report
- amount named in this event: 6,275 EUR
- days since the previous event: 4
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. Dock was busy, sorry for the short note. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop."

EVENT 16
- kind of event: inspection
- amount named in this event: 13,464 EUR
- days since the previous event: 7
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Called back, no answer first time. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 17
- kind of event: inspection
- amount named in this event: 16,961 EUR
- days since the previous event: 1
- note: "Paperwork came in one bundle. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. QA lady at the other end put a big red X on the paperwork and pointed at the exit. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 18
- kind of event: call
- amount named in this event: 6,600 EUR
- days since the previous event: 27
- note: "Called back, no answer first time. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 19
- kind of event: report
- amount named in this event: 13,437 EUR
- days since the previous event: 3
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Dock was busy, sorry for the short note. Still got the full load on, they wont have it. Where do you want me to go?? ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 20
- kind of event: report
- amount named in this event: 13,195 EUR
- days since the previous event: 38
- note: "Receiver refused to pay the freight bill, but the goods themselves were accepted and used. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Dock was busy, sorry for the short note. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead."

EVENT 21
- kind of event: inspection
- amount named in this event: 6,022 EUR
- days since the previous event: 40
- note: "We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. File checked against the booking. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Customer said its your chicken not ours, and that was that, nothing came off the truck. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on."

EVENT 22
- kind of event: report
- amount named in this event: 10,538 EUR
- days since the previous event: 20
- note: "boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Copy of the CMR attached. we only did the first bit, some other lot picked it up from the lay-by and carried on. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop."

EVENT 23
- kind of event: document
- amount named in this event: 19,004 EUR
- days since the previous event: 39
- note: "Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Trailer is rented so it has another firm's logo on it, the transport was all done by us. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Paperwork came in one bundle."

EVENT 24
- kind of event: document
- amount named in this event: 12,944 EUR
- days since the previous event: 28
- note: "started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Weather was fine all day. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything."

EVENT 25
- kind of event: call
- amount named in this event: 3,471 EUR
- days since the previous event: 7
- note: "Called back, no answer first time. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 26
- kind of event: call
- amount named in this event: 17,955 EUR
- days since the previous event: 21
- note: "Customer said its your chicken not ours, and that was that, nothing came off the truck. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. File checked against the booking."

EVENT 27
- kind of event: document
- amount named in this event: 7,784 EUR
- days since the previous event: 21
- note: "Photos are on the shared drive. Still got the full load on, they wont have it. Where do you want me to go?? lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 28
- kind of event: inspection
- amount named in this event: 8,322 EUR
- days since the previous event: 14
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. I wrote refused on the sheet by mistake, should say received, they've got the lot. Dock was busy, sorry for the short note."

EVENT 29
- kind of event: call
- amount named in this event: 1,719 EUR
- days since the previous event: 6
- note: "Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Weather was fine all day. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 30
- kind of event: call
- amount named in this event: 2,459 EUR
- days since the previous event: 22
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Contact person is on leave until Monday."

## File 3
- declared value of the load: 29,443 EUR
- number of pallets: 15
- months the shipper has been under contract: 41
- transport lane: road
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: inspection
- amount named in this event: 1,880 EUR
- days since the previous event: 22
- note: "Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Copy of the CMR attached. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 2
- kind of event: report
- amount named in this event: 13,464 EUR
- days since the previous event: 36
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Dock was busy, sorry for the short note. Customer said its your chicken not ours, and that was that, nothing came off the truck. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on."

EVENT 3
- kind of event: report
- amount named in this event: 19,347 EUR
- days since the previous event: 33
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Receiver refused to pay the freight bill, but the goods themselves were accepted and used. Photos are on the shared drive. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on."

EVENT 4
- kind of event: document
- amount named in this event: 17,513 EUR
- days since the previous event: 33
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Contact person is on leave until Monday. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything."

EVENT 5
- kind of event: document
- amount named in this event: 2,900 EUR
- days since the previous event: 11
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. I wrote refused on the sheet by mistake, should say received, they've got the lot. Dock was busy, sorry for the short note. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 6
- kind of event: inspection
- amount named in this event: 8,776 EUR
- days since the previous event: 18
- note: "Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. File checked against the booking. Still got the full load on, they wont have it. Where do you want me to go?? The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 7
- kind of event: inspection
- amount named in this event: 18,701 EUR
- days since the previous event: 22
- note: "Copy of the CMR attached. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. I wrote refused on the sheet by mistake, should say received, they've got the lot. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. we restarted the logger in the office after delivery to get the data off, during the run nobody touched it."

EVENT 8
- kind of event: document
- amount named in this event: 3,307 EUR
- days since the previous event: 19
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Copy of the CMR attached. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening."

EVENT 9
- kind of event: call
- amount named in this event: 1,501 EUR
- days since the previous event: 5
- note: "Paperwork came in one bundle. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Receiver refused to pay the freight bill, but the goods themselves were accepted and used."

EVENT 10
- kind of event: inspection
- amount named in this event: 7,710 EUR
- days since the previous event: 9
- note: "goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Photos are on the shared drive."

EVENT 11
- kind of event: inspection
- amount named in this event: 4,638 EUR
- days since the previous event: 20
- note: "File checked against the booking. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. tried them twice, second time the manager came out and said no means no, so its heading home."

EVENT 12
- kind of event: document
- amount named in this event: 8,000 EUR
- days since the previous event: 9
- note: "Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. Dock was busy, sorry for the short note. we only did the first bit, some other lot picked it up from the lay-by and carried on. Customer said its your chicken not ours, and that was that, nothing came off the truck. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 13
- kind of event: report
- amount named in this event: 7,469 EUR
- days since the previous event: 2
- note: "Photos are on the shared drive. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 14
- kind of event: inspection
- amount named in this event: 17,223 EUR
- days since the previous event: 20
- note: "tried them twice, second time the manager came out and said no means no, so its heading home. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Photos are on the shared drive. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 15
- kind of event: document
- amount named in this event: 9,719 EUR
- days since the previous event: 28
- note: "Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. I wrote refused on the sheet by mistake, should say received, they've got the lot. Paperwork came in one bundle. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 16
- kind of event: inspection
- amount named in this event: 3,841 EUR
- days since the previous event: 18
- note: "Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. tried them twice, second time the manager came out and said no means no, so its heading home. Called back, no answer first time. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller."

EVENT 17
- kind of event: report
- amount named in this event: 15,486 EUR
- days since the previous event: 23
- note: "Paperwork came in one bundle. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 18
- kind of event: report
- amount named in this event: 3,731 EUR
- days since the previous event: 21
- note: "Still got the full load on, they wont have it. Where do you want me to go?? Weather was fine all day. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 19
- kind of event: document
- amount named in this event: 16,612 EUR
- days since the previous event: 20
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. QA lady at the other end put a big red X on the paperwork and pointed at the exit. Called back, no answer first time."

EVENT 20
- kind of event: report
- amount named in this event: 9,199 EUR
- days since the previous event: 30
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Paperwork came in one bundle. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on."

EVENT 21
- kind of event: document
- amount named in this event: 9,835 EUR
- days since the previous event: 28
- note: "goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. we only did the first bit, some other lot picked it up from the lay-by and carried on. Called back, no answer first time."

EVENT 22
- kind of event: report
- amount named in this event: 17,670 EUR
- days since the previous event: 18
- note: "Weather was fine all day. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop."

EVENT 23
- kind of event: report
- amount named in this event: 4,952 EUR
- days since the previous event: 5
- note: "Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. Dock was busy, sorry for the short note."

EVENT 24
- kind of event: inspection
- amount named in this event: 4,257 EUR
- days since the previous event: 13
- note: "Photos are on the shared drive. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller."

EVENT 25
- kind of event: call
- amount named in this event: 15,822 EUR
- days since the previous event: 31
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Called back, no answer first time."

EVENT 26
- kind of event: document
- amount named in this event: 15,405 EUR
- days since the previous event: 4
- note: "Receiver refused to pay the freight bill, but the goods themselves were accepted and used. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. Contact person is on leave until Monday. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 27
- kind of event: report
- amount named in this event: 18,709 EUR
- days since the previous event: 8
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Trailer is rented so it has another firm's logo on it, the transport was all done by us. Still got the full load on, they wont have it. Where do you want me to go?? File checked against the booking."

EVENT 28
- kind of event: inspection
- amount named in this event: 4,000 EUR
- days since the previous event: 29
- note: "I wrote refused on the sheet by mistake, should say received, they've got the lot. Dock was busy, sorry for the short note. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 29
- kind of event: report
- amount named in this event: 1,184 EUR
- days since the previous event: 36
- note: "Paperwork came in one bundle. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. tried them twice, second time the manager came out and said no means no, so its heading home."

EVENT 30
- kind of event: call
- amount named in this event: 4,533 EUR
- days since the previous event: 30
- note: "Called back, no answer first time. Trailer is rented so it has another firm's logo on it, the transport was all done by us. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything."

## File 4
- declared value of the load: 73,179 EUR
- number of pallets: 18
- months the shipper has been under contract: 51
- transport lane: sea
- cover type: basic
- cargo group: vaccines

EVENT 1
- kind of event: inspection
- amount named in this event: 3,125 EUR
- days since the previous event: 9
- note: "They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Weather was fine all day. I wrote refused on the sheet by mistake, should say received, they've got the lot."

EVENT 2
- kind of event: call
- amount named in this event: 13,025 EUR
- days since the previous event: 11
- note: "Contact person is on leave until Monday. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on."

EVENT 3
- kind of event: inspection
- amount named in this event: 19,408 EUR
- days since the previous event: 0
- note: "Still got the full load on, they wont have it. Where do you want me to go?? We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. File checked against the booking. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped."

EVENT 4
- kind of event: call
- amount named in this event: 129 EUR
- days since the previous event: 0
- note: "Contact person is on leave until Monday. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on."

EVENT 5
- kind of event: document
- amount named in this event: 19,405 EUR
- days since the previous event: 18
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Copy of the CMR attached."

EVENT 6
- kind of event: document
- amount named in this event: 1,500 EUR
- days since the previous event: 26
- note: "Dock was busy, sorry for the short note. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 7
- kind of event: report
- amount named in this event: 6,456 EUR
- days since the previous event: 3
- note: "File checked against the booking. Customer said its your chicken not ours, and that was that, nothing came off the truck."

EVENT 8
- kind of event: document
- amount named in this event: 4,001 EUR
- days since the previous event: 31
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Weather was fine all day. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 9
- kind of event: inspection
- amount named in this event: 14,839 EUR
- days since the previous event: 24
- note: "Called back, no answer first time. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped."

EVENT 10
- kind of event: document
- amount named in this event: 18,177 EUR
- days since the previous event: 10
- note: "Trailer is rented so it has another firm's logo on it, the transport was all done by us. Dock was busy, sorry for the short note. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop."

EVENT 11
- kind of event: call
- amount named in this event: 8,182 EUR
- days since the previous event: 34
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Photos are on the shared drive. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 12
- kind of event: inspection
- amount named in this event: 13,068 EUR
- days since the previous event: 6
- note: "Contact person is on leave until Monday. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 13
- kind of event: call
- amount named in this event: 13,782 EUR
- days since the previous event: 31
- note: "Paperwork came in one bundle. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. tried them twice, second time the manager came out and said no means no, so its heading home."

EVENT 14
- kind of event: call
- amount named in this event: 14,156 EUR
- days since the previous event: 14
- note: "Customer said its your chicken not ours, and that was that, nothing came off the truck. Weather was fine all day. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 15
- kind of event: report
- amount named in this event: 13,568 EUR
- days since the previous event: 40
- note: "They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. File checked against the booking. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 16
- kind of event: call
- amount named in this event: 5,648 EUR
- days since the previous event: 31
- note: "Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. we only did the first bit, some other lot picked it up from the lay-by and carried on. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. Paperwork came in one bundle."

EVENT 17
- kind of event: inspection
- amount named in this event: 11,197 EUR
- days since the previous event: 4
- note: "Photos are on the shared drive. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. I wrote refused on the sheet by mistake, should say received, they've got the lot. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 18
- kind of event: document
- amount named in this event: 12,862 EUR
- days since the previous event: 0
- note: "I wrote refused on the sheet by mistake, should say received, they've got the lot. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Paperwork came in one bundle."

EVENT 19
- kind of event: inspection
- amount named in this event: 8,480 EUR
- days since the previous event: 18
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. File checked against the booking."

EVENT 20
- kind of event: document
- amount named in this event: 13,416 EUR
- days since the previous event: 6
- note: "I wrote refused on the sheet by mistake, should say received, they've got the lot. Trailer is rented so it has another firm's logo on it, the transport was all done by us. Weather was fine all day. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller."

EVENT 21
- kind of event: call
- amount named in this event: 2,037 EUR
- days since the previous event: 9
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Photos are on the shared drive. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything."

EVENT 22
- kind of event: call
- amount named in this event: 8,623 EUR
- days since the previous event: 3
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Paperwork came in one bundle. Receiver refused to pay the freight bill, but the goods themselves were accepted and used."

EVENT 23
- kind of event: inspection
- amount named in this event: 8,000 EUR
- days since the previous event: 8
- note: "boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Weather was fine all day. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 24
- kind of event: report
- amount named in this event: 14,319 EUR
- days since the previous event: 3
- note: "Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Photos are on the shared drive. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller."

EVENT 25
- kind of event: call
- amount named in this event: 18,745 EUR
- days since the previous event: 18
- note: "Copy of the CMR attached. Receiver refused to pay the freight bill, but the goods themselves were accepted and used. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 26
- kind of event: inspection
- amount named in this event: 19,875 EUR
- days since the previous event: 21
- note: "Trailer is rented so it has another firm's logo on it, the transport was all done by us. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. tried them twice, second time the manager came out and said no means no, so its heading home. Photos are on the shared drive."

EVENT 27
- kind of event: document
- amount named in this event: 3,347 EUR
- days since the previous event: 35
- note: "File checked against the booking. Receiver refused to pay the freight bill, but the goods themselves were accepted and used. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped."

EVENT 28
- kind of event: report
- amount named in this event: 2,243 EUR
- days since the previous event: 3
- note: "we restarted the logger in the office after delivery to get the data off, during the run nobody touched it. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Contact person is on leave until Monday. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 29
- kind of event: report
- amount named in this event: 11,957 EUR
- days since the previous event: 11
- note: "Copy of the CMR attached. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands."

EVENT 30
- kind of event: call
- amount named in this event: 8,063 EUR
- days since the previous event: 8
- note: "Contact person is on leave until Monday. Receiver refused to pay the freight bill, but the goods themselves were accepted and used. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. we only did the first bit, some other lot picked it up from the lay-by and carried on."

## File 5
- declared value of the load: 34,928 EUR
- number of pallets: 18
- months the shipper has been under contract: 6
- transport lane: road
- cover type: basic
- cargo group: dairy

EVENT 1
- kind of event: document
- amount named in this event: 2,765 EUR
- days since the previous event: 15
- note: "Still got the full load on, they wont have it. Where do you want me to go?? Paperwork came in one bundle. we only did the first bit, some other lot picked it up from the lay-by and carried on. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 2
- kind of event: document
- amount named in this event: 17,424 EUR
- days since the previous event: 18
- note: "tried them twice, second time the manager came out and said no means no, so its heading home. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Weather was fine all day. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel."

EVENT 3
- kind of event: inspection
- amount named in this event: 6,815 EUR
- days since the previous event: 39
- note: "tried them twice, second time the manager came out and said no means no, so its heading home. Called back, no answer first time."

EVENT 4
- kind of event: document
- amount named in this event: 7,822 EUR
- days since the previous event: 14
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Customer said its your chicken not ours, and that was that, nothing came off the truck. Photos are on the shared drive."

EVENT 5
- kind of event: document
- amount named in this event: 7,327 EUR
- days since the previous event: 12
- note: "Dock was busy, sorry for the short note. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 6
- kind of event: inspection
- amount named in this event: 7,171 EUR
- days since the previous event: 0
- note: "Customer said its your chicken not ours, and that was that, nothing came off the truck. Dock was busy, sorry for the short note."

EVENT 7
- kind of event: report
- amount named in this event: 1,062 EUR
- days since the previous event: 16
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Still got the full load on, they wont have it. Where do you want me to go?? Copy of the CMR attached. we restarted the logger in the office after delivery to get the data off, during the run nobody touched it. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 8
- kind of event: document
- amount named in this event: 717 EUR
- days since the previous event: 0
- note: "Contact person is on leave until Monday. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Trailer is rented so it has another firm's logo on it, the transport was all done by us. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening."

EVENT 9
- kind of event: document
- amount named in this event: 4,000 EUR
- days since the previous event: 3
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Contact person is on leave until Monday."

EVENT 10
- kind of event: report
- amount named in this event: 2,240 EUR
- days since the previous event: 0
- note: "Weather was fine all day. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 11
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 18
- note: "Weather was fine all day. Customer said its your chicken not ours, and that was that, nothing came off the truck."

EVENT 12
- kind of event: call
- amount named in this event: 11,502 EUR
- days since the previous event: 39
- note: "started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Still got the full load on, they wont have it. Where do you want me to go?? Copy of the CMR attached. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 13
- kind of event: call
- amount named in this event: 8,373 EUR
- days since the previous event: 6
- note: "Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Weather was fine all day. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Customer said its your chicken not ours, and that was that, nothing came off the truck."

EVENT 14
- kind of event: report
- amount named in this event: 4,000 EUR
- days since the previous event: 37
- note: "Photos are on the shared drive. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left."

EVENT 15
- kind of event: report
- amount named in this event: 9,333 EUR
- days since the previous event: 35
- note: "Contact person is on leave until Monday. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Receiver refused to pay the freight bill, but the goods themselves were accepted and used."

EVENT 16
- kind of event: inspection
- amount named in this event: 3,999 EUR
- days since the previous event: 33
- note: "Receiver refused to pay the freight bill, but the goods themselves were accepted and used. Dock was busy, sorry for the short note. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 17
- kind of event: call
- amount named in this event: 4,721 EUR
- days since the previous event: 2
- note: "Weather was fine all day. Trailer is rented so it has another firm's logo on it, the transport was all done by us. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 18
- kind of event: report
- amount named in this event: 10,066 EUR
- days since the previous event: 16
- note: "started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Called back, no answer first time."

EVENT 19
- kind of event: document
- amount named in this event: 18,620 EUR
- days since the previous event: 2
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. Customer said its your chicken not ours, and that was that, nothing came off the truck. Dock was busy, sorry for the short note."

EVENT 20
- kind of event: report
- amount named in this event: 12,114 EUR
- days since the previous event: 33
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. File checked against the booking. Still got the full load on, they wont have it. Where do you want me to go?? ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 21
- kind of event: report
- amount named in this event: 12,660 EUR
- days since the previous event: 37
- note: "Contact person is on leave until Monday. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything."

EVENT 22
- kind of event: document
- amount named in this event: 10,659 EUR
- days since the previous event: 11
- note: "Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. Photos are on the shared drive. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 23
- kind of event: call
- amount named in this event: 13,425 EUR
- days since the previous event: 22
- note: "Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. QA lady at the other end put a big red X on the paperwork and pointed at the exit. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Paperwork came in one bundle."

EVENT 24
- kind of event: inspection
- amount named in this event: 4,371 EUR
- days since the previous event: 7
- note: "Paperwork came in one bundle. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening."

EVENT 25
- kind of event: inspection
- amount named in this event: 1,500 EUR
- days since the previous event: 0
- note: "started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Dock was busy, sorry for the short note. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 26
- kind of event: report
- amount named in this event: 10,259 EUR
- days since the previous event: 8
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Called back, no answer first time."

EVENT 27
- kind of event: inspection
- amount named in this event: 1,501 EUR
- days since the previous event: 15
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Copy of the CMR attached. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up."

EVENT 28
- kind of event: report
- amount named in this event: 5,595 EUR
- days since the previous event: 16
- note: "QA lady at the other end put a big red X on the paperwork and pointed at the exit. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Paperwork came in one bundle."

EVENT 29
- kind of event: report
- amount named in this event: 8,897 EUR
- days since the previous event: 14
- note: "Copy of the CMR attached. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. tried them twice, second time the manager came out and said no means no, so its heading home."

EVENT 30
- kind of event: call
- amount named in this event: 12,000 EUR
- days since the previous event: 17
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. File checked against the booking. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

## File 6
- declared value of the load: 5,307 EUR
- number of pallets: 1
- months the shipper has been under contract: 16
- transport lane: rail
- cover type: named-peril
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 11,110 EUR
- days since the previous event: 7
- note: "Still got the full load on, they wont have it. Where do you want me to go?? we only did the first bit, some other lot picked it up from the lay-by and carried on. Dock was busy, sorry for the short note."

EVENT 2
- kind of event: document
- amount named in this event: 18,490 EUR
- days since the previous event: 1
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. tried them twice, second time the manager came out and said no means no, so its heading home. Contact person is on leave until Monday."

EVENT 3
- kind of event: report
- amount named in this event: 13,609 EUR
- days since the previous event: 11
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Photos are on the shared drive."

EVENT 4
- kind of event: call
- amount named in this event: 12,308 EUR
- days since the previous event: 12
- note: "tried them twice, second time the manager came out and said no means no, so its heading home. Trailer is rented so it has another firm's logo on it, the transport was all done by us. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. Paperwork came in one bundle."

EVENT 5
- kind of event: call
- amount named in this event: 9,839 EUR
- days since the previous event: 38
- note: "started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. File checked against the booking. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 6
- kind of event: report
- amount named in this event: 4,000 EUR
- days since the previous event: 13
- note: "Still got the full load on, they wont have it. Where do you want me to go?? We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Weather was fine all day. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel."

EVENT 7
- kind of event: document
- amount named in this event: 3,482 EUR
- days since the previous event: 17
- note: "Still got the full load on, they wont have it. Where do you want me to go?? you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. File checked against the booking. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 8
- kind of event: report
- amount named in this event: 12,887 EUR
- days since the previous event: 2
- note: "Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Weather was fine all day."

EVENT 9
- kind of event: report
- amount named in this event: 4,505 EUR
- days since the previous event: 11
- note: "QA lady at the other end put a big red X on the paperwork and pointed at the exit. Dock was busy, sorry for the short note. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop."

EVENT 10
- kind of event: call
- amount named in this event: 1,546 EUR
- days since the previous event: 15
- note: "boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Photos are on the shared drive. Still got the full load on, they wont have it. Where do you want me to go??"

EVENT 11
- kind of event: report
- amount named in this event: 5,395 EUR
- days since the previous event: 2
- note: "Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. QA lady at the other end put a big red X on the paperwork and pointed at the exit. Called back, no answer first time. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 12
- kind of event: call
- amount named in this event: 13,201 EUR
- days since the previous event: 24
- note: "Receiver refused to pay the freight bill, but the goods themselves were accepted and used. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Photos are on the shared drive. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 13
- kind of event: document
- amount named in this event: 8,557 EUR
- days since the previous event: 28
- note: "goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. Copy of the CMR attached."

EVENT 14
- kind of event: report
- amount named in this event: 12,056 EUR
- days since the previous event: 14
- note: "goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. Trailer is rented so it has another firm's logo on it, the transport was all done by us. File checked against the booking. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 15
- kind of event: report
- amount named in this event: 19,852 EUR
- days since the previous event: 1
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Copy of the CMR attached. we restarted the logger in the office after delivery to get the data off, during the run nobody touched it. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 16
- kind of event: call
- amount named in this event: 3,999 EUR
- days since the previous event: 10
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. QA lady at the other end put a big red X on the paperwork and pointed at the exit. Contact person is on leave until Monday."

EVENT 17
- kind of event: document
- amount named in this event: 5,031 EUR
- days since the previous event: 10
- note: "Weather was fine all day. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 18
- kind of event: call
- amount named in this event: 9,276 EUR
- days since the previous event: 14
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. Photos are on the shared drive. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left."

EVENT 19
- kind of event: document
- amount named in this event: 1,967 EUR
- days since the previous event: 5
- note: "QA lady at the other end put a big red X on the paperwork and pointed at the exit. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Copy of the CMR attached. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop."

EVENT 20
- kind of event: call
- amount named in this event: 2,889 EUR
- days since the previous event: 7
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Contact person is on leave until Monday."

EVENT 21
- kind of event: document
- amount named in this event: 12,491 EUR
- days since the previous event: 29
- note: "Copy of the CMR attached. Customer said its your chicken not ours, and that was that, nothing came off the truck. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 22
- kind of event: document
- amount named in this event: 17,000 EUR
- days since the previous event: 13
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. Called back, no answer first time. Customer said its your chicken not ours, and that was that, nothing came off the truck."

EVENT 23
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 6
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. Dock was busy, sorry for the short note."

EVENT 24
- kind of event: inspection
- amount named in this event: 3,626 EUR
- days since the previous event: 7
- note: "I wrote refused on the sheet by mistake, should say received, they've got the lot. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Weather was fine all day."

EVENT 25
- kind of event: document
- amount named in this event: 5,205 EUR
- days since the previous event: 6
- note: "QA lady at the other end put a big red X on the paperwork and pointed at the exit. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Weather was fine all day. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night."

EVENT 26
- kind of event: inspection
- amount named in this event: 19,456 EUR
- days since the previous event: 2
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Copy of the CMR attached. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 27
- kind of event: call
- amount named in this event: 9,646 EUR
- days since the previous event: 2
- note: "Called back, no answer first time. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands."

EVENT 28
- kind of event: report
- amount named in this event: 9,625 EUR
- days since the previous event: 32
- note: "Copy of the CMR attached. I wrote refused on the sheet by mistake, should say received, they've got the lot. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 29
- kind of event: inspection
- amount named in this event: 12,682 EUR
- days since the previous event: 0
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Dock was busy, sorry for the short note."

EVENT 30
- kind of event: inspection
- amount named in this event: 3,999 EUR
- days since the previous event: 37
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. we only did the first bit, some other lot picked it up from the lay-by and carried on. File checked against the booking. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. tried them twice, second time the manager came out and said no means no, so its heading home."

## File 7
- declared value of the load: 52,798 EUR
- number of pallets: 11
- months the shipper has been under contract: 35
- transport lane: road
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: document
- amount named in this event: 11,854 EUR
- days since the previous event: 23
- note: "Dock was busy, sorry for the short note. Receiver refused to pay the freight bill, but the goods themselves were accepted and used. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 2
- kind of event: document
- amount named in this event: 6,479 EUR
- days since the previous event: 37
- note: "Receiver refused to pay the freight bill, but the goods themselves were accepted and used. Called back, no answer first time. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at."

EVENT 3
- kind of event: document
- amount named in this event: 8,324 EUR
- days since the previous event: 21
- note: "QA lady at the other end put a big red X on the paperwork and pointed at the exit. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Photos are on the shared drive."

EVENT 4
- kind of event: inspection
- amount named in this event: 589 EUR
- days since the previous event: 19
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Customer said its your chicken not ours, and that was that, nothing came off the truck. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Paperwork came in one bundle. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 5
- kind of event: call
- amount named in this event: 18,259 EUR
- days since the previous event: 11
- note: "Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Weather was fine all day."

EVENT 6
- kind of event: report
- amount named in this event: 5,412 EUR
- days since the previous event: 7
- note: "boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. Still got the full load on, they wont have it. Where do you want me to go?? we restarted the logger in the office after delivery to get the data off, during the run nobody touched it. Dock was busy, sorry for the short note."

EVENT 7
- kind of event: document
- amount named in this event: 15,760 EUR
- days since the previous event: 9
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. Copy of the CMR attached."

EVENT 8
- kind of event: report
- amount named in this event: 13,236 EUR
- days since the previous event: 29
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Dock was busy, sorry for the short note. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel."

EVENT 9
- kind of event: inspection
- amount named in this event: 19,044 EUR
- days since the previous event: 3
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Paperwork came in one bundle. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 10
- kind of event: report
- amount named in this event: 4,000 EUR
- days since the previous event: 21
- note: "Paperwork came in one bundle. QA lady at the other end put a big red X on the paperwork and pointed at the exit. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 11
- kind of event: report
- amount named in this event: 9,483 EUR
- days since the previous event: 4
- note: "I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Dock was busy, sorry for the short note. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 12
- kind of event: inspection
- amount named in this event: 6,381 EUR
- days since the previous event: 17
- note: "Weather was fine all day. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 13
- kind of event: report
- amount named in this event: 10,866 EUR
- days since the previous event: 22
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Called back, no answer first time. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 14
- kind of event: call
- amount named in this event: 1,504 EUR
- days since the previous event: 3
- note: "Photos are on the shared drive. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. we restarted the logger in the office after delivery to get the data off, during the run nobody touched it."

EVENT 15
- kind of event: call
- amount named in this event: 838 EUR
- days since the previous event: 25
- note: "QA lady at the other end put a big red X on the paperwork and pointed at the exit. Dock was busy, sorry for the short note. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands."

EVENT 16
- kind of event: call
- amount named in this event: 456 EUR
- days since the previous event: 20
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Photos are on the shared drive. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on."

EVENT 17
- kind of event: call
- amount named in this event: 17,085 EUR
- days since the previous event: 20
- note: "we only did the first bit, some other lot picked it up from the lay-by and carried on. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. Paperwork came in one bundle. QA lady at the other end put a big red X on the paperwork and pointed at the exit."

EVENT 18
- kind of event: inspection
- amount named in this event: 1,633 EUR
- days since the previous event: 6
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip. Paperwork came in one bundle."

EVENT 19
- kind of event: report
- amount named in this event: 8,000 EUR
- days since the previous event: 35
- note: "Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. Paperwork came in one bundle. boss flogged the warm yoghurts to his mate w/ the farm shop, only the top layers left for you to look at. QA lady at the other end put a big red X on the paperwork and pointed at the exit. Trailer is rented so it has another firm's logo on it, the transport was all done by us."

EVENT 20
- kind of event: report
- amount named in this event: 5,997 EUR
- days since the previous event: 9
- note: "Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. Called back, no answer first time. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder."

EVENT 21
- kind of event: call
- amount named in this event: 3,999 EUR
- days since the previous event: 40
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. File checked against the booking."

EVENT 22
- kind of event: inspection
- amount named in this event: 8,783 EUR
- days since the previous event: 5
- note: "Contact person is on leave until Monday. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Receiver refused to pay the freight bill, but the goods themselves were accepted and used."

EVENT 23
- kind of event: report
- amount named in this event: 5,418 EUR
- days since the previous event: 15
- note: "Contact person is on leave until Monday. tried them twice, second time the manager came out and said no means no, so its heading home. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night."

EVENT 24
- kind of event: report
- amount named in this event: 8,000 EUR
- days since the previous event: 36
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. tried them twice, second time the manager came out and said no means no, so its heading home. Photos are on the shared drive."

EVENT 25
- kind of event: call
- amount named in this event: 2,523 EUR
- days since the previous event: 2
- note: "you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. File checked against the booking. We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead."

EVENT 26
- kind of event: document
- amount named in this event: 13,948 EUR
- days since the previous event: 1
- note: "Dock was busy, sorry for the short note. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel."

EVENT 27
- kind of event: report
- amount named in this event: 3,053 EUR
- days since the previous event: 18
- note: "Still got the full load on, they wont have it. Where do you want me to go?? we restarted the logger in the office after delivery to get the data off, during the run nobody touched it. Dock was busy, sorry for the short note. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us."

EVENT 28
- kind of event: report
- amount named in this event: 8,834 EUR
- days since the previous event: 6
- note: "Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Weather was fine all day."

EVENT 29
- kind of event: inspection
- amount named in this event: 3,999 EUR
- days since the previous event: 25
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Customer said its your chicken not ours, and that was that, nothing came off the truck. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. Paperwork came in one bundle. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 30
- kind of event: report
- amount named in this event: 15,147 EUR
- days since the previous event: 6
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Dock was busy, sorry for the short note."

## File 8
- declared value of the load: 11,897 EUR
- number of pallets: 11
- months the shipper has been under contract: 31
- transport lane: rail
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 6,444 EUR
- days since the previous event: 29
- note: "Copy of the CMR attached. Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers."

EVENT 2
- kind of event: call
- amount named in this event: 5,905 EUR
- days since the previous event: 3
- note: "Called back, no answer first time. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening."

EVENT 3
- kind of event: call
- amount named in this event: 11,999 EUR
- days since the previous event: 33
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Copy of the CMR attached. I wrote refused on the sheet by mistake, should say received, they've got the lot."

EVENT 4
- kind of event: document
- amount named in this event: 19,953 EUR
- days since the previous event: 19
- note: "Dock was busy, sorry for the short note. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets."

EVENT 5
- kind of event: call
- amount named in this event: 12,001 EUR
- days since the previous event: 27
- note: "File checked against the booking. The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 6
- kind of event: inspection
- amount named in this event: 18,441 EUR
- days since the previous event: 32
- note: "Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. Copy of the CMR attached. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. I wrote refused on the sheet by mistake, should say received, they've got the lot."

EVENT 7
- kind of event: document
- amount named in this event: 1,385 EUR
- days since the previous event: 22
- note: "We got a quote from an outside cold store for the overnight stop, too dear, driver slept in the cab instead. Weather was fine all day."

EVENT 8
- kind of event: report
- amount named in this event: 16,868 EUR
- days since the previous event: 4
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. File checked against the booking. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. I wrote refused on the sheet by mistake, should say received, they've got the lot."

EVENT 9
- kind of event: document
- amount named in this event: 15,708 EUR
- days since the previous event: 14
- note: "The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. Paperwork came in one bundle. QA lady at the other end put a big red X on the paperwork and pointed at the exit. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least."

EVENT 10
- kind of event: document
- amount named in this event: 10,619 EUR
- days since the previous event: 38
- note: "Look at the plate on the POD, thats not one of ours, we gave that leg away cos we were short of drivers. Still got the full load on, they wont have it. Where do you want me to go?? Paperwork came in one bundle. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop."

EVENT 11
- kind of event: inspection
- amount named in this event: 12,567 EUR
- days since the previous event: 12
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. Looks like a logger reset in the middle of the graph but it's only the clock change, readings carry on. File checked against the booking."

EVENT 12
- kind of event: document
- amount named in this event: 12,067 EUR
- days since the previous event: 24
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Called back, no answer first time."

EVENT 13
- kind of event: call
- amount named in this event: 15,392 EUR
- days since the previous event: 9
- note: "lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. Called back, no answer first time. Asked if we could sell the bad ones for animal feed, vet said no way, all went in the skip."

EVENT 14
- kind of event: document
- amount named in this event: 820 EUR
- days since the previous event: 13
- note: "The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Weather was fine all day. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up."

EVENT 15
- kind of event: call
- amount named in this event: 17,269 EUR
- days since the previous event: 22
- note: "Customer said its your chicken not ours, and that was that, nothing came off the truck. Contact person is on leave until Monday. started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then."

EVENT 16
- kind of event: call
- amount named in this event: 5,555 EUR
- days since the previous event: 33
- note: "I wrote refused on the sheet by mistake, should say received, they've got the lot. Dock was busy, sorry for the short note. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 17
- kind of event: document
- amount named in this event: 4,086 EUR
- days since the previous event: 30
- note: "juice company took two boxes as free samples, didnt buy any, the whole damaged lot is still sat in the chiller. They say the logger was reset en route, the serial number they quote is from a different truck's unit, ours ran nonstop. Photos are on the shared drive. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands."

EVENT 18
- kind of event: call
- amount named in this event: 4,001 EUR
- days since the previous event: 16
- note: "Dock was busy, sorry for the short note. Still got the full load on, they wont have it. Where do you want me to go?? started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night."

EVENT 19
- kind of event: document
- amount named in this event: 13,706 EUR
- days since the previous event: 11
- note: "The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. Paperwork came in one bundle."

EVENT 20
- kind of event: inspection
- amount named in this event: 8,001 EUR
- days since the previous event: 3
- note: "ferry terminal people dragged the trailer off, plugged it in and moved the boxes about, they dont work for us. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Weather was fine all day."

EVENT 21
- kind of event: inspection
- amount named in this event: 2,624 EUR
- days since the previous event: 25
- note: "The sat nav got rebooted on the way, someone wrote logger by mistake, the logger itself never stopped. The dodgy boxes at the back? Discount shop round the corner has them on the shelf now, we got something for them at least. Copy of the CMR attached. I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us."

EVENT 22
- kind of event: document
- amount named in this event: 8,000 EUR
- days since the previous event: 12
- note: "goods in rejected the first pallet, rechecked it with a proper probe, apologised and accepted everything. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. Called back, no answer first time."

EVENT 23
- kind of event: document
- amount named in this event: 11,418 EUR
- days since the previous event: 8
- note: "Customer said its your chicken not ours, and that was that, nothing came off the truck. They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. File checked against the booking."

EVENT 24
- kind of event: document
- amount named in this event: 17,073 EUR
- days since the previous event: 25
- note: "I said another carrier had it for a bit, checked again, that was the March shipment, this one was only us. you'll be short on the count, the bruised ones were let go to a soup factory, receipt in the folder. Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Called back, no answer first time."

EVENT 25
- kind of event: document
- amount named in this event: 5,383 EUR
- days since the previous event: 4
- note: "Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. Dock was busy, sorry for the short note. lad in the cab got fed up of the alarm and wiped the box clean, then set it going again before the tunnel."

EVENT 26
- kind of event: document
- amount named in this event: 4,091 EUR
- days since the previous event: 28
- note: "Their system shows refused because the booking slot had expired, they rebooked it and took the whole load that evening. Paperwork came in one bundle. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. we only did the first bit, some other lot picked it up from the lay-by and carried on."

EVENT 27
- kind of event: inspection
- amount named in this event: 9,477 EUR
- days since the previous event: 35
- note: "started it myself at loading, by the time it got here the start time on the screen was somewhere in the middle of the night. Paperwork came in one bundle. tried them twice, second time the manager came out and said no means no, so its heading home. Got a bit back on the worst of it, pet food outfit came with a van and settled up on the spot."

EVENT 28
- kind of event: inspection
- amount named in this event: 14,083 EUR
- days since the previous event: 4
- note: "They claim a third party reloaded it at the port, terminal log shows it never left our trailer or our driver's hands. tried them twice, second time the manager came out and said no means no, so its heading home. Funny that the counter says 1 again right after his lunch break, it was in the thousands when he parked up. I put 'sold' on the stock sheet for the damaged cases, my mistake, should read 'on hold', none have left. File checked against the booking."

EVENT 29
- kind of event: inspection
- amount named in this event: 8,000 EUR
- days since the previous event: 19
- note: "Ask the agency haulier what happened after the swap at the depot, it was on their wagon by then. we restarted the logger in the office after delivery to get the data off, during the run nobody touched it. The trader says he bought some of the damaged goods off us, he didn't, his invoice is for empty pallets. QA lady at the other end put a big red X on the paperwork and pointed at the exit. Copy of the CMR attached."

EVENT 30
- kind of event: inspection
- amount named in this event: 2,231 EUR
- days since the previous event: 34
- note: "I wrote refused on the sheet by mistake, should say received, they've got the lot. Graph only covers the second half. Driver reckons the screen froze so he turned the little box off and on at the truck stop. Photos are on the shared drive."