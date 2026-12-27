# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the days since the previous event is more than 14 and the amount named in this event is more than 1,500 EUR, move to ON HOLD. Exception: this rule does not apply if the file does not have the mark 'logger gap'.
2. If the number of pallets is more than 5 and the declared value of the load is more than 40,000 EUR, move to EVIDENCE and add the mark 'logger gap'.
3. If the file has the mark 'capped' and this event is a 'document', move to SENIOR REVIEW and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'logger gap'.
4. If the days since the previous event is more than 7 and this event is a 'inspection', move to ON HOLD.
5. If the declared value of the load is 40,000 EUR or less, move to COLD CHECK. Exception: this rule does not apply if the file has the mark 'capped'.
6. If the months the shipper has been under contract is more than 36 and this event is a 'document', move to SENIOR REVIEW and add the mark 'shared fault'.
7. If the cargo group is 'flowers', stay in INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'capped'.
8. In every other case, move to ON HOLD.

### State EVIDENCE
1. If the days since the previous event is 21 or less, stay in EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'capped'.
2. If the amount named in this event is 1,500 EUR or less and the months the shipper has been under contract is 12 or less, stay in EVIDENCE and add the mark 'late notice'.
3. If the file has the mark 'late notice' and the door seal was found broken or cut on arrival, stay in EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if another company handled the goods on the way.
4. If the door seal was found broken or cut on arrival, stay in EVIDENCE and add the mark 'late notice'.
5. If the file does not have the mark 'shared fault' and the months the shipper has been under contract is more than 24, move to INTAKE and add the mark 'logger gap' and remove the mark 'capped'. Exception: this rule does not apply if the days since the previous event is 7 or less.
6. If the file does not have the mark 'repeat claimant' and the file has the mark 'late notice', move to INTAKE and add the mark 'logger gap' and remove the mark 'capped'.
7. If the declared value of the load is more than 40,000 EUR and the receiver refused to take the goods, stay in EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if the number of pallets is 30 or less.
8. In every other case, move to INTAKE and add the mark 'logger gap' and remove the mark 'capped'.

### State COLD CHECK
1. If part of the damaged goods has already been sold on, stay in COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'call'.
2. If the file has the mark 'shared fault' and the declared value of the load is 60,000 EUR or less, move to ON HOLD and remove the mark 'capped'.
3. If the cargo group is 'fish', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'.
4. If the receiver refused to take the goods, move to INTAKE and add the mark 'logger gap'.
5. If part of the damaged goods has already been sold on and the declared value of the load is more than 25,000 EUR, stay in COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is 20 or less.
6. If part of the damaged goods has already been sold on and this event is a 'call', move to ON HOLD and remove the mark 'capped'.
7. If the days since the previous event is more than 21 and the file does not have the mark 'late notice', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the transport lane is 'sea'.
8. In every other case, move to ON HOLD and remove the mark 'capped'.

### State SENIOR REVIEW
1. If the declared value of the load is 10,000 EUR or less, move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'shared fault'.
2. If the days since the previous event is 14 or less and this event is a 'document', move to INTAKE.
3. If the months the shipper has been under contract is more than 36, stay in SENIOR REVIEW and add the mark 'shared fault'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
4. If the file has the mark 'shared fault' and the file does not have the mark 'late notice', move to ON HOLD and add the mark 'shared fault'.
5. If part of the damaged goods has already been sold on, move to INTAKE. Exception: this rule does not apply if the cargo group is 'dairy'.
6. If the months the shipper has been under contract is 6 or less and the door seal was found broken or cut on arrival, move to ON HOLD and add the mark 'shared fault'.
7. If the file has the mark 'capped', move to INTAKE. Exception: this rule does not apply if the number of pallets is more than 5.
8. In every other case, move to ON HOLD and add the mark 'shared fault'.

### State ON HOLD
1. If the amount named in this event is 1,500 EUR or less and the number of pallets is more than 5, stay in ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the days since the previous event is more than 14.
2. If the door seal was found broken or cut on arrival, move to SENIOR REVIEW and add the mark 'capped'.
3. If the file does not have the mark 'repeat claimant' and the number of pallets is more than 5, move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on.
4. If the file has the mark 'capped', move to INTAKE and add the mark 'capped'.
5. If the file does not have the mark 'shared fault' and the file does not have the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'capped'. Exception: this rule does not apply if the amount named in this event is 8,000 EUR or less.
6. If the receiver refused to take the goods and the cargo group is 'dairy', move to SENIOR REVIEW and add the mark 'logger gap'.
7. If the file does not have the mark 'logger gap', move to SENIOR REVIEW and add the mark 'capped'. Exception: this rule does not apply if the receiver refused to take the goods.
8. In every other case, move to INTAKE and add the mark 'capped'.