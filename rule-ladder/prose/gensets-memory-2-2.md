# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If a power cut during the hire caused the customer a loss and this event is a 'workshop note', stay in RETURNED and remove the mark 'disputed'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
2. If the file does not have the mark 'disputed' and the file has the mark 'shared cost', move to FUEL CHECK and add the mark 'meter doubt'.
3. If the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the file has been moved into PARKED at least 2 times before this event.
4. If the cost named in this event is more than 3,500 EUR, move to METER REVIEW and add the mark 'shared cost'.
5. If the file has the mark 'disputed' and the file has the mark 'meter doubt', move to DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the file has been moved into PARKED at least 2 times before this event.
6. If the hour meter was set back or replaced during the hire and the fuel type is 'HVO', stay in RETURNED and remove the mark 'disputed'.
7. If the file does not have the mark 'meter doubt' and the file does not have the mark 'shared cost', move to FUEL CHECK and add the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'return slip'.
8. In every other case, stay in RETURNED and remove the mark 'disputed'.

### State FUEL CHECK
1. If dirty or wrong fuel was found in the tank and the file has the mark 'shared cost', stay in FUEL CHECK. Exception: this rule does not apply if the cost named in this event is more than 2,000 EUR.
2. If the customer group is 'festival', move to METER REVIEW and add the mark 'disputed' and remove the mark 'shared cost'.
3. If the file has the mark 'shared cost' and the agreed value of the hire job is 9,000 EUR or less, move to METER REVIEW and add the mark 'disputed' and remove the mark 'shared cost'. Exception: this rule does not apply if the fuel type is 'gas'.
4. If this event is a 'meter reading' and the number of generators on the job is more than 11, stay in FUEL CHECK.
5. If the hour meter was set back or replaced during the hire, move to PARKED. Exception: this rule does not apply if the generator was moved to another site than agreed.
6. If the hour meter was set back or replaced during the hire, stay in FUEL CHECK.
7. If the number of generators on the job is more than 4, move to RETURNED. Exception: this rule does not apply if the generator was moved to another site than agreed.
8. In every other case, stay in FUEL CHECK.

### State DAMAGE CHECK
1. If the file does not have the mark 'disputed' and the hour meter was set back or replaced during the hire, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is more than 11.
2. If the distance to the site in km is 30 or less and the number of generators on the job is more than 7, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'shared cost'.
3. If the file does not have the mark 'key customer' and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to RETURNED. Exception: this rule does not apply if this event is a 'return slip'.
4. If this event is a 'meter reading', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'shared cost'.
5. If the number of generators on the job is 11 or less and the file does not have the mark 'deposit kept', move to FUEL CHECK and add the mark 'meter doubt'. Exception: this rule does not apply if the file has been moved into PARKED at least 1 time before this event.
6. If the extra run hours reported in this event is more than 120, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'shared cost'.
7. If dirty or wrong fuel was found in the tank and the file does not have the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
8. In every other case, move to RETURNED.

### State METER REVIEW
1. If a power cut during the hire caused the customer a loss and the number of generators on the job is more than 7, move to FUEL CHECK. Exception: this rule does not apply if the cost named in this event is more than 900 EUR.
2. If the file has been moved into PARKED at least 1 time before this event, move to RETURNED.
3. If a power cut during the hire caused the customer a loss and this event is a 'return slip', move to RETURNED. Exception: this rule does not apply if the extra run hours reported in this event is more than 10.
4. If the file has the mark 'disputed' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to FUEL CHECK.
5. If dirty or wrong fuel was found in the tank and the cost named in this event is more than 2,000 EUR, move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is 2 or less.
6. If the service plan is 'standard' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, stay in METER REVIEW.
7. If the file has the mark 'shared cost' and this event is a 'meter reading', move to RETURNED. Exception: this rule does not apply if the distance to the site in km is 150 or less.
8. In every other case, move to RETURNED.

### State PARKED
1. If the generator was moved to another site than agreed and the extra run hours reported in this event is more than 10, move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
2. If the file has the mark 'meter doubt' and the file has been moved into PARKED at least 3 times before this event, stay in PARKED and add the mark 'disputed'.
3. If the file has the mark 'shared cost' and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to DAMAGE CHECK. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR.
4. If this event is a 'phone call' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to DAMAGE CHECK.
5. If dirty or wrong fuel was found in the tank and the file has been moved into PARKED at least 2 times before this event, move to METER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the agreed value of the hire job is 5,000 EUR or less.
6. If the cost named in this event is more than 3,500 EUR and the file does not have the mark 'deposit kept', move to DAMAGE CHECK.
7. If the hour meter was set back or replaced during the hire and a power cut during the hire caused the customer a loss, move to METER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the cost named in this event is more than 900 EUR.
8. In every other case, stay in PARKED and add the mark 'disputed'.