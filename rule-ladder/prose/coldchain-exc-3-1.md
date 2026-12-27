# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file has the mark 'late notice', stay in INTAKE. Exception: this rule does not apply if the number of pallets is 12 or less. That exception itself does not count if the months the shipper has been under contract is more than 24. And that last point is ignored if the file has the mark 'capped'.
2. If the cover type is 'basic', move to OFFER.
3. If the days since the previous event is 21 or less and the file has the mark 'late notice', move to OFFER. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if the cover type is 'named-peril'. And that last point is ignored if the amount named in this event is more than 4,000 EUR.
4. If the file has the mark 'capped' and the cover type is 'named-peril', move to OFFER and add the mark 'capped'.
5. If the days since the previous event is more than 3 and this event is a 'call', move to OFFER. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the cargo group is 'flowers'. And that last point is ignored if the receiver refused to take the goods.
6. If the file has the mark 'late notice', move to ON HOLD and remove the mark 'repeat claimant'.
7. If the amount named in this event is more than 4,000 EUR, stay in INTAKE. Exception: this rule does not apply if the cargo group is 'dairy'. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if the number of pallets is 30 or less.
8. In every other case, move to OFFER.

### State EVIDENCE
1. If the cargo group is 'vaccines' and the file has the mark 'capped', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if the amount named in this event is more than 8,000 EUR. And that last point is ignored if the days since the previous event is 21 or less.
2. If this event is a 'document' and the amount named in this event is more than 8,000 EUR, stay in EVIDENCE and add the mark 'capped'.
3. If the driver was told about the cold problem before unloading, move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the cover type is 'named-peril'. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
4. If this event is a 'call', move to INTAKE and add the mark 'repeat claimant'.
5. If the number of pallets is 30 or less and the file has the mark 'capped', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is more than 6. That exception itself does not count if the cargo group is 'dairy'. And that last point is ignored if the amount named in this event is more than 8,000 EUR.
6. If the cover type is 'named-peril', move to INTAKE and add the mark 'repeat claimant'.
7. If the file has the mark 'late notice', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the amount named in this event is more than 12,000 EUR. That exception itself does not count if this event is a 'inspection'. And that last point is ignored if the file has the mark 'shared fault'.
8. In every other case, move to INTAKE and add the mark 'repeat claimant'.

### State COLD CHECK
1. If the days since the previous event is 14 or less, stay in COLD CHECK. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR. That exception itself does not count if the file does not have the mark 'late notice'. And that last point is ignored if this event is a 'call'.
2. If the receiver refused to take the goods and part of the damaged goods has already been sold on, stay in COLD CHECK.
3. If the days since the previous event is 3 or less and the amount named in this event is 8,000 EUR or less, move to EVIDENCE and add the mark 'capped' and remove the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR. That exception itself does not count if the number of pallets is 20 or less. And that last point is ignored if this event is a 'report'.
4. If part of the damaged goods has already been sold on and the declared value of the load is 60,000 EUR or less, stay in COLD CHECK.
5. If the declared value of the load is 10,000 EUR or less, move to EVIDENCE and add the mark 'capped' and remove the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'capped'. That exception itself does not count if the receiver refused to take the goods. And that last point is ignored if the door seal was found broken or cut on arrival.
6. If the amount named in this event is more than 12,000 EUR and the file does not have the mark 'capped', move to EVIDENCE and add the mark 'capped' and remove the mark 'logger gap'.
7. If the file does not have the mark 'repeat claimant' and the cover type is 'extended', move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 6. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if the file has the mark 'capped'.
8. In every other case, move to INTAKE and add the mark 'late notice'.

### State OFFER
1. If the cargo group is 'dairy' and this event is a 'document', stay in OFFER. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if the file has the mark 'shared fault'.
2. If the cargo group is 'fish', move to COLD CHECK and add the mark 'late notice'.
3. If the days since the previous event is 3 or less and the cargo group is 'flowers', move to COLD CHECK and add the mark 'late notice'. Exception: this rule does not apply if the receiver refused to take the goods. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if this event is a 'document'.
4. If the driver was told about the cold problem before unloading, move to ON HOLD and add the mark 'late notice' and remove the mark 'logger gap'.
5. If the amount named in this event is more than 1,500 EUR and the declared value of the load is 25,000 EUR or less, stay in OFFER. Exception: this rule does not apply if the cover type is 'named-peril'. That exception itself does not count if the days since the previous event is 3 or less. And that last point is ignored if the receiver refused to take the goods.
6. If part of the damaged goods has already been sold on, move to EVIDENCE.
7. If the file has the mark 'shared fault', stay in OFFER. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the file has the mark 'capped'. And that last point is ignored if the months the shipper has been under contract is 36 or less.
8. In every other case, stay in OFFER.

### State ON HOLD
1. If the file has the mark 'shared fault' and the transport lane is 'rail', move to OFFER and add the mark 'shared fault' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the days since the previous event is more than 14. That exception itself does not count if the door seal was found broken or cut on arrival. And that last point is ignored if this event is a 'call'.
2. If the days since the previous event is more than 14 and the cover type is 'named-peril', move to OFFER and add the mark 'shared fault' and remove the mark 'repeat claimant'.
3. If part of the damaged goods has already been sold on, move to COLD CHECK and add the mark 'capped'. Exception: this rule does not apply if this event is a 'document'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the amount named in this event is 12,000 EUR or less.
4. If the number of pallets is 20 or less and the file does not have the mark 'logger gap', move to EVIDENCE and add the mark 'shared fault' and remove the mark 'repeat claimant'.
5. If the file has the mark 'late notice', move to EVIDENCE and add the mark 'shared fault' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the number of pallets is more than 12. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the days since the previous event is 7 or less.
6. If this event is a 'report' and the file has the mark 'late notice', move to OFFER and add the mark 'shared fault' and remove the mark 'repeat claimant'.
7. If the days since the previous event is 7 or less and the file does not have the mark 'repeat claimant', move to OFFER and add the mark 'shared fault' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is more than 4,000 EUR. That exception itself does not count if this event is a 'report'.
8. In every other case, move to OFFER and add the mark 'shared fault' and remove the mark 'repeat claimant'.