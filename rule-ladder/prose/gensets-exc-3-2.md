# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the service plan is 'standard' and the extra run hours reported in this event is more than 120, move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the agreed value of the hire job is 1,500 EUR or less. That exception itself does not count if dirty or wrong fuel was found in the tank. And that last point is ignored if the distance to the site in km is more than 80.
2. If the file does not have the mark 'key customer' and the fuel type is 'gas', move to PARKED and add the mark 'key customer'.
3. If a power cut during the hire caused the customer a loss, stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the agreed value of the hire job is 1,500 EUR or less. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the number of generators on the job is more than 7.
4. If this event is a 'return slip' and the file does not have the mark 'shared cost', move to PARKED and add the mark 'key customer'.
5. If the file does not have the mark 'meter doubt', move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 7.
6. If the cost named in this event is 900 EUR or less, move to MANAGER REVIEW and add the mark 'meter doubt'.
7. If the file does not have the mark 'deposit kept', stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine. That exception itself does not count if the extra run hours reported in this event is more than 120. And that last point is ignored if the service plan is 'full'.
8. In every other case, move to MANAGER REVIEW and add the mark 'meter doubt'.

### State FUEL CHECK
1. If the agreed value of the hire job is 9,000 EUR or less and a power cut during the hire caused the customer a loss, move to MANAGER REVIEW. Exception: this rule does not apply if the distance to the site in km is 80 or less. That exception itself does not count if the service plan is 'none'. And that last point is ignored if this event is a 'return slip'.
2. If this event is a 'meter reading' and the distance to the site in km is more than 80, stay in FUEL CHECK and add the mark 'meter doubt' and remove the mark 'shared cost'.
3. If the cost named in this event is more than 2,000 EUR and the extra run hours reported in this event is 120 or less, move to METER REVIEW. Exception: this rule does not apply if this event is a 'workshop note'. That exception itself does not count if the file has the mark 'shared cost'. And that last point is ignored if the file does not have the mark 'disputed'.
4. If the file does not have the mark 'key customer' and the cost named in this event is 3,500 EUR or less, move to METER REVIEW.
5. If a power cut during the hire caused the customer a loss, move to MANAGER REVIEW. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if the file has the mark 'deposit kept'.
6. If someone on site swapped a part of the machine, stay in FUEL CHECK and add the mark 'meter doubt' and remove the mark 'shared cost'.
7. If dirty or wrong fuel was found in the tank and the file does not have the mark 'deposit kept', move to METER REVIEW. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the number of generators on the job is 4 or less. And that last point is ignored if the service plan is 'none'.
8. In every other case, move to MANAGER REVIEW.

### State METER REVIEW
1. If a power cut during the hire caused the customer a loss and the fuel type is 'HVO', move to FUEL CHECK and add the mark 'key customer'. Exception: this rule does not apply if this event is a 'workshop note'. That exception itself does not count if the file has the mark 'key customer'. And that last point is ignored if the cost named in this event is 3,500 EUR or less.
2. If the number of generators on the job is more than 4 and the extra run hours reported in this event is 80 or less, move to PARKED and add the mark 'shared cost'.
3. If the file has the mark 'deposit kept', move to FUEL CHECK and add the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'shared cost'. That exception itself does not count if the fuel type is 'diesel'. And that last point is ignored if this event is a 'workshop note'.
4. If the cost named in this event is 3,500 EUR or less and the file has the mark 'deposit kept', move to RETURNED and add the mark 'deposit kept'.
5. If the hour meter was set back or replaced during the hire and the file has the mark 'meter doubt', stay in METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less. That exception itself does not count if the file does not have the mark 'shared cost'. And that last point is ignored if the file has the mark 'deposit kept'.
6. If the file does not have the mark 'shared cost' and someone on site swapped a part of the machine, move to PARKED and add the mark 'shared cost'.
7. If the hour meter was set back or replaced during the hire and the file has the mark 'shared cost', move to RETURNED and add the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the extra run hours reported in this event is more than 120.
8. In every other case, stay in METER REVIEW and add the mark 'deposit kept'.

### State MANAGER REVIEW
1. If this event is a 'phone call' and dirty or wrong fuel was found in the tank, move to FUEL CHECK and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if the fuel type is 'diesel'. That exception itself does not count if the file does not have the mark 'shared cost'.
2. If a power cut during the hire caused the customer a loss, move to METER REVIEW.
3. If the file does not have the mark 'key customer', move to FUEL CHECK and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'full'. That exception itself does not count if the distance to the site in km is more than 30. And that last point is ignored if the fuel type is 'HVO'.
4. If the file does not have the mark 'key customer' and the distance to the site in km is more than 250, stay in MANAGER REVIEW and add the mark 'shared cost'.
5. If the file does not have the mark 'meter doubt' and the number of generators on the job is 7 or less, move to RETURNED. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if the file has the mark 'shared cost'. And that last point is ignored if the file has the mark 'deposit kept'.
6. If the agreed value of the hire job is 9,000 EUR or less, stay in MANAGER REVIEW and add the mark 'shared cost'.
7. If the file has the mark 'key customer', move to RETURNED. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the extra run hours reported in this event is 40 or less.
8. In every other case, move to RETURNED.

### State PARKED
1. If the file does not have the mark 'key customer', move to RETURNED. Exception: this rule does not apply if the service plan is 'full'. That exception itself does not count if the agreed value of the hire job is 9,000 EUR or less. And that last point is ignored if the number of generators on the job is 7 or less.
2. If the file has the mark 'meter doubt', move to METER REVIEW and add the mark 'disputed'.
3. If someone on site swapped a part of the machine and the file does not have the mark 'deposit kept', move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the file has the mark 'shared cost'. And that last point is ignored if this event is a 'workshop note'.
4. If the file does not have the mark 'disputed' and the number of generators on the job is 7 or less, move to METER REVIEW and add the mark 'disputed'.
5. If this event is a 'phone call' and the file has the mark 'key customer', stay in PARKED and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if the cost named in this event is more than 3,500 EUR.
6. If the file does not have the mark 'meter doubt' and the cost named in this event is 250 EUR or less, stay in PARKED and add the mark 'shared cost'.
7. If this event is a 'meter reading' and the customer group is 'builder', move to RETURNED. Exception: this rule does not apply if the number of generators on the job is more than 7. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the file has the mark 'shared cost'.
8. In every other case, stay in PARKED and add the mark 'shared cost'.