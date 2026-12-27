# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the extra run hours reported in this event is 40 or less, stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the file has the mark 'key customer'.
2. If the service plan is 'full', move to MANAGER REVIEW.
3. If the agreed value of the hire job is more than 5,000 EUR, move to METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is 80 or less. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the number of generators on the job is more than 7.
4. If dirty or wrong fuel was found in the tank and the number of generators on the job is 7 or less, move to FUEL CHECK and add the mark 'shared cost'.
5. If a power cut during the hire caused the customer a loss and someone on site swapped a part of the machine and the file does not have the mark 'meter doubt', move to WRITE-OFF REVIEW. Exception: this rule does not apply if dirty or wrong fuel was found in the tank. That exception itself does not count if the customer group is 'festival'. And that last point is ignored if the distance to the site in km is more than 30.
6. If the customer group is 'film crew' and the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'deposit kept'.
7. If the fuel type is 'diesel' and the cost named in this event is more than 3,500 EUR, move to MANAGER REVIEW. Exception: this rule does not apply if someone on site swapped a part of the machine. That exception itself does not count if this event is a 'phone call'. And that last point is ignored if a power cut during the hire caused the customer a loss.
8. If the customer agrees to pay for the damage and the file has the mark 'disputed', move to WRITE-OFF REVIEW.
9. If the service plan is 'standard', stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'disputed'. That exception itself does not count if the file has the mark 'key customer'. And that last point is ignored if the cost named in this event is more than 900 EUR.
10. If this event is a 'phone call', move to FUEL CHECK and add the mark 'shared cost'.
11. If the file has the mark 'disputed' and the file does not have the mark 'shared cost', stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the agreed value of the hire job is more than 16,000 EUR. And that last point is ignored if the service plan is 'none'.
12. If dirty or wrong fuel was found in the tank and the agreed value of the hire job is 1,500 EUR or less, move to WRITE-OFF REVIEW.
13. If a power cut during the hire caused the customer a loss, stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 250 EUR. That exception itself does not count if someone on site swapped a part of the machine. And that last point is ignored if the file does not have the mark 'disputed'.
14. If someone on site swapped a part of the machine, stay in RETURNED and add the mark 'disputed'.
15. If the file has the mark 'disputed' and the extra run hours reported in this event is 80 or less, move to MANAGER REVIEW. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if the distance to the site in km is 250 or less.
16. If dirty or wrong fuel was found in the tank, stay in RETURNED and add the mark 'disputed'.
17. If the number of generators on the job is 4 or less, move to MANAGER REVIEW.
18. If the customer group is 'hospital', move to METER REVIEW and add the mark 'deposit kept'.
19. If the file does not have the mark 'deposit kept' and the cost named in this event is more than 2,000 EUR and the file has the mark 'disputed', move to METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the distance to the site in km is 150 or less.
20. If the file does not have the mark 'disputed', move to FUEL CHECK and add the mark 'shared cost'.
21. If the customer group is 'film crew' and the fuel type is 'gas', stay in RETURNED and add the mark 'disputed'.
22. If the file has the mark 'disputed' and the fuel type is 'gas', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the file does not have the mark 'shared cost'. And that last point is ignored if the extra run hours reported in this event is 120 or less.
23. If the agreed value of the hire job is more than 16,000 EUR, move to METER REVIEW and add the mark 'deposit kept'.
24. If the file does not have the mark 'deposit kept' and a power cut during the hire caused the customer a loss, move to METER REVIEW and add the mark 'deposit kept'.
25. If the file does not have the mark 'key customer' and the number of generators on the job is 11 or less, move to WRITE-OFF REVIEW.
26. If the file does not have the mark 'deposit kept' and the file does not have the mark 'meter doubt', stay in RETURNED and add the mark 'disputed'.
27. In every other case, move to METER REVIEW and add the mark 'deposit kept'.

### State FUEL CHECK
1. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and dirty or wrong fuel was found in the tank, move to PARKED. Exception: this rule does not apply if someone on site swapped a part of the machine. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file has the mark 'meter doubt'.
2. If the customer agrees to pay for the damage and the file does not have the mark 'meter doubt', move to PARKED.
3. If the file does not have the mark 'deposit kept' and the customer group is 'hospital', move to COST SPLIT and add the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80. That exception itself does not count if the distance to the site in km is more than 250. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 6,000 EUR.
4. If the cost named in this event is more than 2,000 EUR and the file has the mark 'disputed' and the extra run hours reported in this event is 10 or less, move to METER REVIEW.
5. If the file has the mark 'disputed' and the file has the mark 'shared cost', move to METER REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the file has the mark 'meter doubt'.
6. If the cost named in this event is 3,500 EUR or less and this event is a 'workshop note', move to PARKED.
7. If the file has the mark 'key customer' and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to METER REVIEW. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the fuel type is 'diesel'. And that last point is ignored if the file has the mark 'meter doubt'.
8. If the customer agrees to pay for the damage and the file has the mark 'shared cost', move to METER REVIEW.
9. If someone on site swapped a part of the machine, move to DAMAGE CHECK. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the service plan is 'standard'. And that last point is ignored if the customer group is 'hospital'.
10. If the fuel type is 'diesel', move to PARKED.
11. If dirty or wrong fuel was found in the tank and the file does not have the mark 'disputed' and the file has been moved into PARKED at least 1 time before this event, move to COST SPLIT and add the mark 'key customer'.
12. If the customer agrees to pay for the damage and the cost named in this event is 3,500 EUR or less, move to COST SPLIT and add the mark 'key customer'.
13. If the file has the mark 'deposit kept', move to PARKED. Exception: this rule does not apply if the customer group is 'builder'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if a power cut during the hire caused the customer a loss.
14. If the service plan is 'none' and the number of generators on the job is 7 or less, move to DAMAGE CHECK.
15. If the file has the mark 'shared cost' and the file has been moved into PARKED at least 1 time before this event and the extra run hours reported in this event is more than 10, stay in FUEL CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if someone on site swapped a part of the machine. That exception itself does not count if the fuel type is 'HVO'. And that last point is ignored if this event is a 'return slip'.
16. If the file does not have the mark 'deposit kept' and someone on site swapped a part of the machine and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to COST SPLIT and add the mark 'key customer'.
17. If the distance to the site in km is 150 or less, move to METER REVIEW. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less. That exception itself does not count if the customer group is 'hospital'. And that last point is ignored if the file has the mark 'disputed'.
18. If the distance to the site in km is more than 30 and this event is a 'return slip' and the number of generators on the job is 4 or less, move to PARKED.
19. If the number of generators on the job is more than 2 and the cost named in this event is 2,000 EUR or less, move to COST SPLIT and add the mark 'key customer'. Exception: this rule does not apply if the fuel type is 'gas'. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if a power cut during the hire caused the customer a loss.
20. If the file has the mark 'deposit kept' and the file does not have the mark 'key customer', move to METER REVIEW.
21. If the file has been moved into PARKED at least 1 time before this event, move to DAMAGE CHECK. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if the service plan is 'none'.
22. If the file does not have the mark 'disputed', move to PARKED.
23. If this event is a 'meter reading' and the file does not have the mark 'deposit kept' and the agreed value of the hire job is 16,000 EUR or less, move to COST SPLIT and add the mark 'key customer'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the cost named in this event is 3,500 EUR or less.
24. If a power cut during the hire caused the customer a loss and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to PARKED.
25. If the number of generators on the job is more than 4, move to PARKED.
26. If the agreed value of the hire job is more than 1,500 EUR and the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to PARKED.
27. In every other case, move to METER REVIEW.

### State DAMAGE CHECK
1. If the distance to the site in km is more than 150 and the customer group is 'film crew', move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 11. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if the file has been moved into PARKED at least 2 times before this event.
2. If the customer group is 'hospital' and the file has the mark 'key customer', move to FUEL CHECK.
3. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file does not have the mark 'key customer' and the file has the mark 'deposit kept', move to READY TO BILL and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the service plan is 'none'. And that last point is ignored if the number of generators on the job is 2 or less.
4. If the customer group is 'hospital' and the number of generators on the job is 7 or less, move to READY TO BILL and add the mark 'shared cost'.
5. If the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to FUEL CHECK. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if this event is a 'workshop note'. And that last point is ignored if the cost named in this event is 900 EUR or less.
6. If the customer agrees to pay for the damage, move to READY TO BILL and add the mark 'shared cost'.
7. If the fuel type is 'gas' and the file has been moved into PARKED at least 3 times before this event, move to READY TO BILL and add the mark 'shared cost'.
8. If the file has the mark 'shared cost' and the file has the mark 'deposit kept', move to READY TO BILL and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'key customer'. That exception itself does not count if the cost named in this event is 250 EUR or less. And that last point is ignored if the fuel type is 'diesel'.
9. If dirty or wrong fuel was found in the tank and the file does not have the mark 'shared cost', stay in DAMAGE CHECK and add the mark 'deposit kept'.
10. If the file has the mark 'deposit kept', stay in DAMAGE CHECK and add the mark 'deposit kept'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the distance to the site in km is more than 30. And that last point is ignored if the file has been moved into PARKED at least 2 times before this event.
11. If the cost named in this event is 250 EUR or less, stay in DAMAGE CHECK and add the mark 'deposit kept'.
12. If the file has the mark 'shared cost' and the file has been moved into PARKED at least 2 times before this event and the file does not have the mark 'meter doubt', stay in DAMAGE CHECK and add the mark 'deposit kept'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR. That exception itself does not count if the distance to the site in km is 80 or less. And that last point is ignored if the file has the mark 'disputed'.
13. If the agreed value of the hire job is 5,000 EUR or less, move to FUEL CHECK.
14. If the file does not have the mark 'key customer' and the number of generators on the job is 11 or less and the agreed value of the hire job is more than 16,000 EUR, move to FUEL CHECK.
15. If the file has been moved into PARKED at least 2 times before this event and the running total of all event amounts so far, this one included, is more than 4,000 EUR, stay in DAMAGE CHECK and add the mark 'deposit kept'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the distance to the site in km is 150 or less.
16. If a power cut during the hire caused the customer a loss and the customer group is 'builder', stay in DAMAGE CHECK and add the mark 'deposit kept'.
17. If the extra run hours reported in this event is more than 40 and a power cut during the hire caused the customer a loss, move to FUEL CHECK.
18. If the distance to the site in km is more than 30 and the customer group is 'festival', move to FUEL CHECK.
19. If someone on site swapped a part of the machine and the cost named in this event is more than 250 EUR, move to FUEL CHECK. Exception: this rule does not apply if the number of generators on the job is more than 4.
20. If the file does not have the mark 'key customer', stay in DAMAGE CHECK and add the mark 'deposit kept'.
21. If the file has the mark 'shared cost' and the distance to the site in km is 250 or less, move to READY TO BILL and add the mark 'shared cost'.
22. In every other case, move to FUEL CHECK.

