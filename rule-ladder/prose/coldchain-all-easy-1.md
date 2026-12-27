# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the cover type is 'named-peril' and the door seal was found broken or cut on arrival, stay in INTAKE.
2. If the amount named in this event is more than 1,500 EUR and the declared value of the load is 25,000 EUR or less, stay in INTAKE.
3. In every other case, move to VALUATION.

### State VALUATION
1. If the door seal was found broken or cut on arrival, move to ON HOLD.
2. If the amount named in this event is 4,000 EUR or less and the months the shipper has been under contract is 36 or less, move to ON HOLD.
3. In every other case, move to INTAKE.

### State ON HOLD
1. If this event is a 'document' and the months the shipper has been under contract is more than 12, move to INTAKE.
2. If the months the shipper has been under contract is 36 or less and the temperature logger was restarted during the trip, move to INTAKE.
3. In every other case, move to VALUATION.