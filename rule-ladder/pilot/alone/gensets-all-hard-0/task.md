# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the agreed value of the hire job is more than 9,000 EUR and a power cut during the hire caused the customer a loss, move to METER REVIEW. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if someone on site swapped a part of the machine.
2. If the file has the mark 'deposit kept' and the number of generators on the job is 4 or less, move to DAMAGE CHECK.
3. If the distance to the site in km is more than 30 and the customer agrees to pay for the damage, stay in RETURNED. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the extra run hours reported in this event is more than 120.
4. If the file has the mark 'key customer', stay in RETURNED.
5. If the distance to the site in km is more than 250, move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the customer group is 'film crew'.
6. If the file does not have the mark 'shared cost' and this event is a 'phone call', move to DAMAGE CHECK.
7. If the extra run hours reported in this event is more than 40 and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file does not have the mark 'key customer', move to METER REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the file does not have the mark 'shared cost'.
8. If the file does not have the mark 'shared cost' and the running total of all event amounts so far, this one included, is more than 6,000 EUR and someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
9. If the generator was moved to another site than agreed and the customer group is 'builder', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 3,500 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if a power cut during the hire caused the customer a loss.
10. If the file does not have the mark 'meter doubt' and the distance to the site in km is more than 80, move to FUEL CHECK and add the mark 'disputed'.
11. If a power cut during the hire caused the customer a loss and the customer group is 'hospital' and the generator was moved to another site than agreed, stay in RETURNED.
12. If someone on site swapped a part of the machine and the cost named in this event is more than 2,000 EUR, move to DAMAGE CHECK.
13. If the cost named in this event is more than 900 EUR, move to METER REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to FUEL CHECK and add the mark 'disputed'.
15. If the generator was moved to another site than agreed and the customer group is 'festival', move to FUEL CHECK and add the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'return slip'.
16. In every other case, move to FUEL CHECK and add the mark 'disputed'.

### State FUEL CHECK
1. If the file has been moved into PARKED at least 2 times before this event and the file has the mark 'key customer', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the extra run hours reported in this event is 40 or less.
2. If the file has been moved into PARKED at least 1 time before this event and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the cost named in this event is more than 3,500 EUR, move to PARKED and add the mark 'key customer'.
3. If the file has the mark 'shared cost', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if this event is a 'workshop note'. And that last point is ignored if the distance to the site in km is more than 250.
4. If the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'key customer' and remove the mark 'deposit kept'.
5. If this event is a 'phone call', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if someone on site swapped a part of the machine.
6. If someone on site swapped a part of the machine, stay in FUEL CHECK.
7. If the file does not have the mark 'meter doubt', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR. That exception itself does not count if the agreed value of the hire job is 16,000 EUR or less. And that last point is ignored if the extra run hours reported in this event is more than 80.
8. If this event is a 'meter reading' and the file does not have the mark 'deposit kept', move to PARKED and add the mark 'key customer'.
9. If the service plan is 'none', move to METER REVIEW and add the mark 'key customer' and remove the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the number of generators on the job is more than 11. And that last point is ignored if a power cut during the hire caused the customer a loss.
10. If the agreed value of the hire job is more than 9,000 EUR, stay in FUEL CHECK.
11. If the fuel type is 'diesel' and the file does not have the mark 'shared cost' and the file has the mark 'disputed', stay in FUEL CHECK.
12. If the service plan is 'standard', stay in FUEL CHECK. Exception: this rule does not apply if the agreed value of the hire job is more than 1,500 EUR. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the number of generators on the job is 7 or less.
13. If the fuel type is 'HVO', stay in FUEL CHECK.
14. In every other case, stay in FUEL CHECK.

### State DAMAGE CHECK
1. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 16,000 EUR, stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if a power cut during the hire caused the customer a loss.
2. If the service plan is 'full' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to READY TO BILL and add the mark 'shared cost'.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'meter doubt', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 2. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the fuel type is 'diesel'.
4. If the file has the mark 'disputed' and the file has the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
5. If the cost named in this event is more than 2,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost'.
7. If the cost named in this event is more than 2,000 EUR and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to METER REVIEW and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'meter doubt'.
8. If the agreed value of the hire job is 9,000 EUR or less, move to READY TO BILL and add the mark 'shared cost'.
9. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'deposit kept'.
10. If the file has the mark 'key customer' and the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'meter doubt' and remove the mark 'key customer'.
11. If the cost named in this event is more than 250 EUR, move to COST SPLIT. Exception: this rule does not apply if this event is a 'meter reading'. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the number of generators on the job is more than 2.
12. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost'.
13. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If someone on site swapped a part of the machine, move to READY TO BILL and add the mark 'shared cost'.
15. In every other case, move to COST SPLIT.

### State METER REVIEW
1. If the distance to the site in km is more than 30 and this event is a 'workshop note', move to READY TO BILL and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the extra run hours reported in this event is more than 40.
2. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the service plan is 'standard', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
3. If the file has the mark 'deposit kept', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'return slip'. That exception itself does not count if the extra run hours reported in this event is 120 or less. And that last point is ignored if the customer agrees to pay for the damage.
4. If the file has been moved into PARKED at least 1 time before this event and the number of generators on the job is more than 4, move to FUEL CHECK and add the mark 'shared cost'.
5. If the file does not have the mark 'disputed' and the generator was moved to another site than agreed, stay in METER REVIEW and remove the mark 'deposit kept'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'meter reading'.
6. If this event is a 'return slip', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
7. If this event is a 'phone call', move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the generator was moved to another site than agreed. And that last point is ignored if someone on site swapped a part of the machine.
8. If the distance to the site in km is more than 250, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
9. If the customer agrees to pay for the damage and the file has the mark 'key customer', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if the file does not have the mark 'shared cost'.
10. If the customer agrees to pay for the damage and the agreed value of the hire job is more than 5,000 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
11. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the extra run hours reported in this event is more than 120, move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 4 or less. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the distance to the site in km is 80 or less.
12. If the cost named in this event is more than 250 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
13. If the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in METER REVIEW and remove the mark 'deposit kept'.
14. In every other case, move to WRITE-OFF REVIEW and add the mark 'shared cost'.

### State COST SPLIT
1. If the extra run hours reported in this event is 40 or less and the file does not have the mark 'deposit kept', stay in COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if this event is a 'workshop note'.
2. If this event is a 'meter reading' and the number of generators on the job is 2 or less, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
3. If the distance to the site in km is 80 or less and the running total of all event amounts so far, this one included, is more than 4,000 EUR, stay in COST SPLIT. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if the file has the mark 'deposit kept'.
4. If the file has been moved into PARKED at least 1 time before this event and the generator was moved to another site than agreed, stay in COST SPLIT.
5. If the extra run hours reported in this event is more than 80 and someone on site swapped a part of the machine, stay in COST SPLIT. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if the generator was moved to another site than agreed.
6. If the file has the mark 'deposit kept' and the distance to the site in km is more than 150, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
7. If the number of generators on the job is more than 7 and a power cut during the hire caused the customer a loss, move to PARKED. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less. That exception itself does not count if the extra run hours reported in this event is more than 80. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
8. If the agreed value of the hire job is 1,500 EUR or less and the cost named in this event is more than 900 EUR, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
9. If the extra run hours reported in this event is more than 80 and the distance to the site in km is more than 80, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'none'.
10. If someone on site swapped a part of the machine, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
11. If the file does not have the mark 'key customer' and the file does not have the mark 'shared cost', stay in COST SPLIT. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if the customer agrees to pay for the damage.
12. If the agreed value of the hire job is 16,000 EUR or less and the customer agrees to pay for the damage, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
13. If the extra run hours reported in this event is more than 80, move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the service plan is 'none'. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if the customer agrees to pay for the damage.
14. If the customer group is 'festival' and the file does not have the mark 'meter doubt' and the service plan is 'full', stay in COST SPLIT.
15. If the extra run hours reported in this event is 120 or less, move to PARKED. Exception: this rule does not apply if the service plan is 'standard'. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the file does not have the mark 'disputed'.
16. In every other case, stay in COST SPLIT.

