# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the temperature logger was restarted during the trip and the file has the mark 'repeat claimant', stay in INTAKE. Exception: this rule does not apply if the cargo group is 'dairy'.
2. If the file has the mark 'repeat claimant' and this event is a 'inspection', move to EVIDENCE and add the mark 'late notice'.
3. If the declared value of the load is more than 10,000 EUR and the amount named in this event is 8,000 EUR or less, move to LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if this event is a 'call'. And that last point is ignored if the months the shipper has been under contract is more than 6.
4. If the file does not have the mark 'logger gap' and the file has the mark 'late notice', stay in INTAKE.
5. If part of the damaged goods has already been sold on, move to EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR. That exception itself does not count if the months the shipper has been under contract is more than 12. And that last point is ignored if the file has the mark 'late notice'.
6. If the file does not have the mark 'shared fault' and the declared value of the load is 10,000 EUR or less, stay in INTAKE.
7. If the file does not have the mark 'repeat claimant' and the door seal was found broken or cut on arrival, move to LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is 6 or less. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the number of pallets is more than 20.
8. In every other case, stay in INTAKE.

### State EVIDENCE
1. If the driver was told about the cold problem before unloading and the file has the mark 'shared fault', move to INTAKE. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if this event is a 'call'. And that last point is ignored if the number of pallets is 5 or less.
2. If the file has the mark 'late notice' and the file has the mark 'shared fault', stay in EVIDENCE and add the mark 'logger gap'.
3. If the number of pallets is more than 20, move to INTAKE. Exception: this rule does not apply if the temperature logger was restarted during the trip. That exception itself does not count if the file has the mark 'logger gap'. And that last point is ignored if the door seal was found broken or cut on arrival.
4. If the file does not have the mark 'capped' and the cover type is 'extended', move to COLD CHECK and add the mark 'shared fault'.
5. If the file has the mark 'late notice' and this event is a 'report', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if the months the shipper has been under contract is more than 36. And that last point is ignored if the number of pallets is 30 or less.
6. If the number of pallets is 30 or less and this event is a 'report', move to INTAKE.
7. If the door seal was found broken or cut on arrival and the cover type is 'named-peril', stay in EVIDENCE and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the file does not have the mark 'logger gap'.
8. In every other case, move to LIABILITY.

### State COLD CHECK
1. If the file does not have the mark 'capped' and part of the damaged goods has already been sold on, stay in COLD CHECK and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'logger gap'. That exception itself does not count if the declared value of the load is 10,000 EUR or less. And that last point is ignored if the door seal was found broken or cut on arrival.
2. If the months the shipper has been under contract is more than 36, move to ON HOLD and add the mark 'logger gap'.
3. If the file does not have the mark 'capped' and the file does not have the mark 'logger gap', move to LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the months the shipper has been under contract is more than 24. And that last point is ignored if the declared value of the load is 25,000 EUR or less.
4. If the number of pallets is more than 30 and the door seal was found broken or cut on arrival, move to LIABILITY and add the mark 'shared fault'.
5. If the file has the mark 'late notice' and the number of pallets is more than 12, move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the declared value of the load is 60,000 EUR or less. And that last point is ignored if the driver was told about the cold problem before unloading.
6. If the number of pallets is 5 or less and the declared value of the load is 40,000 EUR or less, move to LIABILITY and add the mark 'shared fault'.
7. If the door seal was found broken or cut on arrival and the cover type is 'named-peril', move to LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the file does not have the mark 'logger gap'. That exception itself does not count if the temperature logger was restarted during the trip. And that last point is ignored if the months the shipper has been under contract is 6 or less.
8. In every other case, stay in COLD CHECK and add the mark 'logger gap'.

### State LIABILITY
1. If part of the damaged goods has already been sold on and this event is a 'document', move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'. That exception itself does not count if the transport lane is 'road'. And that last point is ignored if the days since the previous event is 21 or less.
2. If the months the shipper has been under contract is more than 36 and the driver was told about the cold problem before unloading, move to INTAKE and add the mark 'capped'.
3. If the file has the mark 'logger gap' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'logger gap' and remove the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'late notice'. That exception itself does not count if the declared value of the load is more than 40,000 EUR. And that last point is ignored if the number of pallets is 12 or less.
4. If the file does not have the mark 'logger gap' and the declared value of the load is more than 60,000 EUR, move to INTAKE and add the mark 'capped'.
5. If the temperature logger was restarted during the trip, move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the number of pallets is more than 12. That exception itself does not count if the days since the previous event is 21 or less. And that last point is ignored if the amount named in this event is 8,000 EUR or less.
6. If part of the damaged goods has already been sold on, move to EVIDENCE and add the mark 'logger gap' and remove the mark 'capped'.
7. If this event is a 'report' and the amount named in this event is 8,000 EUR or less, move to EVIDENCE and add the mark 'logger gap' and remove the mark 'capped'. Exception: this rule does not apply if the transport lane is 'rail'. That exception itself does not count if the number of pallets is more than 12. And that last point is ignored if the cover type is 'extended'.
8. In every other case, move to ON HOLD and add the mark 'repeat claimant'.

### State ON HOLD
1. If the file has the mark 'shared fault', move to COLD CHECK and add the mark 'repeat claimant'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the declared value of the load is more than 40,000 EUR.
2. If the days since the previous event is 14 or less, stay in ON HOLD and add the mark 'late notice'.
3. If the cargo group is 'vaccines', stay in ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'. That exception itself does not count if the file has the mark 'late notice'. And that last point is ignored if the file does not have the mark 'repeat claimant'.
4. If this event is a 'call', move to INTAKE and add the mark 'late notice'.
5. If the file does not have the mark 'late notice', move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival. That exception itself does not count if the file has the mark 'shared fault'. And that last point is ignored if the file does not have the mark 'logger gap'.
6. If the temperature logger was restarted during the trip, move to COLD CHECK and add the mark 'repeat claimant'.
7. If this event is a 'report' and the file does not have the mark 'capped', move to COLD CHECK and add the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is more than 8,000 EUR. That exception itself does not count if the number of pallets is 30 or less. And that last point is ignored if the transport lane is 'rail'.
8. In every other case, move to INTAKE and add the mark 'late notice'.