### State METER REVIEW
1. If the file has the mark 'key customer' and dirty or wrong fuel was found in the tank, move to FUEL CHECK. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if this event is a 'meter reading'.
2. If the customer agrees to pay for the damage and the extra run hours reported in this event is 40 or less, move to FUEL CHECK.
3. If the customer agrees to pay for the damage and the file has been moved into PARKED at least 1 time before this event, stay in METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if someone on site swapped a part of the machine. And that last point is ignored if the file does not have the mark 'shared cost'.
4. If the fuel type is 'gas' and dirty or wrong fuel was found in the tank, stay in METER REVIEW and add the mark 'key customer'.
5. If the extra run hours reported in this event is more than 120 and the file does not have the mark 'meter doubt', stay in METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is more than 2,000 EUR. That exception itself does not count if the file does not have the mark 'shared cost'. And that last point is ignored if the number of generators on the job is more than 2.
6. If this event is a 'phone call', move to FUEL CHECK.
7. If the service plan is 'standard' and the file has been moved into PARKED at least 2 times before this event, stay in METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the customer agrees to pay for the damage. That exception itself does not count if someone on site swapped a part of the machine. And that last point is ignored if the file has the mark 'key customer'.
8. If a power cut during the hire caused the customer a loss and the file has the mark 'shared cost', move to FUEL CHECK.
9. If the file does not have the mark 'deposit kept' and the running total of all event amounts so far, this one included, is more than 6,000 EUR, stay in METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if someone on site swapped a part of the machine. That exception itself does not count if the distance to the site in km is more than 250. And that last point is ignored if dirty or wrong fuel was found in the tank.
10. If the file has the mark 'meter doubt', move to FUEL CHECK.
11. If the agreed value of the hire job is more than 9,000 EUR, move to FUEL CHECK. Exception: this rule does not apply if the customer group is 'film crew'. That exception itself does not count if the extra run hours reported in this event is 10 or less. And that last point is ignored if this event is a 'meter reading'.
12. If the number of generators on the job is more than 2 and the file has been moved into PARKED at least 1 time before this event, move to FUEL CHECK.
13. If the running total of all event amounts so far, this one included, is more than 6,000 EUR, move to COST SPLIT and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the file has the mark 'deposit kept'. And that last point is ignored if someone on site swapped a part of the machine.
14. If the fuel type is 'diesel' and the running total of all event amounts so far, this one included, is more than 8,000 EUR, move to COST SPLIT and add the mark 'disputed'.
15. If the customer agrees to pay for the damage, move to FUEL CHECK. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the number of generators on the job is 11 or less. And that last point is ignored if a power cut during the hire caused the customer a loss.
16. If the file has the mark 'disputed' and the distance to the site in km is more than 250, stay in METER REVIEW and add the mark 'key customer'.
17. If the extra run hours reported in this event is 40 or less and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to FUEL CHECK. Exception: this rule does not apply if the file has the mark 'shared cost'.
18. If the file has the mark 'disputed' and the distance to the site in km is more than 80, move to FUEL CHECK. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if the cost named in this event is 900 EUR or less.
19. If the extra run hours reported in this event is 40 or less, stay in METER REVIEW and add the mark 'key customer'.
20. If the file does not have the mark 'meter doubt' and the file has the mark 'deposit kept', stay in METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is more than 2,000 EUR. That exception itself does not count if the agreed value of the hire job is more than 9,000 EUR. And that last point is ignored if the service plan is 'standard'.
21. If the agreed value of the hire job is 5,000 EUR or less and the file does not have the mark 'disputed', move to FUEL CHECK.
22. If the fuel type is 'HVO' and the file has the mark 'disputed', stay in METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'key customer'.
23. If a power cut during the hire caused the customer a loss, stay in METER REVIEW and add the mark 'key customer'.
24. If the customer group is 'hospital', move to COST SPLIT and add the mark 'disputed'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if the number of generators on the job is more than 4. And that last point is ignored if the file does not have the mark 'disputed'.
25. If the file does not have the mark 'deposit kept', move to COST SPLIT and add the mark 'disputed'.
26. If the customer group is 'festival', move to FUEL CHECK.
27. If this event is a 'workshop note' and the number of generators on the job is 2 or less, move to COST SPLIT and add the mark 'disputed'.
28. In every other case, stay in METER REVIEW and add the mark 'key customer'.

### State COST SPLIT
1. If the extra run hours reported in this event is 120 or less, move to DAMAGE CHECK and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the file does not have the mark 'disputed'. And that last point is ignored if the file has been moved into PARKED at least 3 times before this event.
2. If the file has been moved into PARKED at least 3 times before this event, move to PARKED and add the mark 'shared cost'.
3. If this event is a 'return slip' and the file does not have the mark 'disputed', move to PARKED and add the mark 'shared cost'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank. That exception itself does not count if the file does not have the mark 'meter doubt'. And that last point is ignored if the distance to the site in km is 80 or less.
4. If the customer group is 'builder', stay in COST SPLIT.
5. If the cost named in this event is more than 250 EUR and the number of generators on the job is more than 7, move to PARKED and add the mark 'shared cost'. Exception: this rule does not apply if the customer agrees to pay for the damage. That exception itself does not count if the file does not have the mark 'shared cost'. And that last point is ignored if someone on site swapped a part of the machine.
6. If the agreed value of the hire job is more than 16,000 EUR, move to PARKED and add the mark 'shared cost'.
7. If the file has the mark 'disputed' and the customer agrees to pay for the damage, move to MANAGER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR. That exception itself does not count if the file does not have the mark 'deposit kept'. And that last point is ignored if dirty or wrong fuel was found in the tank.
8. If the file does not have the mark 'deposit kept' and the distance to the site in km is more than 80, move to DAMAGE CHECK and add the mark 'key customer'.
9. If the file has the mark 'disputed' and the customer group is 'festival', move to DAMAGE CHECK and add the mark 'key customer'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 6,000 EUR. That exception itself does not count if the customer agrees to pay for the damage. And that last point is ignored if the extra run hours reported in this event is 40 or less.
10. If the file has the mark 'deposit kept' and the number of generators on the job is 2 or less, move to MANAGER REVIEW and add the mark 'shared cost'.
11. If the distance to the site in km is more than 30, move to FUEL CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'key customer'.
12. If the distance to the site in km is more than 250, stay in COST SPLIT.
13. If the distance to the site in km is more than 30 and the customer agrees to pay for the damage, stay in COST SPLIT.
14. If the file has the mark 'shared cost' and someone on site swapped a part of the machine, move to PARKED and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the agreed value of the hire job is 16,000 EUR or less. And that last point is ignored if the file has the mark 'deposit kept'.
15. If this event is a 'meter reading', move to DAMAGE CHECK and add the mark 'key customer'.
16. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and someone on site swapped a part of the machine, move to MANAGER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'shared cost'. That exception itself does not count if the number of generators on the job is 7 or less.
17. If the file has the mark 'shared cost', move to MANAGER REVIEW and add the mark 'shared cost'.
18. If dirty or wrong fuel was found in the tank and the file has been moved into PARKED at least 1 time before this event, move to PARKED and add the mark 'shared cost'.
19. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the cost named in this event is 2,000 EUR or less, move to DAMAGE CHECK and add the mark 'key customer'.
20. If the file does not have the mark 'meter doubt' and someone on site swapped a part of the machine, move to MANAGER REVIEW and add the mark 'shared cost'.
21. If the file has the mark 'key customer' and the service plan is 'none' and the extra run hours reported in this event is 40 or less, move to PARKED and add the mark 'shared cost'.
22. If this event is a 'workshop note' and the file does not have the mark 'meter doubt', move to FUEL CHECK and remove the mark 'deposit kept'.
23. If the running total of all event amounts so far, this one included, is more than 6,000 EUR and the file has the mark 'key customer' and the file has the mark 'disputed', move to PARKED and add the mark 'shared cost'.
24. In every other case, move to MANAGER REVIEW and add the mark 'shared cost'.

### State MANAGER REVIEW
1. If the customer group is 'builder' and the distance to the site in km is more than 250, move to METER REVIEW. Exception: this rule does not apply if the file has been moved into PARKED at least 2 times before this event. That exception itself does not count if the file has the mark 'shared cost'. And that last point is ignored if this event is a 'return slip'.
2. If someone on site swapped a part of the machine, move to METER REVIEW and add the mark 'disputed'.
3. If the extra run hours reported in this event is more than 40 and the file has the mark 'key customer', move to WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the agreed value of the hire job is 5,000 EUR or less. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the file has the mark 'meter doubt'.
4. If the file has been moved into PARKED at least 2 times before this event, move to READY TO BILL.
5. If a power cut during the hire caused the customer a loss, move to WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if this event is a 'workshop note'. That exception itself does not count if dirty or wrong fuel was found in the tank. And that last point is ignored if the service plan is 'none'.
6. If the customer agrees to pay for the damage, move to READY TO BILL.
7. If the file has the mark 'disputed', move to FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if this event is a 'meter reading'. And that last point is ignored if the fuel type is 'diesel'.
8. If this event is a 'return slip', move to FUEL CHECK and add the mark 'shared cost'.
9. If a power cut during the hire caused the customer a loss and the extra run hours reported in this event is 120 or less, move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if the customer group is 'festival'. And that last point is ignored if the fuel type is 'diesel'.
10. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and a power cut during the hire caused the customer a loss and the number of generators on the job is 7 or less, move to FUEL CHECK and add the mark 'shared cost'.
11. If the file does not have the mark 'meter doubt' and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file does not have the mark 'key customer', move to READY TO BILL. Exception: this rule does not apply if this event is a 'phone call'. That exception itself does not count if the file has the mark 'deposit kept'. And that last point is ignored if the extra run hours reported in this event is 120 or less.
12. If the extra run hours reported in this event is more than 120 and a power cut during the hire caused the customer a loss, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
13. If the cost named in this event is 3,500 EUR or less, move to WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the file does not have the mark 'key customer'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if the distance to the site in km is more than 150.
14. If the file has the mark 'shared cost', move to READY TO BILL.
15. If the agreed value of the hire job is 9,000 EUR or less, move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is more than 80. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if the number of generators on the job is 4 or less.
16. If the file has the mark 'deposit kept' and the file does not have the mark 'shared cost', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
17. If the agreed value of the hire job is more than 5,000 EUR and the file does not have the mark 'shared cost' and the file does not have the mark 'disputed', move to METER REVIEW and add the mark 'disputed'.
18. If the extra run hours reported in this event is more than 120, move to METER REVIEW.
19. If the file has the mark 'disputed' and the cost named in this event is 3,500 EUR or less and the file does not have the mark 'meter doubt', move to METER REVIEW and add the mark 'disputed'.
20. If the extra run hours reported in this event is 80 or less and the file has been moved into PARKED at least 1 time before this event, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
21. If the file does not have the mark 'disputed' and the agreed value of the hire job is 1,500 EUR or less and the extra run hours reported in this event is 40 or less, move to READY TO BILL.
22. If the service plan is 'full' and the file does not have the mark 'shared cost', move to METER REVIEW and add the mark 'disputed'.
23. In every other case, move to FUEL CHECK and add the mark 'shared cost'.

