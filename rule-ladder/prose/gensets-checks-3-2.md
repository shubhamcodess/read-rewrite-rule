# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file does not have the mark 'deposit kept' and the distance to the site in km is more than 250, move to COST SPLIT and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'disputed'.
2. If the cost named in this event is more than 900 EUR and the generator was moved to another site than agreed, move to PARKED.
3. In every other case, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.

### State METER REVIEW
1. If the file does not have the mark 'meter doubt', move to COST SPLIT. Exception: this rule does not apply if the agreed value of the hire job is more than 5,000 EUR.
2. If the generator was moved to another site than agreed, move to PARKED and add the mark 'disputed'.
3. In every other case, move to RETURNED.

### State COST SPLIT
1. If the file does not have the mark 'meter doubt' and the file does not have the mark 'key customer', move to WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'deposit kept'.
2. If someone on site swapped a part of the machine and the file has the mark 'disputed', move to WRITE-OFF REVIEW and add the mark 'disputed'.
3. In every other case, stay in COST SPLIT.

### State WRITE-OFF REVIEW
1. If the file does not have the mark 'key customer' and the distance to the site in km is 250 or less, move to METER REVIEW. Exception: this rule does not apply if the customer group is 'festival'.
2. If someone on site swapped a part of the machine and the file has the mark 'deposit kept', move to COST SPLIT.
3. In every other case, move to PARKED.

### State PARKED
1. If the distance to the site in km is more than 150 and the service plan is 'none', move to METER REVIEW. Exception: this rule does not apply if the number of generators on the job is 2 or less.
2. If the generator was moved to another site than agreed, move to METER REVIEW.
3. In every other case, move to COST SPLIT.