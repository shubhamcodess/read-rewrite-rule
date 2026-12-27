# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'logger gap'.
2. If the file has been moved into ON HOLD at least 2 times before this event and the number of pallets is 12 or less, move to LIABILITY and add the mark 'capped' and remove the mark 'logger gap'.
3. If the driver was told about the cold problem before unloading and the file has the mark 'repeat claimant', move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
4. If the months the shipper has been under contract is 6 or less, stay in INTAKE and add the mark 'late notice'.
5. If the file has been moved into ON HOLD at least 2 times before this event, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the number of pallets is more than 30.
6. If the driver was told about the cold problem before unloading, move to ON HOLD and add the mark 'repeat claimant'.
7. If the file has been moved into ON HOLD at least 2 times before this event and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the cargo group is 'fish'.
8. In every other case, move to LIABILITY and add the mark 'capped' and remove the mark 'logger gap'.

### State EVIDENCE
1. If this event is a 'inspection', move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if the file has been moved into ON HOLD at least 2 times before this event.
2. If the file has the mark 'logger gap' and the transport lane is 'rail', move to SENIOR REVIEW.
3. If the file does not have the mark 'late notice' and this event is a 'inspection', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'capped'.
4. If another company handled the goods on the way, move to SENIOR REVIEW and add the mark 'logger gap'.
5. If the days since the previous event is more than 7, move to ON HOLD and add the mark 'shared fault' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'logger gap'.
6. If this event is a 'document', move to SENIOR REVIEW and add the mark 'logger gap'.
7. If the number of pallets is 12 or less and the running total of all event amounts so far, this one included, is more than 32,000 EUR, move to ON HOLD and add the mark 'shared fault' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
8. In every other case, move to LIABILITY.

### State LIABILITY
1. If another company handled the goods on the way, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 8,000 EUR.
2. If the transport lane is 'road' and the receiver refused to take the goods, move to SENIOR REVIEW.
3. If the temperature logger was restarted during the trip and the months the shipper has been under contract is more than 24, move to SENIOR REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
4. If the amount named in this event is 4,000 EUR or less and the file has the mark 'logger gap', stay in LIABILITY and add the mark 'shared fault'.
5. If the months the shipper has been under contract is 24 or less, move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
6. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the receiver refused to take the goods, move to SENIOR REVIEW.
7. If the months the shipper has been under contract is more than 6, stay in LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is more than 12.
8. In every other case, move to EVIDENCE and add the mark 'shared fault'.

### State SENIOR REVIEW
1. If the file has the mark 'shared fault' and the amount named in this event is more than 4,000 EUR, move to LIABILITY. Exception: this rule does not apply if this event is a 'inspection'.
2. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the driver was told about the cold problem before unloading, move to ON HOLD and add the mark 'capped'.
3. If the temperature logger was restarted during the trip and the file does not have the mark 'logger gap', move to LIABILITY. Exception: this rule does not apply if the amount named in this event is more than 4,000 EUR.
4. If the months the shipper has been under contract is 24 or less and the file has been moved into ON HOLD at least 2 times before this event, move to INTAKE and add the mark 'repeat claimant'.
5. If the file has the mark 'shared fault' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, stay in SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if the transport lane is 'air'.
6. If the file does not have the mark 'capped' and the days since the previous event is more than 21, move to INTAKE and add the mark 'repeat claimant'.
7. If the months the shipper has been under contract is more than 24 and the running total of all event amounts so far, this one included, is more than 16,000 EUR, move to LIABILITY. Exception: this rule does not apply if the file has been moved into ON HOLD at least 3 times before this event.
8. In every other case, stay in SENIOR REVIEW and add the mark 'logger gap'.

### State ON HOLD
1. If this event is a 'report', move to EVIDENCE. Exception: this rule does not apply if the temperature logger was restarted during the trip.
2. If the driver was told about the cold problem before unloading and the file has the mark 'logger gap', move to LIABILITY and add the mark 'repeat claimant'.
3. If the file has been moved into ON HOLD at least 2 times before this event and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less.
4. If the running total of all event amounts so far, this one included, is more than 16,000 EUR and this event is a 'inspection', stay in ON HOLD.
5. If the declared value of the load is more than 10,000 EUR and the transport lane is 'road', stay in ON HOLD. Exception: this rule does not apply if the number of pallets is 12 or less.
6. If this event is a 'call', stay in ON HOLD.
7. If the amount named in this event is 1,500 EUR or less and the temperature logger was restarted during the trip, move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'report'.
8. In every other case, stay in ON HOLD.