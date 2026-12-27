# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file does not have the mark 'disputed' and the cost named in this event is more than 2,000 EUR, move to PARKED. Exception: this rule does not apply if the distance to the site in km is 30 or less.
2. If the hour meter was set back or replaced during the hire and the file does not have the mark 'meter doubt', move to FUEL CHECK and add the mark 'key customer'.
3. If the agreed value of the hire job is more than 16,000 EUR and the customer agrees to pay for the damage, move to MANAGER REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
4. If the file does not have the mark 'key customer' and the fuel type is 'gas', move to MANAGER REVIEW.
5. If the extra run hours reported in this event is more than 120 and the file does not have the mark 'deposit kept', move to MANAGER REVIEW. Exception: this rule does not apply if the file does not have the mark 'key customer'.
6. If the file has the mark 'key customer', move to FUEL CHECK and add the mark 'key customer'.
7. If the agreed value of the hire job is 16,000 EUR or less, move to FUEL CHECK and add the mark 'key customer'. Exception: this rule does not apply if the service plan is 'standard'.
8. In every other case, move to FUEL CHECK and add the mark 'key customer'.

### State FUEL CHECK
1. If the distance to the site in km is more than 30, stay in FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'disputed'.
2. If the hour meter was set back or replaced during the hire, move to MANAGER REVIEW and add the mark 'shared cost'.
3. If the service plan is 'none' and the file has the mark 'key customer', move to PARKED. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
4. If the file does not have the mark 'disputed', move to COST SPLIT and add the mark 'shared cost'.
5. If the file does not have the mark 'shared cost' and the file has the mark 'key customer', stay in FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is more than 250.
6. If the distance to the site in km is more than 250, move to COST SPLIT and add the mark 'shared cost'.
7. If the number of generators on the job is more than 4 and this event is a 'phone call', move to MANAGER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
8. In every other case, move to COST SPLIT and add the mark 'shared cost'.

### State COST SPLIT
1. If this event is a 'meter reading' and the file does not have the mark 'deposit kept', stay in COST SPLIT and add the mark 'deposit kept' and remove the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'disputed'.
2. If the cost named in this event is 250 EUR or less, move to MANAGER REVIEW and add the mark 'deposit kept' and remove the mark 'disputed'.
3. If the file does not have the mark 'deposit kept' and a power cut during the hire caused the customer a loss, move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is 4 or less.
4. If the file does not have the mark 'deposit kept' and the file has the mark 'shared cost', move to MANAGER REVIEW and add the mark 'deposit kept' and remove the mark 'disputed'.
5. If the file does not have the mark 'shared cost' and this event is a 'return slip', move to RETURNED. Exception: this rule does not apply if the service plan is 'none'.
6. If the extra run hours reported in this event is 120 or less and a power cut during the hire caused the customer a loss, move to PARKED and add the mark 'disputed'.
7. If the file has the mark 'deposit kept' and the distance to the site in km is more than 80, stay in COST SPLIT and add the mark 'deposit kept' and remove the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is more than 7.
8. In every other case, stay in COST SPLIT and add the mark 'deposit kept' and remove the mark 'shared cost'.

### State MANAGER REVIEW
1. If a power cut during the hire caused the customer a loss, move to RETURNED. Exception: this rule does not apply if this event is a 'phone call'.
2. If the file does not have the mark 'disputed', move to PARKED and add the mark 'shared cost' and remove the mark 'disputed'.
3. If the extra run hours reported in this event is 120 or less and the number of generators on the job is 11 or less, stay in MANAGER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
4. If dirty or wrong fuel was found in the tank, move to RETURNED.
5. If the file does not have the mark 'deposit kept', move to RETURNED. Exception: this rule does not apply if the distance to the site in km is more than 150.
6. If this event is a 'phone call', move to COST SPLIT and add the mark 'meter doubt'.
7. If the file has the mark 'disputed' and the number of generators on the job is more than 11, move to RETURNED. Exception: this rule does not apply if the customer group is 'festival'.
8. In every other case, move to RETURNED.

### State PARKED
1. If the distance to the site in km is 150 or less, move to FUEL CHECK and remove the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
2. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to RETURNED and add the mark 'key customer'.
3. If the hour meter was set back or replaced during the hire and the cost named in this event is 3,500 EUR or less, move to MANAGER REVIEW and add the mark 'meter doubt' and remove the mark 'shared cost'. Exception: this rule does not apply if this event is a 'meter reading'.
4. If this event is a 'meter reading', move to MANAGER REVIEW and add the mark 'meter doubt' and remove the mark 'shared cost'.
5. If the agreed value of the hire job is more than 1,500 EUR, move to COST SPLIT and add the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'key customer'.
6. If the file has the mark 'shared cost', move to FUEL CHECK and remove the mark 'shared cost'.
7. If the number of generators on the job is more than 11 and the fuel type is 'diesel', move to MANAGER REVIEW and add the mark 'meter doubt' and remove the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
8. In every other case, move to COST SPLIT and add the mark 'key customer'.