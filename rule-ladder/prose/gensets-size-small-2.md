# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If someone on site swapped a part of the machine and the customer agrees to pay for the damage, move to MANAGER REVIEW. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
2. If the fuel type is 'HVO' and this event is a 'meter reading', move to PARKED and add the mark 'shared cost'.
3. If this event is a 'phone call', stay in RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'shared cost'.
4. If the number of generators on the job is more than 11 and dirty or wrong fuel was found in the tank, move to PARKED and add the mark 'shared cost'.
5. If the distance to the site in km is more than 80 and this event is a 'phone call', move to PARKED and add the mark 'shared cost'. Exception: this rule does not apply if the customer agrees to pay for the damage.
6. If the file has the mark 'meter doubt', move to MANAGER REVIEW.
7. If the cost named in this event is more than 900 EUR and the file does not have the mark 'disputed', move to PARKED and add the mark 'shared cost'. Exception: this rule does not apply if the distance to the site in km is more than 250.
8. In every other case, move to MANAGER REVIEW.

### State MANAGER REVIEW
1. If the number of generators on the job is 2 or less and the distance to the site in km is 80 or less, move to PARKED and remove the mark 'key customer'. Exception: this rule does not apply if this event is a 'return slip'.
2. If someone on site swapped a part of the machine and the distance to the site in km is 250 or less, move to RETURNED and add the mark 'meter doubt'.
3. If the generator was moved to another site than agreed, move to RETURNED and add the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'disputed'.
4. If the service plan is 'none', stay in MANAGER REVIEW and add the mark 'disputed'.
5. If this event is a 'workshop note' and the file has the mark 'disputed', move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is 11 or less.
6. If the customer group is 'hospital' and someone on site swapped a part of the machine, move to RETURNED and add the mark 'deposit kept'.
7. If someone on site swapped a part of the machine, move to RETURNED and add the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
8. In every other case, stay in MANAGER REVIEW and add the mark 'disputed'.

### State PARKED
1. If the agreed value of the hire job is more than 9,000 EUR, move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the customer group is 'film crew'.
2. If the generator was moved to another site than agreed, move to MANAGER REVIEW and add the mark 'disputed'.
3. If dirty or wrong fuel was found in the tank, move to MANAGER REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if the customer agrees to pay for the damage.
4. If the distance to the site in km is 30 or less, move to MANAGER REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'.
5. If the number of generators on the job is 11 or less and the extra run hours reported in this event is more than 80, move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is 900 EUR or less.
6. If the number of generators on the job is more than 11 and the cost named in this event is more than 2,000 EUR, move to MANAGER REVIEW and add the mark 'key customer'.
7. If the distance to the site in km is 250 or less and the file has the mark 'shared cost', move to MANAGER REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if the extra run hours reported in this event is more than 120.
8. In every other case, move to MANAGER REVIEW and add the mark 'key customer'.