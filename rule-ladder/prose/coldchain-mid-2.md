# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file does not have the mark 'repeat claimant' and part of the damaged goods has already been sold on, move to OFFER and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'late notice'.
2. If this event is a 'inspection' and the file has the mark 'late notice', move to OFFER and add the mark 'logger gap'.
3. If the door seal was found broken or cut on arrival, move to VALUATION and add the mark 'repeat claimant'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
4. If the days since the previous event is more than 21, move to OFFER and add the mark 'logger gap'.
5. If the file has the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if the months the shipper has been under contract is more than 6.
6. If the declared value of the load is more than 40,000 EUR, move to ON HOLD and remove the mark 'repeat claimant'.
7. If the amount named in this event is 1,500 EUR or less and the driver was told about the cold problem before unloading, stay in INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
8. In every other case, stay in INTAKE and add the mark 'logger gap'.

### State VALUATION
1. If the days since the previous event is 14 or less and the door seal was found broken or cut on arrival, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'late notice'.
2. If the file has the mark 'late notice' and the file has the mark 'capped', move to ON HOLD and add the mark 'logger gap'.
3. If the file does not have the mark 'capped' and the file has the mark 'shared fault', stay in VALUATION and add the mark 'capped'. Exception: this rule does not apply if the number of pallets is 20 or less.
4. If part of the damaged goods has already been sold on and the file does not have the mark 'capped', move to INTAKE and add the mark 'late notice'.
5. If the door seal was found broken or cut on arrival and the file does not have the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'capped'.
6. If the amount named in this event is more than 4,000 EUR and the temperature logger was restarted during the trip, stay in VALUATION and add the mark 'capped'.
7. If the file has the mark 'logger gap' and part of the damaged goods has already been sold on, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
8. In every other case, move to SENIOR REVIEW and add the mark 'late notice'.

### State SENIOR REVIEW
1. If the number of pallets is 30 or less, stay in SENIOR REVIEW and add the mark 'logger gap' and remove the mark 'shared fault'. Exception: this rule does not apply if the cover type is 'basic'.
2. If this event is a 'report', move to ON HOLD and add the mark 'late notice'.
3. If part of the damaged goods has already been sold on and the file has the mark 'shared fault', stay in SENIOR REVIEW and add the mark 'logger gap' and remove the mark 'shared fault'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
4. If the file has the mark 'repeat claimant' and the number of pallets is more than 12, move to ON HOLD and add the mark 'late notice'.
5. If the number of pallets is 12 or less, move to ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'.
6. If the driver was told about the cold problem before unloading and the transport lane is 'air', move to VALUATION and remove the mark 'late notice'.
7. If this event is a 'inspection', move to ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less.
8. In every other case, move to VALUATION and remove the mark 'late notice'.

### State OFFER
1. If this event is a 'document' and the door seal was found broken or cut on arrival, stay in OFFER. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
2. If the file does not have the mark 'shared fault' and the amount named in this event is 4,000 EUR or less, move to ON HOLD and add the mark 'logger gap' and remove the mark 'late notice'.
3. If the months the shipper has been under contract is more than 36, move to ON HOLD and add the mark 'logger gap' and remove the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'logger gap'.
4. If the door seal was found broken or cut on arrival and the file does not have the mark 'late notice', stay in OFFER.
5. If the temperature logger was restarted during the trip and the file does not have the mark 'late notice', move to ON HOLD and add the mark 'logger gap' and remove the mark 'late notice'. Exception: this rule does not apply if the cover type is 'extended'.
6. If the cover type is 'extended', move to INTAKE and add the mark 'capped'.
7. If this event is a 'document' and the cover type is 'named-peril', move to ON HOLD and add the mark 'logger gap' and remove the mark 'late notice'. Exception: this rule does not apply if the transport lane is 'sea'.
8. In every other case, move to ON HOLD and add the mark 'logger gap' and remove the mark 'late notice'.

### State ON HOLD
1. If the cover type is 'named-peril' and this event is a 'call', move to INTAKE. Exception: this rule does not apply if the file has the mark 'shared fault'.
2. If the file has the mark 'shared fault' and the driver was told about the cold problem before unloading, move to INTAKE.
3. If the temperature logger was restarted during the trip and this event is a 'document', stay in ON HOLD. Exception: this rule does not apply if the number of pallets is 12 or less.
4. If the file has the mark 'logger gap' and the months the shipper has been under contract is more than 12, move to SENIOR REVIEW.
5. If the number of pallets is 20 or less, stay in ON HOLD. Exception: this rule does not apply if the cover type is 'basic'.
6. If the months the shipper has been under contract is 24 or less and this event is a 'call', move to SENIOR REVIEW.
7. If the number of pallets is more than 5 and the declared value of the load is 25,000 EUR or less, stay in ON HOLD. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
8. In every other case, move to SENIOR REVIEW.