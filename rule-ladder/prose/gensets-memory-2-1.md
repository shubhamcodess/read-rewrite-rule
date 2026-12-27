# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the generator was moved to another site than agreed, stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'phone call'.
2. If the customer group is 'film crew', move to DAMAGE CHECK and remove the mark 'meter doubt'.
3. If this event is a 'workshop note' and the file does not have the mark 'shared cost', move to FUEL CHECK. Exception: this rule does not apply if the distance to the site in km is 250 or less.
4. If the file has been moved into PARKED at least 1 time before this event, stay in RETURNED and add the mark 'disputed'.
5. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the extra run hours reported in this event is 120 or less, move to DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is more than 2.
6. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the generator was moved to another site than agreed, move to PARKED and add the mark 'meter doubt' and remove the mark 'shared cost'.
7. If the cost named in this event is 250 EUR or less and the extra run hours reported in this event is more than 10, move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is 4 or less.
8. In every other case, move to FUEL CHECK.

### State FUEL CHECK
1. If someone on site swapped a part of the machine, move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the distance to the site in km is more than 30.
2. If the generator was moved to another site than agreed and the distance to the site in km is 80 or less, move to DAMAGE CHECK.
3. If the agreed value of the hire job is 5,000 EUR or less and the file does not have the mark 'deposit kept', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the extra run hours reported in this event is 10 or less.
4. If this event is a 'meter reading' and the extra run hours reported in this event is more than 10, move to WRITE-OFF REVIEW.
5. If dirty or wrong fuel was found in the tank, move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'disputed'.
6. If the file has the mark 'meter doubt' and the file does not have the mark 'shared cost', move to DAMAGE CHECK and add the mark 'shared cost'.
7. If someone on site swapped a part of the machine and the distance to the site in km is more than 80, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the cost named in this event is 250 EUR or less.
8. In every other case, move to DAMAGE CHECK.

### State DAMAGE CHECK
1. If the service plan is 'none' and the number of generators on the job is 7 or less, stay in DAMAGE CHECK. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR.
2. If the generator was moved to another site than agreed and the fuel type is 'gas', move to PARKED.
3. If the distance to the site in km is more than 80, move to PARKED. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR.
4. If the file has the mark 'shared cost' and a power cut during the hire caused the customer a loss, move to WRITE-OFF REVIEW and add the mark 'deposit kept' and remove the mark 'meter doubt'.
5. If the file does not have the mark 'key customer', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR.
6. If the extra run hours reported in this event is more than 80 and the customer group is 'festival', stay in DAMAGE CHECK.
7. If the file does not have the mark 'disputed' and the file does not have the mark 'deposit kept', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
8. In every other case, stay in DAMAGE CHECK.

### State WRITE-OFF REVIEW
1. If the fuel type is 'diesel' and the distance to the site in km is more than 80, move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the service plan is 'none'.
2. If the generator was moved to another site than agreed and the fuel type is 'HVO', stay in WRITE-OFF REVIEW and remove the mark 'deposit kept'.
3. If the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to FUEL CHECK. Exception: this rule does not apply if the distance to the site in km is more than 30.
4. If the file does not have the mark 'meter doubt' and the generator was moved to another site than agreed, move to RETURNED and remove the mark 'deposit kept'.
5. If the service plan is 'full' and the cost named in this event is 250 EUR or less, stay in WRITE-OFF REVIEW and remove the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'workshop note'.
6. If this event is a 'return slip' and the agreed value of the hire job is 1,500 EUR or less, move to FUEL CHECK.
7. If a power cut during the hire caused the customer a loss and the distance to the site in km is 250 or less, move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
8. In every other case, move to RETURNED and remove the mark 'deposit kept'.

### State PARKED
1. If the generator was moved to another site than agreed and the number of generators on the job is 2 or less, move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If the file has the mark 'meter doubt' and the agreed value of the hire job is 9,000 EUR or less, stay in PARKED.
3. If the fuel type is 'gas', move to FUEL CHECK and add the mark 'meter doubt'. Exception: this rule does not apply if the generator was moved to another site than agreed.
4. If the distance to the site in km is more than 150 and the cost named in this event is 2,000 EUR or less, stay in PARKED.
5. If the number of generators on the job is 7 or less, move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'meter doubt'.
6. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and this event is a 'meter reading', move to DAMAGE CHECK.
7. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file does not have the mark 'key customer', move to WRITE-OFF REVIEW and remove the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'disputed'.
8. In every other case, move to DAMAGE CHECK.