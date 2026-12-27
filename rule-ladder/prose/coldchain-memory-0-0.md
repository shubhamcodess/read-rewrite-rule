# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the cover type is 'extended' and the receiver refused to take the goods, move to EVIDENCE. Exception: this rule does not apply if the months the shipper has been under contract is 24 or less.
2. If the months the shipper has been under contract is more than 24 and this event is a 'document', move to EVIDENCE.
3. If this event is a 'inspection' and the amount named in this event is more than 8,000 EUR, move to ON HOLD. Exception: this rule does not apply if the days since the previous event is more than 3.
4. If the number of pallets is 12 or less, move to VALUATION.
5. If the months the shipper has been under contract is more than 24 and the driver was told about the cold problem before unloading, move to OFFER. Exception: this rule does not apply if the declared value of the load is more than 40,000 EUR.
6. If the cargo group is 'dairy' and the driver was told about the cold problem before unloading, move to OFFER.
7. If the door seal was found broken or cut on arrival, move to ON HOLD. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less.
8. In every other case, move to VALUATION.

### State EVIDENCE
1. If the receiver refused to take the goods and the door seal was found broken or cut on arrival, move to VALUATION. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If the receiver refused to take the goods and the transport lane is 'sea', move to INTAKE.
3. If the declared value of the load is more than 10,000 EUR and the door seal was found broken or cut on arrival, move to ON HOLD. Exception: this rule does not apply if the number of pallets is 30 or less.
4. If the months the shipper has been under contract is 36 or less and the receiver refused to take the goods, move to INTAKE.
5. If the amount named in this event is 8,000 EUR or less, move to VALUATION. Exception: this rule does not apply if the receiver refused to take the goods.
6. If the amount named in this event is more than 8,000 EUR, stay in EVIDENCE.
7. If the days since the previous event is more than 14 and the months the shipper has been under contract is more than 6, move to ON HOLD. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
8. In every other case, move to OFFER.

### State VALUATION
1. If the transport lane is 'sea' and the driver was told about the cold problem before unloading, stay in VALUATION. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
2. If this event is a 'document', move to OFFER.
3. If the door seal was found broken or cut on arrival and the number of pallets is more than 12, move to EVIDENCE. Exception: this rule does not apply if the days since the previous event is more than 14.
4. If the amount named in this event is more than 8,000 EUR and the days since the previous event is 7 or less, stay in VALUATION.
5. If the driver was told about the cold problem before unloading and the days since the previous event is more than 14, stay in VALUATION. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
6. If the number of pallets is more than 5 and the months the shipper has been under contract is more than 36, stay in VALUATION.
7. If the declared value of the load is 25,000 EUR or less, move to EVIDENCE. Exception: this rule does not apply if the number of pallets is 30 or less.
8. In every other case, move to OFFER.

### State OFFER
1. If the months the shipper has been under contract is 36 or less and the receiver refused to take the goods, move to ON HOLD. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If the days since the previous event is more than 7 and the months the shipper has been under contract is 6 or less, move to EVIDENCE.
3. If this event is a 'report', move to EVIDENCE. Exception: this rule does not apply if the days since the previous event is more than 21.
4. If the amount named in this event is more than 8,000 EUR and the receiver refused to take the goods, move to EVIDENCE.
5. If this event is a 'document', stay in OFFER. Exception: this rule does not apply if the transport lane is 'sea'.
6. If the months the shipper has been under contract is more than 6 and another company handled the goods on the way, move to ON HOLD.
7. If the number of pallets is more than 12, stay in OFFER. Exception: this rule does not apply if the declared value of the load is 60,000 EUR or less.
8. In every other case, move to ON HOLD.

### State ON HOLD
1. If the declared value of the load is 10,000 EUR or less, move to INTAKE. Exception: this rule does not apply if this event is a 'inspection'.
2. If this event is a 'inspection' and the receiver refused to take the goods, move to INTAKE.
3. If this event is a 'report' and the transport lane is 'air', move to OFFER. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
4. If the amount named in this event is more than 12,000 EUR, stay in ON HOLD.
5. If this event is a 'call', stay in ON HOLD. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less.
6. If the receiver refused to take the goods and the transport lane is 'rail', move to VALUATION.
7. If the driver was told about the cold problem before unloading, stay in ON HOLD. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
8. In every other case, move to INTAKE.