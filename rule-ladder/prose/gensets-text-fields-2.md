# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the agreed value of the hire job is 1,500 EUR or less and this event is a 'workshop note', move to FUEL CHECK and add the mark 'deposit kept' and remove the mark 'disputed'. Exception: this rule does not apply if the generator was moved to another site than agreed.
2. If the file has the mark 'deposit kept' and the extra run hours reported in this event is more than 10, move to FUEL CHECK and add the mark 'deposit kept' and remove the mark 'disputed'.
3. If the cost named in this event is more than 3,500 EUR and the customer group is 'festival', move to READY TO BILL and add the mark 'shared cost'. Exception: this rule does not apply if the generator was moved to another site than agreed.
4. If this event is a 'phone call', move to MANAGER REVIEW and add the mark 'key customer'.
5. If the file has the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the generator was moved to another site than agreed.
6. If the distance to the site in km is more than 80 and the file has the mark 'shared cost', move to MANAGER REVIEW and add the mark 'key customer'.
7. If the number of generators on the job is 4 or less, stay in RETURNED. Exception: this rule does not apply if the file has the mark 'meter doubt'.
8. In every other case, move to MANAGER REVIEW and add the mark 'key customer'.

### State FUEL CHECK
1. If the hour meter was set back or replaced during the hire and the distance to the site in km is more than 80, move to READY TO BILL. Exception: this rule does not apply if the file has the mark 'key customer'.
2. If this event is a 'phone call' and the file has the mark 'shared cost', stay in FUEL CHECK and add the mark 'meter doubt'.
3. If someone on site swapped a part of the machine, move to READY TO BILL. Exception: this rule does not apply if the generator was moved to another site than agreed.
4. If the fuel type is 'gas' and the service plan is 'full', move to RETURNED and add the mark 'key customer' and remove the mark 'disputed'.
5. If the cost named in this event is more than 250 EUR, move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the customer group is 'builder'.
6. If the fuel type is 'diesel' and the file does not have the mark 'shared cost', stay in FUEL CHECK and add the mark 'meter doubt'.
7. If the file does not have the mark 'shared cost' and the file has the mark 'key customer', move to RETURNED and add the mark 'key customer' and remove the mark 'disputed'. Exception: this rule does not apply if this event is a 'phone call'.
8. In every other case, stay in FUEL CHECK and add the mark 'meter doubt'.

### State MANAGER REVIEW
1. If the agreed value of the hire job is more than 5,000 EUR and the file has the mark 'deposit kept', move to FUEL CHECK. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If the fuel type is 'diesel', move to RETURNED.
3. If this event is a 'return slip' and the distance to the site in km is 80 or less, move to READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'disputed'.
4. If the file has the mark 'meter doubt', move to RETURNED.
5. If a power cut during the hire caused the customer a loss and the extra run hours reported in this event is 120 or less, move to RETURNED. Exception: this rule does not apply if the file has the mark 'shared cost'.
6. If the generator was moved to another site than agreed, move to FUEL CHECK.
7. If a power cut during the hire caused the customer a loss and the customer group is 'hospital', move to READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'phone call'.
8. In every other case, move to PARKED and add the mark 'deposit kept' and remove the mark 'key customer'.

### State READY TO BILL
1. If the extra run hours reported in this event is 10 or less and this event is a 'phone call', move to FUEL CHECK. Exception: this rule does not apply if the generator was moved to another site than agreed.
2. If the extra run hours reported in this event is 10 or less, move to RETURNED.
3. If the distance to the site in km is 30 or less and the file has the mark 'deposit kept', stay in READY TO BILL. Exception: this rule does not apply if the number of generators on the job is more than 11.
4. If the cost named in this event is more than 3,500 EUR and this event is a 'workshop note', move to RETURNED.
5. If the file does not have the mark 'shared cost' and someone on site swapped a part of the machine, move to RETURNED. Exception: this rule does not apply if the file does not have the mark 'disputed'.
6. If the hour meter was set back or replaced during the hire and the file has the mark 'deposit kept', move to MANAGER REVIEW and remove the mark 'meter doubt'.
7. If the hour meter was set back or replaced during the hire, move to FUEL CHECK. Exception: this rule does not apply if the file has the mark 'meter doubt'.
8. In every other case, move to MANAGER REVIEW and remove the mark 'meter doubt'.

### State PARKED
1. If the number of generators on the job is more than 4 and the file does not have the mark 'meter doubt', stay in PARKED and add the mark 'key customer'. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If the file does not have the mark 'shared cost' and the number of generators on the job is more than 11, move to READY TO BILL.
3. If this event is a 'return slip', move to MANAGER REVIEW. Exception: this rule does not apply if the fuel type is 'HVO'.
4. If the agreed value of the hire job is 16,000 EUR or less and the extra run hours reported in this event is 80 or less, move to READY TO BILL.
5. If the file has the mark 'meter doubt' and the file has the mark 'shared cost', stay in PARKED and add the mark 'key customer'. Exception: this rule does not apply if someone on site swapped a part of the machine.
6. If the file has the mark 'meter doubt' and the file has the mark 'shared cost', move to RETURNED and add the mark 'disputed'.
7. If the generator was moved to another site than agreed and the file has the mark 'deposit kept', move to READY TO BILL. Exception: this rule does not apply if the fuel type is 'gas'.
8. In every other case, move to FUEL CHECK.