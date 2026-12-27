# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the door seal was found broken or cut on arrival and this event is a 'call', move to LIABILITY. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
2. If the cover type is 'basic' and this event is a 'report', stay in INTAKE.
3. If the months the shipper has been under contract is 6 or less, move to RECOVERY and add the mark 'logger gap'. Exception: this rule does not apply if the days since the previous event is 21 or less.
4. If this event is a 'inspection', move to RECOVERY and add the mark 'logger gap'.
5. If part of the damaged goods has already been sold on and this event is a 'document', stay in INTAKE. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
6. If the cover type is 'extended' and the months the shipper has been under contract is more than 36, move to RECOVERY and add the mark 'logger gap'.
7. If the file does not have the mark 'capped' and the door seal was found broken or cut on arrival, stay in INTAKE. Exception: this rule does not apply if part of the damaged goods has already been sold on.
8. In every other case, move to LIABILITY.

### State COLD CHECK
1. If part of the damaged goods has already been sold on, move to RECOVERY. Exception: this rule does not apply if the transport lane is 'air'.
2. If another company handled the goods on the way, stay in COLD CHECK and add the mark 'logger gap'.
3. If the file does not have the mark 'repeat claimant' and the days since the previous event is 3 or less, move to INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less.
4. If the amount named in this event is more than 8,000 EUR and the number of pallets is 20 or less, move to INTAKE and add the mark 'repeat claimant'.
5. If the amount named in this event is more than 12,000 EUR, move to INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if the receiver refused to take the goods.
6. If the file does not have the mark 'late notice', stay in COLD CHECK and add the mark 'logger gap'.
7. If the file has the mark 'late notice' and the amount named in this event is 12,000 EUR or less, stay in COLD CHECK and add the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is 5 or less.
8. In every other case, move to RECOVERY.

### State LIABILITY
1. If part of the damaged goods has already been sold on and the declared value of the load is 60,000 EUR or less, stay in LIABILITY and remove the mark 'late notice'. Exception: this rule does not apply if this event is a 'call'.
2. If the receiver refused to take the goods and this event is a 'inspection', move to COLD CHECK and remove the mark 'repeat claimant'.
3. If the door seal was found broken or cut on arrival, move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'inspection'.
4. If the cargo group is 'dairy' and the amount named in this event is more than 4,000 EUR, move to ON HOLD and add the mark 'logger gap'.
5. If the days since the previous event is 3 or less, move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the cargo group is 'vaccines'.
6. If the file does not have the mark 'shared fault', move to ON HOLD and add the mark 'capped'.
7. If the file does not have the mark 'late notice', move to COLD CHECK and remove the mark 'repeat claimant'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
8. In every other case, stay in LIABILITY and remove the mark 'late notice'.

### State RECOVERY
1. If the cargo group is 'flowers', move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'capped'.
2. If the months the shipper has been under contract is 36 or less and this event is a 'call', move to INTAKE and remove the mark 'shared fault'.
3. If this event is a 'inspection', move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the cover type is 'extended'.
4. If the file has the mark 'capped' and another company handled the goods on the way, move to INTAKE and remove the mark 'shared fault'.
5. If the cargo group is 'vaccines' and the amount named in this event is 12,000 EUR or less, move to COLD CHECK and add the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'capped'.
6. If the file has the mark 'late notice' and the cover type is 'extended', move to ON HOLD.
7. If the file does not have the mark 'capped', stay in RECOVERY and add the mark 'late notice'. Exception: this rule does not apply if the days since the previous event is more than 21.
8. In every other case, move to ON HOLD.

### State ON HOLD
1. If the months the shipper has been under contract is 24 or less and the number of pallets is 12 or less, move to COLD CHECK. Exception: this rule does not apply if another company handled the goods on the way.
2. If the door seal was found broken or cut on arrival and the number of pallets is more than 5, move to INTAKE and add the mark 'shared fault'.
3. If the transport lane is 'air', move to INTAKE and add the mark 'shared fault'. Exception: this rule does not apply if the cargo group is 'fish'.
4. If the cover type is 'basic' and the receiver refused to take the goods, move to COLD CHECK.
5. If the door seal was found broken or cut on arrival, stay in ON HOLD. Exception: this rule does not apply if the cover type is 'basic'.
6. If the transport lane is 'air' and this event is a 'document', move to COLD CHECK and remove the mark 'late notice'.
7. If the cover type is 'extended' and the declared value of the load is 25,000 EUR or less, move to INTAKE and add the mark 'shared fault'. Exception: this rule does not apply if the amount named in this event is more than 8,000 EUR.
8. In every other case, move to COLD CHECK.