### State MANAGER REVIEW
1. If the cost named in this event is more than 2,000 EUR and someone on site swapped a part of the machine and the customer agrees to pay for the damage, move to RETURNED. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the agreed value of the hire job is more than 16,000 EUR. And that last point is ignored if the number of generators on the job is more than 4.
2. If the customer agrees to pay for the damage and the file does not have the mark 'key customer', move to COST SPLIT and add the mark 'deposit kept'.
3. If the distance to the site in km is 250 or less, stay in MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is more than 900 EUR. That exception itself does not count if the agreed value of the hire job is 9,000 EUR or less. And that last point is ignored if the file has the mark 'disputed'.
4. If the generator was moved to another site than agreed, move to RETURNED.
5. If the agreed value of the hire job is 16,000 EUR or less and the cost named in this event is 3,500 EUR or less, move to RETURNED. Exception: this rule does not apply if someone on site swapped a part of the machine. That exception itself does not count if the file has the mark 'deposit kept'. And that last point is ignored if the fuel type is 'gas'.
6. If the number of generators on the job is more than 2 and the agreed value of the hire job is 5,000 EUR or less, stay in MANAGER REVIEW and add the mark 'meter doubt'.
7. If the file does not have the mark 'deposit kept' and someone on site swapped a part of the machine and the cost named in this event is more than 900 EUR, move to COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the number of generators on the job is more than 7. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the fuel type is 'HVO'.
8. If this event is a 'meter reading' and a power cut during the hire caused the customer a loss, move to DAMAGE CHECK and add the mark 'key customer'.
9. If a power cut during the hire caused the customer a loss, stay in MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the file has been moved into PARKED at least 2 times before this event. That exception itself does not count if the extra run hours reported in this event is more than 10. And that last point is ignored if this event is a 'phone call'.
10. If the file has the mark 'meter doubt', move to DAMAGE CHECK and add the mark 'key customer'.
11. If someone on site swapped a part of the machine and a power cut during the hire caused the customer a loss, move to COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is 250 or less. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the file has the mark 'key customer'.
12. If the file has the mark 'key customer' and the cost named in this event is more than 250 EUR, move to COST SPLIT and add the mark 'deposit kept'.
13. If this event is a 'phone call', move to DAMAGE CHECK and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the service plan is 'full'.
14. If the extra run hours reported in this event is more than 80 and the file does not have the mark 'key customer', move to RETURNED.
15. If the file has been moved into PARKED at least 1 time before this event and the file does not have the mark 'meter doubt', stay in MANAGER REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less.
16. In every other case, move to COST SPLIT and add the mark 'deposit kept'.

### State READY TO BILL
1. If someone on site swapped a part of the machine, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the extra run hours reported in this event is more than 10. And that last point is ignored if the customer group is 'hospital'.
2. If the generator was moved to another site than agreed and the number of generators on the job is 11 or less, move to COST SPLIT.
3. If a power cut during the hire caused the customer a loss and the file has the mark 'deposit kept', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is 4 or less and the customer agrees to pay for the damage and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to MANAGER REVIEW and add the mark 'key customer'.
5. If the service plan is 'none' and the fuel type is 'diesel', move to MANAGER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the file has the mark 'disputed'.
6. If the fuel type is 'HVO' and the cost named in this event is 2,000 EUR or less, move to COST SPLIT.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the generator was moved to another site than agreed, move to COST SPLIT. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the agreed value of the hire job is more than 16,000 EUR.
8. If the extra run hours reported in this event is 10 or less, move to WRITE-OFF REVIEW.
9. If the file has the mark 'disputed' and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to COST SPLIT. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR. That exception itself does not count if the fuel type is 'gas'. And that last point is ignored if the number of generators on the job is 4 or less.
10. If the generator was moved to another site than agreed, move to MANAGER REVIEW and add the mark 'key customer'.
11. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the file does not have the mark 'meter doubt' and the customer agrees to pay for the damage, move to COST SPLIT. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the distance to the site in km is more than 80. And that last point is ignored if the file does not have the mark 'key customer'.
12. If the distance to the site in km is 80 or less and the extra run hours reported in this event is more than 40, move to WRITE-OFF REVIEW.
13. If this event is a 'phone call', move to COST SPLIT. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the service plan is 'none'. And that last point is ignored if the file has the mark 'shared cost'.
14. If this event is a 'return slip', move to COST SPLIT.
15. If the file does not have the mark 'key customer' and a power cut during the hire caused the customer a loss and the agreed value of the hire job is more than 16,000 EUR, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the cost named in this event is more than 3,500 EUR.
16. In every other case, move to MANAGER REVIEW and add the mark 'key customer'.

### State WRITE-OFF REVIEW
1. If the file has the mark 'deposit kept' and someone on site swapped a part of the machine, stay in WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'key customer'. That exception itself does not count if the cost named in this event is 2,000 EUR or less. And that last point is ignored if this event is a 'return slip'.
2. If the service plan is 'standard' and the file has the mark 'meter doubt' and the file has the mark 'shared cost', move to DAMAGE CHECK.
3. If someone on site swapped a part of the machine and the distance to the site in km is more than 30, move to COST SPLIT and remove the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'shared cost'. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the service plan is 'none'.
4. If the customer agrees to pay for the damage and the file has the mark 'disputed' and the cost named in this event is 250 EUR or less, move to READY TO BILL.
5. If the file has the mark 'key customer', move to READY TO BILL. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the file has the mark 'shared cost'. And that last point is ignored if the extra run hours reported in this event is more than 120.
6. If the agreed value of the hire job is 9,000 EUR or less, move to COST SPLIT and remove the mark 'disputed'.
7. If the file does not have the mark 'meter doubt' and the extra run hours reported in this event is more than 10, move to DAMAGE CHECK. Exception: this rule does not apply if the cost named in this event is 900 EUR or less. That exception itself does not count if the number of generators on the job is more than 11. And that last point is ignored if the distance to the site in km is 250 or less.
8. If the number of generators on the job is more than 4 and the distance to the site in km is 250 or less, move to READY TO BILL.
9. If someone on site swapped a part of the machine, stay in WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is more than 2. And that last point is ignored if the customer group is 'hospital'.
10. If the customer agrees to pay for the damage, move to READY TO BILL.
11. If the distance to the site in km is 150 or less and the file does not have the mark 'key customer', move to COST SPLIT and remove the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the extra run hours reported in this event is more than 40. And that last point is ignored if the file does not have the mark 'meter doubt'.
12. If the number of generators on the job is 7 or less and the extra run hours reported in this event is more than 80, move to DAMAGE CHECK.
13. If the file does not have the mark 'shared cost' and a power cut during the hire caused the customer a loss, move to DAMAGE CHECK. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR. That exception itself does not count if this event is a 'return slip'. And that last point is ignored if the file does not have the mark 'deposit kept'.
14. If the file does not have the mark 'meter doubt' and this event is a 'return slip' and a power cut during the hire caused the customer a loss, stay in WRITE-OFF REVIEW and add the mark 'deposit kept'.
15. If the agreed value of the hire job is more than 1,500 EUR and the file does not have the mark 'deposit kept', stay in WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the extra run hours reported in this event is 80 or less. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if the number of generators on the job is 4 or less.
16. In every other case, move to READY TO BILL.

### State PARKED
1. If the file has the mark 'key customer', stay in PARKED. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR. That exception itself does not count if the extra run hours reported in this event is more than 120. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
2. If the customer agrees to pay for the damage and the generator was moved to another site than agreed, move to MANAGER REVIEW.
3. If the number of generators on the job is more than 4 and the running total of all event amounts so far, this one included, is more than 8,000 EUR, stay in PARKED. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'phone call'.
4. If the number of generators on the job is more than 11 and the file does not have the mark 'deposit kept', stay in PARKED.
5. If the cost named in this event is more than 900 EUR, move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed. That exception itself does not count if the number of generators on the job is more than 7. And that last point is ignored if this event is a 'meter reading'.
6. If the number of generators on the job is 11 or less and the file has been moved into PARKED at least 3 times before this event, move to RETURNED and add the mark 'key customer'.
7. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and this event is a 'meter reading', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the distance to the site in km is 80 or less. And that last point is ignored if the file does not have the mark 'disputed'.
8. If the distance to the site in km is 150 or less and someone on site swapped a part of the machine, stay in PARKED.
9. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the file has been moved into PARKED at least 1 time before this event, move to MANAGER REVIEW. Exception: this rule does not apply if the distance to the site in km is more than 80. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the file has the mark 'disputed'.
10. If the file has been moved into PARKED at least 2 times before this event, stay in PARKED.
11. If the file does not have the mark 'deposit kept', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the service plan is 'none'.
12. If the file has the mark 'shared cost' and the distance to the site in km is 250 or less, stay in PARKED.
13. If the file has the mark 'disputed', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the fuel type is 'diesel'.
14. If the distance to the site in km is 250 or less and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to MANAGER REVIEW.
15. In every other case, move to MANAGER REVIEW.

# FILES

## File 1
- agreed value of the hire job: 9,001 EUR
- number of generators on the job: 5
- distance to the site in km: 77
- customer group: hospital
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 5,944 EUR
- extra run hours reported in this event: 164
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Job card attached. driver went to the wrong site first, generator was at the right address all along. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 2
- kind of event: phone call
- cost named in this event: 4,105 EUR
- extra run hours reported in this event: 120
- note: "Yard was busy, sorry for the short note. Customer asked if his electrician could change the breaker, in the end he didn't bother. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually."

EVENT 3
- kind of event: meter reading
- cost named in this event: 4,404 EUR
- extra run hours reported in this event: 185
- note: "part swapped by site = other job number, scrap that note, this set is all original. Keys are on the board. Heard it had been taken to a festival, went and looked, still sat at the agreed yard."

