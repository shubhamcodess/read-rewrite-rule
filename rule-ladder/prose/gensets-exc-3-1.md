# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the extra run hours reported in this event is 120 or less, move to FUEL CHECK. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if someone on site swapped a part of the machine.
2. If the number of generators on the job is more than 7, move to PARKED and add the mark 'shared cost' and remove the mark 'disputed'.
3. If the distance to the site in km is more than 250, move to FUEL CHECK. Exception: this rule does not apply if the file does not have the mark 'key customer'. That exception itself does not count if the file does not have the mark 'shared cost'. And that last point is ignored if the cost named in this event is 900 EUR or less.
4. If the number of generators on the job is 7 or less and this event is a 'meter reading', stay in RETURNED.
5. If the file does not have the mark 'disputed' and the file does not have the mark 'deposit kept', move to PARKED and add the mark 'shared cost' and remove the mark 'disputed'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the number of generators on the job is 4 or less. And that last point is ignored if the customer group is 'builder'.
6. If the file does not have the mark 'shared cost' and this event is a 'workshop note', move to FUEL CHECK.
7. If the file does not have the mark 'shared cost', stay in RETURNED. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the agreed value of the hire job is 16,000 EUR or less.
8. In every other case, stay in RETURNED.

### State FUEL CHECK
1. If this event is a 'meter reading' and the file does not have the mark 'key customer', move to DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the file does not have the mark 'shared cost'. And that last point is ignored if the service plan is 'full'.
2. If someone on site swapped a part of the machine and a power cut during the hire caused the customer a loss, move to MANAGER REVIEW and add the mark 'deposit kept'.
3. If this event is a 'workshop note' and the file has the mark 'shared cost', move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
4. If the number of generators on the job is 2 or less, move to DAMAGE CHECK and add the mark 'disputed'.
5. If the number of generators on the job is more than 2 and the file has the mark 'meter doubt', move to MANAGER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the customer agrees to pay for the damage. That exception itself does not count if the file has the mark 'shared cost'. And that last point is ignored if the agreed value of the hire job is more than 16,000 EUR.
6. If the file does not have the mark 'shared cost', move to DAMAGE CHECK and add the mark 'shared cost'.
7. If the cost named in this event is more than 900 EUR and the agreed value of the hire job is more than 9,000 EUR, move to DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the file has the mark 'meter doubt'. And that last point is ignored if this event is a 'phone call'.
8. In every other case, move to DAMAGE CHECK and add the mark 'disputed'.

### State DAMAGE CHECK
1. If this event is a 'return slip' and the file does not have the mark 'key customer', stay in DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is 250 EUR or less. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the distance to the site in km is more than 30.
2. If the customer agrees to pay for the damage and the agreed value of the hire job is 1,500 EUR or less, stay in DAMAGE CHECK and remove the mark 'meter doubt'.
3. If the file does not have the mark 'disputed', move to MANAGER REVIEW. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the cost named in this event is more than 3,500 EUR. And that last point is ignored if the service plan is 'none'.
4. If this event is a 'return slip' and the file has the mark 'shared cost', move to PARKED and add the mark 'key customer'.
5. If the cost named in this event is 3,500 EUR or less and this event is a 'workshop note', move to RETURNED. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the agreed value of the hire job is more than 9,000 EUR. And that last point is ignored if the generator was moved to another site than agreed.
6. If a power cut during the hire caused the customer a loss and this event is a 'phone call', move to PARKED and add the mark 'key customer'.
7. If the extra run hours reported in this event is 120 or less and the cost named in this event is more than 250 EUR, move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if this event is a 'phone call'.
8. In every other case, move to RETURNED.

### State MANAGER REVIEW
1. If a power cut during the hire caused the customer a loss and someone on site swapped a part of the machine, move to DAMAGE CHECK. Exception: this rule does not apply if the number of generators on the job is 11 or less. That exception itself does not count if this event is a 'return slip'. And that last point is ignored if the file does not have the mark 'shared cost'.
2. If someone on site swapped a part of the machine and this event is a 'meter reading', move to DAMAGE CHECK and add the mark 'disputed'.
3. If someone on site swapped a part of the machine, stay in MANAGER REVIEW. Exception: this rule does not apply if the service plan is 'full'. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
4. If the service plan is 'standard', stay in MANAGER REVIEW.
5. If the file has the mark 'shared cost', move to DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the service plan is 'full'. And that last point is ignored if the number of generators on the job is 2 or less.
6. If the file does not have the mark 'disputed' and the cost named in this event is more than 250 EUR, move to DAMAGE CHECK and add the mark 'disputed'.
7. If the cost named in this event is more than 900 EUR, stay in MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the distance to the site in km is more than 150.
8. In every other case, stay in MANAGER REVIEW.

### State PARKED
1. If the file has the mark 'shared cost' and the file does not have the mark 'meter doubt', move to FUEL CHECK and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if the fuel type is 'HVO'. That exception itself does not count if this event is a 'return slip'. And that last point is ignored if the cost named in this event is more than 900 EUR.
2. If the file does not have the mark 'key customer', move to DAMAGE CHECK.
3. If the distance to the site in km is 150 or less and the extra run hours reported in this event is 80 or less, move to FUEL CHECK and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if someone on site swapped a part of the machine.
4. If the file does not have the mark 'meter doubt', stay in PARKED.
5. If the distance to the site in km is more than 30, stay in PARKED. Exception: this rule does not apply if the agreed value of the hire job is more than 5,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the customer group is 'film crew'.
6. If the distance to the site in km is more than 250, stay in PARKED.
7. If the distance to the site in km is more than 80, stay in PARKED. Exception: this rule does not apply if the number of generators on the job is more than 4. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the customer agrees to pay for the damage.
8. In every other case, move to DAMAGE CHECK.