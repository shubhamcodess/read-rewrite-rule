# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If this event is a 'phone call' and the distance to the site in km is 250 or less, move to PARKED. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
2. If the distance to the site in km is more than 30 and this event is a 'phone call', stay in RETURNED and add the mark 'disputed'.
3. If the hour meter was set back or replaced during the hire and the customer agrees to pay for the damage and the agreed value of the hire job is more than 16,000 EUR, move to WRITE-OFF REVIEW and add the mark 'key customer' and remove the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
4. If the extra run hours reported in this event is 40 or less and the agreed value of the hire job is more than 1,500 EUR, stay in RETURNED and add the mark 'disputed'.
5. If the fuel type is 'diesel' and the number of generators on the job is 2 or less, move to DAMAGE CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if the generator was moved to another site than agreed.
6. If the number of generators on the job is more than 4 and the generator was moved to another site than agreed, move to PARKED.
7. If the generator was moved to another site than agreed and the file does not have the mark 'deposit kept', move to PARKED. Exception: this rule does not apply if the customer group is 'builder'.
8. If the customer group is 'hospital', stay in RETURNED and add the mark 'disputed'.
9. If the file does not have the mark 'shared cost' and the hour meter was set back or replaced during the hire, stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is 11 or less.
10. If the file has the mark 'disputed' and this event is a 'phone call', stay in RETURNED and add the mark 'disputed'.
11. If the file has the mark 'disputed', move to PARKED. Exception: this rule does not apply if the customer agrees to pay for the damage.
12. If the distance to the site in km is more than 150, move to WRITE-OFF REVIEW and add the mark 'key customer' and remove the mark 'disputed'.
13. If the file does not have the mark 'disputed', stay in RETURNED and add the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
14. If the file has the mark 'key customer', move to DAMAGE CHECK and remove the mark 'deposit kept'.
15. If the file does not have the mark 'meter doubt', move to DAMAGE CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if the customer agrees to pay for the damage.
16. In every other case, move to WRITE-OFF REVIEW and add the mark 'key customer' and remove the mark 'disputed'.

### State DAMAGE CHECK
1. If the file does not have the mark 'deposit kept' and someone on site swapped a part of the machine, move to PARKED and remove the mark 'deposit kept'. Exception: this rule does not apply if the generator was moved to another site than agreed.
2. If the extra run hours reported in this event is 10 or less and the file has the mark 'deposit kept', stay in DAMAGE CHECK and remove the mark 'deposit kept'.
3. If the service plan is 'standard' and the fuel type is 'HVO', stay in DAMAGE CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is more than 30.
4. If the cost named in this event is more than 900 EUR and the number of generators on the job is more than 4, move to RETURNED.
5. If the hour meter was set back or replaced during the hire, stay in DAMAGE CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'disputed'.
6. If the cost named in this event is 250 EUR or less and the file has the mark 'disputed' and the distance to the site in km is more than 250, stay in DAMAGE CHECK and remove the mark 'deposit kept'.
7. If the fuel type is 'diesel', move to PARKED and remove the mark 'deposit kept'. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
8. If the file has the mark 'disputed', move to PARKED and remove the mark 'deposit kept'.
9. If the file does not have the mark 'meter doubt' and this event is a 'return slip', move to RETURNED. Exception: this rule does not apply if the file has the mark 'deposit kept'.
10. If the number of generators on the job is 4 or less and the fuel type is 'gas', move to RETURNED.
11. If the customer agrees to pay for the damage, stay in DAMAGE CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if the generator was moved to another site than agreed.
12. If the file has the mark 'shared cost' and the file has the mark 'key customer', move to PARKED and remove the mark 'deposit kept'.
13. If the agreed value of the hire job is more than 5,000 EUR and the number of generators on the job is more than 2 and the distance to the site in km is 250 or less, stay in DAMAGE CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'phone call'.
14. If the distance to the site in km is 250 or less and the file does not have the mark 'deposit kept', move to PARKED and remove the mark 'deposit kept'.
15. If the agreed value of the hire job is 16,000 EUR or less, stay in DAMAGE CHECK and remove the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is 250 or less.
16. In every other case, stay in DAMAGE CHECK and remove the mark 'deposit kept'.

### State MANAGER REVIEW
1. If the fuel type is 'diesel' and this event is a 'workshop note' and the extra run hours reported in this event is 40 or less, move to WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is 150 or less.
2. If the cost named in this event is more than 250 EUR and this event is a 'workshop note', move to PARKED and add the mark 'meter doubt'.
3. If the file does not have the mark 'meter doubt' and the generator was moved to another site than agreed and the cost named in this event is more than 900 EUR, move to WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'disputed'. Exception: this rule does not apply if the agreed value of the hire job is 5,000 EUR or less.
4. If this event is a 'return slip', move to DAMAGE CHECK.
5. If the agreed value of the hire job is 16,000 EUR or less and the distance to the site in km is more than 80 and the hour meter was set back or replaced during the hire, move to WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'disputed'. Exception: this rule does not apply if the service plan is 'full'.
6. If the customer agrees to pay for the damage and the file has the mark 'shared cost' and the file has the mark 'key customer', move to WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'disputed'.
7. If the extra run hours reported in this event is 10 or less and the customer agrees to pay for the damage, move to RETURNED and remove the mark 'shared cost'. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR.
8. If the service plan is 'standard' and this event is a 'workshop note' and the distance to the site in km is more than 250, stay in MANAGER REVIEW.
9. If the file does not have the mark 'meter doubt' and the extra run hours reported in this event is 80 or less, move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
10. If the extra run hours reported in this event is 80 or less and the service plan is 'standard' and the fuel type is 'gas', move to WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'disputed'.
11. If the customer agrees to pay for the damage and the file has the mark 'shared cost', stay in MANAGER REVIEW. Exception: this rule does not apply if the number of generators on the job is 4 or less.
12. If the number of generators on the job is 11 or less and the generator was moved to another site than agreed, move to RETURNED and remove the mark 'shared cost'.
13. If the file has the mark 'key customer' and the extra run hours reported in this event is 40 or less and the hour meter was set back or replaced during the hire, move to DAMAGE CHECK. Exception: this rule does not apply if this event is a 'phone call'.
14. If the file has the mark 'disputed' and the file has the mark 'shared cost', move to RETURNED and remove the mark 'shared cost'.
15. If the file has the mark 'disputed' and the cost named in this event is more than 2,000 EUR, move to DAMAGE CHECK. Exception: this rule does not apply if the generator was moved to another site than agreed.
16. In every other case, move to DAMAGE CHECK.

