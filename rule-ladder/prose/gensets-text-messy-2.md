# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file does not have the mark 'meter doubt' and this event is a 'return slip', move to MANAGER REVIEW and add the mark 'key customer' and remove the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If the file does not have the mark 'key customer' and the file has the mark 'meter doubt', move to MANAGER REVIEW and add the mark 'key customer' and remove the mark 'disputed'.
3. If the number of generators on the job is 4 or less and the agreed value of the hire job is 9,000 EUR or less, move to MANAGER REVIEW and add the mark 'key customer' and remove the mark 'disputed'. Exception: this rule does not apply if this event is a 'phone call'.
4. If the number of generators on the job is more than 2 and the generator was moved to another site than agreed, move to MANAGER REVIEW and add the mark 'key customer' and remove the mark 'disputed'.
5. If the file does not have the mark 'shared cost', stay in RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if this event is a 'workshop note'.
6. If the service plan is 'none', stay in RETURNED and add the mark 'shared cost'.
7. If this event is a 'phone call' and dirty or wrong fuel was found in the tank, stay in RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
8. In every other case, move to COST SPLIT and add the mark 'meter doubt'.

### State COST SPLIT
1. If the file does not have the mark 'key customer' and the file has the mark 'meter doubt', move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the customer group is 'film crew'.
2. If the extra run hours reported in this event is more than 80 and this event is a 'return slip', move to MANAGER REVIEW and add the mark 'key customer'.
3. If the fuel type is 'diesel' and the distance to the site in km is 250 or less, move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
4. If a power cut during the hire caused the customer a loss, move to WRITE-OFF REVIEW and remove the mark 'disputed'.
5. If the file does not have the mark 'deposit kept' and the file has the mark 'meter doubt', move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the number of generators on the job is more than 2.
6. If the distance to the site in km is more than 250, stay in COST SPLIT and add the mark 'deposit kept'.
7. If someone on site swapped a part of the machine and dirty or wrong fuel was found in the tank, move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'key customer'.
8. In every other case, move to WRITE-OFF REVIEW and remove the mark 'disputed'.

### State MANAGER REVIEW
1. If this event is a 'phone call', stay in MANAGER REVIEW and remove the mark 'key customer'. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less.
2. If the fuel type is 'diesel', move to COST SPLIT and add the mark 'disputed'.
3. If the customer group is 'film crew' and the file has the mark 'meter doubt', move to WRITE-OFF REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'meter reading'.
4. If the file does not have the mark 'shared cost', move to PARKED and add the mark 'deposit kept'.
5. If the agreed value of the hire job is more than 9,000 EUR, move to PARKED and add the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'meter reading'.
6. If the distance to the site in km is 30 or less, stay in MANAGER REVIEW and remove the mark 'key customer'.
7. If the customer group is 'hospital', move to RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
8. In every other case, move to WRITE-OFF REVIEW and add the mark 'meter doubt'.

### State WRITE-OFF REVIEW
1. If the agreed value of the hire job is 5,000 EUR or less and someone on site swapped a part of the machine, stay in WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the generator was moved to another site than agreed.
2. If the file has the mark 'disputed' and the generator was moved to another site than agreed, move to PARKED and add the mark 'key customer'.
3. If this event is a 'meter reading' and the agreed value of the hire job is 1,500 EUR or less, move to MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the generator was moved to another site than agreed.
4. If the cost named in this event is more than 900 EUR and the generator was moved to another site than agreed, move to MANAGER REVIEW and add the mark 'meter doubt'.
5. If the extra run hours reported in this event is 80 or less and this event is a 'meter reading', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the fuel type is 'HVO'.
6. If the generator was moved to another site than agreed and the agreed value of the hire job is more than 5,000 EUR, stay in WRITE-OFF REVIEW and add the mark 'disputed'.
7. If someone on site swapped a part of the machine, move to MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the file has the mark 'key customer'.
8. In every other case, move to PARKED and add the mark 'key customer'.

### State PARKED
1. If the agreed value of the hire job is 16,000 EUR or less and the distance to the site in km is 250 or less, stay in PARKED and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'key customer'.
2. If the file has the mark 'shared cost' and the number of generators on the job is 11 or less, stay in PARKED and add the mark 'disputed'.
3. If the file does not have the mark 'shared cost' and the fuel type is 'gas', stay in PARKED and add the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
4. If the file has the mark 'shared cost', move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
5. If the customer group is 'film crew' and a power cut during the hire caused the customer a loss, stay in PARKED and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'disputed'.
6. If the extra run hours reported in this event is 120 or less, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
7. If the agreed value of the hire job is more than 1,500 EUR, stay in PARKED and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is more than 4.
8. In every other case, move to RETURNED and remove the mark 'key customer'.