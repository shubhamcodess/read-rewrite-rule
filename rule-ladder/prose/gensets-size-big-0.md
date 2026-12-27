# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file has the mark 'deposit kept' and the generator was moved to another site than agreed, move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the agreed value of the hire job is 9,000 EUR or less.
2. If the file does not have the mark 'key customer' and the distance to the site in km is 80 or less, move to PARKED and add the mark 'disputed'.
3. If someone on site swapped a part of the machine and the file has the mark 'shared cost', stay in RETURNED and add the mark 'meter doubt'. Exception: this rule does not apply if the file has the mark 'disputed'.
4. If the agreed value of the hire job is 5,000 EUR or less, move to PARKED and add the mark 'disputed'.
5. If the distance to the site in km is more than 150, move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'deposit kept'.
6. If this event is a 'meter reading', move to COST SPLIT and add the mark 'meter doubt'.
7. If someone on site swapped a part of the machine and the number of generators on the job is 7 or less, move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'deposit kept'.
8. In every other case, stay in RETURNED and add the mark 'meter doubt'.

### State FUEL CHECK
1. If the distance to the site in km is more than 150 and the file has the mark 'meter doubt', move to MANAGER REVIEW and add the mark 'key customer' and remove the mark 'disputed'. Exception: this rule does not apply if the customer agrees to pay for the damage.
2. If the file has the mark 'disputed' and the cost named in this event is 900 EUR or less, move to RETURNED.
3. If the file has the mark 'shared cost' and the file has the mark 'deposit kept', move to RETURNED. Exception: this rule does not apply if this event is a 'phone call'.
4. If the distance to the site in km is more than 250, move to RETURNED.
5. If the fuel type is 'HVO' and the customer group is 'builder', move to RETURNED. Exception: this rule does not apply if this event is a 'phone call'.
6. If the distance to the site in km is more than 150, move to RETURNED.
7. If the number of generators on the job is more than 7, stay in FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is more than 120.
8. In every other case, stay in FUEL CHECK and add the mark 'disputed'.

### State DAMAGE CHECK
1. If the service plan is 'full', move to COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'phone call'.
2. If the number of generators on the job is 2 or less and the agreed value of the hire job is more than 5,000 EUR, stay in DAMAGE CHECK and add the mark 'key customer' and remove the mark 'shared cost'.
3. If the file has the mark 'meter doubt' and the distance to the site in km is 80 or less, move to RETURNED and add the mark 'deposit kept'. Exception: this rule does not apply if the customer group is 'festival'.
4. If this event is a 'workshop note' and the cost named in this event is 2,000 EUR or less, move to READY TO BILL and remove the mark 'disputed'.
5. If this event is a 'meter reading', move to READY TO BILL and remove the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'deposit kept'.
6. If the file has the mark 'meter doubt' and this event is a 'meter reading', stay in DAMAGE CHECK and add the mark 'key customer' and remove the mark 'shared cost'.
7. If the agreed value of the hire job is more than 1,500 EUR and the number of generators on the job is 11 or less, move to READY TO BILL and remove the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is more than 150.
8. In every other case, move to MANAGER REVIEW.

### State METER REVIEW
1. If the customer agrees to pay for the damage and the generator was moved to another site than agreed, stay in METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If someone on site swapped a part of the machine, move to COST SPLIT and add the mark 'disputed'.
3. If the file does not have the mark 'meter doubt', move to READY TO BILL and remove the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'deposit kept'.
4. If the file has the mark 'meter doubt' and the file has the mark 'deposit kept', move to COST SPLIT and add the mark 'disputed'.
5. If the file has the mark 'disputed' and the file has the mark 'shared cost', move to MANAGER REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'key customer', stay in METER REVIEW and add the mark 'deposit kept'.
7. If the distance to the site in km is 150 or less, stay in METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
8. In every other case, move to MANAGER REVIEW.

