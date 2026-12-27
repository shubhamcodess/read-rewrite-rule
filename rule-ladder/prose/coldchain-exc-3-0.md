# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the driver was told about the cold problem before unloading, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the months the shipper has been under contract is 12 or less. That exception itself does not count if the number of pallets is 30 or less. And that last point is ignored if this event is a 'call'.
2. If the declared value of the load is 60,000 EUR or less and the file does not have the mark 'logger gap', move to SENIOR REVIEW.
3. If the file has the mark 'logger gap' and the file has the mark 'late notice', move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if another company handled the goods on the way.
4. If this event is a 'inspection' and the cargo group is 'flowers', move to OFFER and add the mark 'shared fault'.
5. If the months the shipper has been under contract is more than 6 and the file has the mark 'late notice', move to EVIDENCE. Exception: this rule does not apply if the temperature logger was restarted during the trip. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if this event is a 'report'.
6. If the cover type is 'named-peril' and the file has the mark 'late notice', move to SENIOR REVIEW.
7. If the months the shipper has been under contract is 6 or less, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if this event is a 'call'. And that last point is ignored if another company handled the goods on the way.
8. In every other case, move to OFFER and add the mark 'shared fault'.

### State EVIDENCE
1. If the driver was told about the cold problem before unloading and the file has the mark 'repeat claimant', move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the temperature logger was restarted during the trip. And that last point is ignored if the cargo group is 'fish'.
2. If the receiver refused to take the goods and the temperature logger was restarted during the trip, move to OFFER.
3. If this event is a 'call' and the number of pallets is more than 12, move to OFFER. Exception: this rule does not apply if the months the shipper has been under contract is more than 6. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if the declared value of the load is more than 40,000 EUR.
4. If this event is a 'report' and the file has the mark 'late notice', stay in EVIDENCE and add the mark 'late notice'.
5. If the number of pallets is 12 or less, stay in EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'shared fault'. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the days since the previous event is 3 or less.
6. If the file has the mark 'late notice', move to OFFER.
7. If another company handled the goods on the way and the declared value of the load is more than 40,000 EUR, stay in EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'late notice'. That exception itself does not count if the file does not have the mark 'capped'. And that last point is ignored if the months the shipper has been under contract is more than 24.
8. In every other case, stay in EVIDENCE and add the mark 'late notice'.

### State SENIOR REVIEW
1. If the months the shipper has been under contract is 6 or less, stay in SENIOR REVIEW. Exception: this rule does not apply if the cover type is 'named-peril'. That exception itself does not count if the driver was told about the cold problem before unloading. And that last point is ignored if the file does not have the mark 'shared fault'.
2. If the amount named in this event is 1,500 EUR or less and the declared value of the load is 60,000 EUR or less, stay in SENIOR REVIEW.
3. If the receiver refused to take the goods and the file has the mark 'late notice', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'call'. That exception itself does not count if the file does not have the mark 'logger gap'. And that last point is ignored if the amount named in this event is 4,000 EUR or less.
4. If the number of pallets is more than 12, move to OFFER and add the mark 'late notice'.
5. If the file has the mark 'shared fault' and this event is a 'inspection', stay in SENIOR REVIEW. Exception: this rule does not apply if the temperature logger was restarted during the trip. That exception itself does not count if the receiver refused to take the goods. And that last point is ignored if the months the shipper has been under contract is 24 or less.
6. If the receiver refused to take the goods, stay in SENIOR REVIEW.
7. If the declared value of the load is more than 25,000 EUR, move to OFFER and add the mark 'late notice'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if another company handled the goods on the way.
8. In every other case, move to OFFER and add the mark 'late notice'.

### State OFFER
1. If another company handled the goods on the way and the temperature logger was restarted during the trip, move to SENIOR REVIEW. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the file does not have the mark 'repeat claimant'. And that last point is ignored if the amount named in this event is more than 4,000 EUR.
2. If the file has the mark 'repeat claimant' and the file does not have the mark 'shared fault', move to ON HOLD and add the mark 'late notice'.
3. If the file does not have the mark 'logger gap', move to INTAKE and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is 30 or less. That exception itself does not count if the temperature logger was restarted during the trip. And that last point is ignored if the driver was told about the cold problem before unloading.
4. If the driver was told about the cold problem before unloading and the number of pallets is 20 or less, move to ON HOLD and add the mark 'late notice'.
5. If the file has the mark 'late notice', move to INTAKE and add the mark 'shared fault'. Exception: this rule does not apply if the cover type is 'extended'. That exception itself does not count if the file has the mark 'repeat claimant'. And that last point is ignored if this event is a 'inspection'.
6. If the declared value of the load is 25,000 EUR or less and this event is a 'document', move to INTAKE and add the mark 'shared fault'.
7. If the declared value of the load is 40,000 EUR or less, stay in OFFER and add the mark 'late notice' and remove the mark 'repeat claimant'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the receiver refused to take the goods. And that last point is ignored if the number of pallets is more than 5.
8. In every other case, move to SENIOR REVIEW.

### State ON HOLD
1. If this event is a 'report' and the temperature logger was restarted during the trip, stay in ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 12. That exception itself does not count if the receiver refused to take the goods. And that last point is ignored if the amount named in this event is 1,500 EUR or less.
2. If the declared value of the load is 40,000 EUR or less and the cover type is 'extended', move to INTAKE and add the mark 'shared fault'.
3. If the number of pallets is more than 5, move to EVIDENCE. Exception: this rule does not apply if the file does not have the mark 'capped'. That exception itself does not count if the declared value of the load is 60,000 EUR or less. And that last point is ignored if the amount named in this event is more than 12,000 EUR.
4. If the declared value of the load is more than 40,000 EUR and the months the shipper has been under contract is 6 or less, move to EVIDENCE.
5. If the file does not have the mark 'logger gap' and the receiver refused to take the goods, move to OFFER. Exception: this rule does not apply if the cover type is 'extended'. That exception itself does not count if the file does not have the mark 'shared fault'. And that last point is ignored if this event is a 'report'.
6. If this event is a 'report', move to INTAKE and add the mark 'shared fault'.
7. If the months the shipper has been under contract is 24 or less and the number of pallets is 30 or less, stay in ON HOLD and add the mark 'late notice'. Exception: this rule does not apply if another company handled the goods on the way. That exception itself does not count if the transport lane is 'air'. And that last point is ignored if the driver was told about the cold problem before unloading.
8. In every other case, stay in ON HOLD and add the mark 'late notice'.