# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file has the mark 'deposit kept', stay in RETURNED. Exception: this rule does not apply if the extra run hours reported in this event is more than 40.
2. If the distance to the site in km is more than 150 and this event is a 'phone call', move to COST SPLIT.
3. If the cost named in this event is more than 3,500 EUR and the agreed value of the hire job is more than 9,000 EUR, move to COST SPLIT. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
4. If the fuel type is 'HVO' and the number of generators on the job is 7 or less, stay in RETURNED.
5. If the customer agrees to pay for the damage and the agreed value of the hire job is more than 5,000 EUR, move to READY TO BILL and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'meter doubt'.
6. If the file has the mark 'meter doubt' and the file does not have the mark 'disputed', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is 3,500 EUR or less and dirty or wrong fuel was found in the tank, move to COST SPLIT. Exception: this rule does not apply if the customer agrees to pay for the damage.
8. In every other case, stay in RETURNED.

### State DAMAGE CHECK
1. If the file has the mark 'shared cost' and the agreed value of the hire job is 16,000 EUR or less, move to PARKED and remove the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
2. If the customer agrees to pay for the damage and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to READY TO BILL and add the mark 'deposit kept' and remove the mark 'meter doubt'.
3. If the number of generators on the job is more than 7 and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to PARKED and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less.
4. If the hour meter was set back or replaced during the hire and this event is a 'meter reading', stay in DAMAGE CHECK and add the mark 'shared cost'.
5. If a power cut during the hire caused the customer a loss and the file does not have the mark 'deposit kept', move to RETURNED and add the mark 'deposit kept' and remove the mark 'meter doubt'. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
6. If this event is a 'meter reading' and the file does not have the mark 'disputed', move to COST SPLIT.
7. If the file does not have the mark 'key customer', move to PARKED and remove the mark 'shared cost'. Exception: this rule does not apply if the distance to the site in km is 150 or less.
8. In every other case, move to PARKED and remove the mark 'shared cost'.

### State COST SPLIT
1. If the cost named in this event is more than 2,000 EUR, stay in COST SPLIT. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
2. If a power cut during the hire caused the customer a loss and the service plan is 'full', move to DAMAGE CHECK.
3. If this event is a 'phone call' and the file has the mark 'shared cost', move to DAMAGE CHECK. Exception: this rule does not apply if the fuel type is 'HVO'.
4. If the customer group is 'film crew', move to DAMAGE CHECK.
5. If dirty or wrong fuel was found in the tank, stay in COST SPLIT. Exception: this rule does not apply if the number of generators on the job is 11 or less.
6. If a power cut during the hire caused the customer a loss and the file does not have the mark 'deposit kept', stay in COST SPLIT.
7. If the customer agrees to pay for the damage and the distance to the site in km is 150 or less, move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is more than 250 EUR.
8. In every other case, move to PARKED and add the mark 'meter doubt'.

### State READY TO BILL
1. If the file does not have the mark 'disputed' and this event is a 'meter reading', move to PARKED and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if the customer agrees to pay for the damage.
2. If the hour meter was set back or replaced during the hire, stay in READY TO BILL.
3. If the extra run hours reported in this event is 120 or less and the running total of all event amounts so far, this one included, is more than 6,000 EUR, stay in READY TO BILL. Exception: this rule does not apply if the fuel type is 'HVO'.
4. If the number of generators on the job is 4 or less, move to DAMAGE CHECK and remove the mark 'deposit kept'.
5. If the file has the mark 'deposit kept' and the file has the mark 'shared cost', move to RETURNED. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
6. If dirty or wrong fuel was found in the tank and the file does not have the mark 'meter doubt', move to DAMAGE CHECK and remove the mark 'deposit kept'.
7. If the cost named in this event is more than 250 EUR, move to PARKED and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is more than 30.
8. In every other case, move to DAMAGE CHECK and remove the mark 'deposit kept'.

### State PARKED
1. If the fuel type is 'gas' and the agreed value of the hire job is more than 9,000 EUR, move to DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the extra run hours reported in this event is more than 10.
2. If the customer agrees to pay for the damage and the cost named in this event is more than 3,500 EUR, stay in PARKED.
3. If the agreed value of the hire job is more than 1,500 EUR, move to READY TO BILL and add the mark 'shared cost'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
4. If the distance to the site in km is more than 250 and the customer group is 'builder', move to COST SPLIT and add the mark 'shared cost'.
5. If the cost named in this event is 900 EUR or less and the file has the mark 'shared cost', move to DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is more than 7.
6. If this event is a 'phone call' and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to COST SPLIT and add the mark 'shared cost'.
7. If this event is a 'workshop note', move to READY TO BILL and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
8. In every other case, move to RETURNED and add the mark 'deposit kept'.