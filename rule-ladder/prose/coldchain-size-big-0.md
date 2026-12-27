# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file does not have the mark 'repeat claimant' and the driver was told about the cold problem before unloading, move to EVIDENCE and add the mark 'logger gap'. Exception: this rule does not apply if the file does not have the mark 'shared fault'.
2. If this event is a 'document', move to EVIDENCE and add the mark 'logger gap'.
3. If the file does not have the mark 'late notice' and the number of pallets is 12 or less, move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'call'.
4. If the file does not have the mark 'shared fault' and the declared value of the load is 10,000 EUR or less, stay in INTAKE.
5. If part of the damaged goods has already been sold on and the driver was told about the cold problem before unloading, move to COLD CHECK and add the mark 'shared fault'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
6. If the cargo group is 'dairy' and the number of pallets is 12 or less, move to COLD CHECK and add the mark 'shared fault'.
7. If the door seal was found broken or cut on arrival and the days since the previous event is 3 or less, stay in INTAKE. Exception: this rule does not apply if this event is a 'inspection'.
8. In every other case, move to COLD CHECK and add the mark 'shared fault'.

### State EVIDENCE
1. If another company handled the goods on the way and this event is a 'document', move to VALUATION and add the mark 'late notice' and remove the mark 'logger gap'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
2. If the number of pallets is 5 or less, stay in EVIDENCE and remove the mark 'logger gap'.
3. If the door seal was found broken or cut on arrival, move to ON HOLD. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR.
4. If the number of pallets is more than 12 and this event is a 'report', stay in EVIDENCE and remove the mark 'logger gap'.
5. If the file does not have the mark 'capped', move to VALUATION and add the mark 'late notice' and remove the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way.
6. If the amount named in this event is more than 12,000 EUR and the days since the previous event is 14 or less, move to VALUATION and add the mark 'late notice' and remove the mark 'logger gap'.
7. If the driver was told about the cold problem before unloading, move to ON HOLD. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
8. In every other case, move to ON HOLD.

### State COLD CHECK
1. If the number of pallets is 12 or less and the cargo group is 'flowers', move to RECOVERY. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If the declared value of the load is more than 60,000 EUR, move to INTAKE.
3. If part of the damaged goods has already been sold on and the cargo group is 'dairy', move to RECOVERY. Exception: this rule does not apply if this event is a 'inspection'.
4. If the driver was told about the cold problem before unloading and the number of pallets is 12 or less, move to ON HOLD.
5. If the days since the previous event is more than 14, move to ON HOLD. Exception: this rule does not apply if the declared value of the load is 25,000 EUR or less.
6. If the file does not have the mark 'capped' and the days since the previous event is more than 3, move to RECOVERY.
7. If the file has the mark 'shared fault' and the declared value of the load is 60,000 EUR or less, move to ON HOLD. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
8. In every other case, move to INTAKE.

### State LIABILITY
1. If the file does not have the mark 'repeat claimant', move to VALUATION. Exception: this rule does not apply if the months the shipper has been under contract is 36 or less.
2. If the file has the mark 'late notice', move to VALUATION.
3. If the number of pallets is 30 or less, move to VALUATION. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
4. If the driver was told about the cold problem before unloading and the amount named in this event is 8,000 EUR or less, move to VALUATION.
5. If the file does not have the mark 'logger gap' and the door seal was found broken or cut on arrival, stay in LIABILITY. Exception: this rule does not apply if this event is a 'call'.
6. If the file does not have the mark 'repeat claimant' and the months the shipper has been under contract is more than 12, stay in LIABILITY.
7. If part of the damaged goods has already been sold on, move to COLD CHECK.
8. In every other case, stay in LIABILITY.

