# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the fuel type is 'gas', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
2. If the file has the mark 'deposit kept', move to FUEL CHECK.
3. If the agreed value of the hire job is 5,000 EUR or less, move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'meter doubt'.
4. If the number of generators on the job is 2 or less, stay in RETURNED.
5. If the extra run hours reported in this event is more than 120 and the file has the mark 'key customer', move to FUEL CHECK. Exception: this rule does not apply if the cost named in this event is 900 EUR or less.
6. If this event is a 'workshop note' and the distance to the site in km is 30 or less, move to PARKED and add the mark 'key customer'.
7. If dirty or wrong fuel was found in the tank, move to WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the fuel type is 'HVO'.
8. In every other case, move to WRITE-OFF REVIEW and add the mark 'disputed'.

### State FUEL CHECK
1. If this event is a 'meter reading' and the generator was moved to another site than agreed, move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
2. If the distance to the site in km is 250 or less and this event is a 'phone call', move to DAMAGE CHECK and add the mark 'disputed' and remove the mark 'meter doubt'.
3. If the agreed value of the hire job is 9,000 EUR or less and the file has the mark 'key customer', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
4. If the file does not have the mark 'deposit kept' and a power cut during the hire caused the customer a loss, move to PARKED.
5. If the service plan is 'full', stay in FUEL CHECK and add the mark 'deposit kept' and remove the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less.
6. If the agreed value of the hire job is more than 1,500 EUR and this event is a 'meter reading', move to DAMAGE CHECK and add the mark 'disputed' and remove the mark 'meter doubt'.
7. If the file has the mark 'disputed', stay in FUEL CHECK and add the mark 'deposit kept' and remove the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed.
8. In every other case, move to RETURNED and add the mark 'key customer'.

### State DAMAGE CHECK
1. If the file does not have the mark 'disputed' and this event is a 'phone call', move to FUEL CHECK and add the mark 'meter doubt'. Exception: this rule does not apply if the customer group is 'festival'.
2. If the file does not have the mark 'disputed' and the number of generators on the job is more than 11, move to FUEL CHECK and add the mark 'meter doubt'.
3. If dirty or wrong fuel was found in the tank and the distance to the site in km is more than 250, move to WRITE-OFF REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the file has the mark 'deposit kept'.
4. If the hour meter was set back or replaced during the hire and this event is a 'workshop note', move to FUEL CHECK and add the mark 'meter doubt'.
5. If the number of generators on the job is more than 2 and the cost named in this event is more than 250 EUR, stay in DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
6. If the service plan is 'standard' and the file does not have the mark 'shared cost', stay in DAMAGE CHECK and add the mark 'disputed'.
7. If the number of generators on the job is more than 4, move to RETURNED and add the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'workshop note'.
8. In every other case, move to PARKED and add the mark 'deposit kept' and remove the mark 'disputed'.

### State WRITE-OFF REVIEW
1. If the file has the mark 'disputed', move to RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if the generator was moved to another site than agreed.
2. If the file does not have the mark 'deposit kept' and the file has the mark 'disputed', stay in WRITE-OFF REVIEW.
3. If the customer group is 'hospital', move to RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
4. If the file does not have the mark 'disputed' and this event is a 'return slip', stay in WRITE-OFF REVIEW.
5. If the file has the mark 'shared cost' and this event is a 'meter reading', stay in WRITE-OFF REVIEW. Exception: this rule does not apply if the cost named in this event is 900 EUR or less.
6. If the file does not have the mark 'disputed' and dirty or wrong fuel was found in the tank, stay in WRITE-OFF REVIEW.
7. If the file has the mark 'meter doubt', move to RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR.
8. In every other case, stay in WRITE-OFF REVIEW.

### State PARKED
1. If the agreed value of the hire job is 5,000 EUR or less and the cost named in this event is 2,000 EUR or less, move to RETURNED and add the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
2. If the extra run hours reported in this event is 10 or less, stay in PARKED and add the mark 'deposit kept'.
3. If a power cut during the hire caused the customer a loss, move to RETURNED and add the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'return slip'.
4. If the file does not have the mark 'shared cost' and dirty or wrong fuel was found in the tank, move to RETURNED and add the mark 'meter doubt'.
5. If the agreed value of the hire job is more than 16,000 EUR, move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if this event is a 'return slip'.
6. If this event is a 'meter reading' and the customer group is 'builder', move to DAMAGE CHECK and add the mark 'shared cost'.
7. If the file has the mark 'meter doubt' and the file does not have the mark 'shared cost', move to FUEL CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is 4 or less.
8. In every other case, move to DAMAGE CHECK and add the mark 'shared cost'.