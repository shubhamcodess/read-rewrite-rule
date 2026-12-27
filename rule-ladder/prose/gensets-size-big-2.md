# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the cost named in this event is 2,000 EUR or less and a power cut during the hire caused the customer a loss, move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
2. If this event is a 'workshop note' and the file has the mark 'meter doubt', move to READY TO BILL and add the mark 'meter doubt'.
3. If the number of generators on the job is 2 or less and the distance to the site in km is more than 80, move to WRITE-OFF REVIEW and add the mark 'key customer'. Exception: this rule does not apply if this event is a 'workshop note'.
4. If the file does not have the mark 'deposit kept' and someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'meter doubt'.
5. If the distance to the site in km is more than 150, stay in RETURNED and add the mark 'key customer'. Exception: this rule does not apply if this event is a 'workshop note'.
6. If the file does not have the mark 'meter doubt' and the service plan is 'full', move to READY TO BILL and add the mark 'meter doubt'.
7. If the distance to the site in km is more than 80, move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
8. In every other case, move to WRITE-OFF REVIEW and add the mark 'key customer'.

### State FUEL CHECK
1. If the distance to the site in km is 30 or less and the extra run hours reported in this event is more than 40, move to DAMAGE CHECK and remove the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'meter doubt'.
2. If the file does not have the mark 'key customer' and a power cut during the hire caused the customer a loss, move to WRITE-OFF REVIEW and add the mark 'disputed'.
3. If dirty or wrong fuel was found in the tank, move to DAMAGE CHECK and remove the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is more than 10.
4. If the cost named in this event is 3,500 EUR or less and the extra run hours reported in this event is more than 10, stay in FUEL CHECK and add the mark 'key customer' and remove the mark 'disputed'.
5. If the file has the mark 'disputed' and the file has the mark 'meter doubt', move to WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is 3,500 EUR or less.
6. If the number of generators on the job is 4 or less and the distance to the site in km is 250 or less, move to RETURNED.
7. If the file has the mark 'meter doubt', move to PARKED. Exception: this rule does not apply if the fuel type is 'diesel'.
8. In every other case, move to WRITE-OFF REVIEW and add the mark 'disputed'.

### State DAMAGE CHECK
1. If the agreed value of the hire job is 9,000 EUR or less, move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the number of generators on the job is more than 4.
2. If someone on site swapped a part of the machine, move to COST SPLIT and add the mark 'meter doubt' and remove the mark 'key customer'.
3. If the agreed value of the hire job is more than 5,000 EUR, stay in DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'key customer'.
4. If the hour meter was set back or replaced during the hire and the file has the mark 'shared cost', stay in DAMAGE CHECK and add the mark 'disputed'.
5. If dirty or wrong fuel was found in the tank and the agreed value of the hire job is 16,000 EUR or less, stay in DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
6. If the fuel type is 'diesel' and the extra run hours reported in this event is 120 or less, move to COST SPLIT and add the mark 'meter doubt' and remove the mark 'key customer'.
7. If a power cut during the hire caused the customer a loss and this event is a 'return slip', move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'meter doubt'.
8. In every other case, move to METER REVIEW and add the mark 'key customer'.

### State METER REVIEW
1. If the file has the mark 'disputed' and someone on site swapped a part of the machine, move to DAMAGE CHECK and add the mark 'deposit kept'. Exception: this rule does not apply if the number of generators on the job is more than 7.
2. If dirty or wrong fuel was found in the tank and a power cut during the hire caused the customer a loss, move to PARKED.
3. If a power cut during the hire caused the customer a loss, move to DAMAGE CHECK and add the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'deposit kept'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', move to PARKED.
5. If dirty or wrong fuel was found in the tank and the customer group is 'film crew', move to DAMAGE CHECK and add the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'disputed'.
6. If the file has the mark 'meter doubt' and the file has the mark 'key customer', stay in METER REVIEW.
7. If the file does not have the mark 'key customer' and the extra run hours reported in this event is 120 or less, move to PARKED. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
8. In every other case, stay in METER REVIEW.

