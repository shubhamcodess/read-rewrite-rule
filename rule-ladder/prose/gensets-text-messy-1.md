# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the number of generators on the job is 2 or less and the hour meter was set back or replaced during the hire, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
2. If the extra run hours reported in this event is 10 or less, move to COST SPLIT.
3. If the service plan is 'standard' and the fuel type is 'HVO', move to WRITE-OFF REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'phone call'.
4. If the extra run hours reported in this event is 80 or less and the file does not have the mark 'disputed', move to WRITE-OFF REVIEW.
5. If the file has the mark 'key customer', move to COST SPLIT. Exception: this rule does not apply if this event is a 'workshop note'.
6. If this event is a 'phone call', move to WRITE-OFF REVIEW and add the mark 'meter doubt'.
7. If the file does not have the mark 'disputed', stay in RETURNED. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
8. In every other case, move to WRITE-OFF REVIEW and add the mark 'meter doubt'.

### State COST SPLIT
1. If the generator was moved to another site than agreed and the distance to the site in km is 250 or less, stay in COST SPLIT and add the mark 'key customer' and remove the mark 'deposit kept'. Exception: this rule does not apply if the extra run hours reported in this event is 10 or less.
2. If the service plan is 'none', move to READY TO BILL and add the mark 'disputed'.
3. If the service plan is 'full', move to READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'disputed'.
4. If the number of generators on the job is 4 or less and the agreed value of the hire job is more than 1,500 EUR, move to PARKED and add the mark 'meter doubt'.
5. If dirty or wrong fuel was found in the tank and this event is a 'return slip', move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the customer group is 'film crew'.
6. If the extra run hours reported in this event is more than 40 and the distance to the site in km is more than 30, move to PARKED and add the mark 'meter doubt'.
7. If the cost named in this event is 900 EUR or less and the file has the mark 'meter doubt', move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
8. In every other case, move to PARKED and add the mark 'meter doubt'.

### State READY TO BILL
1. If the file does not have the mark 'meter doubt' and this event is a 'return slip', move to COST SPLIT and add the mark 'disputed'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
2. If the file does not have the mark 'disputed' and the hour meter was set back or replaced during the hire, move to PARKED and add the mark 'key customer'.
3. If a power cut during the hire caused the customer a loss and this event is a 'return slip', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the service plan is 'full'.
4. If the file has the mark 'disputed', move to WRITE-OFF REVIEW.
5. If the file has the mark 'key customer' and this event is a 'workshop note', move to WRITE-OFF REVIEW.
6. If the file has the mark 'meter doubt' and the agreed value of the hire job is more than 5,000 EUR, move to PARKED and add the mark 'key customer'.
7. If the number of generators on the job is 11 or less, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the file has the mark 'key customer'.
8. In every other case, move to WRITE-OFF REVIEW.

### State WRITE-OFF REVIEW
1. If dirty or wrong fuel was found in the tank and a power cut during the hire caused the customer a loss, stay in WRITE-OFF REVIEW. Exception: this rule does not apply if the file has the mark 'disputed'.
2. If the number of generators on the job is more than 7 and dirty or wrong fuel was found in the tank, stay in WRITE-OFF REVIEW.
3. If the agreed value of the hire job is 9,000 EUR or less and the number of generators on the job is more than 2, stay in WRITE-OFF REVIEW. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
4. If this event is a 'workshop note' and the file does not have the mark 'shared cost', move to READY TO BILL.
5. If the hour meter was set back or replaced during the hire and the distance to the site in km is 150 or less, move to READY TO BILL. Exception: this rule does not apply if the file has the mark 'meter doubt'.
6. If the distance to the site in km is 150 or less and the customer group is 'builder', stay in WRITE-OFF REVIEW.
7. If the hour meter was set back or replaced during the hire and the file has the mark 'disputed', stay in WRITE-OFF REVIEW. Exception: this rule does not apply if the fuel type is 'gas'.
8. In every other case, move to COST SPLIT and add the mark 'disputed'.

### State PARKED
1. If the file does not have the mark 'shared cost' and the file has the mark 'disputed', move to RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
2. If the generator was moved to another site than agreed and the customer group is 'festival', move to RETURNED and add the mark 'shared cost'.
3. If a power cut during the hire caused the customer a loss, move to COST SPLIT. Exception: this rule does not apply if the number of generators on the job is 4 or less.
4. If this event is a 'workshop note' and the file does not have the mark 'deposit kept', move to READY TO BILL.
5. If dirty or wrong fuel was found in the tank, move to RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 7 or less.
6. If this event is a 'return slip' and the file has the mark 'meter doubt', move to COST SPLIT.
7. If this event is a 'meter reading' and the file has the mark 'meter doubt', move to RETURNED and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
8. In every other case, move to COST SPLIT.