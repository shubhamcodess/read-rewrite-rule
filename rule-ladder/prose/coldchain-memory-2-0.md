# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the amount named in this event is 4,000 EUR or less and the number of pallets is more than 5, stay in INTAKE. Exception: this rule does not apply if the file has the mark 'logger gap'.
2. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and this event is a 'inspection', stay in INTAKE.
3. If the running total of all event amounts so far, this one included, is more than 24,000 EUR and the file has been moved into ON HOLD at least 2 times before this event, stay in INTAKE. Exception: this rule does not apply if the temperature logger was restarted during the trip.
4. If the days since the previous event is more than 7 and the declared value of the load is 10,000 EUR or less, move to RECOVERY and add the mark 'logger gap'.
5. If the temperature logger was restarted during the trip, move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
6. If the declared value of the load is 60,000 EUR or less and this event is a 'inspection', move to ON HOLD and add the mark 'shared fault'.
7. If this event is a 'report' and the file does not have the mark 'late notice', move to RECOVERY and add the mark 'logger gap'. Exception: this rule does not apply if the amount named in this event is more than 12,000 EUR.
8. In every other case, move to RECOVERY and add the mark 'logger gap'.

### State EVIDENCE
1. If the file does not have the mark 'logger gap', stay in EVIDENCE and add the mark 'capped'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If the months the shipper has been under contract is more than 12 and the file has the mark 'capped', move to INTAKE.
3. If the declared value of the load is 60,000 EUR or less, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 12.
4. If the temperature logger was restarted during the trip and the file has the mark 'repeat claimant', stay in EVIDENCE and add the mark 'capped'.
5. If the cargo group is 'vaccines', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less.
6. If the number of pallets is 5 or less and the running total of all event amounts so far, this one included, is more than 16,000 EUR, stay in EVIDENCE and add the mark 'capped'.
7. If the file has the mark 'repeat claimant', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is 8,000 EUR or less.
8. In every other case, move to OFFER and add the mark 'repeat claimant'.

### State OFFER
1. If the transport lane is 'road' and the file has been moved into ON HOLD at least 1 time before this event, stay in OFFER and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'call'.
2. If the temperature logger was restarted during the trip and another company handled the goods on the way, move to RECOVERY.
3. If the amount named in this event is 12,000 EUR or less and the declared value of the load is more than 60,000 EUR, stay in OFFER and add the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way.
4. If the driver was told about the cold problem before unloading, stay in OFFER and add the mark 'logger gap'.
5. If the number of pallets is 12 or less, move to RECOVERY. Exception: this rule does not apply if this event is a 'call'.
6. If the file has the mark 'shared fault' and the file has been moved into ON HOLD at least 2 times before this event, stay in OFFER and add the mark 'logger gap'.
7. If the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to ON HOLD and add the mark 'late notice' and remove the mark 'shared fault'. Exception: this rule does not apply if this event is a 'inspection'.
8. In every other case, move to RECOVERY.

### State RECOVERY
1. If the declared value of the load is 40,000 EUR or less and the cover type is 'named-peril', move to INTAKE and remove the mark 'late notice'. Exception: this rule does not apply if this event is a 'call'.
2. If this event is a 'report' and the file has the mark 'logger gap', stay in RECOVERY and add the mark 'shared fault'.
3. If the number of pallets is more than 30, move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'.
4. If the amount named in this event is more than 4,000 EUR and the transport lane is 'road', move to ON HOLD and add the mark 'logger gap'.
5. If the file has the mark 'shared fault', move to INTAKE and remove the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'.
6. If the file has the mark 'repeat claimant', move to INTAKE and remove the mark 'late notice'.
7. If the amount named in this event is more than 1,500 EUR, move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'.
8. In every other case, move to ON HOLD and add the mark 'logger gap'.

### State ON HOLD
1. If the file has the mark 'capped', stay in ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR.
2. If the file has the mark 'logger gap', move to EVIDENCE and add the mark 'repeat claimant'.
3. If the declared value of the load is 25,000 EUR or less, move to RECOVERY and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
4. If the file has been moved into ON HOLD at least 3 times before this event and this event is a 'inspection', stay in ON HOLD and add the mark 'capped'.
5. If the amount named in this event is 4,000 EUR or less and the declared value of the load is more than 10,000 EUR, stay in ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
6. If this event is a 'inspection' and the days since the previous event is more than 21, move to EVIDENCE and add the mark 'repeat claimant'.
7. If the file has the mark 'shared fault' and the file does not have the mark 'repeat claimant', stay in ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the cover type is 'named-peril'.
8. In every other case, move to INTAKE and add the mark 'repeat claimant' and remove the mark 'logger gap'.