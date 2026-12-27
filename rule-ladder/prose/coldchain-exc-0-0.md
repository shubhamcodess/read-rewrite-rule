# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the months the shipper has been under contract is 24 or less and this event is a 'call', stay in INTAKE and add the mark 'capped'.
2. If the driver was told about the cold problem before unloading and the file does not have the mark 'repeat claimant', stay in INTAKE and add the mark 'capped'.
3. If the number of pallets is 5 or less and this event is a 'inspection', stay in INTAKE and add the mark 'capped'.
4. If the file does not have the mark 'repeat claimant' and the file does not have the mark 'shared fault', move to SENIOR REVIEW and remove the mark 'capped'.
5. If the transport lane is 'sea' and the file does not have the mark 'capped', stay in INTAKE and add the mark 'capped'.
6. If the amount named in this event is 8,000 EUR or less and the file has the mark 'shared fault', move to SENIOR REVIEW and remove the mark 'capped'.
7. If the file does not have the mark 'logger gap' and the file has the mark 'late notice', move to SENIOR REVIEW and remove the mark 'capped'.
8. In every other case, move to ON HOLD.

### State EVIDENCE
1. If the file does not have the mark 'late notice' and the driver was told about the cold problem before unloading, stay in EVIDENCE.
2. If the amount named in this event is more than 12,000 EUR, move to ON HOLD.
3. If the number of pallets is 5 or less, move to ON HOLD.
4. If the file does not have the mark 'late notice' and the days since the previous event is 21 or less, move to ON HOLD.
5. If the months the shipper has been under contract is more than 6 and the receiver refused to take the goods, stay in EVIDENCE.
6. If the file does not have the mark 'logger gap' and the amount named in this event is more than 4,000 EUR, stay in EVIDENCE.
7. If another company handled the goods on the way and the number of pallets is more than 5, stay in EVIDENCE.
8. In every other case, stay in EVIDENCE.

### State LIABILITY
1. If the driver was told about the cold problem before unloading and the number of pallets is 20 or less, stay in LIABILITY.
2. If the declared value of the load is 25,000 EUR or less and the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'late notice'.
3. If the cover type is 'named-peril' and the file does not have the mark 'logger gap', move to EVIDENCE and add the mark 'late notice'.
4. If the months the shipper has been under contract is more than 36 and this event is a 'call', stay in LIABILITY.
5. If this event is a 'inspection', move to EVIDENCE and add the mark 'late notice'.
6. If the days since the previous event is more than 7, stay in LIABILITY.
7. If the months the shipper has been under contract is more than 24 and the file does not have the mark 'shared fault', move to SENIOR REVIEW and add the mark 'repeat claimant'.
8. In every other case, move to SENIOR REVIEW and add the mark 'repeat claimant'.

### State SENIOR REVIEW
1. If the cargo group is 'fish' and the file does not have the mark 'capped', move to LIABILITY and add the mark 'capped'.
2. If the cargo group is 'flowers', move to INTAKE and add the mark 'shared fault'.
3. If the file does not have the mark 'repeat claimant' and the months the shipper has been under contract is more than 36, stay in SENIOR REVIEW.
4. If the file does not have the mark 'shared fault' and this event is a 'inspection', move to EVIDENCE and add the mark 'capped'.
5. If the file does not have the mark 'late notice' and the file has the mark 'capped', move to EVIDENCE and add the mark 'capped'.
6. If the months the shipper has been under contract is 24 or less and the file has the mark 'late notice', move to EVIDENCE and add the mark 'capped'.
7. If this event is a 'call' and the door seal was found broken or cut on arrival, move to EVIDENCE and add the mark 'capped'.
8. In every other case, move to INTAKE and add the mark 'shared fault'.

### State ON HOLD
1. If this event is a 'report' and the file does not have the mark 'capped', move to SENIOR REVIEW and add the mark 'late notice' and remove the mark 'capped'.
2. If this event is a 'document' and the declared value of the load is more than 60,000 EUR, stay in ON HOLD and add the mark 'repeat claimant' and remove the mark 'late notice'.
3. If the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'late notice' and remove the mark 'capped'.
4. If this event is a 'call' and the months the shipper has been under contract is more than 12, move to EVIDENCE.
5. If the cover type is 'named-peril', move to SENIOR REVIEW and add the mark 'late notice' and remove the mark 'capped'.
6. If the door seal was found broken or cut on arrival and the driver was told about the cold problem before unloading, move to EVIDENCE.
7. If the file does not have the mark 'late notice' and the file has the mark 'shared fault', stay in ON HOLD and add the mark 'repeat claimant' and remove the mark 'late notice'.
8. In every other case, move to EVIDENCE.