# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file does not have the mark 'meter doubt' and the service plan is 'none', move to PARKED and add the mark 'shared cost'. Exception: this rule does not apply if the agreed value of the hire job is 1,500 EUR or less.
2. If the number of generators on the job is 7 or less and dirty or wrong fuel was found in the tank, move to PARKED and add the mark 'shared cost'.
3. In every other case, move to METER REVIEW and add the mark 'meter doubt' and remove the mark 'disputed'.

### State FUEL CHECK
1. If this event is a 'workshop note' and the file does not have the mark 'meter doubt', move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is 10 or less.
2. If the generator was moved to another site than agreed, move to DAMAGE CHECK and add the mark 'disputed'.
3. In every other case, move to METER REVIEW.

### State DAMAGE CHECK
1. If someone on site swapped a part of the machine and the distance to the site in km is 150 or less, move to PARKED. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
2. If the extra run hours reported in this event is more than 80, move to RETURNED.
3. In every other case, move to PARKED.

### State METER REVIEW
1. If the extra run hours reported in this event is 40 or less and the file has the mark 'meter doubt', move to DAMAGE CHECK. Exception: this rule does not apply if the customer group is 'builder'.
2. If the file does not have the mark 'disputed' and the customer agrees to pay for the damage, move to DAMAGE CHECK and add the mark 'shared cost'.
3. In every other case, move to PARKED.

### State PARKED
1. If the service plan is 'none' and the file has the mark 'shared cost', move to METER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
2. If the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'shared cost'.
3. In every other case, move to FUEL CHECK and add the mark 'key customer'.