### State VALUATION
1. If the transport lane is 'sea', move to LIABILITY and remove the mark 'logger gap'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
2. If the door seal was found broken or cut on arrival and this event is a 'document', move to OFFER.
3. If the driver was told about the cold problem before unloading and the amount named in this event is more than 1,500 EUR, move to ON HOLD. Exception: this rule does not apply if this event is a 'report'.
4. If the declared value of the load is more than 40,000 EUR and this event is a 'inspection', move to ON HOLD.
5. If the number of pallets is more than 30 and this event is a 'inspection', move to RECOVERY and add the mark 'late notice'. Exception: this rule does not apply if the amount named in this event is more than 8,000 EUR.
6. If the cover type is 'named-peril', move to OFFER.
7. If the driver was told about the cold problem before unloading, move to ON HOLD. Exception: this rule does not apply if the declared value of the load is more than 40,000 EUR.
8. In every other case, move to ON HOLD.

### State SENIOR REVIEW
1. If the file has the mark 'shared fault' and the door seal was found broken or cut on arrival, move to VALUATION. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR.
2. If the cargo group is 'vaccines', move to COLD CHECK.
3. If the driver was told about the cold problem before unloading, move to VALUATION. Exception: this rule does not apply if the file has the mark 'late notice'.
4. If this event is a 'document' and another company handled the goods on the way, move to VALUATION.
5. If the days since the previous event is 21 or less and the file does not have the mark 'late notice', move to VALUATION. Exception: this rule does not apply if part of the damaged goods has already been sold on.
6. If the file does not have the mark 'repeat claimant' and the file has the mark 'late notice', move to COLD CHECK.
7. If the declared value of the load is more than 40,000 EUR and the file does not have the mark 'logger gap', move to RECOVERY and add the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
8. In every other case, move to COLD CHECK.

### State OFFER
1. If the file does not have the mark 'shared fault' and the file has the mark 'late notice', stay in OFFER. Exception: this rule does not apply if the number of pallets is 20 or less.
2. If the file does not have the mark 'repeat claimant' and the file does not have the mark 'logger gap', move to VALUATION.
3. If this event is a 'call', move to VALUATION. Exception: this rule does not apply if the days since the previous event is more than 14.
4. If part of the damaged goods has already been sold on and the declared value of the load is 10,000 EUR or less, stay in OFFER.
5. If the number of pallets is 30 or less and the driver was told about the cold problem before unloading, move to VALUATION. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
6. If this event is a 'inspection', move to VALUATION.
7. If part of the damaged goods has already been sold on and another company handled the goods on the way, move to SENIOR REVIEW and remove the mark 'late notice'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
8. In every other case, move to VALUATION.

### State RECOVERY
1. If the file has the mark 'late notice' and this event is a 'inspection', move to EVIDENCE. Exception: this rule does not apply if the file has the mark 'logger gap'.
2. If the months the shipper has been under contract is more than 12 and the number of pallets is more than 30, move to VALUATION and add the mark 'shared fault'.
3. If another company handled the goods on the way and the amount named in this event is more than 4,000 EUR, move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'shared fault'.
4. If the door seal was found broken or cut on arrival and the cover type is 'named-peril', move to OFFER and add the mark 'shared fault'.
5. If the transport lane is 'sea', move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the declared value of the load is 25,000 EUR or less.
6. If the file has the mark 'late notice' and the amount named in this event is 12,000 EUR or less, move to VALUATION and add the mark 'shared fault'.
7. If the number of pallets is 30 or less, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the days since the previous event is more than 3.
8. In every other case, move to INTAKE and add the mark 'repeat claimant'.

### State ON HOLD
1. If the file has the mark 'shared fault' and the number of pallets is more than 30, move to COLD CHECK. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If the file has the mark 'late notice' and the cargo group is 'dairy', move to VALUATION and add the mark 'late notice'.
3. If the file has the mark 'shared fault' and the amount named in this event is more than 4,000 EUR, move to COLD CHECK. Exception: this rule does not apply if part of the damaged goods has already been sold on.
4. If the number of pallets is more than 12 and the file does not have the mark 'shared fault', move to VALUATION and add the mark 'late notice'.
5. If the file has the mark 'late notice', move to VALUATION and add the mark 'late notice'. Exception: this rule does not apply if the file does not have the mark 'shared fault'.
6. If the months the shipper has been under contract is more than 24, move to SENIOR REVIEW.
7. If the file does not have the mark 'late notice', move to COLD CHECK. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR.
8. In every other case, move to VALUATION and add the mark 'late notice'.