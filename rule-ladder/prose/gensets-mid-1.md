# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If someone on site swapped a part of the machine, move to READY TO BILL. Exception: this rule does not apply if the distance to the site in km is 150 or less.
2. If the agreed value of the hire job is more than 16,000 EUR, move to PARKED.
3. If the file does not have the mark 'deposit kept', move to METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the agreed value of the hire job is more than 5,000 EUR.
4. If the file has the mark 'meter doubt' and the cost named in this event is more than 900 EUR, move to READY TO BILL.
5. If the file has the mark 'disputed', move to READY TO BILL. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less.
6. If the customer group is 'builder' and this event is a 'meter reading', stay in RETURNED and add the mark 'meter doubt'.
7. If the file has the mark 'deposit kept', move to METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if someone on site swapped a part of the machine.
8. In every other case, move to READY TO BILL.

### State DAMAGE CHECK
1. If the extra run hours reported in this event is 80 or less and the generator was moved to another site than agreed, move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'deposit kept'.
2. If this event is a 'workshop note', stay in DAMAGE CHECK and add the mark 'key customer' and remove the mark 'meter doubt'.
3. If the file has the mark 'meter doubt' and the file does not have the mark 'deposit kept', move to READY TO BILL and add the mark 'deposit kept' and remove the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'key customer'.
4. If the file does not have the mark 'key customer' and the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'key customer'.
5. If the cost named in this event is 900 EUR or less and the agreed value of the hire job is 16,000 EUR or less, stay in DAMAGE CHECK and add the mark 'key customer' and remove the mark 'meter doubt'. Exception: this rule does not apply if the extra run hours reported in this event is 80 or less.
6. If the number of generators on the job is more than 2, move to METER REVIEW and add the mark 'key customer'.
7. If the file does not have the mark 'disputed' and the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'key customer' and remove the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less.
8. In every other case, stay in DAMAGE CHECK and add the mark 'key customer' and remove the mark 'meter doubt'.

### State METER REVIEW
1. If the file does not have the mark 'shared cost' and this event is a 'phone call', move to PARKED and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if the generator was moved to another site than agreed.
2. If dirty or wrong fuel was found in the tank, move to RETURNED and add the mark 'deposit kept'.
3. If the extra run hours reported in this event is more than 120 and the file does not have the mark 'meter doubt', move to PARKED and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
4. If this event is a 'phone call' and someone on site swapped a part of the machine, move to RETURNED and add the mark 'deposit kept'.
5. If the file does not have the mark 'disputed', move to READY TO BILL and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if this event is a 'workshop note'.
6. If this event is a 'phone call' and the customer agrees to pay for the damage, move to DAMAGE CHECK and add the mark 'meter doubt'.
7. If the fuel type is 'HVO' and the customer group is 'festival', move to RETURNED and add the mark 'deposit kept'. Exception: this rule does not apply if the extra run hours reported in this event is 80 or less.
8. In every other case, move to RETURNED and add the mark 'deposit kept'.

### State READY TO BILL
1. If the file has the mark 'meter doubt' and the file has the mark 'key customer', move to RETURNED. Exception: this rule does not apply if the service plan is 'standard'.
2. If the file does not have the mark 'deposit kept' and the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'meter doubt' and remove the mark 'key customer'.
3. If the file has the mark 'meter doubt', stay in READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'workshop note'.
4. If the file has the mark 'key customer' and the service plan is 'none', move to METER REVIEW and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the customer agrees to pay for the damage and the file does not have the mark 'disputed', stay in READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR.
6. If the file does not have the mark 'deposit kept' and this event is a 'phone call', move to METER REVIEW and add the mark 'meter doubt' and remove the mark 'key customer'.
7. If someone on site swapped a part of the machine and the file does not have the mark 'disputed', stay in READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'return slip'.
8. In every other case, move to METER REVIEW and add the mark 'meter doubt' and remove the mark 'key customer'.

### State PARKED
1. If the distance to the site in km is 30 or less, move to READY TO BILL and add the mark 'meter doubt'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
2. If this event is a 'workshop note' and the generator was moved to another site than agreed, move to DAMAGE CHECK.
3. If dirty or wrong fuel was found in the tank and the file does not have the mark 'key customer', move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
4. If the file does not have the mark 'key customer' and the extra run hours reported in this event is more than 40, move to RETURNED and add the mark 'key customer'.
5. If dirty or wrong fuel was found in the tank and the customer group is 'builder', move to READY TO BILL and add the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is more than 11.
6. If the file has the mark 'meter doubt' and someone on site swapped a part of the machine, move to DAMAGE CHECK.
7. If the service plan is 'standard', move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 3,500 EUR.
8. In every other case, move to DAMAGE CHECK.