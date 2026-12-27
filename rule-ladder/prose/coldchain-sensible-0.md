# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the days since the previous event is more than 14, move to EVIDENCE and add the mark 'late notice'. Exception: this rule does not apply if the months the shipper has been under contract is more than 36. That exception itself does not count if the temperature logger was restarted during the trip.
2. If the receiver refused to take the goods and this event is a 'report', move to COLD CHECK.
3. If the door seal was found broken or cut on arrival, move to LIABILITY. Exception: this rule does not apply if the receiver refused to take the goods.
4. If the declared value of the load is more than 60,000 EUR and the cover type is 'basic', move to SENIOR REVIEW. Exception: this rule does not apply if the months the shipper has been under contract is more than 24.
5. If part of the damaged goods has already been sold on and the file does not have the mark 'capped', move to ON HOLD and add the mark 'capped'.
6. If this event is a 'document' and the days since the previous event is 7 or less, move to COLD CHECK.
7. In every other case, move to EVIDENCE.

### State EVIDENCE
1. If the temperature logger was restarted during the trip and the file does not have the mark 'logger gap', move to COLD CHECK and add the mark 'logger gap'.
2. If the file has the mark 'late notice' and the days since the previous event is more than 21, move to ON HOLD. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 16,000 EUR.
3. If this event is a 'document' and the cargo group is 'vaccines', move to SENIOR REVIEW. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the file has the mark 'logger gap'.
4. If this event is a 'inspection', move to COLD CHECK.
5. If the door seal was found broken or cut on arrival and another company handled the goods on the way, move to LIABILITY and add the mark 'shared fault'.
6. If the amount named in this event is more than 8,000 EUR and this event is a 'call', move to ON HOLD. Exception: this rule does not apply if the months the shipper has been under contract is more than 12.
7. In every other case, stay in EVIDENCE.

### State COLD CHECK
1. If the temperature logger was restarted during the trip and the cargo group is 'vaccines', move to SENIOR REVIEW and add the mark 'logger gap'.
2. If the driver was told about the cold problem before unloading and it is not the case that another company handled the goods on the way, move to LIABILITY. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the door seal was found broken or cut on arrival.
3. If the driver was told about the cold problem before unloading and another company handled the goods on the way, move to LIABILITY and add the mark 'shared fault'.
4. If the file has the mark 'logger gap' and this event is a 'report', move to EVIDENCE and remove the mark 'logger gap'. Exception: this rule does not apply if the file has been moved into ON HOLD at least 2 times before this event.
5. If the receiver refused to take the goods and the number of pallets is more than 20, move to LIABILITY.
6. If this event is a 'inspection' and the days since the previous event is 7 or less, move to VALUATION. Exception: this rule does not apply if the file has the mark 'late notice'.
7. If the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to SENIOR REVIEW.
8. In every other case, move to LIABILITY.

### State LIABILITY
1. If the cover type is 'named-peril' and it is not the case that the door seal was found broken or cut on arrival, move to OFFER and add the mark 'capped'. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If another company handled the goods on the way and the transport lane is 'sea', move to VALUATION and add the mark 'shared fault'.
3. If the file has the mark 'shared fault' and the amount named in this event is more than 4,000 EUR, move to SENIOR REVIEW. Exception: this rule does not apply if the cover type is 'extended'. That exception itself does not count if the file has the mark 'repeat claimant'.
4. If the file has the mark 'late notice' and the cover type is 'basic', move to OFFER and add the mark 'capped'. Exception: this rule does not apply if the driver was told about the cold problem before unloading. That exception itself does not count if the days since the previous event is more than 21.
5. If the door seal was found broken or cut on arrival, move to VALUATION.
6. If this event is a 'call', move to ON HOLD. Exception: this rule does not apply if the months the shipper has been under contract is more than 24.
7. In every other case, move to VALUATION.

### State VALUATION
1. If part of the damaged goods has already been sold on and the file does not have the mark 'capped', move to LIABILITY and add the mark 'capped'.
2. If the declared value of the load is more than 40,000 EUR and the amount named in this event is more than 8,000 EUR, move to SENIOR REVIEW. Exception: this rule does not apply if the file has the mark 'capped'.
3. If the running total of all event amounts so far, this one included, is more than 32,000 EUR and the file does not have the mark 'repeat claimant', move to SENIOR REVIEW and add the mark 'repeat claimant'.
4. If the file has the mark 'shared fault' and this event is a 'document', move to OFFER. Exception: this rule does not apply if the receiver refused to take the goods.
5. If the number of pallets is 5 or less and the amount named in this event is 1,500 EUR or less, move to OFFER.
6. If this event is a 'inspection', move to COLD CHECK. Exception: this rule does not apply if the file has the mark 'logger gap'.
7. If the days since the previous event is more than 21, move to ON HOLD.
8. In every other case, move to OFFER.

### State SENIOR REVIEW
1. If the file has the mark 'repeat claimant' and the file has the mark 'late notice', move to ON HOLD. Exception: this rule does not apply if the cargo group is 'vaccines'.
2. If this event is a 'inspection' and the driver was told about the cold problem before unloading, move to VALUATION and remove the mark 'shared fault'.
3. If the file has been moved into ON HOLD at least 2 times before this event, move to OFFER and add the mark 'capped'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 32,000 EUR.
4. If this event is a 'document' and it is not the case that the temperature logger was restarted during the trip, move to VALUATION. Exception: this rule does not apply if the file has the mark 'logger gap'. That exception itself does not count if the months the shipper has been under contract is more than 36.
5. If the door seal was found broken or cut on arrival and the transport lane is 'road', move to LIABILITY.
6. If the amount named in this event is more than 12,000 EUR, stay in SENIOR REVIEW and add the mark 'repeat claimant'.
7. In every other case, move to VALUATION.

### State ON HOLD
1. If this event is a 'call' and the days since the previous event is 3 or less, stay in ON HOLD.
2. If this event is a 'document' and the file has the mark 'logger gap', move to EVIDENCE and remove the mark 'logger gap'.
3. If this event is a 'document', move to COLD CHECK. Exception: this rule does not apply if the file has the mark 'late notice'. That exception itself does not count if the months the shipper has been under contract is more than 12.
4. If the days since the previous event is more than 21 and the file does not have the mark 'capped', move to OFFER and add the mark 'capped'.
5. If the receiver refused to take the goods, move to LIABILITY.
6. If the file has been moved into ON HOLD at least 3 times before this event, move to SENIOR REVIEW.
7. In every other case, move to EVIDENCE.

### State OFFER
1. If this event is a 'call' and the amount named in this event is more than 4,000 EUR, move to VALUATION. Exception: this rule does not apply if the file has the mark 'capped'.
2. If part of the damaged goods has already been sold on and the file does not have the mark 'shared fault', move to LIABILITY and add the mark 'shared fault'.
3. If another company handled the goods on the way and the file has the mark 'capped', move to SENIOR REVIEW.
4. If this event is a 'document' and the running total of all event amounts so far, this one included, is more than 24,000 EUR, move to SENIOR REVIEW. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
5. If the days since the previous event is more than 21, move to ON HOLD.
6. If the driver was told about the cold problem before unloading and the file has the mark 'late notice', move to LIABILITY and remove the mark 'late notice'.
7. In every other case, stay in OFFER.