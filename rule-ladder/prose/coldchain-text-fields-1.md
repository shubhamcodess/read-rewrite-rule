# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the driver was told about the cold problem before unloading, move to OFFER. Exception: this rule does not apply if the declared value of the load is more than 60,000 EUR.
2. If the driver was told about the cold problem before unloading, move to OFFER.
3. If the declared value of the load is 25,000 EUR or less and the months the shipper has been under contract is 36 or less, move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the amount named in this event is more than 4,000 EUR.
4. If this event is a 'report', stay in INTAKE and add the mark 'shared fault'.
5. If this event is a 'inspection', move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the cover type is 'named-peril'.
6. If the declared value of the load is more than 60,000 EUR, move to OFFER.
7. If the file has the mark 'shared fault', move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is 36 or less.
8. In every other case, stay in INTAKE and add the mark 'shared fault'.

### State LIABILITY
1. If this event is a 'call' and the amount named in this event is more than 12,000 EUR, move to RECOVERY and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is 12 or less.
2. If the driver was told about the cold problem before unloading and the file does not have the mark 'shared fault', move to OFFER and add the mark 'logger gap'.
3. If another company handled the goods on the way and the driver was told about the cold problem before unloading, stay in LIABILITY. Exception: this rule does not apply if this event is a 'document'.
4. If this event is a 'call', stay in LIABILITY.
5. If the file has the mark 'shared fault', move to RECOVERY and add the mark 'shared fault'. Exception: this rule does not apply if part of the damaged goods has already been sold on.
6. If the file does not have the mark 'repeat claimant' and the receiver refused to take the goods, move to OFFER and add the mark 'logger gap'.
7. If the number of pallets is more than 12, stay in LIABILITY. Exception: this rule does not apply if the days since the previous event is more than 3.
8. In every other case, move to RECOVERY and add the mark 'shared fault'.

### State OFFER
1. If the driver was told about the cold problem before unloading, move to INTAKE. Exception: this rule does not apply if the cover type is 'extended'.
2. If the file has the mark 'shared fault', move to ON HOLD and add the mark 'shared fault'.
3. If the file does not have the mark 'capped' and the file does not have the mark 'logger gap', move to RECOVERY and add the mark 'logger gap'. Exception: this rule does not apply if the days since the previous event is more than 3.
4. If the transport lane is 'air' and the declared value of the load is 25,000 EUR or less, move to RECOVERY and add the mark 'logger gap'.
5. If the file does not have the mark 'logger gap' and this event is a 'document', move to INTAKE. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less.
6. If the driver was told about the cold problem before unloading, move to INTAKE.
7. If another company handled the goods on the way and the days since the previous event is 7 or less, move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
8. In every other case, move to ON HOLD and add the mark 'shared fault'.

### State RECOVERY
1. If this event is a 'inspection' and the amount named in this event is 12,000 EUR or less, move to LIABILITY. Exception: this rule does not apply if the receiver refused to take the goods.
2. If the amount named in this event is 1,500 EUR or less, move to LIABILITY.
3. If the driver was told about the cold problem before unloading, move to OFFER and add the mark 'shared fault' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'logger gap'.
4. If the amount named in this event is more than 4,000 EUR and this event is a 'document', move to OFFER and add the mark 'shared fault' and remove the mark 'repeat claimant'.
5. If the declared value of the load is more than 10,000 EUR and the receiver refused to take the goods, move to ON HOLD. Exception: this rule does not apply if this event is a 'document'.
6. If the file does not have the mark 'shared fault', move to LIABILITY.
7. If the days since the previous event is more than 21, move to LIABILITY. Exception: this rule does not apply if this event is a 'report'.
8. In every other case, move to LIABILITY.

### State ON HOLD
1. If this event is a 'inspection', move to RECOVERY. Exception: this rule does not apply if the number of pallets is 12 or less.
2. If this event is a 'call' and the declared value of the load is 60,000 EUR or less, move to OFFER and remove the mark 'logger gap'.
3. If the receiver refused to take the goods and the driver was told about the cold problem before unloading, move to LIABILITY. Exception: this rule does not apply if this event is a 'document'.
4. If this event is a 'call' and the cargo group is 'flowers', move to RECOVERY.
5. If this event is a 'call' and the number of pallets is 5 or less, move to LIABILITY. Exception: this rule does not apply if the cargo group is 'fish'.
6. If the amount named in this event is more than 8,000 EUR and the file does not have the mark 'shared fault', move to LIABILITY.
7. If the number of pallets is more than 12 and this event is a 'report', move to RECOVERY. Exception: this rule does not apply if part of the damaged goods has already been sold on.
8. In every other case, move to LIABILITY.