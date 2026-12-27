# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the declared value of the load is 60,000 EUR or less and the number of pallets is more than 12, stay in INTAKE. Exception: this rule does not apply if the amount named in this event is more than 8,000 EUR.
2. If this event is a 'report', move to EVIDENCE and add the mark 'capped'.
3. In every other case, move to COLD CHECK.

### State EVIDENCE
1. If the cover type is 'extended' and part of the damaged goods has already been sold on, move to INTAKE and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is more than 12.
2. If the temperature logger was restarted during the trip, move to ON HOLD and add the mark 'logger gap'.
3. In every other case, move to SENIOR REVIEW and remove the mark 'capped'.

### State COLD CHECK
1. If the receiver refused to take the goods and this event is a 'document', move to ON HOLD. Exception: this rule does not apply if the file has the mark 'capped'.
2. If another company handled the goods on the way, move to ON HOLD.
3. In every other case, move to EVIDENCE and add the mark 'shared fault'.

### State SENIOR REVIEW
1. If the declared value of the load is more than 40,000 EUR and the cargo group is 'flowers', move to EVIDENCE. Exception: this rule does not apply if another company handled the goods on the way.
2. If another company handled the goods on the way, move to EVIDENCE and add the mark 'logger gap'.
3. In every other case, move to EVIDENCE.

### State ON HOLD
1. If the file does not have the mark 'repeat claimant' and the file does not have the mark 'shared fault', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'inspection'.
2. If the file has the mark 'shared fault', move to SENIOR REVIEW.
3. In every other case, move to SENIOR REVIEW.