### State READY TO BILL
1. If dirty or wrong fuel was found in the tank and the file has been moved into PARKED at least 3 times before this event, move to COST SPLIT and remove the mark 'meter doubt'. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the file has the mark 'shared cost'. And that last point is ignored if the distance to the site in km is more than 250.
2. If the customer agrees to pay for the damage and someone on site swapped a part of the machine, stay in READY TO BILL and remove the mark 'key customer'.
3. If the file does not have the mark 'shared cost' and the agreed value of the hire job is more than 16,000 EUR and the extra run hours reported in this event is more than 80, move to METER REVIEW and remove the mark 'meter doubt'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank. That exception itself does not count if the customer group is 'festival'. And that last point is ignored if the file has the mark 'disputed'.
4. If the distance to the site in km is 80 or less and the file has the mark 'shared cost', stay in READY TO BILL and remove the mark 'key customer'.
5. If the number of generators on the job is 2 or less and the customer agrees to pay for the damage, move to WRITE-OFF REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 6,000 EUR. And that last point is ignored if the file does not have the mark 'deposit kept'.
6. If the file has been moved into PARKED at least 2 times before this event, stay in READY TO BILL and remove the mark 'key customer'.
7. If the agreed value of the hire job is more than 16,000 EUR, stay in READY TO BILL and remove the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'meter doubt'. That exception itself does not count if the fuel type is 'HVO'. And that last point is ignored if the file has the mark 'disputed'.
8. If someone on site swapped a part of the machine, move to MANAGER REVIEW and add the mark 'shared cost'.
9. If the file has the mark 'key customer', move to COST SPLIT and remove the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is more than 7. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if dirty or wrong fuel was found in the tank.
10. If the file has the mark 'deposit kept' and this event is a 'meter reading' and dirty or wrong fuel was found in the tank, move to COST SPLIT and remove the mark 'meter doubt'.
11. If the file does not have the mark 'meter doubt' and the file has the mark 'shared cost', move to MANAGER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'deposit kept'. That exception itself does not count if the agreed value of the hire job is 9,000 EUR or less. And that last point is ignored if the file does not have the mark 'disputed'.
12. If the file does not have the mark 'key customer' and the file has the mark 'shared cost', move to MANAGER REVIEW and add the mark 'shared cost'.
13. If the fuel type is 'gas' and the file has the mark 'deposit kept', move to MANAGER REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank. That exception itself does not count if the cost named in this event is 250 EUR or less.
14. If the file has been moved into PARKED at least 1 time before this event and the file does not have the mark 'key customer', stay in READY TO BILL and remove the mark 'key customer'.
15. If the number of generators on the job is 4 or less, move to METER REVIEW and remove the mark 'meter doubt'. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if the file does not have the mark 'shared cost'. And that last point is ignored if the distance to the site in km is more than 150.
16. If this event is a 'return slip' and the file does not have the mark 'meter doubt' and dirty or wrong fuel was found in the tank, move to COST SPLIT and remove the mark 'meter doubt'.
17. If this event is a 'meter reading' and the file does not have the mark 'deposit kept', move to WRITE-OFF REVIEW and add the mark 'meter doubt'. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR.
18. If the agreed value of the hire job is 9,000 EUR or less, move to COST SPLIT and remove the mark 'meter doubt'.
19. If the running total of all event amounts so far, this one included, is more than 4,000 EUR and the cost named in this event is 3,500 EUR or less and the customer group is 'festival', move to WRITE-OFF REVIEW and add the mark 'meter doubt'.
20. If the customer agrees to pay for the damage, move to COST SPLIT and remove the mark 'meter doubt'. Exception: this rule does not apply if the distance to the site in km is more than 80. That exception itself does not count if the file does not have the mark 'key customer'. And that last point is ignored if the file does not have the mark 'disputed'.
21. If the service plan is 'standard', stay in READY TO BILL and remove the mark 'key customer'.
22. If the file does not have the mark 'meter doubt' and the running total of all event amounts so far, this one included, is more than 4,000 EUR, stay in READY TO BILL and remove the mark 'key customer'. Exception: this rule does not apply if the agreed value of the hire job is more than 5,000 EUR. That exception itself does not count if the file has the mark 'disputed'. And that last point is ignored if the cost named in this event is more than 3,500 EUR.
23. If the number of generators on the job is 11 or less, move to WRITE-OFF REVIEW and add the mark 'meter doubt'.
24. If the file has the mark 'shared cost', move to MANAGER REVIEW and add the mark 'shared cost'.
25. If the fuel type is 'HVO' and this event is a 'workshop note', stay in READY TO BILL and remove the mark 'key customer'.
26. If dirty or wrong fuel was found in the tank, move to MANAGER REVIEW and add the mark 'shared cost'.
27. In every other case, move to COST SPLIT and remove the mark 'meter doubt'.

### State WRITE-OFF REVIEW
1. If the file has been moved into PARKED at least 1 time before this event and the file has the mark 'disputed', move to MANAGER REVIEW. Exception: this rule does not apply if this event is a 'workshop note'. That exception itself does not count if the cost named in this event is 3,500 EUR or less. And that last point is ignored if the number of generators on the job is more than 2.
2. If the customer agrees to pay for the damage and the running total of all event amounts so far, this one included, is more than 6,000 EUR and the agreed value of the hire job is more than 16,000 EUR, move to MANAGER REVIEW.
3. If the file has been moved into PARKED at least 3 times before this event and this event is a 'phone call', move to COST SPLIT and remove the mark 'deposit kept'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if someone on site swapped a part of the machine.
4. If the file has the mark 'key customer' and the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'deposit kept'.
5. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the file has the mark 'shared cost', move to METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the number of generators on the job is 7 or less. And that last point is ignored if the file has the mark 'key customer'.
6. If dirty or wrong fuel was found in the tank and this event is a 'phone call', move to MANAGER REVIEW.
7. If this event is a 'workshop note' and the distance to the site in km is more than 80, stay in WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the agreed value of the hire job is more than 5,000 EUR. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the cost named in this event is more than 900 EUR.
8. If this event is a 'phone call', stay in WRITE-OFF REVIEW and add the mark 'disputed'.
9. If the file has the mark 'shared cost', move to MANAGER REVIEW. Exception: this rule does not apply if the agreed value of the hire job is more than 1,500 EUR. That exception itself does not count if a power cut during the hire caused the customer a loss. And that last point is ignored if this event is a 'workshop note'.
10. If a power cut during the hire caused the customer a loss and the extra run hours reported in this event is 10 or less and someone on site swapped a part of the machine, move to METER REVIEW and add the mark 'deposit kept'.
11. If the file has the mark 'deposit kept' and dirty or wrong fuel was found in the tank, move to DAMAGE CHECK. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 4,000 EUR. That exception itself does not count if the service plan is 'none'. And that last point is ignored if the file has the mark 'disputed'.
12. If the cost named in this event is 900 EUR or less and dirty or wrong fuel was found in the tank and the file has the mark 'disputed', move to MANAGER REVIEW.
13. If this event is a 'return slip' and the file does not have the mark 'key customer', move to COST SPLIT and remove the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'deposit kept'. That exception itself does not count if someone on site swapped a part of the machine. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 4,000 EUR.
14. If the number of generators on the job is more than 7, move to DAMAGE CHECK.
15. If the agreed value of the hire job is more than 1,500 EUR and the file has been moved into PARKED at least 2 times before this event, stay in WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is 11 or less. That exception itself does not count if the fuel type is 'diesel'. And that last point is ignored if someone on site swapped a part of the machine.
16. If the file has the mark 'meter doubt' and the file has the mark 'shared cost', move to MANAGER REVIEW.
17. If the file does not have the mark 'shared cost' and the extra run hours reported in this event is more than 40 and this event is a 'return slip', move to DAMAGE CHECK. Exception: this rule does not apply if the distance to the site in km is 250 or less. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 4,000 EUR. And that last point is ignored if the cost named in this event is 3,500 EUR or less.
18. If this event is a 'return slip' and the file has been moved into PARKED at least 1 time before this event, move to DAMAGE CHECK.
19. If dirty or wrong fuel was found in the tank and the number of generators on the job is 4 or less and the file does not have the mark 'meter doubt', move to COST SPLIT and remove the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'disputed'. That exception itself does not count if the distance to the site in km is more than 30. And that last point is ignored if the file has the mark 'deposit kept'.
20. If the distance to the site in km is more than 250 and the file has the mark 'shared cost', stay in WRITE-OFF REVIEW and add the mark 'disputed'.
21. If the number of generators on the job is more than 2 and the running total of all event amounts so far, this one included, is more than 4,000 EUR, move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'meter doubt'. That exception itself does not count if the file does not have the mark 'shared cost'. And that last point is ignored if the agreed value of the hire job is 16,000 EUR or less.
22. If the file has been moved into PARKED at least 2 times before this event and the file has the mark 'deposit kept', move to DAMAGE CHECK.
23. If the extra run hours reported in this event is more than 40 and the fuel type is 'diesel', move to MANAGER REVIEW. Exception: this rule does not apply if the running total of all event amounts so far, this one included, is more than 8,000 EUR. That exception itself does not count if the customer group is 'hospital'.
24. If the file has the mark 'meter doubt', move to DAMAGE CHECK.
25. If the file has the mark 'shared cost', stay in WRITE-OFF REVIEW and add the mark 'disputed'.
26. If the file does not have the mark 'shared cost', move to DAMAGE CHECK.
27. In every other case, stay in WRITE-OFF REVIEW and add the mark 'disputed'.

