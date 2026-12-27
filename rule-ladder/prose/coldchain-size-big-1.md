# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the amount named in this event is 1,500 EUR or less and the file has the mark 'repeat claimant', move to LIABILITY. Exception: this rule does not apply if the temperature logger was restarted during the trip.
2. If the file has the mark 'late notice' and the months the shipper has been under contract is 36 or less, stay in INTAKE.
3. If part of the damaged goods has already been sold on, move to COLD CHECK and add the mark 'shared fault' and remove the mark 'capped'. Exception: this rule does not apply if the cargo group is 'fish'.
4. If the file has the mark 'shared fault', move to ON HOLD.
5. If the declared value of the load is more than 40,000 EUR, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is 5 or less.
6. If the months the shipper has been under contract is more than 24, stay in INTAKE.
7. If the file does not have the mark 'shared fault' and the declared value of the load is 10,000 EUR or less, move to LIABILITY. Exception: this rule does not apply if the number of pallets is 30 or less.
8. In every other case, stay in INTAKE.

### State EVIDENCE
1. If the temperature logger was restarted during the trip, move to OFFER. Exception: this rule does not apply if the transport lane is 'rail'.
2. If the file has the mark 'repeat claimant' and the file does not have the mark 'capped', move to RECOVERY and add the mark 'repeat claimant'.
3. If the temperature logger was restarted during the trip and the file has the mark 'logger gap', move to LIABILITY and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
4. If the number of pallets is more than 30 and the temperature logger was restarted during the trip, stay in EVIDENCE.
5. If the amount named in this event is 8,000 EUR or less, move to RECOVERY and add the mark 'repeat claimant'. Exception: this rule does not apply if the receiver refused to take the goods.
6. If the receiver refused to take the goods, move to LIABILITY and add the mark 'late notice'.
7. If the file has the mark 'logger gap' and the file does not have the mark 'late notice', move to OFFER. Exception: this rule does not apply if this event is a 'document'.
8. In every other case, move to OFFER.

### State COLD CHECK
1. If the number of pallets is more than 30, move to INTAKE and remove the mark 'capped'. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less.
2. If the days since the previous event is 14 or less, move to INTAKE and remove the mark 'capped'.
3. If the months the shipper has been under contract is more than 6, move to SENIOR REVIEW and add the mark 'capped'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
4. If the amount named in this event is 12,000 EUR or less, move to INTAKE and remove the mark 'capped'.
5. If the declared value of the load is 25,000 EUR or less, move to LIABILITY. Exception: this rule does not apply if the cargo group is 'vaccines'.
6. If this event is a 'inspection', move to SENIOR REVIEW and add the mark 'capped'.
7. If the file does not have the mark 'late notice', move to EVIDENCE and add the mark 'repeat claimant' and remove the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'.
8. In every other case, stay in COLD CHECK and add the mark 'shared fault'.

### State LIABILITY
1. If the temperature logger was restarted during the trip and the file has the mark 'capped', move to ON HOLD. Exception: this rule does not apply if the number of pallets is 5 or less.
2. If the file has the mark 'logger gap' and the days since the previous event is 3 or less, stay in LIABILITY and add the mark 'capped'.
3. If part of the damaged goods has already been sold on, move to COLD CHECK and add the mark 'logger gap'. Exception: this rule does not apply if the receiver refused to take the goods.
4. If this event is a 'inspection', move to RECOVERY.
5. If the amount named in this event is 4,000 EUR or less, move to COLD CHECK and add the mark 'logger gap'. Exception: this rule does not apply if the cover type is 'basic'.
6. If the temperature logger was restarted during the trip and the months the shipper has been under contract is more than 24, move to RECOVERY.
7. If this event is a 'call', move to ON HOLD. Exception: this rule does not apply if the transport lane is 'road'.
8. In every other case, move to ON HOLD.

### State VALUATION
1. If the temperature logger was restarted during the trip, stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is more than 5.
2. If the cover type is 'basic' and the transport lane is 'air', move to ON HOLD and add the mark 'repeat claimant'.
3. If the transport lane is 'air' and the driver was told about the cold problem before unloading, move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if the receiver refused to take the goods.
4. If the file does not have the mark 'logger gap' and the receiver refused to take the goods, move to LIABILITY and add the mark 'repeat claimant'.
5. If the months the shipper has been under contract is 12 or less, stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'.
6. If the file has the mark 'capped' and the receiver refused to take the goods, move to LIABILITY and add the mark 'repeat claimant'.
7. If the number of pallets is 20 or less, stay in VALUATION and add the mark 'logger gap'. Exception: this rule does not apply if the months the shipper has been under contract is 12 or less.
8. In every other case, move to ON HOLD and add the mark 'repeat claimant'.

