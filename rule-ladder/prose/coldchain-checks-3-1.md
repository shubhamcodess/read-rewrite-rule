# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the driver was told about the cold problem before unloading and this event is a 'inspection', move to LIABILITY and add the mark 'repeat claimant' and remove the mark 'late notice'. Exception: this rule does not apply if the file has the mark 'logger gap'.
2. If the driver was told about the cold problem before unloading, move to LIABILITY and add the mark 'repeat claimant' and remove the mark 'late notice'.
3. In every other case, move to LIABILITY and add the mark 'capped'.

### State LIABILITY
1. If the months the shipper has been under contract is 12 or less and the file does not have the mark 'shared fault', move to INTAKE and remove the mark 'shared fault'. Exception: this rule does not apply if the declared value of the load is 25,000 EUR or less.
2. If the driver was told about the cold problem before unloading, move to ON HOLD and remove the mark 'shared fault'.
3. In every other case, move to VALUATION.

### State VALUATION
1. If the days since the previous event is more than 7, move to OFFER. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
2. If the file has the mark 'repeat claimant' and the cover type is 'named-peril', move to OFFER.
3. In every other case, move to INTAKE and add the mark 'repeat claimant'.

### State OFFER
1. If the driver was told about the cold problem before unloading, move to ON HOLD and add the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'inspection'.
2. If the number of pallets is more than 5 and the declared value of the load is 40,000 EUR or less, move to LIABILITY and add the mark 'logger gap'.
3. In every other case, move to INTAKE and add the mark 'repeat claimant'.

### State ON HOLD
1. If part of the damaged goods has already been sold on and the file does not have the mark 'logger gap', move to VALUATION and add the mark 'shared fault' and remove the mark 'logger gap'. Exception: this rule does not apply if the transport lane is 'rail'.
2. If another company handled the goods on the way, move to OFFER and add the mark 'logger gap'.
3. In every other case, move to OFFER and remove the mark 'shared fault'.