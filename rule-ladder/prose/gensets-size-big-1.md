# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If this event is a 'meter reading' and the cost named in this event is more than 900 EUR, move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
2. If the distance to the site in km is more than 150 and the file has the mark 'deposit kept', move to WRITE-OFF REVIEW and add the mark 'disputed' and remove the mark 'shared cost'.
3. If the file has the mark 'deposit kept' and the distance to the site in km is more than 30, move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
4. If the customer group is 'builder' and the file has the mark 'shared cost', move to WRITE-OFF REVIEW and add the mark 'disputed' and remove the mark 'shared cost'.
5. If the agreed value of the hire job is 1,500 EUR or less, move to WRITE-OFF REVIEW and add the mark 'disputed' and remove the mark 'shared cost'. Exception: this rule does not apply if this event is a 'workshop note'.
6. If the file does not have the mark 'shared cost' and the agreed value of the hire job is more than 16,000 EUR, move to FUEL CHECK and add the mark 'shared cost'.
7. If the generator was moved to another site than agreed and dirty or wrong fuel was found in the tank, move to PARKED. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
8. In every other case, move to WRITE-OFF REVIEW.

### State FUEL CHECK
1. If the file does not have the mark 'meter doubt' and someone on site swapped a part of the machine, move to COST SPLIT. Exception: this rule does not apply if the extra run hours reported in this event is 80 or less.
2. If someone on site swapped a part of the machine, move to MANAGER REVIEW.
3. If the cost named in this event is more than 3,500 EUR, move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'disputed'.
4. If the service plan is 'standard', move to RETURNED and add the mark 'meter doubt'.
5. If the service plan is 'full' and the file does not have the mark 'deposit kept', stay in FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the agreed value of the hire job is 5,000 EUR or less.
6. If the cost named in this event is more than 900 EUR and the extra run hours reported in this event is more than 80, move to COST SPLIT.
7. If the extra run hours reported in this event is more than 120 and the distance to the site in km is more than 80, move to RETURNED and add the mark 'meter doubt'. Exception: this rule does not apply if the file has the mark 'meter doubt'.
8. In every other case, move to READY TO BILL.

### State DAMAGE CHECK
1. If the file does not have the mark 'meter doubt' and the generator was moved to another site than agreed, move to METER REVIEW and add the mark 'deposit kept' and remove the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'meter reading'.
2. If the hour meter was set back or replaced during the hire and the file has the mark 'key customer', move to METER REVIEW and remove the mark 'meter doubt'.
3. If this event is a 'phone call', move to RETURNED and remove the mark 'deposit kept'. Exception: this rule does not apply if someone on site swapped a part of the machine.
4. If the file does not have the mark 'meter doubt' and the hour meter was set back or replaced during the hire, stay in DAMAGE CHECK and remove the mark 'meter doubt'.
5. If the file does not have the mark 'meter doubt' and the extra run hours reported in this event is 80 or less, stay in DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'phone call'.
6. If the file does not have the mark 'key customer' and the file does not have the mark 'meter doubt', move to METER REVIEW and add the mark 'deposit kept' and remove the mark 'meter doubt'.
7. If the agreed value of the hire job is 9,000 EUR or less and the file does not have the mark 'deposit kept', move to RETURNED and remove the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'shared cost'.
8. In every other case, move to RETURNED and remove the mark 'deposit kept'.

### State METER REVIEW
1. If this event is a 'workshop note' and the number of generators on the job is more than 2, move to COST SPLIT. Exception: this rule does not apply if the distance to the site in km is more than 80.
2. If the file does not have the mark 'shared cost', move to RETURNED.
3. If the file has the mark 'deposit kept' and the fuel type is 'diesel', move to RETURNED. Exception: this rule does not apply if the file does not have the mark 'key customer'.
4. If the agreed value of the hire job is more than 1,500 EUR and the file has the mark 'deposit kept', move to PARKED and add the mark 'deposit kept'.
5. If the extra run hours reported in this event is 40 or less and the file has the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
6. If this event is a 'meter reading' and the file has the mark 'disputed', stay in METER REVIEW and add the mark 'meter doubt'.
7. If the generator was moved to another site than agreed and the file does not have the mark 'key customer', move to DAMAGE CHECK. Exception: this rule does not apply if someone on site swapped a part of the machine.
8. In every other case, move to PARKED and add the mark 'deposit kept'.