### State SENIOR REVIEW
1. If the temperature logger was restarted during the trip and the declared value of the load is more than 60,000 EUR, move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'logger gap'.
2. If the transport lane is 'rail', move to COLD CHECK and add the mark 'capped' and remove the mark 'repeat claimant'.
3. If the file does not have the mark 'logger gap' and the months the shipper has been under contract is 36 or less, stay in SENIOR REVIEW and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'report'.
4. If part of the damaged goods has already been sold on, stay in SENIOR REVIEW and add the mark 'repeat claimant'.
5. If the driver was told about the cold problem before unloading and the declared value of the load is 25,000 EUR or less, move to RECOVERY. Exception: this rule does not apply if the temperature logger was restarted during the trip.
6. If the declared value of the load is more than 25,000 EUR, move to INTAKE and add the mark 'capped'.
7. If the temperature logger was restarted during the trip, move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the receiver refused to take the goods.
8. In every other case, stay in SENIOR REVIEW and add the mark 'repeat claimant'.

### State OFFER
1. If the number of pallets is 12 or less and the receiver refused to take the goods, move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if part of the damaged goods has already been sold on.
2. If this event is a 'call' and the amount named in this event is 12,000 EUR or less, move to SENIOR REVIEW and add the mark 'logger gap'.
3. If the months the shipper has been under contract is 24 or less, stay in OFFER and add the mark 'shared fault' and remove the mark 'logger gap'. Exception: this rule does not apply if the receiver refused to take the goods.
4. If the file has the mark 'repeat claimant' and this event is a 'report', move to SENIOR REVIEW and add the mark 'logger gap'.
5. If the file has the mark 'repeat claimant', stay in OFFER and add the mark 'shared fault' and remove the mark 'logger gap'. Exception: this rule does not apply if this event is a 'inspection'.
6. If part of the damaged goods has already been sold on and the file does not have the mark 'logger gap', stay in OFFER and add the mark 'shared fault' and remove the mark 'logger gap'.
7. If the amount named in this event is 12,000 EUR or less and the declared value of the load is more than 40,000 EUR, move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'.
8. In every other case, move to SENIOR REVIEW and add the mark 'logger gap'.

### State RECOVERY
1. If the file has the mark 'capped', move to VALUATION. Exception: this rule does not apply if the cargo group is 'flowers'.
2. If the number of pallets is more than 12, move to EVIDENCE.
3. If the file has the mark 'shared fault' and part of the damaged goods has already been sold on, move to INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'inspection'.
4. If the days since the previous event is 3 or less, move to EVIDENCE.
5. If the file has the mark 'repeat claimant' and the file has the mark 'logger gap', move to INTAKE and add the mark 'repeat claimant'. Exception: this rule does not apply if the receiver refused to take the goods.
6. If this event is a 'call', stay in RECOVERY and add the mark 'late notice'.
7. If the amount named in this event is more than 4,000 EUR and the receiver refused to take the goods, move to LIABILITY. Exception: this rule does not apply if this event is a 'inspection'.
8. In every other case, move to LIABILITY.

### State ON HOLD
1. If the driver was told about the cold problem before unloading and the temperature logger was restarted during the trip, move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if the transport lane is 'sea'.
2. If the transport lane is 'road' and the file has the mark 'repeat claimant', move to RECOVERY and add the mark 'repeat claimant'.
3. If the file has the mark 'repeat claimant', move to RECOVERY and add the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is more than 12,000 EUR.
4. If the declared value of the load is 60,000 EUR or less and the file has the mark 'logger gap', move to RECOVERY and add the mark 'repeat claimant'.
5. If the number of pallets is 12 or less and the receiver refused to take the goods, move to LIABILITY and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'document'.
6. If the declared value of the load is 10,000 EUR or less and the temperature logger was restarted during the trip, move to LIABILITY and add the mark 'logger gap'.
7. If the days since the previous event is 21 or less and the file has the mark 'logger gap', move to SENIOR REVIEW. Exception: this rule does not apply if this event is a 'inspection'.
8. In every other case, stay in ON HOLD.