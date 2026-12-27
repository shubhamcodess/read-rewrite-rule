# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the service plan is 'standard', stay in RETURNED.
2. If the number of generators on the job is 7 or less, move to METER REVIEW.
3. In every other case, move to PARKED.

### State METER REVIEW
1. If the extra run hours reported in this event is more than 120 and the number of generators on the job is 7 or less, move to PARKED.
2. If this event is a 'meter reading', move to PARKED.
3. In every other case, move to PARKED.

### State PARKED
1. If the number of generators on the job is 7 or less and the customer group is 'festival', move to METER REVIEW.
2. If the generator was moved to another site than agreed and the number of generators on the job is 7 or less, move to METER REVIEW.
3. In every other case, move to METER REVIEW.