### State COST SPLIT
1. If dirty or wrong fuel was found in the tank and this event is a 'return slip', stay in COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is 80 or less.
2. If dirty or wrong fuel was found in the tank and the agreed value of the hire job is more than 9,000 EUR, stay in COST SPLIT and add the mark 'deposit kept'.
3. If the file has the mark 'shared cost' and dirty or wrong fuel was found in the tank, move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'phone call'.
4. If the file has the mark 'disputed' and the hour meter was set back or replaced during the hire, move to PARKED and add the mark 'meter doubt'.
5. If someone on site swapped a part of the machine, stay in COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the customer group is 'builder'.
6. If the generator was moved to another site than agreed and this event is a 'meter reading', move to MANAGER REVIEW and add the mark 'disputed'.
7. If the generator was moved to another site than agreed, move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is more than 2.
8. In every other case, move to MANAGER REVIEW and add the mark 'disputed'.

### State MANAGER REVIEW
1. If this event is a 'return slip', move to PARKED. Exception: this rule does not apply if the file has the mark 'meter doubt'.
2. If this event is a 'meter reading' and the service plan is 'standard', move to READY TO BILL and add the mark 'key customer'.
3. If the service plan is 'full' and the extra run hours reported in this event is 80 or less, move to READY TO BILL and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'.
4. If the file has the mark 'shared cost' and dirty or wrong fuel was found in the tank, move to READY TO BILL and add the mark 'key customer'.
5. If the extra run hours reported in this event is 120 or less, move to PARKED. Exception: this rule does not apply if someone on site swapped a part of the machine.
6. If the generator was moved to another site than agreed, move to DAMAGE CHECK and add the mark 'disputed'.
7. If the file has the mark 'disputed' and the cost named in this event is more than 900 EUR, move to PARKED. Exception: this rule does not apply if the file has the mark 'meter doubt'.
8. In every other case, move to READY TO BILL and add the mark 'key customer'.

### State READY TO BILL
1. If the file has the mark 'disputed' and the distance to the site in km is more than 30, move to PARKED and add the mark 'disputed' and remove the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'meter reading'.
2. If the cost named in this event is 900 EUR or less and the extra run hours reported in this event is more than 10, move to PARKED and add the mark 'disputed' and remove the mark 'meter doubt'.
3. If the file has the mark 'shared cost' and the file has the mark 'meter doubt', stay in READY TO BILL and add the mark 'deposit kept'.
4. If the distance to the site in km is 80 or less and the file has the mark 'disputed', stay in READY TO BILL and add the mark 'deposit kept'.
5. If this event is a 'meter reading', stay in READY TO BILL and add the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
6. If the file does not have the mark 'deposit kept' and the hour meter was set back or replaced during the hire, stay in READY TO BILL and add the mark 'deposit kept'.
7. If someone on site swapped a part of the machine, move to PARKED and add the mark 'disputed' and remove the mark 'meter doubt'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
8. In every other case, stay in READY TO BILL and add the mark 'deposit kept'.

### State WRITE-OFF REVIEW
1. If the hour meter was set back or replaced during the hire and the distance to the site in km is more than 80, stay in WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'key customer'.
2. If the cost named in this event is 250 EUR or less, move to COST SPLIT and add the mark 'deposit kept'.
3. If the customer group is 'film crew', stay in WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if someone on site swapped a part of the machine.
4. If the file has the mark 'deposit kept' and someone on site swapped a part of the machine, stay in WRITE-OFF REVIEW and add the mark 'shared cost'.
5. If this event is a 'phone call', move to COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'deposit kept'.
6. If the hour meter was set back or replaced during the hire, move to COST SPLIT and add the mark 'deposit kept'.
7. If the fuel type is 'gas', move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if this event is a 'return slip'.
8. In every other case, move to MANAGER REVIEW and add the mark 'key customer'.

### State PARKED
1. If the file has the mark 'shared cost' and the distance to the site in km is more than 150, move to FUEL CHECK. Exception: this rule does not apply if the file has the mark 'deposit kept'.
2. If the file has the mark 'meter doubt', move to METER REVIEW and add the mark 'disputed'.
3. If the agreed value of the hire job is 1,500 EUR or less, move to FUEL CHECK. Exception: this rule does not apply if the extra run hours reported in this event is 80 or less.
4. If the file has the mark 'key customer', move to COST SPLIT and add the mark 'shared cost'.
5. If the agreed value of the hire job is 16,000 EUR or less, move to MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
6. If someone on site swapped a part of the machine and the customer group is 'builder', move to FUEL CHECK.
7. If the distance to the site in km is 80 or less and the file does not have the mark 'disputed', move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
8. In every other case, move to METER REVIEW and add the mark 'disputed'.