### State PARKED
1. If the file does not have the mark 'disputed', stay in PARKED. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if the customer group is 'festival'. And that last point is ignored if the agreed value of the hire job is more than 1,500 EUR.
2. If the file has the mark 'shared cost' and the file has the mark 'disputed', stay in PARKED.
3. If the file does not have the mark 'key customer' and dirty or wrong fuel was found in the tank, move to MANAGER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'shared cost'. That exception itself does not count if the file has been moved into PARKED at least 1 time before this event. And that last point is ignored if the customer agrees to pay for the damage.
4. If the file has the mark 'shared cost' and a power cut during the hire caused the customer a loss, move to MANAGER REVIEW and add the mark 'deposit kept'.
5. If a power cut during the hire caused the customer a loss and the file has the mark 'deposit kept', move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the cost named in this event is 2,000 EUR or less. That exception itself does not count if the file has been moved into PARKED at least 2 times before this event. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 6,000 EUR.
6. If the file has the mark 'disputed' and the customer agrees to pay for the damage and a power cut during the hire caused the customer a loss, move to RETURNED.
7. If the file has the mark 'key customer' and the distance to the site in km is 150 or less, move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss. That exception itself does not count if this event is a 'workshop note'. And that last point is ignored if the cost named in this event is 2,000 EUR or less.
8. If the file has been moved into PARKED at least 3 times before this event and this event is a 'return slip', move to WRITE-OFF REVIEW and add the mark 'meter doubt'.
9. If the agreed value of the hire job is 5,000 EUR or less and someone on site swapped a part of the machine, move to RETURNED. Exception: this rule does not apply if the fuel type is 'HVO'. That exception itself does not count if the distance to the site in km is more than 30. And that last point is ignored if the extra run hours reported in this event is more than 120.
10. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and dirty or wrong fuel was found in the tank, move to MANAGER REVIEW and add the mark 'deposit kept'.
11. If the file does not have the mark 'shared cost', stay in PARKED. Exception: this rule does not apply if the distance to the site in km is more than 30. That exception itself does not count if this event is a 'workshop note'. And that last point is ignored if the running total of all event amounts so far, this one included, is more than 8,000 EUR.
12. If a power cut during the hire caused the customer a loss, move to WRITE-OFF REVIEW and add the mark 'meter doubt'.
13. If this event is a 'meter reading', move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the file has been moved into PARKED at least 3 times before this event. That exception itself does not count if the file has the mark 'key customer'. And that last point is ignored if the number of generators on the job is 7 or less.
14. If the fuel type is 'diesel' and the file has been moved into PARKED at least 1 time before this event, move to RETURNED.
15. If the distance to the site in km is more than 250, move to RETURNED. Exception: this rule does not apply if the extra run hours reported in this event is more than 80. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the fuel type is 'gas'.
16. If the running total of all event amounts so far, this one included, is more than 8,000 EUR and the extra run hours reported in this event is 10 or less, stay in PARKED.
17. If the agreed value of the hire job is 9,000 EUR or less and the running total of all event amounts so far, this one included, is more than 8,000 EUR and the cost named in this event is 250 EUR or less, stay in PARKED.
18. If the number of generators on the job is 4 or less and the fuel type is 'HVO', move to WRITE-OFF REVIEW and add the mark 'meter doubt'.
19. If the file has the mark 'disputed', move to RETURNED. Exception: this rule does not apply if the customer agrees to pay for the damage. That exception itself does not count if the running total of all event amounts so far, this one included, is more than 8,000 EUR. And that last point is ignored if the file has the mark 'key customer'.
20. If the file has the mark 'disputed', move to RETURNED.
21. In every other case, stay in PARKED.

# FILES

## File 1
- agreed value of the hire job: 22,039 EUR
- number of generators on the job: 12
- distance to the site in km: 107
- customer group: hospital
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 5,194 EUR
- extra run hours reported in this event: 120
- note: "Called back, no answer first time. showed him the pics of the canopy, he signed the charge sheet no arguments. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 2
- kind of event: meter reading
- cost named in this event: 4,154 EUR
- extra run hours reported in this event: 110
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Job card attached."

EVENT 3
- kind of event: phone call
- cost named in this event: 3,540 EUR
- extra run hours reported in this event: 16
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Paint scratched on one corner, normal wear."

EVENT 4
- kind of event: return slip
- cost named in this event: 3,524 EUR
- extra run hours reported in this event: 43
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Keys are on the board."

EVENT 5
- kind of event: workshop note
- cost named in this event: 4,245 EUR
- extra run hours reported in this event: 29
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Paint scratched on one corner, normal wear."

EVENT 6
- kind of event: meter reading
- cost named in this event: 2,246 EUR
- extra run hours reported in this event: 9
- note: "the sludge was in the drip tray under the set, tank itself dipped clean. Checked against the hire sheet. spoke 2 accts at their end, repair inv is approved n going in next pay run. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 7
- kind of event: workshop note
- cost named in this event: 4,248 EUR
- extra run hours reported in this event: 107
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. "our fault, just bill us" - thats word for word off the phone about the smashed door. Keys are on the board. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 8
- kind of event: return slip
- cost named in this event: 2,583 EUR
- extra run hours reported in this event: 87
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Lost a day's trade in the power cut, she said, but that was before they hired our set. Photos are on the shared drive."

EVENT 9
- kind of event: meter reading
- cost named in this event: 4,016 EUR
- extra run hours reported in this event: 93
- note: "that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Yard was busy, sorry for the short note."

EVENT 10
- kind of event: meter reading
- cost named in this event: 5,675 EUR
- extra run hours reported in this event: 55
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. moaned a bit about the scrapes then said go on then, put it through on our account. Keys are on the board. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 11
- kind of event: meter reading
- cost named in this event: 1,280 EUR
- extra run hours reported in this event: 80
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Checked against the hire sheet. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. They swapped the whole generator for a bigger one from us, no parts changed on either."

EVENT 12
- kind of event: workshop note
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 2
- note: "Booked a tank flush for bad diesel, then the sample came back good so flush cancelled. Called back, no answer first time. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 13
- kind of event: return slip
- cost named in this event: 4,246 EUR
- extra run hours reported in this event: 187
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. showed him the pics of the canopy, he signed the charge sheet no arguments. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Photos are on the shared drive."

EVENT 14
- kind of event: return slip
- cost named in this event: 174 EUR
- extra run hours reported in this event: 145
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Paint scratched on one corner, normal wear."

EVENT 15
- kind of event: return slip
- cost named in this event: 2,738 EUR
- extra run hours reported in this event: 18
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. the sludge was in the drip tray under the set, tank itself dipped clean. Keys are on the board."

EVENT 16
- kind of event: return slip
- cost named in this event: 1,836 EUR
- extra run hours reported in this event: 55
- note: "We hoped the customer would agree to pay for the damage; the answer today was a flat no. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Called back, no answer first time. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 17
- kind of event: phone call
- cost named in this event: 460 EUR
- extra run hours reported in this event: 155
- note: "Keys are on the board. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 18
- kind of event: meter reading
- cost named in this event: 3,538 EUR
- extra run hours reported in this event: 60
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Paint scratched on one corner, normal wear."

EVENT 19
- kind of event: phone call
- cost named in this event: 3,604 EUR
- extra run hours reported in this event: 80
- note: "power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Photos are on the shared drive. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 20
- kind of event: phone call
- cost named in this event: 833 EUR
- extra run hours reported in this event: 119
- note: "Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. "our fault, just bill us" - thats word for word off the phone about the smashed door. Checked against the hire sheet."

EVENT 21
- kind of event: return slip
- cost named in this event: 900 EUR
- extra run hours reported in this event: 176
- note: "looks like a different belt but its the one we fitted at last service, checked the log. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Keys are on the board."

EVENT 22
- kind of event: phone call
- cost named in this event: 2,799 EUR
- extra run hours reported in this event: 84
- note: "Paint scratched on one corner, normal wear. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 23
- kind of event: workshop note
- cost named in this event: 4,667 EUR
- extra run hours reported in this event: 114
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. the sludge was in the drip tray under the set, tank itself dipped clean. Keys are on the board. Customer asked if his electrician could change the breaker, in the end he didn't bother. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 24
- kind of event: return slip
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 92
- note: "Job card attached. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. breaker is a brand we never stock, their spark grinned n said u can keep that one. "our fault, just bill us" - thats word for word off the phone about the smashed door."

EVENT 25
- kind of event: phone call
- cost named in this event: 3,021 EUR
- extra run hours reported in this event: 124
- note: "They swapped the whole generator for a bigger one from us, no parts changed on either. Yard was busy, sorry for the short note. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 26
- kind of event: meter reading
- cost named in this event: 3,750 EUR
- extra run hours reported in this event: 103
- note: "the sludge was in the drip tray under the set, tank itself dipped clean. Customer asked if his electrician could change the breaker, in the end he didn't bother. Job card attached."

EVENT 27
- kind of event: phone call
- cost named in this event: 1,965 EUR
- extra run hours reported in this event: 43
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Job card attached. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin."

EVENT 28
- kind of event: phone call
- cost named in this event: 1,786 EUR
- extra run hours reported in this event: 92
- note: "Called back, no answer first time. looks like a different belt but its the one we fitted at last service, checked the log. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out."

EVENT 29
- kind of event: meter reading
- cost named in this event: 524 EUR
- extra run hours reported in this event: 113
- note: "planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Called back, no answer first time. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Booked a tank flush for bad diesel, then the sample came back good so flush cancelled."

EVENT 30
- kind of event: phone call
- cost named in this event: 1,536 EUR
- extra run hours reported in this event: 59
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. moaned a bit about the scrapes then said go on then, put it through on our account. Called back, no answer first time."

## File 2
- agreed value of the hire job: 8,172 EUR
- number of generators on the job: 2
- distance to the site in km: 186
- customer group: builder
- service plan: full
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 3,902 EUR
- extra run hours reported in this event: 29
- note: "Paint scratched on one corner, normal wear. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. "our fault, just bill us" - thats word for word off the phone about the smashed door."

EVENT 2
- kind of event: phone call
- cost named in this event: 9 EUR
- extra run hours reported in this event: 120
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. Job card attached. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 3
- kind of event: return slip
- cost named in this event: 250 EUR
- extra run hours reported in this event: 81
- note: "Paint scratched on one corner, normal wear. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok."

EVENT 4
- kind of event: meter reading
- cost named in this event: 3,175 EUR
- extra run hours reported in this event: 12
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Job card attached. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 5
- kind of event: phone call
- cost named in this event: 3,755 EUR
- extra run hours reported in this event: 60
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Lost a day's trade in the power cut, she said, but that was before they hired our set. Photos are on the shared drive."

EVENT 6
- kind of event: return slip
- cost named in this event: 4,775 EUR
- extra run hours reported in this event: 119
- note: "Keys are on the board. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 7
- kind of event: phone call
- cost named in this event: 4,456 EUR
- extra run hours reported in this event: 53
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. "our fault, just bill us" - thats word for word off the phone about the smashed door. Called back, no answer first time."

EVENT 8
- kind of event: meter reading
- cost named in this event: 1,613 EUR
- extra run hours reported in this event: 73
- note: "Checked against the hire sheet. part swapped by site = other job number, scrap that note, this set is all original. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

EVENT 9
- kind of event: workshop note
- cost named in this event: 2,961 EUR
- extra run hours reported in this event: 191
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Called back, no answer first time."

EVENT 10
- kind of event: phone call
- cost named in this event: 5,137 EUR
- extra run hours reported in this event: 111
- note: "Keys are on the board. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin."

EVENT 11
- kind of event: return slip
- cost named in this event: 5,812 EUR
- extra run hours reported in this event: 155
- note: "Booked a tank flush for bad diesel, then the sample came back good so flush cancelled. moaned a bit about the scrapes then said go on then, put it through on our account. Contact person is on leave until Monday."

