# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the distance to the site in km is more than 80, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the cost named in this event is more than 900 EUR.
2. If this event is a 'workshop note', move to PARKED.
3. If the hour meter was set back or replaced during the hire, move to PARKED. Exception: this rule does not apply if the customer group is 'festival'.
4. If the fuel type is 'diesel' and the cost named in this event is 3,500 EUR or less, move to PARKED.
5. If the service plan is 'full', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is 2 or less.
6. If the extra run hours reported in this event is 80 or less and someone on site swapped a part of the machine, move to PARKED.
7. If the distance to the site in km is 250 or less and the agreed value of the hire job is more than 1,500 EUR, move to FUEL CHECK. Exception: this rule does not apply if this event is a 'meter reading'.
8. In every other case, move to WRITE-OFF REVIEW.

### State FUEL CHECK
1. If the number of generators on the job is more than 2 and this event is a 'return slip', move to READY TO BILL. Exception: this rule does not apply if the distance to the site in km is more than 80.
2. If someone on site swapped a part of the machine and the hour meter was set back or replaced during the hire, stay in FUEL CHECK.
3. If the distance to the site in km is more than 150 and the extra run hours reported in this event is 80 or less, move to RETURNED. Exception: this rule does not apply if this event is a 'phone call'.
4. If this event is a 'return slip', move to READY TO BILL.
5. If the number of generators on the job is more than 7 and the distance to the site in km is more than 30, move to RETURNED. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less.
6. If the cost named in this event is 250 EUR or less and the distance to the site in km is more than 30, stay in FUEL CHECK.
7. If the extra run hours reported in this event is more than 80 and the service plan is 'standard', move to READY TO BILL. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less.
8. In every other case, stay in FUEL CHECK.

### State READY TO BILL
1. If the hour meter was set back or replaced during the hire and this event is a 'return slip', stay in READY TO BILL. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
2. If the cost named in this event is more than 2,000 EUR and the extra run hours reported in this event is more than 40, move to WRITE-OFF REVIEW.
3. If the agreed value of the hire job is 5,000 EUR or less, move to PARKED. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
4. If a power cut during the hire caused the customer a loss and the cost named in this event is 250 EUR or less, move to RETURNED.
5. If the service plan is 'standard' and the hour meter was set back or replaced during the hire, move to PARKED. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
6. If the cost named in this event is more than 3,500 EUR and someone on site swapped a part of the machine, move to WRITE-OFF REVIEW.
7. If the cost named in this event is more than 250 EUR and a power cut during the hire caused the customer a loss, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR.
8. In every other case, move to FUEL CHECK.

### State WRITE-OFF REVIEW
1. If the extra run hours reported in this event is 10 or less and the fuel type is 'diesel', stay in WRITE-OFF REVIEW. Exception: this rule does not apply if the service plan is 'standard'.
2. If the distance to the site in km is more than 250, stay in WRITE-OFF REVIEW.
3. If this event is a 'return slip' and the extra run hours reported in this event is 120 or less, move to RETURNED. Exception: this rule does not apply if the cost named in this event is 900 EUR or less.
4. If the cost named in this event is more than 250 EUR, move to RETURNED.
5. If the agreed value of the hire job is 16,000 EUR or less, move to PARKED. Exception: this rule does not apply if this event is a 'return slip'.
6. If the extra run hours reported in this event is more than 40, move to PARKED.
7. If the distance to the site in km is more than 80, move to RETURNED. Exception: this rule does not apply if someone on site swapped a part of the machine.
8. In every other case, stay in WRITE-OFF REVIEW.

### State PARKED
1. If the agreed value of the hire job is more than 16,000 EUR, stay in PARKED. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
2. If a power cut during the hire caused the customer a loss, move to WRITE-OFF REVIEW.
3. If the agreed value of the hire job is more than 5,000 EUR and this event is a 'meter reading', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the fuel type is 'HVO'.
4. If dirty or wrong fuel was found in the tank, stay in PARKED.
5. If the hour meter was set back or replaced during the hire, move to RETURNED. Exception: this rule does not apply if the number of generators on the job is 4 or less.
6. If someone on site swapped a part of the machine, stay in PARKED.
7. If the agreed value of the hire job is more than 1,500 EUR and the cost named in this event is 3,500 EUR or less, move to WRITE-OFF REVIEW. Exception: this rule does not apply if this event is a 'phone call'.
8. In every other case, move to WRITE-OFF REVIEW.