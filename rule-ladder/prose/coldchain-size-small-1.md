# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file does not have the mark 'shared fault' and the months the shipper has been under contract is 36 or less, move to ON HOLD. Exception: this rule does not apply if the days since the previous event is more than 3.
2. If part of the damaged goods has already been sold on, move to EVIDENCE.
3. If this event is a 'call' and the file does not have the mark 'late notice', move to ON HOLD. Exception: this rule does not apply if the months the shipper has been under contract is more than 6.
4. If the file has the mark 'repeat claimant' and this event is a 'call', move to EVIDENCE.
5. If the file does not have the mark 'logger gap' and the amount named in this event is more than 4,000 EUR, move to ON HOLD. Exception: this rule does not apply if the months the shipper has been under contract is 24 or less.
6. If the amount named in this event is more than 1,500 EUR, move to ON HOLD and add the mark 'repeat claimant'.
7. If the file does not have the mark 'logger gap' and the declared value of the load is more than 10,000 EUR, stay in INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'document'.
8. In every other case, move to EVIDENCE.

### State EVIDENCE
1. If the file has the mark 'capped' and another company handled the goods on the way, move to INTAKE. Exception: this rule does not apply if the number of pallets is more than 12.
2. If the amount named in this event is 12,000 EUR or less and another company handled the goods on the way, move to INTAKE.
3. If the months the shipper has been under contract is 36 or less and the number of pallets is more than 20, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if another company handled the goods on the way.
4. If the declared value of the load is 10,000 EUR or less, stay in EVIDENCE and add the mark 'capped'.
5. If the amount named in this event is 12,000 EUR or less, stay in EVIDENCE and add the mark 'capped'. Exception: this rule does not apply if this event is a 'inspection'.
6. If the months the shipper has been under contract is 12 or less and this event is a 'inspection', move to INTAKE.
7. If the file has the mark 'repeat claimant' and the file has the mark 'shared fault', move to INTAKE. Exception: this rule does not apply if the cover type is 'basic'.
8. In every other case, stay in EVIDENCE and add the mark 'capped'.

### State ON HOLD
1. If this event is a 'call' and the door seal was found broken or cut on arrival, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the amount named in this event is 8,000 EUR or less.
2. If the door seal was found broken or cut on arrival, move to EVIDENCE and add the mark 'shared fault'.
3. If part of the damaged goods has already been sold on and the file does not have the mark 'repeat claimant', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
4. If part of the damaged goods has already been sold on and this event is a 'inspection', move to INTAKE and add the mark 'logger gap'.
5. If this event is a 'document' and the declared value of the load is 25,000 EUR or less, stay in ON HOLD. Exception: this rule does not apply if the cover type is 'extended'.
6. If this event is a 'call' and the cargo group is 'vaccines', move to EVIDENCE and add the mark 'shared fault'.
7. If the days since the previous event is more than 21 and the file does not have the mark 'repeat claimant', stay in ON HOLD. Exception: this rule does not apply if the amount named in this event is more than 1,500 EUR.
8. In every other case, move to INTAKE and add the mark 'logger gap'.