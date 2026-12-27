# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If another company handled the goods on the way, move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the transport lane is 'rail'.
2. If the number of pallets is more than 12 and this event is a 'call', stay in INTAKE and add the mark 'capped'.
3. If the file does not have the mark 'logger gap' and another company handled the goods on the way, move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is 24 or less.
4. If the file does not have the mark 'late notice' and the file does not have the mark 'capped', stay in INTAKE and add the mark 'capped'.
5. If the file has the mark 'capped' and the days since the previous event is more than 21, stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if this event is a 'call'.
6. If the file does not have the mark 'late notice' and the transport lane is 'rail' and the months the shipper has been under contract is 24 or less, move to LIABILITY.
7. If the months the shipper has been under contract is more than 12 and the door seal was found broken or cut on arrival, move to EVIDENCE and add the mark 'capped'. Exception: this rule does not apply if the number of pallets is 30 or less.
8. If the declared value of the load is 60,000 EUR or less, move to LIABILITY.
9. If the receiver refused to take the goods, move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the cargo group is 'vaccines'.
10. If the file does not have the mark 'repeat claimant' and the transport lane is 'road', move to COLD CHECK and add the mark 'shared fault'.
11. If the months the shipper has been under contract is 12 or less, move to EVIDENCE and add the mark 'capped'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
12. If the file does not have the mark 'logger gap' and this event is a 'inspection' and the months the shipper has been under contract is more than 12, move to EVIDENCE and add the mark 'capped'.
13. If the door seal was found broken or cut on arrival and the file does not have the mark 'late notice', move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the receiver refused to take the goods.
14. If the file does not have the mark 'shared fault' and the file does not have the mark 'repeat claimant' and the days since the previous event is more than 7, move to LIABILITY.
15. If the days since the previous event is 3 or less and the file does not have the mark 'late notice', move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the cover type is 'named-peril'.
16. In every other case, move to LIABILITY.

### State EVIDENCE
1. If the days since the previous event is 21 or less and the number of pallets is more than 30, stay in EVIDENCE and remove the mark 'logger gap'. Exception: this rule does not apply if this event is a 'inspection'.
2. If the receiver refused to take the goods, move to LIABILITY and add the mark 'repeat claimant'.
3. If the file has the mark 'shared fault' and the file does not have the mark 'logger gap', stay in EVIDENCE and remove the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'.
4. If the amount named in this event is more than 1,500 EUR and the months the shipper has been under contract is 24 or less and the file has the mark 'shared fault', move to LIABILITY and add the mark 'repeat claimant'.
5. If this event is a 'report', stay in EVIDENCE and remove the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'capped'.
6. If the temperature logger was restarted during the trip, stay in EVIDENCE and remove the mark 'logger gap'.
7. If the cover type is 'basic' and the cargo group is 'flowers', move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'call'.
8. If another company handled the goods on the way and the file has the mark 'capped', move to ON HOLD and add the mark 'repeat claimant'.
9. If the file does not have the mark 'logger gap' and the declared value of the load is 60,000 EUR or less and the door seal was found broken or cut on arrival, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'call'.
10. If the file does not have the mark 'repeat claimant', move to COLD CHECK and add the mark 'shared fault'.
11. If the file has the mark 'repeat claimant' and another company handled the goods on the way, stay in EVIDENCE and remove the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'.
12. If the door seal was found broken or cut on arrival, move to COLD CHECK and add the mark 'shared fault'.
13. If the amount named in this event is more than 12,000 EUR and the declared value of the load is more than 40,000 EUR, stay in EVIDENCE and remove the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'.
14. If the file does not have the mark 'late notice' and the amount named in this event is 4,000 EUR or less, move to ON HOLD and add the mark 'repeat claimant'.
15. In every other case, stay in EVIDENCE and remove the mark 'logger gap'.

### State COLD CHECK
1. If the number of pallets is more than 30, move to ON HOLD. Exception: this rule does not apply if the file does not have the mark 'shared fault'.
2. If the declared value of the load is more than 25,000 EUR and the file has the mark 'late notice', move to LIABILITY.
3. If the months the shipper has been under contract is 24 or less and the door seal was found broken or cut on arrival and the days since the previous event is more than 14, move to ON HOLD. Exception: this rule does not apply if the file has the mark 'shared fault'.
4. If the temperature logger was restarted during the trip and the file has the mark 'repeat claimant', move to LIABILITY.
5. If this event is a 'call' and another company handled the goods on the way, stay in COLD CHECK and add the mark 'logger gap'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
6. If the receiver refused to take the goods and the cargo group is 'vaccines' and the transport lane is 'air', move to LIABILITY.
7. If another company handled the goods on the way and this event is a 'report' and the temperature logger was restarted during the trip, move to LIABILITY. Exception: this rule does not apply if the number of pallets is 20 or less.
8. If the file has the mark 'capped', move to ON HOLD.
9. If the file has the mark 'logger gap' and another company handled the goods on the way, move to ON HOLD. Exception: this rule does not apply if this event is a 'document'.
10. If the days since the previous event is 21 or less and the temperature logger was restarted during the trip and the file does not have the mark 'repeat claimant', stay in COLD CHECK and add the mark 'logger gap'.
11. If this event is a 'call' and the file has the mark 'shared fault' and the cover type is 'basic', move to ON HOLD. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR.
12. If the months the shipper has been under contract is 12 or less and the transport lane is 'air', move to LIABILITY.
13. If the months the shipper has been under contract is more than 12 and this event is a 'document', move to ON HOLD. Exception: this rule does not apply if the amount named in this event is more than 4,000 EUR.
14. If the declared value of the load is more than 10,000 EUR, move to LIABILITY.
15. If the amount named in this event is 12,000 EUR or less and the months the shipper has been under contract is more than 36, move to ON HOLD. Exception: this rule does not apply if another company handled the goods on the way.
16. In every other case, move to LIABILITY.