EVENT 4
- kind of event: workshop note
- cost named in this event: 5,191 EUR
- extra run hours reported in this event: 44
- note: "Yard was busy, sorry for the short note. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. "our fault, just bill us" - thats word for word off the phone about the smashed door. Heard it had been taken to a festival, went and looked, still sat at the agreed yard."

EVENT 5
- kind of event: phone call
- cost named in this event: 1,590 EUR
- extra run hours reported in this event: 40
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. "our fault, just bill us" - thats word for word off the phone about the smashed door. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Job card attached."

EVENT 6
- kind of event: workshop note
- cost named in this event: 1,063 EUR
- extra run hours reported in this event: 170
- note: "Keys are on the board. Site moved = their office moved, new postal address only, the set didn't go anywhere. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 7
- kind of event: workshop note
- cost named in this event: 574 EUR
- extra run hours reported in this event: 171
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Job card attached. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 8
- kind of event: workshop note
- cost named in this event: 3,501 EUR
- extra run hours reported in this event: 166
- note: "Contact person is on leave until Monday. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 9
- kind of event: workshop note
- cost named in this event: 4,970 EUR
- extra run hours reported in this event: 41
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. Job card attached. part swapped by site = other job number, scrap that note, this set is all original. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 10
- kind of event: return slip
- cost named in this event: 1,160 EUR
- extra run hours reported in this event: 34
- note: "Yard was busy, sorry for the short note. other genny on their account went to the quarry, this one stopped where we dropped it. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Customer asked if his electrician could change the breaker, in the end he didn't bother. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 11
- kind of event: phone call
- cost named in this event: 901 EUR
- extra run hours reported in this event: 94
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Keys are on the board."

EVENT 12
- kind of event: workshop note
- cost named in this event: 249 EUR
- extra run hours reported in this event: 83
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Site moved = their office moved, new postal address only, the set didn't go anywhere. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Job card attached."

## File 2
- agreed value of the hire job: 15,364 EUR
- number of generators on the job: 11
- distance to the site in km: 298
- customer group: builder
- service plan: full
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 2,829 EUR
- extra run hours reported in this event: 97
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. other genny on their account went to the quarry, this one stopped where we dropped it. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. spoke 2 accts at their end, repair inv is approved n going in next pay run. Photos are on the shared drive."

EVENT 2
- kind of event: workshop note
- cost named in this event: 2,678 EUR
- extra run hours reported in this event: 7
- note: "Heard it had been taken to a festival, went and looked, still sat at the agreed yard. moaned a bit about the scrapes then said go on then, put it through on our account. Photos are on the shared drive. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 3
- kind of event: workshop note
- cost named in this event: 4,436 EUR
- extra run hours reported in this event: 31
- note: "Yard was busy, sorry for the short note. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 4
- kind of event: return slip
- cost named in this event: 250 EUR
- extra run hours reported in this event: 144
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Keys are on the board. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 5
- kind of event: phone call
- cost named in this event: 5,173 EUR
- extra run hours reported in this event: 141
- note: "Yard was busy, sorry for the short note. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin."

EVENT 6
- kind of event: return slip
- cost named in this event: 1,877 EUR
- extra run hours reported in this event: 49
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Yard was busy, sorry for the short note. "our fault, just bill us" - thats word for word off the phone about the smashed door. other genny on their account went to the quarry, this one stopped where we dropped it."

EVENT 7
- kind of event: meter reading
- cost named in this event: 5,563 EUR
- extra run hours reported in this event: 120
- note: "he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Yard was busy, sorry for the short note."

EVENT 8
- kind of event: meter reading
- cost named in this event: 250 EUR
- extra run hours reported in this event: 10
- note: "Checked against the hire sheet. spoke 2 accts at their end, repair inv is approved n going in next pay run. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. They swapped the whole generator for a bigger one from us, no parts changed on either. Heard it had been taken to a festival, went and looked, still sat at the agreed yard."

EVENT 9
- kind of event: return slip
- cost named in this event: 2,167 EUR
- extra run hours reported in this event: 10
- note: "Checked against the hire sheet. lads stuck it on their own low loader n took it up to the quarry, never told us. We hoped the customer would agree to pay for the damage; the answer today was a flat no. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 10
- kind of event: meter reading
- cost named in this event: 1,306 EUR
- extra run hours reported in this event: 72
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Job card attached. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 11
- kind of event: return slip
- cost named in this event: 3,679 EUR
- extra run hours reported in this event: 151
- note: "power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Called back, no answer first time."

EVENT 12
- kind of event: phone call
- cost named in this event: 466 EUR
- extra run hours reported in this event: 8
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Paint scratched on one corner, normal wear. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. moaned a bit about the scrapes then said go on then, put it through on our account."

## File 3
- agreed value of the hire job: 4,884 EUR
- number of generators on the job: 5
- distance to the site in km: 151
- customer group: festival
- service plan: none
- fuel type: diesel

EVENT 1
- kind of event: return slip
- cost named in this event: 3,853 EUR
- extra run hours reported in this event: 142
- note: "other genny on their account went to the quarry, this one stopped where we dropped it. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Checked against the hire sheet. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 2
- kind of event: return slip
- cost named in this event: 3,543 EUR
- extra run hours reported in this event: 51
- note: "Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. looks like a different belt but its the one we fitted at last service, checked the log. Photos are on the shared drive."

EVENT 3
- kind of event: workshop note
- cost named in this event: 1,444 EUR
- extra run hours reported in this event: 45
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. driver went to the wrong site first, generator was at the right address all along. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Checked against the hire sheet."

EVENT 4
- kind of event: return slip
- cost named in this event: 4,365 EUR
- extra run hours reported in this event: 150
- note: "looks like a different belt but its the one we fitted at last service, checked the log. Checked against the hire sheet. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 5
- kind of event: phone call
- cost named in this event: 700 EUR
- extra run hours reported in this event: 183
- note: "looks like a different belt but its the one we fitted at last service, checked the log. Job card attached. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 6
- kind of event: meter reading
- cost named in this event: 2,825 EUR
- extra run hours reported in this event: 193
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Yard was busy, sorry for the short note. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 7
- kind of event: meter reading
- cost named in this event: 3,519 EUR
- extra run hours reported in this event: 91
- note: "Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Keys are on the board."

EVENT 8
- kind of event: workshop note
- cost named in this event: 387 EUR
- extra run hours reported in this event: 164
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Job card attached. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. hired for the car park job, ended up at some festival field, I loaded it there myself. power dropped for a blink, thought the servers had gone, all came back up, nothing lost."

EVENT 9
- kind of event: return slip
- cost named in this event: 3,845 EUR
- extra run hours reported in this event: 67
- note: "del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Paint scratched on one corner, normal wear. Lost a day's trade in the power cut, she said, but that was before they hired our set. They swapped the whole generator for a bigger one from us, no parts changed on either."

EVENT 10
- kind of event: phone call
- cost named in this event: 4,297 EUR
- extra run hours reported in this event: 50
- note: "Called back, no answer first time. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Customer asked if his electrician could change the breaker, in the end he didn't bother. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 11
- kind of event: phone call
- cost named in this event: 3,776 EUR
- extra run hours reported in this event: 60
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Called back, no answer first time. driver went to the wrong site first, generator was at the right address all along. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 12
- kind of event: workshop note
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 146
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Called back, no answer first time."

## File 4
- agreed value of the hire job: 22,862 EUR
- number of generators on the job: 16
- distance to the site in km: 224
- customer group: film crew
- service plan: full
- fuel type: gas

EVENT 1
- kind of event: workshop note
- cost named in this event: 1,496 EUR
- extra run hours reported in this event: 194
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Checked against the hire sheet. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job."

EVENT 2
- kind of event: phone call
- cost named in this event: 1,605 EUR
- extra run hours reported in this event: 48
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. Contact person is on leave until Monday. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 3
- kind of event: phone call
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 80
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Keys are on the board. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 4
- kind of event: meter reading
- cost named in this event: 1,480 EUR
- extra run hours reported in this event: 112
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Job card attached."

EVENT 5
- kind of event: phone call
- cost named in this event: 499 EUR
- extra run hours reported in this event: 157
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. looks like a different belt but its the one we fitted at last service, checked the log. Job card attached."

EVENT 6
- kind of event: phone call
- cost named in this event: 2,412 EUR
- extra run hours reported in this event: 3
- note: "Paint scratched on one corner, normal wear. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 7
- kind of event: return slip
- cost named in this event: 1,280 EUR
- extra run hours reported in this event: 126
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. showed him the pics of the canopy, he signed the charge sheet no arguments. Checked against the hire sheet."

EVENT 8
- kind of event: phone call
- cost named in this event: 2,934 EUR
- extra run hours reported in this event: 133
- note: "Called back, no answer first time. They swapped the whole generator for a bigger one from us, no parts changed on either. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. driver went to the wrong site first, generator was at the right address all along."

