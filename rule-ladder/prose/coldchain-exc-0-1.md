# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the declared value of the load is 10,000 EUR or less and the days since the previous event is more than 7, move to ON HOLD.
2. If another company handled the goods on the way and the driver was told about the cold problem before unloading, move to EVIDENCE.
3. If part of the damaged goods has already been sold on and the file does not have the mark 'shared fault', move to VALUATION and add the mark 'repeat claimant'.
4. If the number of pallets is 12 or less and the receiver refused to take the goods, move to VALUATION and add the mark 'repeat claimant'.
5. If the transport lane is 'air' and the declared value of the load is more than 60,000 EUR, move to EVIDENCE.
6. If the months the shipper has been under contract is more than 12 and the file has the mark 'logger gap', move to ON HOLD.
7. If the cover type is 'named-peril' and the amount named in this event is more than 12,000 EUR, move to VALUATION and add the mark 'repeat claimant'.
8. In every other case, move to OFFER and remove the mark 'repeat claimant'.

### State EVIDENCE
1. If another company handled the goods on the way and the file has the mark 'logger gap', move to INTAKE and add the mark 'logger gap'.
2. If the file has the mark 'logger gap' and the declared value of the load is 60,000 EUR or less, move to OFFER.
3. If the declared value of the load is 10,000 EUR or less and the driver was told about the cold problem before unloading, move to INTAKE and add the mark 'logger gap'.
4. If this event is a 'document', move to OFFER.
5. If the number of pallets is more than 30, move to VALUATION.
6. If the file does not have the mark 'shared fault' and the transport lane is 'air', stay in EVIDENCE.
7. If the file has the mark 'logger gap', move to VALUATION.
8. In every other case, move to OFFER.

### State VALUATION
1. If the driver was told about the cold problem before unloading and the file does not have the mark 'repeat claimant', stay in VALUATION.
2. If the amount named in this event is 8,000 EUR or less and the file has the mark 'repeat claimant', move to INTAKE and add the mark 'logger gap' and remove the mark 'repeat claimant'.
3. If the cargo group is 'dairy' and the file does not have the mark 'late notice', stay in VALUATION.
4. If this event is a 'document', move to ON HOLD and add the mark 'logger gap'.
5. If the number of pallets is more than 30 and the cover type is 'extended', move to INTAKE and add the mark 'logger gap' and remove the mark 'repeat claimant'.
6. If the number of pallets is 12 or less, stay in VALUATION.
7. If the file does not have the mark 'logger gap', move to OFFER and add the mark 'logger gap' and remove the mark 'capped'.
8. In every other case, move to ON HOLD and add the mark 'logger gap'.

### State OFFER
1. If the declared value of the load is more than 25,000 EUR and the amount named in this event is 4,000 EUR or less, move to VALUATION.
2. If the cover type is 'named-peril', move to VALUATION.
3. If the file does not have the mark 'late notice' and the driver was told about the cold problem before unloading, stay in OFFER and add the mark 'logger gap'.
4. If the declared value of the load is more than 60,000 EUR, stay in OFFER and add the mark 'logger gap'.
5. If part of the damaged goods has already been sold on, move to EVIDENCE.
6. If another company handled the goods on the way and the file does not have the mark 'shared fault', move to VALUATION.
7. If the transport lane is 'sea', move to EVIDENCE.
8. In every other case, move to EVIDENCE.

### State ON HOLD
1. If the number of pallets is 5 or less and the file has the mark 'repeat claimant', stay in ON HOLD.
2. If this event is a 'call' and the months the shipper has been under contract is more than 36, stay in ON HOLD.
3. If the receiver refused to take the goods and the months the shipper has been under contract is more than 36, move to EVIDENCE.
4. If the amount named in this event is 8,000 EUR or less and the file does not have the mark 'shared fault', move to EVIDENCE.
5. If the file does not have the mark 'logger gap', stay in ON HOLD.
6. If the file has the mark 'repeat claimant' and the months the shipper has been under contract is 24 or less, move to EVIDENCE.
7. If the days since the previous event is more than 3, move to OFFER.
8. In every other case, stay in ON HOLD.