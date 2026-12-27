# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the driver was told about the cold problem before unloading, move to EVIDENCE. Exception: this rule does not apply if this event is a 'inspection'.
2. If the receiver refused to take the goods, move to COLD CHECK and add the mark 'late notice'.
3. In every other case, move to ON HOLD and add the mark 'capped'.

### State EVIDENCE
1. If the file does not have the mark 'logger gap', move to SENIOR REVIEW and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is more than 40,000 EUR.
2. If the months the shipper has been under contract is 24 or less and the amount named in this event is 8,000 EUR or less, stay in EVIDENCE and add the mark 'capped'.
3. In every other case, move to SENIOR REVIEW and add the mark 'logger gap' and remove the mark 'shared fault'.

### State COLD CHECK
1. If the file does not have the mark 'shared fault' and the receiver refused to take the goods, move to SENIOR REVIEW. Exception: this rule does not apply if this event is a 'document'.
2. If the driver was told about the cold problem before unloading, stay in COLD CHECK.
3. In every other case, move to SENIOR REVIEW and add the mark 'capped'.

### State SENIOR REVIEW
1. If the file does not have the mark 'late notice' and the file has the mark 'capped', move to COLD CHECK. Exception: this rule does not apply if the amount named in this event is more than 12,000 EUR.
2. If the months the shipper has been under contract is more than 12 and the cargo group is 'fish', move to COLD CHECK.
3. In every other case, move to INTAKE and add the mark 'capped'.

### State ON HOLD
1. If the file does not have the mark 'shared fault' and the amount named in this event is more than 8,000 EUR, stay in ON HOLD. Exception: this rule does not apply if the declared value of the load is 10,000 EUR or less.
2. If this event is a 'call', move to COLD CHECK and add the mark 'logger gap'.
3. In every other case, move to SENIOR REVIEW and add the mark 'shared fault'.