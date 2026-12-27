# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If this event is a 'meter reading', stay in RETURNED.
2. If this event is a 'workshop note' and the distance to the site in km is more than 150, move to PARKED.
3. If dirty or wrong fuel was found in the tank and the file has the mark 'deposit kept', move to METER REVIEW and add the mark 'deposit kept'.
4. If the file does not have the mark 'disputed' and the fuel type is 'gas', move to PARKED.
5. If the file has the mark 'deposit kept' and the file does not have the mark 'key customer', stay in RETURNED.
6. If the number of generators on the job is more than 7 and the file does not have the mark 'key customer', move to PARKED.
7. If dirty or wrong fuel was found in the tank and the file does not have the mark 'deposit kept', move to METER REVIEW and add the mark 'deposit kept'.
8. In every other case, move to METER REVIEW and add the mark 'deposit kept'.

### State METER REVIEW
1. If a power cut during the hire caused the customer a loss and the distance to the site in km is 150 or less, move to READY TO BILL and add the mark 'deposit kept'.
2. If dirty or wrong fuel was found in the tank and this event is a 'return slip', move to MANAGER REVIEW and add the mark 'shared cost'.
3. If someone on site swapped a part of the machine and the customer group is 'builder', move to MANAGER REVIEW and add the mark 'shared cost'.
4. If this event is a 'phone call' and the number of generators on the job is 7 or less, move to MANAGER REVIEW and add the mark 'deposit kept' and remove the mark 'shared cost'.
5. If the file has the mark 'deposit kept' and the fuel type is 'HVO', move to MANAGER REVIEW and add the mark 'deposit kept' and remove the mark 'shared cost'.
6. If this event is a 'meter reading', move to PARKED and add the mark 'meter doubt'.
7. If the file has the mark 'deposit kept', move to MANAGER REVIEW and add the mark 'shared cost'.
8. In every other case, move to PARKED and add the mark 'meter doubt'.

### State MANAGER REVIEW
1. If the extra run hours reported in this event is 40 or less and this event is a 'meter reading', move to RETURNED.
2. If a power cut during the hire caused the customer a loss and the fuel type is 'HVO', move to PARKED and add the mark 'deposit kept'.
3. If the file does not have the mark 'meter doubt' and a power cut during the hire caused the customer a loss, move to READY TO BILL and add the mark 'meter doubt'.
4. If the customer group is 'hospital', move to READY TO BILL and add the mark 'meter doubt'.
5. If dirty or wrong fuel was found in the tank and the cost named in this event is 3,500 EUR or less, move to PARKED and add the mark 'deposit kept'.
6. If the file has the mark 'deposit kept' and the distance to the site in km is 250 or less, move to RETURNED.
7. If this event is a 'phone call' and the file does not have the mark 'key customer', move to READY TO BILL and add the mark 'meter doubt'.
8. In every other case, move to PARKED and add the mark 'deposit kept'.

### State READY TO BILL
1. If the service plan is 'full', move to METER REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'.
2. If someone on site swapped a part of the machine, stay in READY TO BILL and add the mark 'shared cost'.
3. If the service plan is 'standard' and the cost named in this event is 900 EUR or less, move to RETURNED.
4. If the distance to the site in km is more than 150, move to RETURNED.
5. If the file has the mark 'deposit kept' and the distance to the site in km is 30 or less, move to RETURNED.
6. If the file does not have the mark 'deposit kept', move to METER REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'.
7. If this event is a 'phone call' and dirty or wrong fuel was found in the tank, stay in READY TO BILL and add the mark 'shared cost'.
8. In every other case, move to RETURNED.

### State PARKED
1. If the service plan is 'full', move to MANAGER REVIEW.
2. If a power cut during the hire caused the customer a loss and the distance to the site in km is 250 or less, move to MANAGER REVIEW.
3. If someone on site swapped a part of the machine, move to METER REVIEW and add the mark 'deposit kept'.
4. If the distance to the site in km is more than 30, move to METER REVIEW.
5. If the service plan is 'none' and the hour meter was set back or replaced during the hire, move to METER REVIEW.
6. If the agreed value of the hire job is 16,000 EUR or less and the extra run hours reported in this event is more than 10, move to READY TO BILL.
7. If the file has the mark 'deposit kept', move to METER REVIEW.
8. In every other case, move to READY TO BILL.