EVENT 9
- kind of event: workshop note
- cost named in this event: 5,324 EUR
- extra run hours reported in this event: 195
- note: "Photos are on the shared drive. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 10
- kind of event: meter reading
- cost named in this event: 249 EUR
- extra run hours reported in this event: 171
- note: "Paint scratched on one corner, normal wear. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 11
- kind of event: phone call
- cost named in this event: 4,709 EUR
- extra run hours reported in this event: 122
- note: "Yard was busy, sorry for the short note. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Customer asked if his electrician could change the breaker, in the end he didn't bother. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 12
- kind of event: return slip
- cost named in this event: 429 EUR
- extra run hours reported in this event: 34
- note: "Photos are on the shared drive. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

## File 5
- agreed value of the hire job: 14,692 EUR
- number of generators on the job: 13
- distance to the site in km: 30
- customer group: film crew
- service plan: full
- fuel type: diesel

EVENT 1
- kind of event: return slip
- cost named in this event: 2,759 EUR
- extra run hours reported in this event: 173
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. lads stuck it on their own low loader n took it up to the quarry, never told us. Yard was busy, sorry for the short note. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 2
- kind of event: workshop note
- cost named in this event: 35 EUR
- extra run hours reported in this event: 7
- note: "Job card attached. hired for the car park job, ended up at some festival field, I loaded it there myself. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 3
- kind of event: return slip
- cost named in this event: 901 EUR
- extra run hours reported in this event: 121
- note: "Called back, no answer first time. lads stuck it on their own low loader n took it up to the quarry, never told us. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 4
- kind of event: workshop note
- cost named in this event: 2,502 EUR
- extra run hours reported in this event: 129
- note: "Checked against the hire sheet. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. other genny on their account went to the quarry, this one stopped where we dropped it. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 5
- kind of event: phone call
- cost named in this event: 1,683 EUR
- extra run hours reported in this event: 2
- note: "Job card attached. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. lads stuck it on their own low loader n took it up to the quarry, never told us."

EVENT 6
- kind of event: meter reading
- cost named in this event: 1,630 EUR
- extra run hours reported in this event: 41
- note: "Checked against the hire sheet. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. part swapped by site = other job number, scrap that note, this set is all original. "our fault, just bill us" - thats word for word off the phone about the smashed door."

EVENT 7
- kind of event: return slip
- cost named in this event: 14 EUR
- extra run hours reported in this event: 184
- note: "pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. showed him the pics of the canopy, he signed the charge sheet no arguments. Called back, no answer first time. hired for the car park job, ended up at some festival field, I loaded it there myself. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 8
- kind of event: phone call
- cost named in this event: 766 EUR
- extra run hours reported in this event: 117
- note: "Paint scratched on one corner, normal wear. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. driver went to the wrong site first, generator was at the right address all along."

EVENT 9
- kind of event: return slip
- cost named in this event: 2,077 EUR
- extra run hours reported in this event: 61
- note: "Keys are on the board. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 10
- kind of event: meter reading
- cost named in this event: 4,426 EUR
- extra run hours reported in this event: 116
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Called back, no answer first time. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 11
- kind of event: phone call
- cost named in this event: 143 EUR
- extra run hours reported in this event: 173
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Photos are on the shared drive."

EVENT 12
- kind of event: return slip
- cost named in this event: 5,743 EUR
- extra run hours reported in this event: 55
- note: "Paint scratched on one corner, normal wear. showed him the pics of the canopy, he signed the charge sheet no arguments. part swapped by site = other job number, scrap that note, this set is all original. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

## File 6
- agreed value of the hire job: 23,328 EUR
- number of generators on the job: 6
- distance to the site in km: 329
- customer group: hospital
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 4,759 EUR
- extra run hours reported in this event: 40
- note: "Job card attached. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 2
- kind of event: phone call
- cost named in this event: 250 EUR
- extra run hours reported in this event: 190
- note: "Photos are on the shared drive. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually."

EVENT 3
- kind of event: workshop note
- cost named in this event: 1,969 EUR
- extra run hours reported in this event: 89
- note: "power dropped for a blink, thought the servers had gone, all came back up, nothing lost. part swapped by site = other job number, scrap that note, this set is all original. other genny on their account went to the quarry, this one stopped where we dropped it. "our fault, just bill us" - thats word for word off the phone about the smashed door. Yard was busy, sorry for the short note."

EVENT 4
- kind of event: meter reading
- cost named in this event: 5,520 EUR
- extra run hours reported in this event: 77
- note: "Contact person is on leave until Monday. breaker is a brand we never stock, their spark grinned n said u can keep that one. lads stuck it on their own low loader n took it up to the quarry, never told us."

EVENT 5
- kind of event: return slip
- cost named in this event: 899 EUR
- extra run hours reported in this event: 1
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Job card attached. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 6
- kind of event: phone call
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 61
- note: "pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Job card attached."

EVENT 7
- kind of event: workshop note
- cost named in this event: 5,984 EUR
- extra run hours reported in this event: 9
- note: "he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Paint scratched on one corner, normal wear."

EVENT 8
- kind of event: workshop note
- cost named in this event: 5,364 EUR
- extra run hours reported in this event: 119
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. moaned a bit about the scrapes then said go on then, put it through on our account. Yard was busy, sorry for the short note."

EVENT 9
- kind of event: phone call
- cost named in this event: 2,901 EUR
- extra run hours reported in this event: 151
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Job card attached."

EVENT 10
- kind of event: return slip
- cost named in this event: 2,778 EUR
- extra run hours reported in this event: 191
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Keys are on the board. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job."

EVENT 11
- kind of event: workshop note
- cost named in this event: 854 EUR
- extra run hours reported in this event: 159
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Photos are on the shared drive. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 12
- kind of event: return slip
- cost named in this event: 5,728 EUR
- extra run hours reported in this event: 151
- note: "pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Keys are on the board. breaker is a brand we never stock, their spark grinned n said u can keep that one."

## File 7
- agreed value of the hire job: 19,122 EUR
- number of generators on the job: 6
- distance to the site in km: 30
- customer group: hospital
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 5,867 EUR
- extra run hours reported in this event: 142
- note: "Called back, no answer first time. Heard it had been taken to a festival, went and looked, still sat at the agreed yard."

EVENT 2
- kind of event: phone call
- cost named in this event: 4,636 EUR
- extra run hours reported in this event: 94
- note: "Contact person is on leave until Monday. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 3
- kind of event: phone call
- cost named in this event: 1,917 EUR
- extra run hours reported in this event: 46
- note: "Called back, no answer first time. lads stuck it on their own low loader n took it up to the quarry, never told us. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 4
- kind of event: workshop note
- cost named in this event: 1,962 EUR
- extra run hours reported in this event: 59
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Yard was busy, sorry for the short note. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 5
- kind of event: workshop note
- cost named in this event: 3,840 EUR
- extra run hours reported in this event: 114
- note: "power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. Called back, no answer first time."

EVENT 6
- kind of event: return slip
- cost named in this event: 251 EUR
- extra run hours reported in this event: 49
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Job card attached. spoke 2 accts at their end, repair inv is approved n going in next pay run. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

EVENT 7
- kind of event: phone call
- cost named in this event: 4,474 EUR
- extra run hours reported in this event: 10
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. moaned a bit about the scrapes then said go on then, put it through on our account. Yard was busy, sorry for the short note. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 8
- kind of event: return slip
- cost named in this event: 1,120 EUR
- extra run hours reported in this event: 22
- note: "spoke 2 accts at their end, repair inv is approved n going in next pay run. Paint scratched on one corner, normal wear. Lost a day's trade in the power cut, she said, but that was before they hired our set. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 9
- kind of event: return slip
- cost named in this event: 4,229 EUR
- extra run hours reported in this event: 198
- note: "Job card attached."

EVENT 10
- kind of event: phone call
- cost named in this event: 5,616 EUR
- extra run hours reported in this event: 102
- note: "Keys are on the board. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 11
- kind of event: workshop note
- cost named in this event: 5,562 EUR
- extra run hours reported in this event: 153
- note: "driver went to the wrong site first, generator was at the right address all along. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Paint scratched on one corner, normal wear."

EVENT 12
- kind of event: phone call
- cost named in this event: 1,386 EUR
- extra run hours reported in this event: 177
- note: "del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Paint scratched on one corner, normal wear. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

## File 8
- agreed value of the hire job: 1,745 EUR
- number of generators on the job: 9
- distance to the site in km: 79
- customer group: hospital
- service plan: none
- fuel type: diesel

EVENT 1
- kind of event: return slip
- cost named in this event: 3,294 EUR
- extra run hours reported in this event: 41
- note: "driver went to the wrong site first, generator was at the right address all along. They swapped the whole generator for a bigger one from us, no parts changed on either. Paint scratched on one corner, normal wear. power dropped for a blink, thought the servers had gone, all came back up, nothing lost."

