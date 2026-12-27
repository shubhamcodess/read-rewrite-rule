# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file has the mark 'shared cost' and this event is a 'return slip' and the customer agrees to pay for the damage, stay in RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is 80 or less.
2. If someone on site swapped a part of the machine and this event is a 'return slip', move to METER REVIEW.
3. If the file does not have the mark 'disputed', move to WRITE-OFF REVIEW and remove the mark 'deposit kept'. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR.
4. If the extra run hours reported in this event is more than 10 and the file has the mark 'disputed' and the file does not have the mark 'key customer', move to WRITE-OFF REVIEW and remove the mark 'deposit kept'.
5. If the distance to the site in km is more than 150 and the agreed value of the hire job is more than 5,000 EUR, stay in RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'key customer'.
6. If the file does not have the mark 'key customer' and the number of generators on the job is 11 or less and someone on site swapped a part of the machine, move to METER REVIEW.
7. If someone on site swapped a part of the machine and the file has the mark 'disputed', move to METER REVIEW. Exception: this rule does not apply if the number of generators on the job is 7 or less.
8. If the service plan is 'none', move to METER REVIEW.
9. If the agreed value of the hire job is 16,000 EUR or less, move to METER REVIEW. Exception: this rule does not apply if the customer agrees to pay for the damage.
10. If the file has the mark 'meter doubt' and the number of generators on the job is more than 7, move to METER REVIEW.
11. If this event is a 'meter reading', stay in RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'meter doubt'.
12. If the number of generators on the job is 11 or less and the hour meter was set back or replaced during the hire and someone on site swapped a part of the machine, move to WRITE-OFF REVIEW and remove the mark 'deposit kept'.
13. If the file does not have the mark 'key customer' and the generator was moved to another site than agreed, stay in RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the customer agrees to pay for the damage.
14. If the hour meter was set back or replaced during the hire, stay in RETURNED and add the mark 'key customer'.
15. If the agreed value of the hire job is more than 1,500 EUR, move to METER REVIEW. Exception: this rule does not apply if the fuel type is 'gas'.
16. In every other case, stay in RETURNED and add the mark 'key customer'.

### State METER REVIEW
1. If the extra run hours reported in this event is 10 or less and someone on site swapped a part of the machine and the distance to the site in km is more than 30, move to RETURNED and add the mark 'meter doubt' and remove the mark 'deposit kept'. Exception: this rule does not apply if the generator was moved to another site than agreed.
2. If the file has the mark 'shared cost', move to READY TO BILL and add the mark 'shared cost' and remove the mark 'meter doubt'.
3. If the distance to the site in km is 250 or less and the file does not have the mark 'disputed', stay in METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80.
4. If the extra run hours reported in this event is 40 or less, move to READY TO BILL and add the mark 'shared cost' and remove the mark 'meter doubt'.
5. If the file does not have the mark 'shared cost' and the file has the mark 'disputed' and the cost named in this event is more than 2,000 EUR, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less.
6. If the file does not have the mark 'shared cost' and someone on site swapped a part of the machine, move to WRITE-OFF REVIEW.
7. If the number of generators on the job is 7 or less and this event is a 'meter reading', move to PARKED. Exception: this rule does not apply if the cost named in this event is more than 2,000 EUR.
8. If the extra run hours reported in this event is more than 80, stay in METER REVIEW and add the mark 'disputed'.
9. If the file has the mark 'meter doubt', move to READY TO BILL and add the mark 'shared cost' and remove the mark 'meter doubt'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
10. If the hour meter was set back or replaced during the hire and the file has the mark 'key customer' and the agreed value of the hire job is more than 9,000 EUR, move to PARKED.
11. If the hour meter was set back or replaced during the hire and the cost named in this event is more than 2,000 EUR, move to RETURNED and add the mark 'meter doubt' and remove the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'disputed'.
12. If the file has the mark 'disputed' and the agreed value of the hire job is more than 16,000 EUR, move to WRITE-OFF REVIEW.
13. If the number of generators on the job is 4 or less and the agreed value of the hire job is 16,000 EUR or less, move to RETURNED and add the mark 'meter doubt' and remove the mark 'deposit kept'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
14. If the distance to the site in km is more than 250, move to RETURNED and add the mark 'meter doubt' and remove the mark 'deposit kept'.
15. If the file does not have the mark 'meter doubt' and the agreed value of the hire job is more than 5,000 EUR and this event is a 'phone call', move to READY TO BILL and add the mark 'shared cost' and remove the mark 'meter doubt'. Exception: this rule does not apply if the fuel type is 'gas'.
16. In every other case, stay in METER REVIEW and add the mark 'disputed'.