EVENT 12
- kind of event: workshop note
- cost named in this event: 2,356 EUR
- extra run hours reported in this event: 93
- note: "Checked against the hire sheet. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 13
- kind of event: phone call
- cost named in this event: 609 EUR
- extra run hours reported in this event: 119
- note: "Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Job card attached. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 14
- kind of event: phone call
- cost named in this event: 3,616 EUR
- extra run hours reported in this event: 79
- note: "Yard was busy, sorry for the short note. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 15
- kind of event: meter reading
- cost named in this event: 1,931 EUR
- extra run hours reported in this event: 117
- note: "They swapped the whole generator for a bigger one from us, no parts changed on either. Called back, no answer first time. spoke 2 accts at their end, repair inv is approved n going in next pay run. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct."

EVENT 16
- kind of event: meter reading
- cost named in this event: 5,828 EUR
- extra run hours reported in this event: 13
- note: "Contact person is on leave until Monday. They swapped the whole generator for a bigger one from us, no parts changed on either. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 17
- kind of event: meter reading
- cost named in this event: 899 EUR
- extra run hours reported in this event: 10
- note: "They swapped the whole generator for a bigger one from us, no parts changed on either. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. Checked against the hire sheet. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 18
- kind of event: meter reading
- cost named in this event: 899 EUR
- extra run hours reported in this event: 110
- note: "Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Checked against the hire sheet."

EVENT 19
- kind of event: phone call
- cost named in this event: 5,241 EUR
- extra run hours reported in this event: 36
- note: "the sludge was in the drip tray under the set, tank itself dipped clean. Checked against the hire sheet. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 20
- kind of event: return slip
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 102
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Photos are on the shared drive."

EVENT 21
- kind of event: phone call
- cost named in this event: 807 EUR
- extra run hours reported in this event: 138
- note: "Paint scratched on one corner, normal wear. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 22
- kind of event: workshop note
- cost named in this event: 394 EUR
- extra run hours reported in this event: 73
- note: "Keys are on the board. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 23
- kind of event: phone call
- cost named in this event: 250 EUR
- extra run hours reported in this event: 12
- note: "Keys are on the board. moaned a bit about the scrapes then said go on then, put it through on our account. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

EVENT 24
- kind of event: workshop note
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 42
- note: "Job card attached. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. showed him the pics of the canopy, he signed the charge sheet no arguments. the sludge was in the drip tray under the set, tank itself dipped clean."

EVENT 25
- kind of event: return slip
- cost named in this event: 2,260 EUR
- extra run hours reported in this event: 112
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. Keys are on the board."

EVENT 26
- kind of event: workshop note
- cost named in this event: 29 EUR
- extra run hours reported in this event: 154
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Contact person is on leave until Monday. the sludge was in the drip tray under the set, tank itself dipped clean. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin."

EVENT 27
- kind of event: workshop note
- cost named in this event: 4,032 EUR
- extra run hours reported in this event: 27
- note: "Keys are on the board. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. showed him the pics of the canopy, he signed the charge sheet no arguments. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct."

EVENT 28
- kind of event: return slip
- cost named in this event: 1,230 EUR
- extra run hours reported in this event: 187
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Checked against the hire sheet. moaned a bit about the scrapes then said go on then, put it through on our account. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely."

EVENT 29
- kind of event: phone call
- cost named in this event: 3,091 EUR
- extra run hours reported in this event: 120
- note: "They swapped the whole generator for a bigger one from us, no parts changed on either. Job card attached. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 30
- kind of event: phone call
- cost named in this event: 5,423 EUR
- extra run hours reported in this event: 146
- note: "Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Called back, no answer first time. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. part swapped by site = other job number, scrap that note, this set is all original."

## File 3
- agreed value of the hire job: 3,624 EUR
- number of generators on the job: 8
- distance to the site in km: 64
- customer group: hospital
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: return slip
- cost named in this event: 4,877 EUR
- extra run hours reported in this event: 150
- note: "Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Checked against the hire sheet."

EVENT 2
- kind of event: meter reading
- cost named in this event: 3,186 EUR
- extra run hours reported in this event: 17
- note: "Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Yard was busy, sorry for the short note."

EVENT 3
- kind of event: phone call
- cost named in this event: 907 EUR
- extra run hours reported in this event: 8
- note: "the sludge was in the drip tray under the set, tank itself dipped clean. Job card attached. Customer asked if his electrician could change the breaker, in the end he didn't bother. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 4
- kind of event: return slip
- cost named in this event: 2,067 EUR
- extra run hours reported in this event: 101
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Contact person is on leave until Monday. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 5
- kind of event: meter reading
- cost named in this event: 901 EUR
- extra run hours reported in this event: 178
- note: "spoke 2 accts at their end, repair inv is approved n going in next pay run. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Customer asked if his electrician could change the breaker, in the end he didn't bother. Job card attached."

EVENT 6
- kind of event: meter reading
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 0
- note: "Keys are on the board. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok."

EVENT 7
- kind of event: meter reading
- cost named in this event: 5,285 EUR
- extra run hours reported in this event: 25
- note: "Photos are on the shared drive."

EVENT 8
- kind of event: meter reading
- cost named in this event: 5,304 EUR
- extra run hours reported in this event: 120
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Keys are on the board. showed him the pics of the canopy, he signed the charge sheet no arguments. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out."

EVENT 9
- kind of event: workshop note
- cost named in this event: 927 EUR
- extra run hours reported in this event: 147
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Photos are on the shared drive. We hoped the customer would agree to pay for the damage; the answer today was a flat no. the sludge was in the drip tray under the set, tank itself dipped clean."

EVENT 10
- kind of event: phone call
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 113
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Called back, no answer first time."

EVENT 11
- kind of event: workshop note
- cost named in this event: 2,936 EUR
- extra run hours reported in this event: 180
- note: "planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Keys are on the board. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 12
- kind of event: phone call
- cost named in this event: 3,501 EUR
- extra run hours reported in this event: 176
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. moaned a bit about the scrapes then said go on then, put it through on our account. Photos are on the shared drive. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

EVENT 13
- kind of event: phone call
- cost named in this event: 790 EUR
- extra run hours reported in this event: 72
- note: "We hoped the customer would agree to pay for the damage; the answer today was a flat no. Checked against the hire sheet. Booked a tank flush for bad diesel, then the sample came back good so flush cancelled."

EVENT 14
- kind of event: meter reading
- cost named in this event: 5,412 EUR
- extra run hours reported in this event: 113
- note: "Called back, no answer first time. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. We hoped the customer would agree to pay for the damage; the answer today was a flat no. part swapped by site = other job number, scrap that note, this set is all original. power dropped for a blink, thought the servers had gone, all came back up, nothing lost."

EVENT 15
- kind of event: workshop note
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 134
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. spoke 2 accts at their end, repair inv is approved n going in next pay run. Job card attached. the sludge was in the drip tray under the set, tank itself dipped clean."

EVENT 16
- kind of event: meter reading
- cost named in this event: 1,648 EUR
- extra run hours reported in this event: 57
- note: "part swapped by site = other job number, scrap that note, this set is all original. Paint scratched on one corner, normal wear. spoke 2 accts at their end, repair inv is approved n going in next pay run. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. the sludge was in the drip tray under the set, tank itself dipped clean."

EVENT 17
- kind of event: meter reading
- cost named in this event: 5,229 EUR
- extra run hours reported in this event: 125
- note: "Checked against the hire sheet. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 18
- kind of event: phone call
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 65
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Keys are on the board. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing."

EVENT 19
- kind of event: return slip
- cost named in this event: 3,028 EUR
- extra run hours reported in this event: 131
- note: "Photos are on the shared drive. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 20
- kind of event: phone call
- cost named in this event: 3,873 EUR
- extra run hours reported in this event: 63
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. "our fault, just bill us" - thats word for word off the phone about the smashed door. Keys are on the board. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 21
- kind of event: return slip
- cost named in this event: 899 EUR
- extra run hours reported in this event: 100
- note: "Yard was busy, sorry for the short note. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely."

EVENT 22
- kind of event: phone call
- cost named in this event: 1,988 EUR
- extra run hours reported in this event: 122
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Called back, no answer first time."

EVENT 23
- kind of event: meter reading
- cost named in this event: 239 EUR
- extra run hours reported in this event: 10
- note: "Photos are on the shared drive. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 24
- kind of event: workshop note
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 142
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Contact person is on leave until Monday. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

EVENT 25
- kind of event: return slip
- cost named in this event: 131 EUR
- extra run hours reported in this event: 30
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. spoke 2 accts at their end, repair inv is approved n going in next pay run. Photos are on the shared drive. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely."

EVENT 26
- kind of event: phone call
- cost named in this event: 4,161 EUR
- extra run hours reported in this event: 78
- note: "planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Yard was busy, sorry for the short note. part swapped by site = other job number, scrap that note, this set is all original. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct."

EVENT 27
- kind of event: meter reading
- cost named in this event: 1,677 EUR
- extra run hours reported in this event: 41
- note: "Yard was busy, sorry for the short note. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen."

EVENT 28
- kind of event: return slip
- cost named in this event: 1,098 EUR
- extra run hours reported in this event: 51
- note: "planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Job card attached. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 29
- kind of event: workshop note
- cost named in this event: 4,868 EUR
- extra run hours reported in this event: 120
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Yard was busy, sorry for the short note."

EVENT 30
- kind of event: return slip
- cost named in this event: 487 EUR
- extra run hours reported in this event: 195
- note: "Checked against the hire sheet."

## File 4
- agreed value of the hire job: 1,500 EUR
- number of generators on the job: 3
- distance to the site in km: 51
- customer group: film crew
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: return slip
- cost named in this event: 403 EUR
- extra run hours reported in this event: 143
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Yard was busy, sorry for the short note."

EVENT 2
- kind of event: workshop note
- cost named in this event: 3,016 EUR
- extra run hours reported in this event: 197
- note: "Lost a day's trade in the power cut, she said, but that was before they hired our set. Checked against the hire sheet. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 3
- kind of event: meter reading
- cost named in this event: 250 EUR
- extra run hours reported in this event: 192
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Yard was busy, sorry for the short note."

EVENT 4
- kind of event: meter reading
- cost named in this event: 4,493 EUR
- extra run hours reported in this event: 28
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Paint scratched on one corner, normal wear. the sludge was in the drip tray under the set, tank itself dipped clean. part swapped by site = other job number, scrap that note, this set is all original. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 5
- kind of event: return slip
- cost named in this event: 2,910 EUR
- extra run hours reported in this event: 117
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Called back, no answer first time."

EVENT 6
- kind of event: phone call
- cost named in this event: 4,903 EUR
- extra run hours reported in this event: 40
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Paint scratched on one corner, normal wear. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely."