EVENT 2
- kind of event: meter reading
- cost named in this event: 78 EUR
- extra run hours reported in this event: 68
- note: "Lost a day's trade in the power cut, she said, but that was before they hired our set. Job card attached. hired for the car park job, ended up at some festival field, I loaded it there myself. breaker is a brand we never stock, their spark grinned n said u can keep that one. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 3
- kind of event: phone call
- cost named in this event: 480 EUR
- extra run hours reported in this event: 193
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. "our fault, just bill us" - thats word for word off the phone about the smashed door. other genny on their account went to the quarry, this one stopped where we dropped it. Yard was busy, sorry for the short note. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 4
- kind of event: phone call
- cost named in this event: 1,484 EUR
- extra run hours reported in this event: 81
- note: "Photos are on the shared drive. Customer asked if his electrician could change the breaker, in the end he didn't bother. spoke 2 accts at their end, repair inv is approved n going in next pay run. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually."

EVENT 5
- kind of event: meter reading
- cost named in this event: 4,834 EUR
- extra run hours reported in this event: 198
- note: "Job card attached. showed him the pics of the canopy, he signed the charge sheet no arguments. Customer asked if his electrician could change the breaker, in the end he didn't bother. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 6
- kind of event: workshop note
- cost named in this event: 4,523 EUR
- extra run hours reported in this event: 83
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Checked against the hire sheet. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 7
- kind of event: meter reading
- cost named in this event: 5,755 EUR
- extra run hours reported in this event: 75
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Yard was busy, sorry for the short note."

EVENT 8
- kind of event: meter reading
- cost named in this event: 5,043 EUR
- extra run hours reported in this event: 140
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Customer asked if his electrician could change the breaker, in the end he didn't bother. Keys are on the board."

EVENT 9
- kind of event: workshop note
- cost named in this event: 3,487 EUR
- extra run hours reported in this event: 199
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Job card attached. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 10
- kind of event: meter reading
- cost named in this event: 592 EUR
- extra run hours reported in this event: 158
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. Checked against the hire sheet. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 11
- kind of event: phone call
- cost named in this event: 1,831 EUR
- extra run hours reported in this event: 28
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. spoke 2 accts at their end, repair inv is approved n going in next pay run. Checked against the hire sheet. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 12
- kind of event: phone call
- cost named in this event: 579 EUR
- extra run hours reported in this event: 168
- note: "Keys are on the board. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin."

## File 9
- agreed value of the hire job: 1,499 EUR
- number of generators on the job: 9
- distance to the site in km: 369
- customer group: builder
- service plan: none
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 2,205 EUR
- extra run hours reported in this event: 69
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. breaker is a brand we never stock, their spark grinned n said u can keep that one. Job card attached. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 2
- kind of event: meter reading
- cost named in this event: 4,570 EUR
- extra run hours reported in this event: 124
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Paint scratched on one corner, normal wear. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually."

EVENT 3
- kind of event: phone call
- cost named in this event: 354 EUR
- extra run hours reported in this event: 72
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Called back, no answer first time. They swapped the whole generator for a bigger one from us, no parts changed on either. Site moved = their office moved, new postal address only, the set didn't go anywhere."

EVENT 4
- kind of event: phone call
- cost named in this event: 3,418 EUR
- extra run hours reported in this event: 31
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Yard was busy, sorry for the short note. "our fault, just bill us" - thats word for word off the phone about the smashed door."

EVENT 5
- kind of event: workshop note
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 17
- note: "Photos are on the shared drive. hired for the car park job, ended up at some festival field, I loaded it there myself."

EVENT 6
- kind of event: workshop note
- cost named in this event: 40 EUR
- extra run hours reported in this event: 67
- note: "looks like a different belt but its the one we fitted at last service, checked the log. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Job card attached."

EVENT 7
- kind of event: meter reading
- cost named in this event: 5,579 EUR
- extra run hours reported in this event: 10
- note: "planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. spoke 2 accts at their end, repair inv is approved n going in next pay run. Photos are on the shared drive. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 8
- kind of event: return slip
- cost named in this event: 2,233 EUR
- extra run hours reported in this event: 171
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. breaker is a brand we never stock, their spark grinned n said u can keep that one. Yard was busy, sorry for the short note."

EVENT 9
- kind of event: return slip
- cost named in this event: 2,469 EUR
- extra run hours reported in this event: 190
- note: "Keys are on the board. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. hired for the car park job, ended up at some festival field, I loaded it there myself. "our fault, just bill us" - thats word for word off the phone about the smashed door. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin."

EVENT 10
- kind of event: workshop note
- cost named in this event: 2,270 EUR
- extra run hours reported in this event: 9
- note: "Heard it had been taken to a festival, went and looked, still sat at the agreed yard. looks like a different belt but its the one we fitted at last service, checked the log. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Paint scratched on one corner, normal wear."

EVENT 11
- kind of event: return slip
- cost named in this event: 491 EUR
- extra run hours reported in this event: 127
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Keys are on the board."

EVENT 12
- kind of event: workshop note
- cost named in this event: 1,143 EUR
- extra run hours reported in this event: 67
- note: "planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Yard was busy, sorry for the short note."

## File 10
- agreed value of the hire job: 3,370 EUR
- number of generators on the job: 2
- distance to the site in km: 17
- customer group: builder
- service plan: none
- fuel type: gas

EVENT 1
- kind of event: phone call
- cost named in this event: 4,293 EUR
- extra run hours reported in this event: 175
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Called back, no answer first time. "our fault, just bill us" - thats word for word off the phone about the smashed door. Lost a day's trade in the power cut, she said, but that was before they hired our set. hired for the car park job, ended up at some festival field, I loaded it there myself."

EVENT 2
- kind of event: return slip
- cost named in this event: 5,487 EUR
- extra run hours reported in this event: 39
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Checked against the hire sheet. lads stuck it on their own low loader n took it up to the quarry, never told us."

EVENT 3
- kind of event: meter reading
- cost named in this event: 526 EUR
- extra run hours reported in this event: 147
- note: "part swapped by site = other job number, scrap that note, this set is all original. Photos are on the shared drive. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. driver went to the wrong site first, generator was at the right address all along."

EVENT 4
- kind of event: phone call
- cost named in this event: 3,271 EUR
- extra run hours reported in this event: 15
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. "our fault, just bill us" - thats word for word off the phone about the smashed door. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Contact person is on leave until Monday. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 5
- kind of event: meter reading
- cost named in this event: 2,727 EUR
- extra run hours reported in this event: 39
- note: "he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Photos are on the shared drive. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job."

EVENT 6
- kind of event: workshop note
- cost named in this event: 742 EUR
- extra run hours reported in this event: 151
- note: "Keys are on the board. "our fault, just bill us" - thats word for word off the phone about the smashed door. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 7
- kind of event: return slip
- cost named in this event: 3,328 EUR
- extra run hours reported in this event: 5
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. Customer asked if his electrician could change the breaker, in the end he didn't bother. moaned a bit about the scrapes then said go on then, put it through on our account. Checked against the hire sheet."

EVENT 8
- kind of event: return slip
- cost named in this event: 2,616 EUR
- extra run hours reported in this event: 183
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Yard was busy, sorry for the short note."

EVENT 9
- kind of event: return slip
- cost named in this event: 4,945 EUR
- extra run hours reported in this event: 134
- note: "spoke 2 accts at their end, repair inv is approved n going in next pay run. Yard was busy, sorry for the short note. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 10
- kind of event: workshop note
- cost named in this event: 4,736 EUR
- extra run hours reported in this event: 80
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Contact person is on leave until Monday."

EVENT 11
- kind of event: phone call
- cost named in this event: 2,814 EUR
- extra run hours reported in this event: 141
- note: "Checked against the hire sheet."

EVENT 12
- kind of event: phone call
- cost named in this event: 926 EUR
- extra run hours reported in this event: 32
- note: "looks like a different belt but its the one we fitted at last service, checked the log. Checked against the hire sheet. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

## File 11
- agreed value of the hire job: 12,779 EUR
- number of generators on the job: 15
- distance to the site in km: 94
- customer group: film crew
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 1,486 EUR
- extra run hours reported in this event: 80
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Keys are on the board. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 2
- kind of event: meter reading
- cost named in this event: 3,284 EUR
- extra run hours reported in this event: 103
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. Checked against the hire sheet."

EVENT 3
- kind of event: return slip
- cost named in this event: 862 EUR
- extra run hours reported in this event: 94
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. lads stuck it on their own low loader n took it up to the quarry, never told us. Paint scratched on one corner, normal wear. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 4
- kind of event: phone call
- cost named in this event: 3,025 EUR
- extra run hours reported in this event: 195
- note: "Paint scratched on one corner, normal wear. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 5
- kind of event: phone call
- cost named in this event: 2,018 EUR
- extra run hours reported in this event: 140
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. They swapped the whole generator for a bigger one from us, no parts changed on either. Photos are on the shared drive. Heard it had been taken to a festival, went and looked, still sat at the agreed yard."

