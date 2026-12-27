# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If dirty or wrong fuel was found in the tank and the service plan is 'none', stay in RETURNED. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If dirty or wrong fuel was found in the tank, move to MANAGER REVIEW.
3. If someone on site swapped a part of the machine and a power cut during the hire caused the customer a loss, stay in RETURNED. Exception: this rule does not apply if this event is a 'phone call'.
4. If the extra run hours reported in this event is more than 10 and the number of generators on the job is 2 or less, move to MANAGER REVIEW.
5. If the customer group is 'festival' and the number of generators on the job is more than 2, move to FUEL CHECK. Exception: this rule does not apply if this event is a 'return slip'.
6. If the distance to the site in km is more than 30 and a power cut during the hire caused the customer a loss, stay in RETURNED.
7. If the fuel type is 'HVO', move to FUEL CHECK. Exception: this rule does not apply if this event is a 'meter reading'.
8. In every other case, stay in RETURNED.

### State FUEL CHECK
1. If this event is a 'workshop note' and the cost named in this event is more than 3,500 EUR, move to PARKED. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
2. If someone on site swapped a part of the machine and this event is a 'meter reading', move to PARKED.
3. If dirty or wrong fuel was found in the tank, move to PARKED. Exception: this rule does not apply if the generator was moved to another site than agreed.
4. If the distance to the site in km is 150 or less, move to RETURNED.
5. If the cost named in this event is more than 2,000 EUR, move to RETURNED. Exception: this rule does not apply if the service plan is 'full'.
6. If someone on site swapped a part of the machine and a power cut during the hire caused the customer a loss, move to PARKED.
7. If the service plan is 'full' and the distance to the site in km is 250 or less, stay in FUEL CHECK. Exception: this rule does not apply if the customer group is 'festival'.
8. In every other case, move to RETURNED.

### State MANAGER REVIEW
1. If this event is a 'meter reading' and a power cut during the hire caused the customer a loss, move to PARKED. Exception: this rule does not apply if someone on site swapped a part of the machine.
2. If dirty or wrong fuel was found in the tank and the distance to the site in km is 250 or less, stay in MANAGER REVIEW.
3. If a power cut during the hire caused the customer a loss and the fuel type is 'gas', move to READY TO BILL. Exception: this rule does not apply if this event is a 'return slip'.
4. If the agreed value of the hire job is 1,500 EUR or less and this event is a 'return slip', move to RETURNED.
5. If this event is a 'return slip' and the distance to the site in km is 250 or less, move to READY TO BILL. Exception: this rule does not apply if the customer group is 'builder'.
6. If someone on site swapped a part of the machine, move to RETURNED.
7. If the service plan is 'none' and the fuel type is 'HVO', stay in MANAGER REVIEW. Exception: this rule does not apply if the number of generators on the job is 4 or less.
8. In every other case, move to RETURNED.

### State READY TO BILL
1. If the fuel type is 'HVO', move to RETURNED. Exception: this rule does not apply if the service plan is 'none'.
2. If the customer group is 'builder' and the cost named in this event is more than 3,500 EUR, stay in READY TO BILL.
3. If the fuel type is 'HVO', move to RETURNED. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
4. If the generator was moved to another site than agreed, stay in READY TO BILL.
5. If the cost named in this event is 2,000 EUR or less, stay in READY TO BILL. Exception: this rule does not apply if the fuel type is 'diesel'.
6. If dirty or wrong fuel was found in the tank and the distance to the site in km is 80 or less, move to RETURNED.
7. If dirty or wrong fuel was found in the tank and a power cut during the hire caused the customer a loss, move to FUEL CHECK. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR.
8. In every other case, move to FUEL CHECK.

### State PARKED
1. If a power cut during the hire caused the customer a loss and the extra run hours reported in this event is 80 or less, move to READY TO BILL. Exception: this rule does not apply if the customer group is 'hospital'.
2. If the distance to the site in km is 30 or less and the cost named in this event is 3,500 EUR or less, move to READY TO BILL.
3. If the customer group is 'hospital' and the cost named in this event is 900 EUR or less, move to READY TO BILL. Exception: this rule does not apply if the distance to the site in km is more than 250.
4. If the extra run hours reported in this event is 40 or less and the distance to the site in km is more than 30, stay in PARKED.
5. If someone on site swapped a part of the machine and the cost named in this event is more than 3,500 EUR, move to READY TO BILL. Exception: this rule does not apply if the service plan is 'standard'.
6. If the cost named in this event is 3,500 EUR or less, move to RETURNED.
7. If the fuel type is 'gas', stay in PARKED. Exception: this rule does not apply if the agreed value of the hire job is 5,000 EUR or less.
8. In every other case, move to READY TO BILL.