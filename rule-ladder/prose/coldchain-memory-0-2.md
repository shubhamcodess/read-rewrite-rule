# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If another company handled the goods on the way and the months the shipper has been under contract is more than 36, move to EVIDENCE. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If the number of pallets is more than 30, move to VALUATION.
3. If the days since the previous event is 3 or less, move to VALUATION. Exception: this rule does not apply if the months the shipper has been under contract is 36 or less.
4. If the cover type is 'named-peril' and another company handled the goods on the way, stay in INTAKE.
5. If the driver was told about the cold problem before unloading and the months the shipper has been under contract is more than 24, stay in INTAKE. Exception: this rule does not apply if the days since the previous event is more than 3.
6. If the declared value of the load is 40,000 EUR or less and the temperature logger was restarted during the trip, move to VALUATION.
7. If the months the shipper has been under contract is more than 12 and the transport lane is 'road', stay in INTAKE. Exception: this rule does not apply if this event is a 'call'.
8. In every other case, move to EVIDENCE.

### State EVIDENCE
1. If the months the shipper has been under contract is 6 or less and the transport lane is 'road', move to VALUATION. Exception: this rule does not apply if the receiver refused to take the goods.
2. If this event is a 'call', stay in EVIDENCE.
3. If the driver was told about the cold problem before unloading and the number of pallets is more than 5, move to ON HOLD. Exception: this rule does not apply if the cargo group is 'fish'.
4. If this event is a 'document' and the amount named in this event is 12,000 EUR or less, move to SENIOR REVIEW.
5. If the cover type is 'extended', stay in EVIDENCE. Exception: this rule does not apply if the number of pallets is 30 or less.
6. If the months the shipper has been under contract is more than 12 and the cover type is 'basic', move to SENIOR REVIEW.
7. If this event is a 'report' and the receiver refused to take the goods, move to VALUATION. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR.
8. In every other case, move to ON HOLD.

### State VALUATION
1. If this event is a 'document' and the temperature logger was restarted during the trip, stay in VALUATION. Exception: this rule does not apply if the days since the previous event is 3 or less.
2. If the temperature logger was restarted during the trip and the driver was told about the cold problem before unloading, move to SENIOR REVIEW.
3. If the days since the previous event is 7 or less and this event is a 'document', move to EVIDENCE. Exception: this rule does not apply if the transport lane is 'air'.
4. If this event is a 'inspection' and the days since the previous event is 14 or less, stay in VALUATION.
5. If this event is a 'document' and the transport lane is 'road', stay in VALUATION. Exception: this rule does not apply if the number of pallets is more than 5.
6. If another company handled the goods on the way and the number of pallets is 20 or less, stay in VALUATION.
7. If the days since the previous event is more than 21 and the months the shipper has been under contract is more than 12, move to EVIDENCE. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
8. In every other case, move to SENIOR REVIEW.

### State SENIOR REVIEW
1. If the number of pallets is 5 or less and the months the shipper has been under contract is more than 36, move to ON HOLD. Exception: this rule does not apply if another company handled the goods on the way.
2. If the amount named in this event is 8,000 EUR or less and the days since the previous event is 21 or less, move to ON HOLD.
3. If the temperature logger was restarted during the trip, move to ON HOLD. Exception: this rule does not apply if the receiver refused to take the goods.
4. If this event is a 'call' and the days since the previous event is 3 or less, move to INTAKE.
5. If the driver was told about the cold problem before unloading and another company handled the goods on the way, move to EVIDENCE. Exception: this rule does not apply if the number of pallets is 5 or less.
6. If the cargo group is 'fish' and the temperature logger was restarted during the trip, move to INTAKE.
7. If this event is a 'document' and the months the shipper has been under contract is 36 or less, move to INTAKE. Exception: this rule does not apply if another company handled the goods on the way.
8. In every other case, stay in SENIOR REVIEW.

### State ON HOLD
1. If this event is a 'inspection', stay in ON HOLD. Exception: this rule does not apply if the cargo group is 'flowers'.
2. If the days since the previous event is more than 14 and the months the shipper has been under contract is more than 24, move to EVIDENCE.
3. If the number of pallets is 30 or less, move to SENIOR REVIEW. Exception: this rule does not apply if the declared value of the load is 40,000 EUR or less.
4. If the days since the previous event is 14 or less, move to EVIDENCE.
5. If the declared value of the load is more than 60,000 EUR, move to SENIOR REVIEW. Exception: this rule does not apply if the cargo group is 'flowers'.
6. If the number of pallets is more than 12 and the months the shipper has been under contract is more than 6, move to VALUATION.
7. If the temperature logger was restarted during the trip, stay in ON HOLD. Exception: this rule does not apply if the cover type is 'basic'.
8. In every other case, move to SENIOR REVIEW.