### State COST SPLIT
1. If the file does not have the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'disputed'.
2. If the file has the mark 'meter doubt' and the file has the mark 'disputed', move to DAMAGE CHECK.
3. If this event is a 'return slip', move to WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
4. If the file has the mark 'shared cost' and the file does not have the mark 'deposit kept', stay in COST SPLIT and add the mark 'disputed'.
5. If the number of generators on the job is 11 or less and the customer agrees to pay for the damage, move to RETURNED. Exception: this rule does not apply if someone on site swapped a part of the machine.
6. If the customer group is 'hospital' and this event is a 'return slip', move to RETURNED.
7. If the file has the mark 'deposit kept' and the number of generators on the job is 4 or less, move to READY TO BILL and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'disputed'.
8. In every other case, move to READY TO BILL and add the mark 'shared cost'.

### State MANAGER REVIEW
1. If the agreed value of the hire job is 5,000 EUR or less and the distance to the site in km is more than 150, move to FUEL CHECK. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If the file has the mark 'shared cost' and the fuel type is 'gas', move to FUEL CHECK.
3. If this event is a 'return slip' and the agreed value of the hire job is more than 1,500 EUR, move to PARKED. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less.
4. If the agreed value of the hire job is 9,000 EUR or less and the file has the mark 'shared cost', move to FUEL CHECK.
5. If the file has the mark 'meter doubt' and the customer agrees to pay for the damage, stay in MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is more than 3,500 EUR.
6. If the file has the mark 'shared cost' and the agreed value of the hire job is more than 9,000 EUR, stay in MANAGER REVIEW and add the mark 'meter doubt'.
7. If the file has the mark 'meter doubt' and the distance to the site in km is more than 30, move to PARKED. Exception: this rule does not apply if the service plan is 'none'.
8. In every other case, stay in MANAGER REVIEW and add the mark 'meter doubt'.

### State READY TO BILL
1. If the cost named in this event is more than 900 EUR and the customer group is 'builder', move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If the file does not have the mark 'meter doubt' and this event is a 'workshop note', move to COST SPLIT.
3. If the fuel type is 'gas', stay in READY TO BILL. Exception: this rule does not apply if the customer group is 'hospital'.
4. If the file has the mark 'meter doubt' and dirty or wrong fuel was found in the tank, move to COST SPLIT.
5. If the fuel type is 'diesel' and the distance to the site in km is more than 250, move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is 2 or less.
6. If the customer group is 'film crew' and the file has the mark 'deposit kept', move to METER REVIEW.
7. If the file does not have the mark 'meter doubt' and the customer group is 'festival', move to METER REVIEW. Exception: this rule does not apply if this event is a 'phone call'.
8. In every other case, move to RETURNED and remove the mark 'deposit kept'.

### State WRITE-OFF REVIEW
1. If this event is a 'meter reading', move to COST SPLIT. Exception: this rule does not apply if the customer group is 'hospital'.
2. If the agreed value of the hire job is more than 9,000 EUR and dirty or wrong fuel was found in the tank, move to COST SPLIT.
3. If someone on site swapped a part of the machine, move to READY TO BILL. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
4. If the extra run hours reported in this event is 120 or less and the distance to the site in km is 80 or less, stay in WRITE-OFF REVIEW.
5. If the number of generators on the job is more than 7 and the file has the mark 'deposit kept', move to READY TO BILL. Exception: this rule does not apply if the generator was moved to another site than agreed.
6. If the cost named in this event is 3,500 EUR or less and the distance to the site in km is 80 or less, move to COST SPLIT.
7. If the extra run hours reported in this event is more than 120 and someone on site swapped a part of the machine, move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'.
8. In every other case, move to READY TO BILL.

### State PARKED
1. If someone on site swapped a part of the machine and the agreed value of the hire job is more than 1,500 EUR, move to COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'deposit kept'.
2. If the number of generators on the job is 7 or less, move to DAMAGE CHECK and add the mark 'shared cost'.
3. If the file does not have the mark 'deposit kept', move to COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
4. If the fuel type is 'HVO' and the customer agrees to pay for the damage, move to COST SPLIT and add the mark 'deposit kept'.
5. If the file has the mark 'deposit kept' and the extra run hours reported in this event is 80 or less, move to METER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if this event is a 'workshop note'.
6. If the file does not have the mark 'deposit kept' and the distance to the site in km is more than 250, move to METER REVIEW and add the mark 'shared cost'.
7. If the agreed value of the hire job is more than 1,500 EUR, stay in PARKED and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'disputed'.
8. In every other case, move to DAMAGE CHECK and add the mark 'shared cost'.