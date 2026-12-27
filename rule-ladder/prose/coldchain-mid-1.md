# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file has the mark 'repeat claimant' and the amount named in this event is 8,000 EUR or less, stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if this event is a 'document'.
2. If the cargo group is 'dairy', move to VALUATION and add the mark 'capped'.
3. If the file has the mark 'shared fault' and this event is a 'report', stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if another company handled the goods on the way.
4. If the months the shipper has been under contract is 12 or less, move to COLD CHECK and add the mark 'logger gap'.
5. If the declared value of the load is 10,000 EUR or less and the number of pallets is more than 20, move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the cover type is 'basic'.
6. If the transport lane is 'air' and the amount named in this event is 8,000 EUR or less, move to ON HOLD.
7. If this event is a 'document' and the file does not have the mark 'logger gap', move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'capped'.
8. In every other case, move to ON HOLD.

### State COLD CHECK
1. If this event is a 'call' and the number of pallets is more than 12, move to RECOVERY. Exception: this rule does not apply if the temperature logger was restarted during the trip.
2. If the temperature logger was restarted during the trip, move to RECOVERY.
3. If the file does not have the mark 'logger gap' and the file has the mark 'shared fault', move to ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if the transport lane is 'air'.
4. If the days since the previous event is more than 14, move to INTAKE.
5. If the cover type is 'basic' and this event is a 'report', move to RECOVERY. Exception: this rule does not apply if the number of pallets is 20 or less.
6. If the amount named in this event is more than 1,500 EUR and another company handled the goods on the way, stay in COLD CHECK.
7. If the days since the previous event is more than 3 and the file does not have the mark 'shared fault', move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'capped'.
8. In every other case, move to VALUATION and add the mark 'shared fault'.

### State VALUATION
1. If the temperature logger was restarted during the trip and the cover type is 'basic', move to COLD CHECK. Exception: this rule does not apply if the amount named in this event is 1,500 EUR or less.
2. If the receiver refused to take the goods, stay in VALUATION.
3. If the months the shipper has been under contract is more than 36 and this event is a 'report', stay in VALUATION. Exception: this rule does not apply if the declared value of the load is 40,000 EUR or less.
4. If the file has the mark 'logger gap' and the amount named in this event is more than 4,000 EUR, move to ON HOLD.
5. If the temperature logger was restarted during the trip, stay in VALUATION. Exception: this rule does not apply if this event is a 'document'.
6. If the file does not have the mark 'late notice' and another company handled the goods on the way, move to ON HOLD.
7. If the months the shipper has been under contract is more than 6, move to COLD CHECK. Exception: this rule does not apply if the amount named in this event is more than 12,000 EUR.
8. In every other case, move to COLD CHECK.

### State RECOVERY
1. If the amount named in this event is more than 8,000 EUR, move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'capped'.
2. If the cover type is 'named-peril' and the cargo group is 'dairy', move to ON HOLD and add the mark 'shared fault'.
3. If the file has the mark 'capped' and the file does not have the mark 'logger gap', move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR.
4. If the file has the mark 'capped', stay in RECOVERY.
5. If another company handled the goods on the way, stay in RECOVERY. Exception: this rule does not apply if the file does not have the mark 'logger gap'.
6. If another company handled the goods on the way, move to INTAKE and add the mark 'repeat claimant'.
7. If the file does not have the mark 'capped' and the cover type is 'named-peril', move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if part of the damaged goods has already been sold on.
8. In every other case, move to VALUATION and add the mark 'repeat claimant'.

### State ON HOLD
1. If the file has the mark 'shared fault' and part of the damaged goods has already been sold on, stay in ON HOLD. Exception: this rule does not apply if another company handled the goods on the way.
2. If part of the damaged goods has already been sold on and the cover type is 'basic', move to INTAKE and add the mark 'capped'.
3. If the number of pallets is more than 12 and the amount named in this event is more than 8,000 EUR, move to COLD CHECK. Exception: this rule does not apply if the file has the mark 'shared fault'.
4. If the number of pallets is more than 20, stay in ON HOLD.
5. If part of the damaged goods has already been sold on and the file does not have the mark 'capped', stay in ON HOLD. Exception: this rule does not apply if the days since the previous event is 14 or less.
6. If the file does not have the mark 'capped' and the declared value of the load is 25,000 EUR or less, move to COLD CHECK.
7. If the receiver refused to take the goods and the cover type is 'named-peril', stay in ON HOLD. Exception: this rule does not apply if this event is a 'inspection'.
8. In every other case, move to INTAKE and add the mark 'capped'.