### State COST SPLIT
1. If the number of generators on the job is 2 or less and the file has the mark 'deposit kept', move to METER REVIEW. Exception: this rule does not apply if the cost named in this event is 3,500 EUR or less.
2. If the fuel type is 'diesel', move to FUEL CHECK and remove the mark 'deposit kept'.
3. If the file has the mark 'deposit kept' and the distance to the site in km is more than 250, stay in COST SPLIT. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
4. If the file has the mark 'deposit kept' and the distance to the site in km is more than 80, move to METER REVIEW.
5. If the extra run hours reported in this event is more than 80 and the fuel type is 'gas', move to FUEL CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is more than 150.
6. If the file has the mark 'shared cost', move to METER REVIEW.
7. If the agreed value of the hire job is more than 5,000 EUR, move to METER REVIEW. Exception: this rule does not apply if the customer group is 'festival'.
8. In every other case, move to FUEL CHECK and remove the mark 'deposit kept'.

### State MANAGER REVIEW
1. If the distance to the site in km is 150 or less and this event is a 'return slip', stay in MANAGER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
2. If the hour meter was set back or replaced during the hire and the fuel type is 'diesel', move to RETURNED and remove the mark 'deposit kept'.
3. If the file does not have the mark 'deposit kept', stay in MANAGER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'meter reading'.
4. If the number of generators on the job is 7 or less and this event is a 'meter reading', stay in MANAGER REVIEW and add the mark 'deposit kept'.
5. If the file has the mark 'deposit kept', move to RETURNED and remove the mark 'deposit kept'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
6. If this event is a 'workshop note', stay in MANAGER REVIEW and add the mark 'deposit kept'.
7. If a power cut during the hire caused the customer a loss and the file has the mark 'shared cost', stay in MANAGER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the number of generators on the job is 11 or less.
8. In every other case, move to RETURNED and remove the mark 'deposit kept'.

### State READY TO BILL
1. If the cost named in this event is 900 EUR or less, stay in READY TO BILL. Exception: this rule does not apply if this event is a 'return slip'.
2. If dirty or wrong fuel was found in the tank, stay in READY TO BILL.
3. If the extra run hours reported in this event is more than 10, move to FUEL CHECK and add the mark 'key customer' and remove the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'return slip'.
4. If the distance to the site in km is 150 or less, move to COST SPLIT and add the mark 'meter doubt'.
5. If the file does not have the mark 'shared cost' and the hour meter was set back or replaced during the hire, move to DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if the service plan is 'none'.
6. If someone on site swapped a part of the machine, move to DAMAGE CHECK and add the mark 'disputed'.
7. If this event is a 'return slip' and the cost named in this event is 2,000 EUR or less, move to RETURNED. Exception: this rule does not apply if the file does not have the mark 'key customer'.
8. In every other case, move to DAMAGE CHECK and add the mark 'disputed'.

### State WRITE-OFF REVIEW
1. If the file has the mark 'shared cost' and dirty or wrong fuel was found in the tank, move to COST SPLIT and remove the mark 'shared cost'. Exception: this rule does not apply if the distance to the site in km is more than 80.
2. If the agreed value of the hire job is 9,000 EUR or less and the file has the mark 'shared cost', move to METER REVIEW and add the mark 'shared cost'.
3. If the hour meter was set back or replaced during the hire and the extra run hours reported in this event is 40 or less, move to METER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the service plan is 'full'.
4. If the file does not have the mark 'shared cost', move to METER REVIEW and add the mark 'shared cost'.
5. If the file does not have the mark 'key customer' and the distance to the site in km is more than 250, move to RETURNED. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
6. If the cost named in this event is 250 EUR or less, move to METER REVIEW and add the mark 'shared cost'.
7. If the extra run hours reported in this event is more than 10 and the number of generators on the job is more than 11, stay in WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
8. In every other case, stay in WRITE-OFF REVIEW and add the mark 'shared cost'.

### State PARKED
1. If the file does not have the mark 'meter doubt' and the file has the mark 'shared cost', move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
2. If the file does not have the mark 'meter doubt', move to MANAGER REVIEW.
3. If this event is a 'return slip' and the extra run hours reported in this event is more than 10, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
4. If the hour meter was set back or replaced during the hire and the file has the mark 'disputed', move to MANAGER REVIEW.
5. If dirty or wrong fuel was found in the tank and a power cut during the hire caused the customer a loss, move to MANAGER REVIEW. Exception: this rule does not apply if this event is a 'return slip'.
6. If a power cut during the hire caused the customer a loss and the fuel type is 'diesel', stay in PARKED.
7. If the file has the mark 'shared cost' and someone on site swapped a part of the machine, move to MANAGER REVIEW. Exception: this rule does not apply if the file does not have the mark 'deposit kept'.
8. In every other case, move to DAMAGE CHECK.