EVENT 6
- kind of event: meter reading
- cost named in this event: 3,501 EUR
- extra run hours reported in this event: 173
- note: "Heard it had been taken to a festival, went and looked, still sat at the agreed yard. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Contact person is on leave until Monday."

EVENT 7
- kind of event: meter reading
- cost named in this event: 4,226 EUR
- extra run hours reported in this event: 120
- note: "Yard was busy, sorry for the short note. They swapped the whole generator for a bigger one from us, no parts changed on either. "our fault, just bill us" - thats word for word off the phone about the smashed door."

EVENT 8
- kind of event: return slip
- cost named in this event: 129 EUR
- extra run hours reported in this event: 141
- note: "Keys are on the board. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 9
- kind of event: meter reading
- cost named in this event: 3,836 EUR
- extra run hours reported in this event: 70
- note: "driver went to the wrong site first, generator was at the right address all along. part swapped by site = other job number, scrap that note, this set is all original. Contact person is on leave until Monday."

EVENT 10
- kind of event: return slip
- cost named in this event: 287 EUR
- extra run hours reported in this event: 0
- note: "Contact person is on leave until Monday. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 11
- kind of event: meter reading
- cost named in this event: 5,560 EUR
- extra run hours reported in this event: 126
- note: "part swapped by site = other job number, scrap that note, this set is all original. driver went to the wrong site first, generator was at the right address all along. Paint scratched on one corner, normal wear."

EVENT 12
- kind of event: phone call
- cost named in this event: 415 EUR
- extra run hours reported in this event: 171
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Keys are on the board."

## File 12
- agreed value of the hire job: 14,962 EUR
- number of generators on the job: 15
- distance to the site in km: 135
- customer group: festival
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 2,695 EUR
- extra run hours reported in this event: 1
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. hired for the car park job, ended up at some festival field, I loaded it there myself. Checked against the hire sheet."

EVENT 2
- kind of event: return slip
- cost named in this event: 3,730 EUR
- extra run hours reported in this event: 29
- note: "Photos are on the shared drive. Lost a day's trade in the power cut, she said, but that was before they hired our set. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 3
- kind of event: phone call
- cost named in this event: 1,885 EUR
- extra run hours reported in this event: 106
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Job card attached. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 4
- kind of event: return slip
- cost named in this event: 5,252 EUR
- extra run hours reported in this event: 68
- note: "Job card attached. showed him the pics of the canopy, he signed the charge sheet no arguments. Customer asked if his electrician could change the breaker, in the end he didn't bother. power dropped for a blink, thought the servers had gone, all came back up, nothing lost."

EVENT 5
- kind of event: return slip
- cost named in this event: 4,344 EUR
- extra run hours reported in this event: 54
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Photos are on the shared drive. Site moved = their office moved, new postal address only, the set didn't go anywhere. They swapped the whole generator for a bigger one from us, no parts changed on either. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 6
- kind of event: phone call
- cost named in this event: 1,604 EUR
- extra run hours reported in this event: 40
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Customer asked if his electrician could change the breaker, in the end he didn't bother. Checked against the hire sheet."

EVENT 7
- kind of event: return slip
- cost named in this event: 4,665 EUR
- extra run hours reported in this event: 21
- note: "Job card attached. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. breaker is a brand we never stock, their spark grinned n said u can keep that one. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 8
- kind of event: workshop note
- cost named in this event: 4,524 EUR
- extra run hours reported in this event: 128
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Keys are on the board. other genny on their account went to the quarry, this one stopped where we dropped it. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 9
- kind of event: phone call
- cost named in this event: 548 EUR
- extra run hours reported in this event: 122
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Checked against the hire sheet."

EVENT 10
- kind of event: workshop note
- cost named in this event: 3,985 EUR
- extra run hours reported in this event: 24
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Paint scratched on one corner, normal wear. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 11
- kind of event: phone call
- cost named in this event: 1,167 EUR
- extra run hours reported in this event: 51
- note: "Yard was busy, sorry for the short note. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job."

EVENT 12
- kind of event: meter reading
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 83
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Contact person is on leave until Monday. spoke 2 accts at their end, repair inv is approved n going in next pay run. driver went to the wrong site first, generator was at the right address all along."

## File 13
- agreed value of the hire job: 16,731 EUR
- number of generators on the job: 7
- distance to the site in km: 266
- customer group: builder
- service plan: none
- fuel type: gas

EVENT 1
- kind of event: meter reading
- cost named in this event: 1,630 EUR
- extra run hours reported in this event: 34
- note: "planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Photos are on the shared drive. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. "our fault, just bill us" - thats word for word off the phone about the smashed door."

EVENT 2
- kind of event: workshop note
- cost named in this event: 2,724 EUR
- extra run hours reported in this event: 124
- note: "power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Checked against the hire sheet. moaned a bit about the scrapes then said go on then, put it through on our account. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job."

EVENT 3
- kind of event: return slip
- cost named in this event: 3,094 EUR
- extra run hours reported in this event: 148
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Contact person is on leave until Monday. Heard it had been taken to a festival, went and looked, still sat at the agreed yard."

EVENT 4
- kind of event: workshop note
- cost named in this event: 771 EUR
- extra run hours reported in this event: 34
- note: "Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Yard was busy, sorry for the short note."

EVENT 5
- kind of event: meter reading
- cost named in this event: 2,474 EUR
- extra run hours reported in this event: 102
- note: "looks like a different belt but its the one we fitted at last service, checked the log. Keys are on the board. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 6
- kind of event: workshop note
- cost named in this event: 5,888 EUR
- extra run hours reported in this event: 185
- note: "other genny on their account went to the quarry, this one stopped where we dropped it. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Lost a day's trade in the power cut, she said, but that was before they hired our set. Checked against the hire sheet. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin."

EVENT 7
- kind of event: meter reading
- cost named in this event: 5,138 EUR
- extra run hours reported in this event: 80
- note: "Heard it had been taken to a festival, went and looked, still sat at the agreed yard. "our fault, just bill us" - thats word for word off the phone about the smashed door. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Keys are on the board."

EVENT 8
- kind of event: return slip
- cost named in this event: 4,557 EUR
- extra run hours reported in this event: 98
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. Called back, no answer first time. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 9
- kind of event: return slip
- cost named in this event: 3,499 EUR
- extra run hours reported in this event: 187
- note: "Checked against the hire sheet. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. They swapped the whole generator for a bigger one from us, no parts changed on either. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. driver went to the wrong site first, generator was at the right address all along."

EVENT 10
- kind of event: return slip
- cost named in this event: 5,340 EUR
- extra run hours reported in this event: 136
- note: "Keys are on the board. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. "our fault, just bill us" - thats word for word off the phone about the smashed door. other genny on their account went to the quarry, this one stopped where we dropped it."

EVENT 11
- kind of event: return slip
- cost named in this event: 3,833 EUR
- extra run hours reported in this event: 73
- note: "Called back, no answer first time. driver went to the wrong site first, generator was at the right address all along. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 12
- kind of event: workshop note
- cost named in this event: 251 EUR
- extra run hours reported in this event: 154
- note: "We hoped the customer would agree to pay for the damage; the answer today was a flat no. Job card attached. part swapped by site = other job number, scrap that note, this set is all original. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

## File 14
- agreed value of the hire job: 21,248 EUR
- number of generators on the job: 6
- distance to the site in km: 16
- customer group: hospital
- service plan: none
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 1,527 EUR
- extra run hours reported in this event: 119
- note: "del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Called back, no answer first time. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 2
- kind of event: phone call
- cost named in this event: 250 EUR
- extra run hours reported in this event: 134
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Paint scratched on one corner, normal wear. We hoped the customer would agree to pay for the damage; the answer today was a flat no. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 3
- kind of event: return slip
- cost named in this event: 472 EUR
- extra run hours reported in this event: 10
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Called back, no answer first time. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 4
- kind of event: phone call
- cost named in this event: 2,824 EUR
- extra run hours reported in this event: 40
- note: "Site moved = their office moved, new postal address only, the set didn't go anywhere. "our fault, just bill us" - thats word for word off the phone about the smashed door. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Yard was busy, sorry for the short note. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 5
- kind of event: phone call
- cost named in this event: 3,079 EUR
- extra run hours reported in this event: 72
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. lads stuck it on their own low loader n took it up to the quarry, never told us. moaned a bit about the scrapes then said go on then, put it through on our account. Checked against the hire sheet."

EVENT 6
- kind of event: phone call
- cost named in this event: 312 EUR
- extra run hours reported in this event: 119
- note: "hired for the car park job, ended up at some festival field, I loaded it there myself. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Called back, no answer first time."

EVENT 7
- kind of event: return slip
- cost named in this event: 352 EUR
- extra run hours reported in this event: 120
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. moaned a bit about the scrapes then said go on then, put it through on our account. Called back, no answer first time."