EVENT 7
- kind of event: meter reading
- cost named in this event: 2,824 EUR
- extra run hours reported in this event: 150
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Yard was busy, sorry for the short note. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. power dropped for a blink, thought the servers had gone, all came back up, nothing lost."

EVENT 8
- kind of event: workshop note
- cost named in this event: 1,804 EUR
- extra run hours reported in this event: 178
- note: "he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Checked against the hire sheet."

EVENT 9
- kind of event: meter reading
- cost named in this event: 5,478 EUR
- extra run hours reported in this event: 75
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Contact person is on leave until Monday. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 10
- kind of event: phone call
- cost named in this event: 5,475 EUR
- extra run hours reported in this event: 76
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Paint scratched on one corner, normal wear. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway."

EVENT 11
- kind of event: return slip
- cost named in this event: 3,885 EUR
- extra run hours reported in this event: 59
- note: "Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. Paint scratched on one corner, normal wear. showed him the pics of the canopy, he signed the charge sheet no arguments. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 12
- kind of event: return slip
- cost named in this event: 1,971 EUR
- extra run hours reported in this event: 13
- note: "Photos are on the shared drive. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. spoke 2 accts at their end, repair inv is approved n going in next pay run. They swapped the whole generator for a bigger one from us, no parts changed on either."

EVENT 13
- kind of event: workshop note
- cost named in this event: 5,223 EUR
- extra run hours reported in this event: 151
- note: "Photos are on the shared drive."

EVENT 14
- kind of event: phone call
- cost named in this event: 1,620 EUR
- extra run hours reported in this event: 152
- note: "Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Lost a day's trade in the power cut, she said, but that was before they hired our set. Photos are on the shared drive. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 15
- kind of event: workshop note
- cost named in this event: 1,651 EUR
- extra run hours reported in this event: 85
- note: "Job card attached. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 16
- kind of event: workshop note
- cost named in this event: 2,071 EUR
- extra run hours reported in this event: 41
- note: "Called back, no answer first time. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen."

EVENT 17
- kind of event: meter reading
- cost named in this event: 1,775 EUR
- extra run hours reported in this event: 196
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Checked against the hire sheet. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing."

EVENT 18
- kind of event: return slip
- cost named in this event: 1,322 EUR
- extra run hours reported in this event: 168
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Paint scratched on one corner, normal wear. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 19
- kind of event: workshop note
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 150
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Contact person is on leave until Monday. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 20
- kind of event: return slip
- cost named in this event: 269 EUR
- extra run hours reported in this event: 128
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. Keys are on the board. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

EVENT 21
- kind of event: phone call
- cost named in this event: 3,091 EUR
- extra run hours reported in this event: 176
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Yard was busy, sorry for the short note. Booked a tank flush for bad diesel, then the sample came back good so flush cancelled."

EVENT 22
- kind of event: return slip
- cost named in this event: 4,047 EUR
- extra run hours reported in this event: 80
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Checked against the hire sheet. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing."

EVENT 23
- kind of event: workshop note
- cost named in this event: 228 EUR
- extra run hours reported in this event: 73
- note: "Paint scratched on one corner, normal wear. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

EVENT 24
- kind of event: phone call
- cost named in this event: 3,481 EUR
- extra run hours reported in this event: 145
- note: "he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. part swapped by site = other job number, scrap that note, this set is all original. Job card attached."

EVENT 25
- kind of event: return slip
- cost named in this event: 3,842 EUR
- extra run hours reported in this event: 103
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. moaned a bit about the scrapes then said go on then, put it through on our account. Paint scratched on one corner, normal wear."

EVENT 26
- kind of event: meter reading
- cost named in this event: 900 EUR
- extra run hours reported in this event: 120
- note: "Booked a tank flush for bad diesel, then the sample came back good so flush cancelled. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. spoke 2 accts at their end, repair inv is approved n going in next pay run. Keys are on the board."

EVENT 27
- kind of event: phone call
- cost named in this event: 637 EUR
- extra run hours reported in this event: 199
- note: "Keys are on the board. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 28
- kind of event: workshop note
- cost named in this event: 3,499 EUR
- extra run hours reported in this event: 10
- note: "Paint scratched on one corner, normal wear. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct."

EVENT 29
- kind of event: meter reading
- cost named in this event: 2,344 EUR
- extra run hours reported in this event: 68
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Paint scratched on one corner, normal wear."

EVENT 30
- kind of event: return slip
- cost named in this event: 5,287 EUR
- extra run hours reported in this event: 10
- note: "Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. Contact person is on leave until Monday. breaker is a brand we never stock, their spark grinned n said u can keep that one."

## File 5
- agreed value of the hire job: 21,063 EUR
- number of generators on the job: 13
- distance to the site in km: 167
- customer group: hospital
- service plan: full
- fuel type: gas

EVENT 1
- kind of event: workshop note
- cost named in this event: 2,402 EUR
- extra run hours reported in this event: 139
- note: "Contact person is on leave until Monday. looks like a different belt but its the one we fitted at last service, checked the log. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok."

EVENT 2
- kind of event: meter reading
- cost named in this event: 2,603 EUR
- extra run hours reported in this event: 119
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Lost a day's trade in the power cut, she said, but that was before they hired our set. Job card attached. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok."

EVENT 3
- kind of event: meter reading
- cost named in this event: 250 EUR
- extra run hours reported in this event: 9
- note: "Job card attached. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. showed him the pics of the canopy, he signed the charge sheet no arguments. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

EVENT 4
- kind of event: return slip
- cost named in this event: 625 EUR
- extra run hours reported in this event: 136
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. They swapped the whole generator for a bigger one from us, no parts changed on either. Paint scratched on one corner, normal wear. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 5
- kind of event: return slip
- cost named in this event: 5,654 EUR
- extra run hours reported in this event: 40
- note: "Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Job card attached. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 6
- kind of event: meter reading
- cost named in this event: 3,582 EUR
- extra run hours reported in this event: 100
- note: "Paint scratched on one corner, normal wear. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. spoke 2 accts at their end, repair inv is approved n going in next pay run. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok."

EVENT 7
- kind of event: phone call
- cost named in this event: 3,536 EUR
- extra run hours reported in this event: 122
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Yard was busy, sorry for the short note."

EVENT 8
- kind of event: meter reading
- cost named in this event: 1,472 EUR
- extra run hours reported in this event: 0
- note: "Job card attached. showed him the pics of the canopy, he signed the charge sheet no arguments. Customer asked if his electrician could change the breaker, in the end he didn't bother. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 9
- kind of event: phone call
- cost named in this event: 4,789 EUR
- extra run hours reported in this event: 155
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Photos are on the shared drive. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway."

EVENT 10
- kind of event: meter reading
- cost named in this event: 1,283 EUR
- extra run hours reported in this event: 107
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Called back, no answer first time. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 11
- kind of event: phone call
- cost named in this event: 1,305 EUR
- extra run hours reported in this event: 79
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Keys are on the board."

EVENT 12
- kind of event: phone call
- cost named in this event: 19 EUR
- extra run hours reported in this event: 66
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Contact person is on leave until Monday."

EVENT 13
- kind of event: workshop note
- cost named in this event: 4,752 EUR
- extra run hours reported in this event: 9
- note: "Keys are on the board. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. They swapped the whole generator for a bigger one from us, no parts changed on either."

EVENT 14
- kind of event: meter reading
- cost named in this event: 3,451 EUR
- extra run hours reported in this event: 162
- note: "looks like a different belt but its the one we fitted at last service, checked the log. moaned a bit about the scrapes then said go on then, put it through on our account. Keys are on the board. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen."

EVENT 15
- kind of event: return slip
- cost named in this event: 4,272 EUR
- extra run hours reported in this event: 28
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Called back, no answer first time. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 16
- kind of event: return slip
- cost named in this event: 584 EUR
- extra run hours reported in this event: 106
- note: "Photos are on the shared drive. spoke 2 accts at their end, repair inv is approved n going in next pay run. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 17
- kind of event: workshop note
- cost named in this event: 3,499 EUR
- extra run hours reported in this event: 53
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Paint scratched on one corner, normal wear. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

EVENT 18
- kind of event: phone call
- cost named in this event: 3,301 EUR
- extra run hours reported in this event: 192
- note: "showed him the pics of the canopy, he signed the charge sheet no arguments. Keys are on the board. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. They swapped the whole generator for a bigger one from us, no parts changed on either. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 19
- kind of event: meter reading
- cost named in this event: 3,683 EUR
- extra run hours reported in this event: 190
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. Yard was busy, sorry for the short note."

EVENT 20
- kind of event: meter reading
- cost named in this event: 4,952 EUR
- extra run hours reported in this event: 129
- note: "Job card attached. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. moaned a bit about the scrapes then said go on then, put it through on our account. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 21
- kind of event: return slip
- cost named in this event: 3,785 EUR
- extra run hours reported in this event: 152
- note: "looks like a different belt but its the one we fitted at last service, checked the log. Lost a day's trade in the power cut, she said, but that was before they hired our set. Keys are on the board. Booked a tank flush for bad diesel, then the sample came back good so flush cancelled. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 22
- kind of event: meter reading
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 147
- note: "Checked against the hire sheet. moaned a bit about the scrapes then said go on then, put it through on our account. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 23
- kind of event: phone call
- cost named in this event: 5,814 EUR
- extra run hours reported in this event: 94
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Contact person is on leave until Monday. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out."

EVENT 24
- kind of event: meter reading
- cost named in this event: 2,776 EUR
- extra run hours reported in this event: 26
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Photos are on the shared drive. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing."

EVENT 25
- kind of event: workshop note
- cost named in this event: 702 EUR
- extra run hours reported in this event: 10
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. the sludge was in the drip tray under the set, tank itself dipped clean. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. showed him the pics of the canopy, he signed the charge sheet no arguments. Keys are on the board."

EVENT 26
- kind of event: meter reading
- cost named in this event: 2,167 EUR
- extra run hours reported in this event: 77
- note: "black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. spoke 2 accts at their end, repair inv is approved n going in next pay run. Photos are on the shared drive. power dropped for a blink, thought the servers had gone, all came back up, nothing lost."

EVENT 27
- kind of event: workshop note
- cost named in this event: 4,998 EUR
- extra run hours reported in this event: 172
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Paint scratched on one corner, normal wear. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok."

EVENT 28
- kind of event: workshop note
- cost named in this event: 250 EUR
- extra run hours reported in this event: 50
- note: "went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Paint scratched on one corner, normal wear. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin."

EVENT 29
- kind of event: workshop note
- cost named in this event: 2,209 EUR
- extra run hours reported in this event: 10
- note: "part swapped by site = other job number, scrap that note, this set is all original. We hoped the customer would agree to pay for the damage; the answer today was a flat no. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Keys are on the board."

