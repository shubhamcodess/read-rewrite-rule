# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the fuel type is 'HVO', move to READY TO BILL and add the mark 'meter doubt' and remove the mark 'disputed'.
2. If the hour meter was set back or replaced during the hire and the file has the mark 'shared cost', move to METER REVIEW.
3. If the file has the mark 'deposit kept' and the distance to the site in km is more than 150, move to READY TO BILL and add the mark 'meter doubt' and remove the mark 'disputed'.
4. If someone on site swapped a part of the machine, move to METER REVIEW.
5. If the hour meter was set back or replaced during the hire, stay in RETURNED and add the mark 'shared cost'.
6. If the file has the mark 'key customer' and a power cut during the hire caused the customer a loss, move to READY TO BILL and add the mark 'meter doubt' and remove the mark 'disputed'.
7. If the number of generators on the job is more than 4, move to WRITE-OFF REVIEW and add the mark 'key customer'.
8. In every other case, stay in RETURNED and add the mark 'shared cost'.

### State METER REVIEW
1. If the distance to the site in km is 30 or less, move to READY TO BILL and add the mark 'disputed'.
2. If this event is a 'phone call' and the file does not have the mark 'shared cost', stay in METER REVIEW.
3. If the cost named in this event is more than 3,500 EUR, move to PARKED and add the mark 'shared cost'.
4. If the extra run hours reported in this event is more than 80, move to READY TO BILL and add the mark 'disputed'.
5. If the cost named in this event is 900 EUR or less and the number of generators on the job is 2 or less, move to PARKED and add the mark 'shared cost'.
6. If the hour meter was set back or replaced during the hire and this event is a 'return slip', move to READY TO BILL and add the mark 'disputed'.
7. If this event is a 'return slip', move to RETURNED.
8. In every other case, move to RETURNED.

### State READY TO BILL
1. If the distance to the site in km is more than 30 and the file has the mark 'deposit kept', move to PARKED and add the mark 'disputed'.
2. If this event is a 'return slip' and the file has the mark 'deposit kept', stay in READY TO BILL and add the mark 'deposit kept' and remove the mark 'key customer'.
3. If the fuel type is 'diesel' and dirty or wrong fuel was found in the tank, move to PARKED and add the mark 'disputed'.
4. If dirty or wrong fuel was found in the tank and the file has the mark 'key customer', move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
5. If the file has the mark 'shared cost' and dirty or wrong fuel was found in the tank, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
6. If this event is a 'return slip' and a power cut during the hire caused the customer a loss, stay in READY TO BILL and add the mark 'deposit kept' and remove the mark 'key customer'.
7. If the number of generators on the job is more than 11 and the file has the mark 'deposit kept', move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
8. In every other case, stay in READY TO BILL and add the mark 'deposit kept' and remove the mark 'key customer'.

### State WRITE-OFF REVIEW
1. If the file does not have the mark 'disputed' and this event is a 'return slip', move to PARKED.
2. If the file has the mark 'shared cost', move to METER REVIEW and add the mark 'deposit kept' and remove the mark 'key customer'.
3. If the hour meter was set back or replaced during the hire, stay in WRITE-OFF REVIEW and add the mark 'disputed'.
4. If this event is a 'meter reading' and dirty or wrong fuel was found in the tank, move to RETURNED and remove the mark 'shared cost'.
5. If the customer group is 'film crew', move to RETURNED and remove the mark 'shared cost'.
6. If dirty or wrong fuel was found in the tank and the extra run hours reported in this event is more than 80, move to METER REVIEW and add the mark 'deposit kept' and remove the mark 'key customer'.
7. If the distance to the site in km is 80 or less, stay in WRITE-OFF REVIEW and add the mark 'disputed'.
8. In every other case, move to PARKED.

### State PARKED
1. If someone on site swapped a part of the machine and the file does not have the mark 'deposit kept', move to METER REVIEW.
2. If this event is a 'phone call', move to METER REVIEW.
3. If the distance to the site in km is 80 or less and dirty or wrong fuel was found in the tank, move to RETURNED.
4. If the file has the mark 'deposit kept' and the extra run hours reported in this event is 120 or less, stay in PARKED.
5. If a power cut during the hire caused the customer a loss and the file has the mark 'deposit kept', stay in PARKED.
6. If the number of generators on the job is 2 or less and the file does not have the mark 'key customer', move to RETURNED.
7. If a power cut during the hire caused the customer a loss and the customer group is 'builder', move to METER REVIEW.
8. In every other case, move to METER REVIEW.