### State WRITE-OFF REVIEW
1. If the service plan is 'standard' and someone on site swapped a part of the machine, move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is more than 250.
2. If the cost named in this event is 250 EUR or less and the agreed value of the hire job is 5,000 EUR or less and the file has the mark 'key customer', move to MANAGER REVIEW and add the mark 'disputed'.
3. If the cost named in this event is more than 250 EUR and the customer agrees to pay for the damage and someone on site swapped a part of the machine, move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is 2 or less.
4. If the file does not have the mark 'deposit kept' and the distance to the site in km is more than 80 and this event is a 'meter reading', move to MANAGER REVIEW and add the mark 'disputed'.
5. If the agreed value of the hire job is 5,000 EUR or less and the number of generators on the job is 2 or less, move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'return slip'.
6. If the hour meter was set back or replaced during the hire, move to DAMAGE CHECK.
7. If the file has the mark 'key customer' and the fuel type is 'diesel', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is 2 or less.
8. If the fuel type is 'diesel', stay in WRITE-OFF REVIEW.
9. If the file does not have the mark 'meter doubt' and the cost named in this event is more than 250 EUR, move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if this event is a 'phone call'.
10. If the customer agrees to pay for the damage and the distance to the site in km is 250 or less, move to RETURNED and add the mark 'disputed'.
11. If the service plan is 'none' and the file has the mark 'key customer', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the generator was moved to another site than agreed.
12. If the agreed value of the hire job is 9,000 EUR or less and the cost named in this event is more than 900 EUR, move to MANAGER REVIEW and add the mark 'disputed'.
13. If someone on site swapped a part of the machine and the file does not have the mark 'shared cost', move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is more than 11.
14. If the distance to the site in km is 250 or less and the agreed value of the hire job is 16,000 EUR or less and the service plan is 'standard', move to RETURNED and add the mark 'disputed'.
15. If the file has the mark 'key customer', move to MANAGER REVIEW and add the mark 'disputed'. Exception: this rule does not apply if the service plan is 'none'.
16. In every other case, move to MANAGER REVIEW and add the mark 'disputed'.

### State PARKED
1. If someone on site swapped a part of the machine and the file has the mark 'disputed', move to MANAGER REVIEW. Exception: this rule does not apply if the file has the mark 'meter doubt'.
2. If the distance to the site in km is 80 or less and someone on site swapped a part of the machine, move to DAMAGE CHECK and add the mark 'deposit kept'.
3. If the number of generators on the job is 2 or less and the service plan is 'full', move to DAMAGE CHECK and add the mark 'deposit kept'. Exception: this rule does not apply if the cost named in this event is more than 900 EUR.
4. If the file does not have the mark 'key customer' and the generator was moved to another site than agreed, move to MANAGER REVIEW.
5. If the customer agrees to pay for the damage and this event is a 'phone call', stay in PARKED. Exception: this rule does not apply if the service plan is 'standard'.
6. If the number of generators on the job is more than 2 and the file has the mark 'key customer', move to DAMAGE CHECK and add the mark 'deposit kept'.
7. If this event is a 'phone call' and the file does not have the mark 'shared cost', stay in PARKED. Exception: this rule does not apply if the customer agrees to pay for the damage.
8. If this event is a 'phone call' and the hour meter was set back or replaced during the hire, move to DAMAGE CHECK and add the mark 'deposit kept'.
9. If the customer agrees to pay for the damage and the cost named in this event is more than 250 EUR and the service plan is 'standard', move to MANAGER REVIEW. Exception: this rule does not apply if the distance to the site in km is 250 or less.
10. If the distance to the site in km is 80 or less and the cost named in this event is 2,000 EUR or less, stay in PARKED.
11. If the cost named in this event is more than 900 EUR and the file does not have the mark 'disputed', stay in PARKED. Exception: this rule does not apply if the customer group is 'film crew'.
12. If the generator was moved to another site than agreed and the customer agrees to pay for the damage, move to DAMAGE CHECK and add the mark 'deposit kept'.
13. If the agreed value of the hire job is 9,000 EUR or less, stay in PARKED. Exception: this rule does not apply if the cost named in this event is 250 EUR or less.
14. If this event is a 'return slip' and the customer agrees to pay for the damage, stay in PARKED.
15. If the customer agrees to pay for the damage, move to DAMAGE CHECK and add the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is 250 or less.
16. In every other case, stay in PARKED.