EVENT 30
- kind of event: meter reading
- cost named in this event: 4,267 EUR
- extra run hours reported in this event: 79
- note: "Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Paint scratched on one corner, normal wear. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. looks like a different belt but its the one we fitted at last service, checked the log."

## File 6
- agreed value of the hire job: 7,616 EUR
- number of generators on the job: 6
- distance to the site in km: 333
- customer group: festival
- service plan: full
- fuel type: gas

EVENT 1
- kind of event: workshop note
- cost named in this event: 3,894 EUR
- extra run hours reported in this event: 16
- note: "Photos are on the shared drive. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 2
- kind of event: meter reading
- cost named in this event: 271 EUR
- extra run hours reported in this event: 45
- note: "moaned a bit about the scrapes then said go on then, put it through on our account. Keys are on the board. the sludge was in the drip tray under the set, tank itself dipped clean. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 3
- kind of event: return slip
- cost named in this event: 4,368 EUR
- extra run hours reported in this event: 120
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Called back, no answer first time. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 4
- kind of event: phone call
- cost named in this event: 1,928 EUR
- extra run hours reported in this event: 165
- note: "he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. Contact person is on leave until Monday."

EVENT 5
- kind of event: return slip
- cost named in this event: 5,384 EUR
- extra run hours reported in this event: 25
- note: "black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Paint scratched on one corner, normal wear."

EVENT 6
- kind of event: meter reading
- cost named in this event: 901 EUR
- extra run hours reported in this event: 65
- note: "Lost a day's trade in the power cut, she said, but that was before they hired our set. showed him the pics of the canopy, he signed the charge sheet no arguments. Paint scratched on one corner, normal wear."

EVENT 7
- kind of event: return slip
- cost named in this event: 118 EUR
- extra run hours reported in this event: 115
- note: "looks like a different belt but its the one we fitted at last service, checked the log. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. showed him the pics of the canopy, he signed the charge sheet no arguments. Photos are on the shared drive."

EVENT 8
- kind of event: meter reading
- cost named in this event: 5,067 EUR
- extra run hours reported in this event: 121
- note: "Yard was busy, sorry for the short note. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Booked a tank flush for bad diesel, then the sample came back good so flush cancelled. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 9
- kind of event: phone call
- cost named in this event: 5,931 EUR
- extra run hours reported in this event: 101
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Contact person is on leave until Monday."

EVENT 10
- kind of event: meter reading
- cost named in this event: 1,223 EUR
- extra run hours reported in this event: 131
- note: "Keys are on the board. breaker is a brand we never stock, their spark grinned n said u can keep that one. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 11
- kind of event: meter reading
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 81
- note: "Contact person is on leave until Monday. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 12
- kind of event: return slip
- cost named in this event: 4,271 EUR
- extra run hours reported in this event: 76
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Keys are on the board. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 13
- kind of event: meter reading
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 10
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. part swapped by site = other job number, scrap that note, this set is all original. the sludge was in the drip tray under the set, tank itself dipped clean. Photos are on the shared drive."

EVENT 14
- kind of event: phone call
- cost named in this event: 3,499 EUR
- extra run hours reported in this event: 139
- note: "Paint scratched on one corner, normal wear. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. They swapped the whole generator for a bigger one from us, no parts changed on either."

EVENT 15
- kind of event: phone call
- cost named in this event: 5,608 EUR
- extra run hours reported in this event: 4
- note: "Lost a day's trade in the power cut, she said, but that was before they hired our set. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. Contact person is on leave until Monday."

EVENT 16
- kind of event: workshop note
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 80
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Yard was busy, sorry for the short note. They swapped the whole generator for a bigger one from us, no parts changed on either. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 17
- kind of event: return slip
- cost named in this event: 5,069 EUR
- extra run hours reported in this event: 108
- note: "Paint scratched on one corner, normal wear. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

EVENT 18
- kind of event: return slip
- cost named in this event: 5,604 EUR
- extra run hours reported in this event: 40
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Job card attached."

EVENT 19
- kind of event: return slip
- cost named in this event: 4,112 EUR
- extra run hours reported in this event: 90
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Checked against the hire sheet. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. We hoped the customer would agree to pay for the damage; the answer today was a flat no. the sludge was in the drip tray under the set, tank itself dipped clean."

EVENT 20
- kind of event: phone call
- cost named in this event: 3,270 EUR
- extra run hours reported in this event: 31
- note: "Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. Keys are on the board. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 21
- kind of event: phone call
- cost named in this event: 5,595 EUR
- extra run hours reported in this event: 21
- note: "that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. Checked against the hire sheet. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. power dropped for a blink, thought the servers had gone, all came back up, nothing lost."

EVENT 22
- kind of event: workshop note
- cost named in this event: 136 EUR
- extra run hours reported in this event: 142
- note: "black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. "our fault, just bill us" - thats word for word off the phone about the smashed door. Paint scratched on one corner, normal wear. Customer asked if his electrician could change the breaker, in the end he didn't bother. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 23
- kind of event: phone call
- cost named in this event: 3,535 EUR
- extra run hours reported in this event: 151
- note: "Keys are on the board."

EVENT 24
- kind of event: return slip
- cost named in this event: 1,851 EUR
- extra run hours reported in this event: 125
- note: "Paint scratched on one corner, normal wear. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 25
- kind of event: meter reading
- cost named in this event: 3,501 EUR
- extra run hours reported in this event: 174
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Checked against the hire sheet. moaned a bit about the scrapes then said go on then, put it through on our account. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out."

EVENT 26
- kind of event: workshop note
- cost named in this event: 2,206 EUR
- extra run hours reported in this event: 8
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Contact person is on leave until Monday. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 27
- kind of event: return slip
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 35
- note: "the sludge was in the drip tray under the set, tank itself dipped clean. spoke 2 accts at their end, repair inv is approved n going in next pay run. Photos are on the shared drive."

EVENT 28
- kind of event: return slip
- cost named in this event: 4,815 EUR
- extra run hours reported in this event: 36
- note: "the sludge was in the drip tray under the set, tank itself dipped clean. Keys are on the board. They swapped the whole generator for a bigger one from us, no parts changed on either. "our fault, just bill us" - thats word for word off the phone about the smashed door."

EVENT 29
- kind of event: return slip
- cost named in this event: 3,275 EUR
- extra run hours reported in this event: 93
- note: "Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Photos are on the shared drive."

EVENT 30
- kind of event: meter reading
- cost named in this event: 1,172 EUR
- extra run hours reported in this event: 128
- note: "Yard was busy, sorry for the short note. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. the sludge was in the drip tray under the set, tank itself dipped clean."

## File 7
- agreed value of the hire job: 4,999 EUR
- number of generators on the job: 11
- distance to the site in km: 277
- customer group: builder
- service plan: standard
- fuel type: gas

EVENT 1
- kind of event: return slip
- cost named in this event: 2,374 EUR
- extra run hours reported in this event: 28
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. showed him the pics of the canopy, he signed the charge sheet no arguments. Photos are on the shared drive."

EVENT 2
- kind of event: workshop note
- cost named in this event: 900 EUR
- extra run hours reported in this event: 113
- note: "Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. Yard was busy, sorry for the short note."

EVENT 3
- kind of event: workshop note
- cost named in this event: 3,833 EUR
- extra run hours reported in this event: 154
- note: "part swapped by site = other job number, scrap that note, this set is all original. "our fault, just bill us" - thats word for word off the phone about the smashed door. Paint scratched on one corner, normal wear. Booked a tank flush for bad diesel, then the sample came back good so flush cancelled."

EVENT 4
- kind of event: phone call
- cost named in this event: 1,448 EUR
- extra run hours reported in this event: 165
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Paint scratched on one corner, normal wear. Customer asked if his electrician could change the breaker, in the end he didn't bother. spoke 2 accts at their end, repair inv is approved n going in next pay run."

EVENT 5
- kind of event: workshop note
- cost named in this event: 3,014 EUR
- extra run hours reported in this event: 75
- note: "Checked against the hire sheet. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 6
- kind of event: return slip
- cost named in this event: 2,414 EUR
- extra run hours reported in this event: 68
- note: "it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Job card attached. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 7
- kind of event: return slip
- cost named in this event: 3,963 EUR
- extra run hours reported in this event: 152
- note: "that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Photos are on the shared drive. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 8
- kind of event: meter reading
- cost named in this event: 940 EUR
- extra run hours reported in this event: 125
- note: "Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Keys are on the board. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

EVENT 9
- kind of event: workshop note
- cost named in this event: 4,322 EUR
- extra run hours reported in this event: 165
- note: "We hoped the customer would agree to pay for the damage; the answer today was a flat no. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Checked against the hire sheet."

EVENT 10
- kind of event: return slip
- cost named in this event: 1,649 EUR
- extra run hours reported in this event: 194
- note: "Job card attached. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok."

EVENT 11
- kind of event: phone call
- cost named in this event: 1,689 EUR
- extra run hours reported in this event: 9
- note: "Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. Customer asked if his electrician could change the breaker, in the end he didn't bother. Yard was busy, sorry for the short note. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. yeah right, he'll pay for the dent when pigs fly, his words, then hung up."

EVENT 12
- kind of event: meter reading
- cost named in this event: 5,006 EUR
- extra run hours reported in this event: 32
- note: "power dropped for a blink, thought the servers had gone, all came back up, nothing lost. Checked against the hire sheet. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. showed him the pics of the canopy, he signed the charge sheet no arguments."

EVENT 13
- kind of event: return slip
- cost named in this event: 3,696 EUR
- extra run hours reported in this event: 80
- note: "Customer asked if his electrician could change the breaker, in the end he didn't bother. Yard was busy, sorry for the short note. spoke 2 accts at their end, repair inv is approved n going in next pay run. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok."

EVENT 14
- kind of event: meter reading
- cost named in this event: 1,933 EUR
- extra run hours reported in this event: 110
- note: "Photos are on the shared drive. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

EVENT 15
- kind of event: meter reading
- cost named in this event: 681 EUR
- extra run hours reported in this event: 70
- note: "Yard was busy, sorry for the short note."

EVENT 16
- kind of event: return slip
- cost named in this event: 4,485 EUR
- extra run hours reported in this event: 66
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. Yard was busy, sorry for the short note. the sludge was in the drip tray under the set, tank itself dipped clean. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line."

EVENT 17
- kind of event: meter reading
- cost named in this event: 369 EUR
- extra run hours reported in this event: 191
- note: "Contact person is on leave until Monday. Lost a day's trade in the power cut, she said, but that was before they hired our set. part swapped by site = other job number, scrap that note, this set is all original. spoke 2 accts at their end, repair inv is approved n going in next pay run. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely."

EVENT 18
- kind of event: workshop note
- cost named in this event: 5,296 EUR
- extra run hours reported in this event: 177
- note: "black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. Called back, no answer first time."

