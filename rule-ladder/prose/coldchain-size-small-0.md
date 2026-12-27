# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file does not have the mark 'late notice', move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if another company handled the goods on the way.
2. If the days since the previous event is more than 7, move to LIABILITY.
3. If the temperature logger was restarted during the trip and the number of pallets is more than 12, stay in INTAKE and remove the mark 'repeat claimant'. Exception: this rule does not apply if the transport lane is 'road'.
4. If the days since the previous event is 21 or less and the cargo group is 'flowers', move to LIABILITY.
5. If the transport lane is 'road', stay in INTAKE and remove the mark 'repeat claimant'. Exception: this rule does not apply if the declared value of the load is 10,000 EUR or less.
6. If the door seal was found broken or cut on arrival, stay in INTAKE and remove the mark 'repeat claimant'.
7. If the driver was told about the cold problem before unloading and the file does not have the mark 'logger gap', move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'.
8. In every other case, move to ON HOLD and add the mark 'logger gap'.

### State LIABILITY
1. If this event is a 'inspection' and the cargo group is 'vaccines', move to INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
2. If this event is a 'inspection' and the file does not have the mark 'late notice', move to INTAKE.
3. If the file does not have the mark 'late notice' and the cover type is 'extended', move to INTAKE. Exception: this rule does not apply if the number of pallets is 5 or less.
4. If this event is a 'document', move to ON HOLD and add the mark 'repeat claimant'.
5. If the door seal was found broken or cut on arrival, move to INTAKE. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'.
6. If the days since the previous event is more than 3, move to INTAKE and add the mark 'repeat claimant'.
7. If the file does not have the mark 'repeat claimant', move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less.
8. In every other case, move to INTAKE and add the mark 'repeat claimant'.

### State ON HOLD
1. If this event is a 'inspection' and the file does not have the mark 'logger gap', move to LIABILITY. Exception: this rule does not apply if the declared value of the load is 10,000 EUR or less.
2. If the driver was told about the cold problem before unloading and the file does not have the mark 'capped', move to INTAKE and add the mark 'logger gap'.
3. If the declared value of the load is 25,000 EUR or less and the temperature logger was restarted during the trip, move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if this event is a 'report'.
4. If the transport lane is 'air' and the amount named in this event is more than 1,500 EUR, move to INTAKE and add the mark 'capped'.
5. If the door seal was found broken or cut on arrival, stay in ON HOLD and add the mark 'capped'. Exception: this rule does not apply if another company handled the goods on the way.
6. If this event is a 'call', stay in ON HOLD and add the mark 'capped'.
7. If the declared value of the load is more than 10,000 EUR, move to LIABILITY. Exception: this rule does not apply if the amount named in this event is more than 4,000 EUR.
8. In every other case, stay in ON HOLD and add the mark 'capped'.