EVENT 8
- kind of event: workshop note
- cost named in this event: 107 EUR
- extra run hours reported in this event: 77
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Contact person is on leave until Monday."

EVENT 9
- kind of event: meter reading
- cost named in this event: 4,874 EUR
- extra run hours reported in this event: 22
- note: "Yard was busy, sorry for the short note. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 10
- kind of event: phone call
- cost named in this event: 303 EUR
- extra run hours reported in this event: 30
- note: "Contact person is on leave until Monday. part swapped by site = other job number, scrap that note, this set is all original. lads stuck it on their own low loader n took it up to the quarry, never told us. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 11
- kind of event: workshop note
- cost named in this event: 4,183 EUR
- extra run hours reported in this event: 112
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Job card attached. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually."

EVENT 12
- kind of event: meter reading
- cost named in this event: 4,788 EUR
- extra run hours reported in this event: 120
- note: "pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Called back, no answer first time. hired for the car park job, ended up at some festival field, I loaded it there myself. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

## File 15
- agreed value of the hire job: 22,216 EUR
- number of generators on the job: 5
- distance to the site in km: 332
- customer group: hospital
- service plan: standard
- fuel type: gas

EVENT 1
- kind of event: phone call
- cost named in this event: 878 EUR
- extra run hours reported in this event: 46
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. hired for the car park job, ended up at some festival field, I loaded it there myself. spoke 2 accts at their end, repair inv is approved n going in next pay run. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Keys are on the board."

EVENT 2
- kind of event: workshop note
- cost named in this event: 899 EUR
- extra run hours reported in this event: 9
- note: "Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. Paint scratched on one corner, normal wear. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 3
- kind of event: return slip
- cost named in this event: 3,211 EUR
- extra run hours reported in this event: 92
- note: "Photos are on the shared drive. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 4
- kind of event: workshop note
- cost named in this event: 251 EUR
- extra run hours reported in this event: 172
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. part swapped by site = other job number, scrap that note, this set is all original. spoke 2 accts at their end, repair inv is approved n going in next pay run. Paint scratched on one corner, normal wear."

EVENT 5
- kind of event: phone call
- cost named in this event: 722 EUR
- extra run hours reported in this event: 122
- note: "Site moved = their office moved, new postal address only, the set didn't go anywhere. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Photos are on the shared drive. looks like a different belt but its the one we fitted at last service, checked the log. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 6
- kind of event: return slip
- cost named in this event: 4,451 EUR
- extra run hours reported in this event: 10
- note: "Paint scratched on one corner, normal wear. Heard it had been taken to a festival, went and looked, still sat at the agreed yard."

EVENT 7
- kind of event: return slip
- cost named in this event: 3,888 EUR
- extra run hours reported in this event: 46
- note: "Paint scratched on one corner, normal wear. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. They swapped the whole generator for a bigger one from us, no parts changed on either."

EVENT 8
- kind of event: phone call
- cost named in this event: 5,673 EUR
- extra run hours reported in this event: 200
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. other genny on their account went to the quarry, this one stopped where we dropped it. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Contact person is on leave until Monday."

EVENT 9
- kind of event: workshop note
- cost named in this event: 4,194 EUR
- extra run hours reported in this event: 5
- note: "del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. moaned a bit about the scrapes then said go on then, put it through on our account. Job card attached."

EVENT 10
- kind of event: workshop note
- cost named in this event: 4,980 EUR
- extra run hours reported in this event: 73
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Keys are on the board."

EVENT 11
- kind of event: workshop note
- cost named in this event: 2,067 EUR
- extra run hours reported in this event: 59
- note: "pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. Yard was busy, sorry for the short note. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 12
- kind of event: return slip
- cost named in this event: 901 EUR
- extra run hours reported in this event: 130
- note: "Lost a day's trade in the power cut, she said, but that was before they hired our set. They swapped the whole generator for a bigger one from us, no parts changed on either. Checked against the hire sheet."

## File 16
- agreed value of the hire job: 10,364 EUR
- number of generators on the job: 3
- distance to the site in km: 384
- customer group: film crew
- service plan: none
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 5,652 EUR
- extra run hours reported in this event: 80
- note: "looks like a different belt but its the one we fitted at last service, checked the log. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Contact person is on leave until Monday. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. lads stuck it on their own low loader n took it up to the quarry, never told us."

EVENT 2
- kind of event: workshop note
- cost named in this event: 1,953 EUR
- extra run hours reported in this event: 24
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Lost a day's trade in the power cut, she said, but that was before they hired our set. Keys are on the board. part swapped by site = other job number, scrap that note, this set is all original. hired for the car park job, ended up at some festival field, I loaded it there myself."

EVENT 3
- kind of event: phone call
- cost named in this event: 4,320 EUR
- extra run hours reported in this event: 169
- note: "Photos are on the shared drive. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 4
- kind of event: phone call
- cost named in this event: 4,050 EUR
- extra run hours reported in this event: 112
- note: "pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. showed him the pics of the canopy, he signed the charge sheet no arguments. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. Photos are on the shared drive. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 5
- kind of event: workshop note
- cost named in this event: 246 EUR
- extra run hours reported in this event: 115
- note: "Lost a day's trade in the power cut, she said, but that was before they hired our set. Keys are on the board. driver went to the wrong site first, generator was at the right address all along."

EVENT 6
- kind of event: workshop note
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 43
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. Photos are on the shared drive."

EVENT 7
- kind of event: return slip
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 104
- note: "Paint scratched on one corner, normal wear. part swapped by site = other job number, scrap that note, this set is all original. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 8
- kind of event: phone call
- cost named in this event: 4,986 EUR
- extra run hours reported in this event: 10
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Called back, no answer first time."

EVENT 9
- kind of event: meter reading
- cost named in this event: 2,729 EUR
- extra run hours reported in this event: 18
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Checked against the hire sheet. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 10
- kind of event: workshop note
- cost named in this event: 5,114 EUR
- extra run hours reported in this event: 78
- note: "Photos are on the shared drive. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

EVENT 11
- kind of event: return slip
- cost named in this event: 324 EUR
- extra run hours reported in this event: 98
- note: "Keys are on the board. They swapped the whole generator for a bigger one from us, no parts changed on either."

EVENT 12
- kind of event: return slip
- cost named in this event: 358 EUR
- extra run hours reported in this event: 89
- note: "Job card attached. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Customer asked if his electrician could change the breaker, in the end he didn't bother."

## File 17
- agreed value of the hire job: 9,376 EUR
- number of generators on the job: 13
- distance to the site in km: 149
- customer group: builder
- service plan: full
- fuel type: diesel

EVENT 1
- kind of event: workshop note
- cost named in this event: 399 EUR
- extra run hours reported in this event: 9
- note: "Keys are on the board. hired for the car park job, ended up at some festival field, I loaded it there myself. looks like a different belt but its the one we fitted at last service, checked the log. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 2
- kind of event: phone call
- cost named in this event: 5,201 EUR
- extra run hours reported in this event: 78
- note: "Site moved = their office moved, new postal address only, the set didn't go anywhere. Contact person is on leave until Monday. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 3
- kind of event: return slip
- cost named in this event: 3,501 EUR
- extra run hours reported in this event: 198
- note: "Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. Contact person is on leave until Monday."

EVENT 4
- kind of event: phone call
- cost named in this event: 1,344 EUR
- extra run hours reported in this event: 129
- note: "Paint scratched on one corner, normal wear. "our fault, just bill us" - thats word for word off the phone about the smashed door. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 5
- kind of event: workshop note
- cost named in this event: 3,959 EUR
- extra run hours reported in this event: 89
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Customer asked if his electrician could change the breaker, in the end he didn't bother. Keys are on the board."

EVENT 6
- kind of event: workshop note
- cost named in this event: 2,403 EUR
- extra run hours reported in this event: 39
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Called back, no answer first time. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin."

EVENT 7
- kind of event: return slip
- cost named in this event: 3,986 EUR
- extra run hours reported in this event: 44
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Contact person is on leave until Monday. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. other genny on their account went to the quarry, this one stopped where we dropped it."

EVENT 8
- kind of event: meter reading
- cost named in this event: 1,757 EUR
- extra run hours reported in this event: 98
- note: "Job card attached. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 9
- kind of event: workshop note
- cost named in this event: 5,386 EUR
- extra run hours reported in this event: 151
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Called back, no answer first time."

EVENT 10
- kind of event: workshop note
- cost named in this event: 2,934 EUR
- extra run hours reported in this event: 178
- note: "part swapped by site = other job number, scrap that note, this set is all original. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Called back, no answer first time."

EVENT 11
- kind of event: return slip
- cost named in this event: 3,499 EUR
- extra run hours reported in this event: 75
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. showed him the pics of the canopy, he signed the charge sheet no arguments. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Job card attached."