### State READY TO BILL
1. If the number of generators on the job is 4 or less, stay in READY TO BILL and add the mark 'key customer'. Exception: this rule does not apply if this event is a 'phone call'.
2. If the file does not have the mark 'shared cost', move to PARKED.
3. If the file has the mark 'disputed', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed.
4. If the agreed value of the hire job is more than 16,000 EUR and the service plan is 'standard', move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
5. If the number of generators on the job is more than 11 and the file does not have the mark 'disputed', stay in READY TO BILL and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'key customer'.
6. If someone on site swapped a part of the machine, move to PARKED.
7. If the file has the mark 'disputed' and the file has the mark 'shared cost' and the number of generators on the job is 7 or less, stay in READY TO BILL and add the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is 80 or less.
8. If the service plan is 'standard' and the customer group is 'builder', move to RETURNED and add the mark 'key customer'.
9. If the hour meter was set back or replaced during the hire, move to PARKED. Exception: this rule does not apply if the number of generators on the job is 2 or less.
10. If the file does not have the mark 'meter doubt' and the hour meter was set back or replaced during the hire, move to METER REVIEW and add the mark 'key customer'.
11. If the generator was moved to another site than agreed and the file does not have the mark 'disputed', move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'key customer'.
12. If the fuel type is 'diesel', move to PARKED.
13. If the agreed value of the hire job is 16,000 EUR or less and the number of generators on the job is more than 4, move to RETURNED and add the mark 'key customer'. Exception: this rule does not apply if the service plan is 'standard'.
14. If the extra run hours reported in this event is more than 120, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.
15. If the file does not have the mark 'deposit kept', stay in READY TO BILL and add the mark 'key customer'. Exception: this rule does not apply if the generator was moved to another site than agreed.
16. In every other case, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.

### State WRITE-OFF REVIEW
1. If the distance to the site in km is 150 or less and the file does not have the mark 'key customer' and the cost named in this event is more than 900 EUR, move to RETURNED. Exception: this rule does not apply if the number of generators on the job is more than 7.
2. If the customer agrees to pay for the damage, move to PARKED and remove the mark 'deposit kept'.
3. If the file does not have the mark 'shared cost', move to RETURNED. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
4. If someone on site swapped a part of the machine and the customer group is 'builder', move to RETURNED.
5. If the distance to the site in km is more than 150 and the number of generators on the job is 7 or less, move to READY TO BILL. Exception: this rule does not apply if the file does not have the mark 'disputed'.
6. If the agreed value of the hire job is 16,000 EUR or less and someone on site swapped a part of the machine, move to READY TO BILL.
7. If the agreed value of the hire job is 1,500 EUR or less, move to RETURNED. Exception: this rule does not apply if the distance to the site in km is more than 250.
8. If the file does not have the mark 'key customer' and the agreed value of the hire job is more than 5,000 EUR and the generator was moved to another site than agreed, move to READY TO BILL.
9. If the file does not have the mark 'deposit kept' and this event is a 'meter reading' and the agreed value of the hire job is more than 9,000 EUR, move to RETURNED. Exception: this rule does not apply if the distance to the site in km is more than 150.
10. If someone on site swapped a part of the machine and this event is a 'meter reading', move to RETURNED.
11. If the agreed value of the hire job is more than 16,000 EUR, move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'key customer'.
12. If this event is a 'return slip' and the generator was moved to another site than agreed and the file does not have the mark 'meter doubt', move to READY TO BILL.
13. If this event is a 'workshop note' and the hour meter was set back or replaced during the hire, move to METER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the generator was moved to another site than agreed.
14. If someone on site swapped a part of the machine and the file does not have the mark 'key customer' and the file has the mark 'disputed', move to METER REVIEW and add the mark 'disputed'.
15. If the number of generators on the job is 7 or less, move to READY TO BILL. Exception: this rule does not apply if the distance to the site in km is 150 or less.
16. In every other case, move to PARKED and remove the mark 'deposit kept'.

### State PARKED
1. If someone on site swapped a part of the machine and the customer agrees to pay for the damage, stay in PARKED and remove the mark 'disputed'. Exception: this rule does not apply if this event is a 'meter reading'.
2. If the number of generators on the job is 11 or less and the agreed value of the hire job is 16,000 EUR or less and the file has the mark 'disputed', move to READY TO BILL.
3. If the file has the mark 'meter doubt' and the file does not have the mark 'key customer', stay in PARKED and remove the mark 'disputed'. Exception: this rule does not apply if this event is a 'return slip'.
4. If the fuel type is 'gas', move to METER REVIEW.
5. If the number of generators on the job is more than 11, stay in PARKED and remove the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'key customer'.
6. If the file has the mark 'shared cost' and the agreed value of the hire job is 16,000 EUR or less, move to METER REVIEW.
7. If someone on site swapped a part of the machine and the agreed value of the hire job is 5,000 EUR or less, stay in PARKED and remove the mark 'disputed'. Exception: this rule does not apply if this event is a 'return slip'.
8. If the agreed value of the hire job is 5,000 EUR or less and the file has the mark 'key customer', move to READY TO BILL.
9. If the file does not have the mark 'shared cost' and the generator was moved to another site than agreed, move to READY TO BILL. Exception: this rule does not apply if the file has the mark 'disputed'.
10. If the distance to the site in km is more than 150 and the number of generators on the job is 7 or less, move to METER REVIEW.
11. If the hour meter was set back or replaced during the hire and the file has the mark 'disputed' and the file does not have the mark 'deposit kept', move to READY TO BILL. Exception: this rule does not apply if the customer group is 'builder'.
12. If the agreed value of the hire job is more than 1,500 EUR, stay in PARKED and remove the mark 'disputed'.
13. If the cost named in this event is more than 2,000 EUR and the file does not have the mark 'key customer' and the extra run hours reported in this event is 40 or less, move to READY TO BILL. Exception: this rule does not apply if the customer agrees to pay for the damage.
14. If the file does not have the mark 'shared cost' and the extra run hours reported in this event is 120 or less, move to READY TO BILL.
15. If the file does not have the mark 'disputed', move to READY TO BILL. Exception: this rule does not apply if this event is a 'workshop note'.
16. In every other case, move to READY TO BILL.