### State LIABILITY
1. If the number of pallets is 30 or less and this event is a 'document', stay in LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
2. If the file does not have the mark 'late notice' and the temperature logger was restarted during the trip, stay in LIABILITY and add the mark 'late notice'.
3. If the amount named in this event is 1,500 EUR or less and the file has the mark 'capped' and this event is a 'call', move to EVIDENCE and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'.
4. If the months the shipper has been under contract is 6 or less and another company handled the goods on the way and the file has the mark 'repeat claimant', move to EVIDENCE and add the mark 'capped'.
5. If the file does not have the mark 'late notice' and the declared value of the load is more than 40,000 EUR, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'inspection'.
6. If the transport lane is 'road' and the months the shipper has been under contract is more than 24 and this event is a 'report', move to EVIDENCE and add the mark 'capped'.
7. If the file has the mark 'logger gap' and the receiver refused to take the goods, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the months the shipper has been under contract is 6 or less.
8. If the temperature logger was restarted during the trip and the file has the mark 'repeat claimant', move to ON HOLD and add the mark 'repeat claimant'.
9. If the file has the mark 'logger gap' and this event is a 'inspection', stay in LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
10. If the days since the previous event is 7 or less, move to ON HOLD and add the mark 'repeat claimant'.
11. If the file does not have the mark 'repeat claimant' and the file has the mark 'capped', stay in LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if another company handled the goods on the way.
12. If this event is a 'document' and another company handled the goods on the way and the amount named in this event is 4,000 EUR or less, move to EVIDENCE and add the mark 'capped'.
13. If this event is a 'report', move to EVIDENCE and add the mark 'capped'. Exception: this rule does not apply if the transport lane is 'road'.
14. If the temperature logger was restarted during the trip and the file has the mark 'logger gap' and the declared value of the load is more than 40,000 EUR, move to ON HOLD and add the mark 'repeat claimant'.
15. If the days since the previous event is more than 3 and the file has the mark 'late notice', move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the transport lane is 'rail'.
16. In every other case, move to ON HOLD and add the mark 'repeat claimant'.

### State ON HOLD
1. If the cargo group is 'flowers' and this event is a 'report', move to LIABILITY. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
2. If the file has the mark 'shared fault' and the declared value of the load is more than 60,000 EUR and the door seal was found broken or cut on arrival, move to EVIDENCE.
3. If the file does not have the mark 'logger gap' and the amount named in this event is 1,500 EUR or less, move to LIABILITY. Exception: this rule does not apply if the file has the mark 'shared fault'.
4. If the file does not have the mark 'repeat claimant' and this event is a 'report', move to COLD CHECK and remove the mark 'shared fault'.
5. If the months the shipper has been under contract is 24 or less and another company handled the goods on the way, move to LIABILITY. Exception: this rule does not apply if the file does not have the mark 'logger gap'.
6. If the file has the mark 'capped' and the file has the mark 'repeat claimant', stay in ON HOLD and add the mark 'logger gap'.
7. If the temperature logger was restarted during the trip, move to EVIDENCE. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR.
8. If the door seal was found broken or cut on arrival and another company handled the goods on the way, stay in ON HOLD and add the mark 'logger gap'.
9. If the file has the mark 'logger gap' and this event is a 'document', stay in ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the receiver refused to take the goods.
10. If the amount named in this event is more than 12,000 EUR, move to EVIDENCE.
11. If the file has the mark 'repeat claimant' and the file does not have the mark 'late notice', move to LIABILITY. Exception: this rule does not apply if the days since the previous event is more than 21.
12. If the file does not have the mark 'logger gap' and the number of pallets is 12 or less, move to EVIDENCE.
13. If the number of pallets is more than 5 and the days since the previous event is more than 21 and the declared value of the load is more than 60,000 EUR, stay in ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
14. If the months the shipper has been under contract is more than 12 and the file has the mark 'capped', move to COLD CHECK and remove the mark 'shared fault'.
15. If another company handled the goods on the way and the file does not have the mark 'logger gap', move to COLD CHECK and remove the mark 'shared fault'. Exception: this rule does not apply if the declared value of the load is 10,000 EUR or less.
16. In every other case, move to EVIDENCE.