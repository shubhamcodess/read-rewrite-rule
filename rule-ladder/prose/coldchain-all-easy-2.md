# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the temperature logger was restarted during the trip, move to ON HOLD.
2. If this event is a 'report' and the months the shipper has been under contract is more than 6, move to ON HOLD.
3. In every other case, move to EVIDENCE.

### State EVIDENCE
1. If the cover type is 'basic', stay in EVIDENCE.
2. If the months the shipper has been under contract is more than 24, move to INTAKE.
3. In every other case, move to ON HOLD.

### State ON HOLD
1. If this event is a 'report', move to EVIDENCE.
2. If the number of pallets is 30 or less and the declared value of the load is 40,000 EUR or less, move to EVIDENCE.
3. In every other case, move to EVIDENCE.