EVENT 19
- kind of event: workshop note
- cost named in this event: 4,638 EUR
- extra run hours reported in this event: 29
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. "our fault, just bill us" - thats word for word off the phone about the smashed door. Checked against the hire sheet. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything."

EVENT 20
- kind of event: phone call
- cost named in this event: 251 EUR
- extra run hours reported in this event: 143
- note: "Booked a tank flush for bad diesel, then the sample came back good so flush cancelled. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. spoke 2 accts at their end, repair inv is approved n going in next pay run. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Job card attached."

EVENT 21
- kind of event: return slip
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 88
- note: "he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Called back, no answer first time. looks like a different belt but its the one we fitted at last service, checked the log."

EVENT 22
- kind of event: workshop note
- cost named in this event: 1,475 EUR
- extra run hours reported in this event: 196
- note: "that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. Lost a day's trade in the power cut, she said, but that was before they hired our set. Contact person is on leave until Monday."

EVENT 23
- kind of event: return slip
- cost named in this event: 4,012 EUR
- extra run hours reported in this event: 105
- note: "Job card attached. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Lost a day's trade in the power cut, she said, but that was before they hired our set. spoke 2 accts at their end, repair inv is approved n going in next pay run. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 24
- kind of event: workshop note
- cost named in this event: 2,783 EUR
- extra run hours reported in this event: 116
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Yard was busy, sorry for the short note. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. part swapped by site = other job number, scrap that note, this set is all original. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway."

EVENT 25
- kind of event: workshop note
- cost named in this event: 3,891 EUR
- extra run hours reported in this event: 79
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Paint scratched on one corner, normal wear. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. the sludge was in the drip tray under the set, tank itself dipped clean."

EVENT 26
- kind of event: meter reading
- cost named in this event: 5,278 EUR
- extra run hours reported in this event: 166
- note: "They swapped the whole generator for a bigger one from us, no parts changed on either. Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Keys are on the board. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen."

EVENT 27
- kind of event: workshop note
- cost named in this event: 4,014 EUR
- extra run hours reported in this event: 37
- note: "Contact person is on leave until Monday. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. moaned a bit about the scrapes then said go on then, put it through on our account."

EVENT 28
- kind of event: return slip
- cost named in this event: 762 EUR
- extra run hours reported in this event: 19
- note: "Called back, no answer first time. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

EVENT 29
- kind of event: meter reading
- cost named in this event: 5,225 EUR
- extra run hours reported in this event: 80
- note: "Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Called back, no answer first time. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 30
- kind of event: phone call
- cost named in this event: 2,220 EUR
- extra run hours reported in this event: 134
- note: "Yard was busy, sorry for the short note. moaned a bit about the scrapes then said go on then, put it through on our account. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag."

## File 8
- agreed value of the hire job: 6,835 EUR
- number of generators on the job: 14
- distance to the site in km: 95
- customer group: hospital
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: workshop note
- cost named in this event: 4 EUR
- extra run hours reported in this event: 121
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Job card attached. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Booked a tank flush for bad diesel, then the sample came back good so flush cancelled. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 2
- kind of event: phone call
- cost named in this event: 2,083 EUR
- extra run hours reported in this event: 130
- note: "that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway. Keys are on the board. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. Lost a day's trade in the power cut, she said, but that was before they hired our set."

EVENT 3
- kind of event: phone call
- cost named in this event: 3,232 EUR
- extra run hours reported in this event: 87
- note: "Paint scratched on one corner, normal wear. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Booked a tank flush for bad diesel, then the sample came back good so flush cancelled."

EVENT 4
- kind of event: phone call
- cost named in this event: 934 EUR
- extra run hours reported in this event: 97
- note: ""our fault, just bill us" - thats word for word off the phone about the smashed door. Checked against the hire sheet. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper."

EVENT 5
- kind of event: return slip
- cost named in this event: 1,988 EUR
- extra run hours reported in this event: 73
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Paint scratched on one corner, normal wear. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin."

EVENT 6
- kind of event: meter reading
- cost named in this event: 1,396 EUR
- extra run hours reported in this event: 85
- note: "AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. spoke 2 accts at their end, repair inv is approved n going in next pay run. Photos are on the shared drive."

EVENT 7
- kind of event: phone call
- cost named in this event: 5,483 EUR
- extra run hours reported in this event: 146
- note: "Yard was busy, sorry for the short note. Lost a day's trade in the power cut, she said, but that was before they hired our set. part swapped by site = other job number, scrap that note, this set is all original."

EVENT 8
- kind of event: meter reading
- cost named in this event: 3,938 EUR
- extra run hours reported in this event: 53
- note: "Contact person is on leave until Monday. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin."

EVENT 9
- kind of event: phone call
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 39
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Customer asked if his electrician could change the breaker, in the end he didn't bother. Checked against the hire sheet."

EVENT 10
- kind of event: return slip
- cost named in this event: 1,496 EUR
- extra run hours reported in this event: 123
- note: "Called back, no answer first time. spoke 2 accts at their end, repair inv is approved n going in next pay run. power dropped for a blink, thought the servers had gone, all came back up, nothing lost."

EVENT 11
- kind of event: phone call
- cost named in this event: 1,812 EUR
- extra run hours reported in this event: 172
- note: "Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. Paint scratched on one corner, normal wear. We hoped the customer would agree to pay for the damage; the answer today was a flat no."

EVENT 12
- kind of event: meter reading
- cost named in this event: 250 EUR
- extra run hours reported in this event: 3
- note: "planned shutdown for service, cust knew, they'd closed up anyway so didn't cost them anything. Checked against the hire sheet. site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. the sludge was in the drip tray under the set, tank itself dipped clean."

EVENT 13
- kind of event: phone call
- cost named in this event: 3,507 EUR
- extra run hours reported in this event: 103
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Yard was busy, sorry for the short note. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen."

EVENT 14
- kind of event: workshop note
- cost named in this event: 3,015 EUR
- extra run hours reported in this event: 167
- note: "Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. Paint scratched on one corner, normal wear. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block."

EVENT 15
- kind of event: workshop note
- cost named in this event: 547 EUR
- extra run hours reported in this event: 126
- note: "Keys are on the board. AVR diff make to ours. asked foreman, he goes yeah we put that in, old one's in the cabin. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing."

EVENT 16
- kind of event: return slip
- cost named in this event: 5,929 EUR
- extra run hours reported in this event: 180
- note: "tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. Contact person is on leave until Monday."

EVENT 17
- kind of event: return slip
- cost named in this event: 1,252 EUR
- extra run hours reported in this event: 3
- note: "Job card attached. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin."

EVENT 18
- kind of event: workshop note
- cost named in this event: 4,701 EUR
- extra run hours reported in this event: 41
- note: "Checked against the hire sheet. Lost a day's trade in the power cut, she said, but that was before they hired our set. They swapped the whole generator for a bigger one from us, no parts changed on either."

EVENT 19
- kind of event: workshop note
- cost named in this event: 3,030 EUR
- extra run hours reported in this event: 195
- note: "yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Paint scratched on one corner, normal wear. Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked."

EVENT 20
- kind of event: meter reading
- cost named in this event: 5,034 EUR
- extra run hours reported in this event: 199
- note: "They swapped the whole generator for a bigger one from us, no parts changed on either. Contact person is on leave until Monday. black slime all up the dipstick n floating bits in the diesel, needs a proper clean out. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin."

EVENT 21
- kind of event: return slip
- cost named in this event: 2,508 EUR
- extra run hours reported in this event: 188
- note: "Job card attached. We hoped the customer would agree to pay for the damage; the answer today was a flat no. the sludge was in the drip tray under the set, tank itself dipped clean. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone. breaker is a brand we never stock, their spark grinned n said u can keep that one."

EVENT 22
- kind of event: return slip
- cost named in this event: 2,140 EUR
- extra run hours reported in this event: 189
- note: "Office wrote 'wrong fuel in tank' by mistake, should read 'wrong fuel card on file', tank contents ok. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. part swapped by site = other job number, scrap that note, this set is all original. he signed the sheet alright, but wrote 'charge not accepted' next to the damage line. Called back, no answer first time."

EVENT 23
- kind of event: meter reading
- cost named in this event: 2,554 EUR
- extra run hours reported in this event: 60
- note: "Pulled the drain plug and got a cupful of sand before any juice came through. Lovely. pwr dropped, their print run scrapped halfway, had to do it all again on their own time n paper. Photos are on the shared drive."

EVENT 24
- kind of event: return slip
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 163
- note: "Photos are on the shared drive. yeah right, he'll pay for the dent when pigs fly, his words, then hung up. Claim for spoiled meat after outage withdrawn, customer checked and the meat had stayed frozen. the sludge was in the drip tray under the set, tank itself dipped clean. Customer asked if his electrician could change the breaker, in the end he didn't bother."

EVENT 25
- kind of event: phone call
- cost named in this event: 4,093 EUR
- extra run hours reported in this event: 34
- note: "Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell. Someone there's had the panel off, our controller's gone and theirs is wired in with choc block. Outside of tank filthy, mud everywhere, but the fuel inside is clear and correct. We hoped the customer would agree to pay for the damage; the answer today was a flat no. Called back, no answer first time."

EVENT 26
- kind of event: phone call
- cost named in this event: 125 EUR
- extra run hours reported in this event: 155
- note: "Lost a day's trade in the power cut, she said, but that was before they hired our set. They swapped the whole generator for a bigger one from us, no parts changed on either. Checked against the hire sheet."

EVENT 27
- kind of event: phone call
- cost named in this event: 250 EUR
- extra run hours reported in this event: 40
- note: "breaker is a brand we never stock, their spark grinned n said u can keep that one. Paint scratched on one corner, normal wear. Cust on phone: ice cream van stock all soup after our set conked out, nothing left to sell."

EVENT 28
- kind of event: workshop note
- cost named in this event: 2,738 EUR
- extra run hours reported in this event: 18
- note: "Booked a tank flush for bad diesel, then the sample came back good so flush cancelled. it cut out in the night n the pumps stopped, basement flooded, carpets n stock wrecked. breaker is a brand we never stock, their spark grinned n said u can keep that one. Yard was busy, sorry for the short note."

EVENT 29
- kind of event: return slip
- cost named in this event: 1,829 EUR
- extra run hours reported in this event: 135
- note: "site mech couldnt wait for us so bunged his own water pump on, handed me ours in a carrier bag. tnk smpl NG, cloudy + rust flakes settled at bottom, sent for flushing. Checked against the hire sheet. went dark at the wedding, caterer couldnt cook, bride's dad had to pay for takeaway for everyone."

EVENT 30
- kind of event: meter reading
- cost named in this event: 1,453 EUR
- extra run hours reported in this event: 179
- note: "Checked against the hire sheet. Happy to pay for the delivery, she said, but the damage bill is going straight in the bin. power dropped for a blink, thought the servers had gone, all came back up, nothing lost. that wasnt diesel we pumped out, more like old chip fat, smelt like a takeaway."