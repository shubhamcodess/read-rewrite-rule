# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the service plan is 'full' and the customer agrees to pay for the damage, move to FUEL CHECK and add the mark 'shared cost' and remove the mark 'meter doubt'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
2. If dirty or wrong fuel was found in the tank, move to METER REVIEW.
3. In every other case, stay in RETURNED and add the mark 'key customer' and remove the mark 'shared cost'.

### State FUEL CHECK
1. If the distance to the site in km is more than 150, move to RETURNED and add the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'key customer'.
2. If this event is a 'meter reading' and dirty or wrong fuel was found in the tank, move to DAMAGE CHECK.
3. In every other case, move to METER REVIEW and remove the mark 'meter doubt'.

### State DAMAGE CHECK
1. If the service plan is 'full' and the file does not have the mark 'shared cost', stay in DAMAGE CHECK. Exception: this rule does not apply if the customer agrees to pay for the damage.
2. If a power cut during the hire caused the customer a loss and the extra run hours reported in this event is 120 or less, move to FUEL CHECK and add the mark 'disputed'.
3. In every other case, move to METER REVIEW.

### State METER REVIEW
1. If the number of generators on the job is more than 4, move to PARKED and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if the customer agrees to pay for the damage.
2. If a power cut during the hire caused the customer a loss and the distance to the site in km is 80 or less, move to PARKED.
3. In every other case, move to PARKED.

### State PARKED
1. If this event is a 'phone call', move to DAMAGE CHECK. Exception: this rule does not apply if the agreed value of the hire job is more than 5,000 EUR.
2. If someone on site swapped a part of the machine, move to DAMAGE CHECK.
3. In every other case, stay in PARKED and add the mark 'meter doubt'.