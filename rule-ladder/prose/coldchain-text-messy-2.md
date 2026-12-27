# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file has the mark 'repeat claimant' and the months the shipper has been under contract is 36 or less, move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if the days since the previous event is more than 21.
2. If the months the shipper has been under contract is more than 24 and the file has the mark 'late notice', move to COLD CHECK and add the mark 'capped'.
3. If the file has the mark 'repeat claimant', move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if part of the damaged goods has already been sold on.
4. If the file does not have the mark 'late notice' and this event is a 'report', stay in INTAKE and remove the mark 'late notice'.
5. If the door seal was found broken or cut on arrival and the file does not have the mark 'shared fault', move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'inspection'.
6. If the temperature logger was restarted during the trip and the file does not have the mark 'late notice', move to COLD CHECK and add the mark 'capped'.
7. If the file does not have the mark 'shared fault' and the declared value of the load is more than 10,000 EUR, move to COLD CHECK and add the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
8. In every other case, move to LIABILITY and add the mark 'repeat claimant'.

### State COLD CHECK
1. If the file has the mark 'logger gap' and this event is a 'call', move to ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if the number of pallets is 12 or less.
2. If the cargo group is 'vaccines', move to SENIOR REVIEW.
3. If the cargo group is 'dairy', move to ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'document'.
4. If the transport lane is 'rail' and this event is a 'call', move to SENIOR REVIEW.
5. If the door seal was found broken or cut on arrival and the declared value of the load is more than 25,000 EUR, move to SENIOR REVIEW. Exception: this rule does not apply if the file has the mark 'capped'.
6. If the months the shipper has been under contract is more than 12 and the number of pallets is 12 or less, stay in COLD CHECK and add the mark 'shared fault' and remove the mark 'capped'.
7. If the file does not have the mark 'shared fault', move to SENIOR REVIEW. Exception: this rule does not apply if the number of pallets is more than 30.
8. In every other case, stay in COLD CHECK and add the mark 'shared fault' and remove the mark 'capped'.

### State LIABILITY
1. If the file has the mark 'logger gap', move to COLD CHECK. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If the temperature logger was restarted during the trip and this event is a 'document', move to COLD CHECK.
3. If the door seal was found broken or cut on arrival and this event is a 'document', move to ON HOLD and remove the mark 'late notice'. Exception: this rule does not apply if the transport lane is 'rail'.
4. If the number of pallets is 12 or less and the cover type is 'named-peril', stay in LIABILITY and add the mark 'repeat claimant'.
5. If the months the shipper has been under contract is more than 12, move to COLD CHECK. Exception: this rule does not apply if this event is a 'inspection'.
6. If the door seal was found broken or cut on arrival and the file does not have the mark 'capped', move to ON HOLD and remove the mark 'late notice'.
7. If the file does not have the mark 'capped' and the temperature logger was restarted during the trip, move to COLD CHECK. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
8. In every other case, move to ON HOLD and remove the mark 'late notice'.

### State SENIOR REVIEW
1. If the declared value of the load is 60,000 EUR or less and this event is a 'document', move to COLD CHECK and remove the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'.
2. If the file has the mark 'shared fault' and the months the shipper has been under contract is more than 36, move to INTAKE.
3. If the days since the previous event is 7 or less and the file has the mark 'shared fault', move to COLD CHECK and remove the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
4. If the temperature logger was restarted during the trip, move to ON HOLD.
5. If the months the shipper has been under contract is more than 12 and part of the damaged goods has already been sold on, move to COLD CHECK and remove the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is 12 or less.
6. If the driver was told about the cold problem before unloading and this event is a 'inspection', move to ON HOLD.
7. If this event is a 'document' and the declared value of the load is 40,000 EUR or less, move to LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if the number of pallets is 30 or less.
8. In every other case, move to COLD CHECK and remove the mark 'logger gap'.

### State ON HOLD
1. If the number of pallets is more than 12 and the file does not have the mark 'late notice', stay in ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
2. If the cover type is 'named-peril', move to SENIOR REVIEW and remove the mark 'repeat claimant'.
3. If the days since the previous event is more than 21 and the file does not have the mark 'logger gap', stay in ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if the number of pallets is more than 5.
4. If the transport lane is 'sea' and part of the damaged goods has already been sold on, move to COLD CHECK and add the mark 'capped'.
5. If the driver was told about the cold problem before unloading, move to INTAKE and add the mark 'logger gap' and remove the mark 'shared fault'. Exception: this rule does not apply if the transport lane is 'sea'.
6. If the file does not have the mark 'shared fault' and the number of pallets is more than 5, move to INTAKE and add the mark 'logger gap' and remove the mark 'shared fault'.
7. If the cover type is 'basic' and the file does not have the mark 'logger gap', move to SENIOR REVIEW and remove the mark 'repeat claimant'. Exception: this rule does not apply if the declared value of the load is 40,000 EUR or less.
8. In every other case, move to INTAKE and add the mark 'logger gap' and remove the mark 'shared fault'.