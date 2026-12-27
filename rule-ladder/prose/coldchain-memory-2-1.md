# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file does not have the mark 'shared fault' and the file has the mark 'late notice', move to LIABILITY. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 24,000 EUR.
2. If the file has the mark 'logger gap' and the receiver refused to take the goods, move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'.
3. If the file does not have the mark 'shared fault', move to EVIDENCE and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if another company handled the goods on the way.
4. If the days since the previous event is 21 or less and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to ON HOLD and remove the mark 'capped'.
5. If the transport lane is 'sea' and another company handled the goods on the way, move to ON HOLD and remove the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is more than 24.
6. If the file does not have the mark 'late notice' and the number of pallets is more than 12, move to LIABILITY.
7. If the months the shipper has been under contract is more than 36, move to LIABILITY. Exception: this rule does not apply if this event is a 'call'.
8. In every other case, move to LIABILITY.

### State EVIDENCE
1. If the file has the mark 'capped', move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if the cover type is 'extended'.
2. If the cargo group is 'flowers', move to LIABILITY and add the mark 'repeat claimant'.
3. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and the temperature logger was restarted during the trip, move to SENIOR REVIEW and add the mark 'capped'. Exception: this rule does not apply if the amount named in this event is more than 8,000 EUR.
4. If the file has the mark 'logger gap' and the cargo group is 'vaccines', move to SENIOR REVIEW and add the mark 'capped'.
5. If the file has the mark 'logger gap' and part of the damaged goods has already been sold on, move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way.
6. If the months the shipper has been under contract is 36 or less, stay in EVIDENCE and add the mark 'logger gap'.
7. If the declared value of the load is 10,000 EUR or less, move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if the transport lane is 'air'.
8. In every other case, stay in EVIDENCE and add the mark 'logger gap'.

### State LIABILITY
1. If the cover type is 'extended' and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to SENIOR REVIEW and remove the mark 'capped'. Exception: this rule does not apply if the transport lane is 'rail'.
2. If the file has the mark 'repeat claimant' and the transport lane is 'sea', move to ON HOLD and add the mark 'late notice'.
3. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the declared value of the load is more than 10,000 EUR, move to EVIDENCE. Exception: this rule does not apply if the file has the mark 'logger gap'.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and the file has the mark 'capped', stay in LIABILITY.
5. If the file does not have the mark 'late notice', move to SENIOR REVIEW and remove the mark 'capped'. Exception: this rule does not apply if the receiver refused to take the goods.
6. If the file does not have the mark 'capped' and the cargo group is 'vaccines', move to ON HOLD and add the mark 'late notice'.
7. If the number of pallets is more than 5 and the amount named in this event is more than 12,000 EUR, move to EVIDENCE. Exception: this rule does not apply if another company handled the goods on the way.
8. In every other case, stay in LIABILITY.

### State SENIOR REVIEW
1. If the amount named in this event is 4,000 EUR or less and the receiver refused to take the goods, move to LIABILITY and add the mark 'repeat claimant' and remove the mark 'late notice'. Exception: this rule does not apply if the transport lane is 'rail'.
2. If the declared value of the load is more than 10,000 EUR and the temperature logger was restarted during the trip, move to LIABILITY and add the mark 'repeat claimant' and remove the mark 'late notice'.
3. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the receiver refused to take the goods, move to LIABILITY and add the mark 'repeat claimant' and remove the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'capped'.
4. If this event is a 'document' and the file does not have the mark 'shared fault', move to EVIDENCE and add the mark 'repeat claimant'.
5. If the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the months the shipper has been under contract is 24 or less.
6. If the days since the previous event is 7 or less, stay in SENIOR REVIEW and add the mark 'capped'.
7. If part of the damaged goods has already been sold on and the file has the mark 'capped', move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'report'.
8. In every other case, move to ON HOLD and add the mark 'repeat claimant'.

### State ON HOLD
1. If this event is a 'report' and the file does not have the mark 'shared fault', move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
2. If the declared value of the load is more than 60,000 EUR, stay in ON HOLD and add the mark 'logger gap'.
3. If the file does not have the mark 'repeat claimant' and the receiver refused to take the goods, move to EVIDENCE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'shared fault'.
4. If another company handled the goods on the way, move to INTAKE and add the mark 'late notice'.
5. If the months the shipper has been under contract is 6 or less, move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if the days since the previous event is 3 or less.
6. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and the file has the mark 'capped', move to LIABILITY.
7. If the file does not have the mark 'shared fault', stay in ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the days since the previous event is more than 3.
8. In every other case, move to INTAKE and add the mark 'late notice'.