EVENT 12
- kind of event: phone call
- cost named in this event: 4,483 EUR
- extra run hours reported in this event: 76
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. showed him the pics of the canopy, he signed the charge sheet no arguments. Contact person is on leave until Monday."

## File 18
- agreed value of the hire job: 14,704 EUR
- number of generators on the job: 8
- distance to the site in km: 267
- customer group: film crew
- service plan: none
- fuel type: gas

EVENT 1
- kind of event: meter reading
- cost named in this event: 2,349 EUR
- extra run hours reported in this event: 59
- note: "Paint scratched on one corner, normal wear. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 2
- kind of event: phone call
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 5
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Keys are on the board. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 3
- kind of event: meter reading
- cost named in this event: 2,484 EUR
- extra run hours reported in this event: 34
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Lost a day's trade in the power cut, she said, but that was before they hired our set. Collection addy wrong on sheet cos cust hauled it to his brothers farm, found it there eventually. Paint scratched on one corner, normal wear."

EVENT 4
- kind of event: phone call
- cost named in this event: 3,694 EUR
- extra run hours reported in this event: 93
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Checked against the hire sheet. hired for the car park job, ended up at some festival field, I loaded it there myself."

EVENT 5
- kind of event: workshop note
- cost named in this event: 250 EUR
- extra run hours reported in this event: 97
- note: "Yard was busy, sorry for the short note. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. "our fault, just bill us" - thats word for word off the phone about the smashed door. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 6
- kind of event: meter reading
- cost named in this event: 5,364 EUR
- extra run hours reported in this event: 23
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Yard was busy, sorry for the short note. lads stuck it on their own low loader n took it up to the quarry, never told us."

EVENT 7
- kind of event: return slip
- cost named in this event: 1,128 EUR
- extra run hours reported in this event: 40
- note: "Photos are on the shared drive. showed him the pics of the canopy, he signed the charge sheet no arguments. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. hired for the car park job, ended up at some festival field, I loaded it there myself."

EVENT 8
- kind of event: return slip
- cost named in this event: 1,501 EUR
- extra run hours reported in this event: 167
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Contact person is on leave until Monday. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 9
- kind of event: return slip
- cost named in this event: 1,592 EUR
- extra run hours reported in this event: 172
- note: "Yard was busy, sorry for the short note. Customer asked if his electrician could change the breaker, in the end he didn't bother. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. hired for the car park job, ended up at some festival field, I loaded it there myself."

EVENT 10
- kind of event: workshop note
- cost named in this event: 1,315 EUR
- extra run hours reported in this event: 48
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. Paint scratched on one corner, normal wear. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 11
- kind of event: return slip
- cost named in this event: 251 EUR
- extra run hours reported in this event: 50
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. "our fault, just bill us" - thats word for word off the phone about the smashed door. Heard it had been taken to a festival, went and looked, still sat at the agreed yard. Contact person is on leave until Monday."

EVENT 12
- kind of event: return slip
- cost named in this event: 2,250 EUR
- extra run hours reported in this event: 71
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Called back, no answer first time. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job."

## File 19
- agreed value of the hire job: 9,678 EUR
- number of generators on the job: 4
- distance to the site in km: 215
- customer group: builder
- service plan: none
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 4,089 EUR
- extra run hours reported in this event: 143
- note: "Called back, no answer first time. They swapped the whole generator for a bigger one from us, no parts changed on either. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 2
- kind of event: workshop note
- cost named in this event: 1,268 EUR
- extra run hours reported in this event: 135
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Yard was busy, sorry for the short note. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job."

EVENT 3
- kind of event: return slip
- cost named in this event: 901 EUR
- extra run hours reported in this event: 80
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Photos are on the shared drive. driver went to the wrong site first, generator was at the right address all along. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 4
- kind of event: meter reading
- cost named in this event: 4,736 EUR
- extra run hours reported in this event: 41
- note: "Yard was busy, sorry for the short note. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 5
- kind of event: workshop note
- cost named in this event: 3,562 EUR
- extra run hours reported in this event: 165
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Keys are on the board. looks like a different belt but its the one we fitted at last service, checked the log. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen."

EVENT 6
- kind of event: phone call
- cost named in this event: 250 EUR
- extra run hours reported in this event: 130
- note: "Called back, no answer first time. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. looks like a different belt but its the one we fitted at last service, checked the log. lads stuck it on their own low loader n took it up to the quarry, never told us."

EVENT 7
- kind of event: meter reading
- cost named in this event: 2,570 EUR
- extra run hours reported in this event: 123
- note: "del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Keys are on the board. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 8
- kind of event: phone call
- cost named in this event: 5,637 EUR
- extra run hours reported in this event: 186
- note: "looks like a different belt but its the one we fitted at last service, checked the log. showed him the pics of the canopy, he signed the charge sheet no arguments. Contact person is on leave until Monday. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 9
- kind of event: meter reading
- cost named in this event: 3,096 EUR
- extra run hours reported in this event: 52
- note: "Lost a day's trade in the power cut, she said, but that was before they hired our set. Site moved = their office moved, new postal address only, the set didn't go anywhere. Contact person is on leave until Monday. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 10
- kind of event: phone call
- cost named in this event: 2,901 EUR
- extra run hours reported in this event: 120
- note: "other genny on their account went to the quarry, this one stopped where we dropped it. Contact person is on leave until Monday. We hoped the customer would agree to pay for the damage; the answer today was a flat no. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 11
- kind of event: phone call
- cost named in this event: 900 EUR
- extra run hours reported in this event: 151
- note: "part swapped by site = other job number, scrap that note, this set is all original. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Keys are on the board. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. lads stuck it on their own low loader n took it up to the quarry, never told us."

EVENT 12
- kind of event: return slip
- cost named in this event: 4,127 EUR
- extra run hours reported in this event: 178
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Lost a day's trade in the power cut, she said, but that was before they hired our set. lads stuck it on their own low loader n took it up to the quarry, never told us. spoke 2 accts at their end, repair inv is approved n going in next pay run. Called back, no answer first time."

## File 20
- agreed value of the hire job: 4,131 EUR
- number of generators on the job: 11
- distance to the site in km: 22
- customer group: builder
- service plan: none
- fuel type: gas

EVENT 1
- kind of event: workshop note
- cost named in this event: 5,824 EUR
- extra run hours reported in this event: 47
- note: "Job card attached. hired for the car park job, ended up at some festival field, I loaded it there myself."

EVENT 2
- kind of event: return slip
- cost named in this event: 5,872 EUR
- extra run hours reported in this event: 164
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. Contact person is on leave until Monday."

EVENT 3
- kind of event: workshop note
- cost named in this event: 4,316 EUR
- extra run hours reported in this event: 187
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. moaned a bit about the scrapes then said go on then, put it through on our account. Site moved = their office moved, new postal address only, the set didn't go anywhere. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Checked against the hire sheet."

EVENT 4
- kind of event: meter reading
- cost named in this event: 899 EUR
- extra run hours reported in this event: 80
- note: "part swapped by site = other job number, scrap that note, this set is all original. spoke 2 accts at their end, repair inv is approved n going in next pay run. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Yard was busy, sorry for the short note."

EVENT 5
- kind of event: workshop note
- cost named in this event: 2,333 EUR
- extra run hours reported in this event: 138
- note: "power dropped for a blink, thought the servers had gone, all came back up, nothing lost. del to north yard, coll from south yard, cust says they 'borrowed it across' for another job. Checked against the hire sheet."

EVENT 6
- kind of event: phone call
- cost named in this event: 3,785 EUR
- extra run hours reported in this event: 1
- note: "Photos are on the shared drive. hired for the car park job, ended up at some festival field, I loaded it there myself. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin."

EVENT 7
- kind of event: meter reading
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 168
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Job card attached. lads stuck it on their own low loader n took it up to the quarry, never told us."

EVENT 8
- kind of event: workshop note
- cost named in this event: 5,862 EUR
- extra run hours reported in this event: 100
- note: "Keys are on the board. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. driver went to the wrong site first, generator was at the right address all along."

EVENT 9
- kind of event: phone call
- cost named in this event: 843 EUR
- extra run hours reported in this event: 31
- note: "part swapped by site = other job number, scrap that note, this set is all original. Contact person is on leave until Monday. driver went to the wrong site first, generator was at the right address all along."

EVENT 10
- kind of event: return slip
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 18
- note: "lads stuck it on their own low loader n took it up to the quarry, never told us. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Job card attached."

EVENT 11
- kind of event: meter reading
- cost named in this event: 5,128 EUR
- extra run hours reported in this event: 67
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. spoke 2 accts at their end, repair inv is approved n going in next pay run. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. hired for the car park job, ended up at some festival field, I loaded it there myself. Job card attached."

EVENT 12
- kind of event: return slip
- cost named in this event: 2,834 EUR
- extra run hours reported in this event: 165
- note: "Called back, no answer first time. breaker is a brand we never stock, their spark grinned n said u can keep that one. moaned a bit about the scrapes then said go on then, put it through on our account. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."