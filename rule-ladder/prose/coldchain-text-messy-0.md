# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If this event is a 'document', stay in INTAKE. Exception: this rule does not apply if part of the damaged goods has already been sold on.
2. If the cover type is 'basic', move to COLD CHECK.
3. If the cargo group is 'vaccines' and the file has the mark 'capped', move to EVIDENCE and add the mark 'repeat claimant'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
4. If this event is a 'inspection' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'repeat claimant'.
5. If the file does not have the mark 'late notice' and this event is a 'report', move to COLD CHECK. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
6. If the file has the mark 'repeat claimant' and the receiver refused to take the goods, move to COLD CHECK.
7. If the number of pallets is more than 12 and the days since the previous event is 21 or less, stay in INTAKE. Exception: this rule does not apply if the declared value of the load is more than 40,000 EUR.
8. In every other case, stay in INTAKE.

### State EVIDENCE
1. If the driver was told about the cold problem before unloading, move to LIABILITY. Exception: this rule does not apply if the file does not have the mark 'capped'.
2. If the amount named in this event is 12,000 EUR or less and the door seal was found broken or cut on arrival, move to COLD CHECK and add the mark 'repeat claimant'.
3. If the declared value of the load is more than 25,000 EUR and the file does not have the mark 'shared fault', move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the file has the mark 'capped'.
4. If the months the shipper has been under contract is more than 36, move to INTAKE and add the mark 'capped'.
5. If the number of pallets is more than 12 and the months the shipper has been under contract is 6 or less, stay in EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if the cover type is 'basic'.
6. If the declared value of the load is more than 40,000 EUR, move to ON HOLD.
7. If part of the damaged goods has already been sold on, move to COLD CHECK and add the mark 'repeat claimant'. Exception: this rule does not apply if the receiver refused to take the goods.
8. In every other case, move to COLD CHECK and add the mark 'repeat claimant'.

### State COLD CHECK
1. If the months the shipper has been under contract is 24 or less and the number of pallets is more than 30, move to LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'report'.
2. If the declared value of the load is more than 60,000 EUR, move to LIABILITY and add the mark 'late notice'.
3. If the file has the mark 'repeat claimant' and the door seal was found broken or cut on arrival, stay in COLD CHECK. Exception: this rule does not apply if the cargo group is 'flowers'.
4. If the amount named in this event is more than 4,000 EUR and the file does not have the mark 'repeat claimant', move to EVIDENCE.
5. If the receiver refused to take the goods and the amount named in this event is 4,000 EUR or less, stay in COLD CHECK. Exception: this rule does not apply if the cargo group is 'flowers'.
6. If the days since the previous event is 3 or less and the file does not have the mark 'logger gap', move to INTAKE and add the mark 'shared fault'.
7. If the file has the mark 'repeat claimant', stay in COLD CHECK. Exception: this rule does not apply if the receiver refused to take the goods.
8. In every other case, move to LIABILITY and add the mark 'late notice'.

### State LIABILITY
1. If the receiver refused to take the goods and the amount named in this event is more than 8,000 EUR, stay in LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the days since the previous event is 3 or less.
2. If the declared value of the load is 25,000 EUR or less and the amount named in this event is 4,000 EUR or less, move to ON HOLD.
3. If the receiver refused to take the goods, move to ON HOLD. Exception: this rule does not apply if the file has the mark 'shared fault'.
4. If the door seal was found broken or cut on arrival and this event is a 'report', stay in LIABILITY and add the mark 'logger gap'.
5. If the door seal was found broken or cut on arrival, move to ON HOLD. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
6. If the file does not have the mark 'repeat claimant' and the receiver refused to take the goods, move to COLD CHECK and add the mark 'capped'.
7. If this event is a 'report' and the file has the mark 'repeat claimant', move to ON HOLD. Exception: this rule does not apply if the transport lane is 'rail'.
8. In every other case, move to COLD CHECK and add the mark 'capped'.

### State ON HOLD
1. If the file has the mark 'late notice' and the file does not have the mark 'capped', move to LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is more than 5.
2. If the number of pallets is 30 or less and the cover type is 'basic', move to LIABILITY and add the mark 'shared fault'.
3. If the door seal was found broken or cut on arrival and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 7.
4. If the file has the mark 'capped' and the declared value of the load is 60,000 EUR or less, move to COLD CHECK and remove the mark 'repeat claimant'.
5. If part of the damaged goods has already been sold on and the file does not have the mark 'logger gap', move to LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the receiver refused to take the goods.
6. If the number of pallets is 12 or less and part of the damaged goods has already been sold on, move to LIABILITY and add the mark 'shared fault'.
7. If the declared value of the load is more than 10,000 EUR and the driver was told about the cold problem before unloading, move to COLD CHECK and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'capped'.
8. In every other case, stay in ON HOLD.