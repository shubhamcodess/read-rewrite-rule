# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file has the mark 'logger gap', move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the declared value of the load is more than 60,000 EUR.
2. If the cargo group is 'flowers' and the file does not have the mark 'capped', move to COLD CHECK and add the mark 'shared fault'.
3. If the driver was told about the cold problem before unloading and the amount named in this event is 12,000 EUR or less, move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'logger gap'.
4. If the number of pallets is more than 20, stay in INTAKE and add the mark 'capped'.
5. If the file does not have the mark 'logger gap', move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
6. If the temperature logger was restarted during the trip and the file has the mark 'capped', stay in INTAKE and add the mark 'capped'.
7. If the transport lane is 'air', move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if the file does not have the mark 'capped'.
8. In every other case, move to ON HOLD and add the mark 'shared fault'.

### State COLD CHECK
1. If this event is a 'inspection' and the number of pallets is more than 20, move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR.
2. If this event is a 'call', stay in COLD CHECK and add the mark 'late notice'.
3. If the file does not have the mark 'capped' and the file has the mark 'logger gap', move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
4. If the days since the previous event is 14 or less and the file has the mark 'repeat claimant', move to VALUATION and add the mark 'shared fault'.
5. If another company handled the goods on the way, stay in COLD CHECK and add the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'late notice'.
6. If another company handled the goods on the way and this event is a 'report', stay in COLD CHECK and add the mark 'late notice'.
7. If the file has the mark 'shared fault' and this event is a 'document', move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
8. In every other case, move to ON HOLD and add the mark 'late notice'.

### State LIABILITY
1. If the cargo group is 'flowers' and the amount named in this event is more than 1,500 EUR, move to INTAKE. Exception: this rule does not apply if the temperature logger was restarted during the trip.
2. If the temperature logger was restarted during the trip and the months the shipper has been under contract is more than 36, move to INTAKE.
3. If the months the shipper has been under contract is 12 or less and the driver was told about the cold problem before unloading, move to ON HOLD. Exception: this rule does not apply if the number of pallets is 30 or less.
4. If the file has the mark 'repeat claimant', move to VALUATION.
5. If another company handled the goods on the way and the file has the mark 'logger gap', move to VALUATION. Exception: this rule does not apply if the file has the mark 'late notice'.
6. If the months the shipper has been under contract is 12 or less, move to INTAKE.
7. If the file has the mark 'late notice' and the months the shipper has been under contract is more than 36, move to VALUATION. Exception: this rule does not apply if another company handled the goods on the way.
8. In every other case, move to VALUATION.

### State VALUATION
1. If the file does not have the mark 'late notice' and the transport lane is 'sea', stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'capped'.
2. If the days since the previous event is more than 21 and the driver was told about the cold problem before unloading, move to LIABILITY.
3. If the number of pallets is more than 12 and the declared value of the load is 10,000 EUR or less, move to LIABILITY. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
4. If the months the shipper has been under contract is 24 or less, move to LIABILITY.
5. If this event is a 'report' and the file has the mark 'shared fault', move to INTAKE and add the mark 'logger gap' and remove the mark 'capped'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
6. If the cargo group is 'vaccines', move to COLD CHECK and add the mark 'repeat claimant'.
7. If the temperature logger was restarted during the trip, move to INTAKE and add the mark 'logger gap' and remove the mark 'capped'. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less.
8. In every other case, move to COLD CHECK and add the mark 'repeat claimant'.

### State ON HOLD
1. If the amount named in this event is 8,000 EUR or less and the declared value of the load is more than 25,000 EUR, move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'logger gap'.
2. If the number of pallets is 12 or less and the file does not have the mark 'late notice', move to VALUATION and add the mark 'shared fault'.
3. If the file has the mark 'capped', move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'document'.
4. If the cover type is 'extended', stay in ON HOLD and add the mark 'logger gap'.
5. If the temperature logger was restarted during the trip and the days since the previous event is more than 7, move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR.
6. If the cover type is 'named-peril' and this event is a 'report', move to VALUATION and add the mark 'shared fault'.
7. If this event is a 'call', stay in ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
8. In every other case, move to LIABILITY and remove the mark 'capped'.