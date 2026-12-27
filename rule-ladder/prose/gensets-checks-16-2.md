# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the fuel type is 'gas' and this event is a 'meter reading', move to WRITE-OFF REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the number of generators on the job is 2 or less.
2. If the distance to the site in km is more than 30 and the file has the mark 'deposit kept', move to WRITE-OFF REVIEW and add the mark 'key customer'.
3. If the agreed value of the hire job is 16,000 EUR or less and the file does not have the mark 'deposit kept' and the file has the mark 'meter doubt', move to DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is more than 4.
4. If someone on site swapped a part of the machine and the file has the mark 'disputed', move to DAMAGE CHECK and add the mark 'disputed'.
5. If the agreed value of the hire job is 9,000 EUR or less, move to DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is 30 or less.
6. If the generator was moved to another site than agreed and the customer group is 'film crew', move to WRITE-OFF REVIEW and add the mark 'key customer'.
7. If the number of generators on the job is more than 2, move to WRITE-OFF REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less.
8. If the customer group is 'hospital', move to WRITE-OFF REVIEW and add the mark 'key customer'.
9. If the file has the mark 'key customer' and the file does not have the mark 'shared cost', move to DAMAGE CHECK and add the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is 80 or less.
10. If this event is a 'return slip' and the distance to the site in km is more than 150, move to WRITE-OFF REVIEW and add the mark 'key customer'.
11. If the extra run hours reported in this event is more than 80, stay in RETURNED and add the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is more than 250 EUR.
12. If this event is a 'return slip', move to WRITE-OFF REVIEW and add the mark 'key customer'.
13. If the generator was moved to another site than agreed and the extra run hours reported in this event is more than 40 and the file has the mark 'meter doubt', stay in RETURNED and add the mark 'meter doubt'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
14. If the distance to the site in km is more than 80 and the file does not have the mark 'deposit kept', stay in RETURNED and add the mark 'meter doubt'.
15. If the generator was moved to another site than agreed, stay in RETURNED and add the mark 'meter doubt'. Exception: this rule does not apply if the cost named in this event is more than 2,000 EUR.
16. In every other case, move to WRITE-OFF REVIEW and add the mark 'key customer'.

### State DAMAGE CHECK
1. If the hour meter was set back or replaced during the hire and the file has the mark 'key customer', move to COST SPLIT. Exception: this rule does not apply if the service plan is 'standard'.
2. If the file has the mark 'disputed' and the generator was moved to another site than agreed, move to PARKED.
3. If the service plan is 'standard' and the file does not have the mark 'meter doubt', move to RETURNED and add the mark 'key customer' and remove the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is more than 40.
4. If the file does not have the mark 'deposit kept' and the file has the mark 'disputed' and the file does not have the mark 'shared cost', move to RETURNED and add the mark 'key customer' and remove the mark 'shared cost'.
5. If the file has the mark 'shared cost' and the file does not have the mark 'disputed', move to COST SPLIT. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR.
6. If the agreed value of the hire job is more than 1,500 EUR and the hour meter was set back or replaced during the hire, move to COST SPLIT.
7. If this event is a 'return slip' and the fuel type is 'diesel', move to COST SPLIT and remove the mark 'key customer'. Exception: this rule does not apply if the file has the mark 'meter doubt'.
8. If the file has the mark 'key customer' and the file has the mark 'meter doubt', move to COST SPLIT.
9. If the generator was moved to another site than agreed, move to RETURNED and add the mark 'key customer' and remove the mark 'shared cost'. Exception: this rule does not apply if the agreed value of the hire job is more than 16,000 EUR.
10. If the file has the mark 'shared cost', move to COST SPLIT.
11. If a power cut during the hire caused the customer a loss, move to COST SPLIT.
12. If this event is a 'meter reading' and the cost named in this event is more than 250 EUR and the extra run hours reported in this event is more than 80, move to RETURNED and add the mark 'key customer' and remove the mark 'shared cost'.
13. If the agreed value of the hire job is more than 5,000 EUR and the generator was moved to another site than agreed, move to RETURNED and add the mark 'key customer' and remove the mark 'shared cost'. Exception: this rule does not apply if the fuel type is 'HVO'.
14. If the file does not have the mark 'deposit kept' and the file does not have the mark 'disputed', move to PARKED.
15. If the number of generators on the job is more than 2 and the file does not have the mark 'meter doubt', move to COST SPLIT and remove the mark 'key customer'. Exception: this rule does not apply if the fuel type is 'HVO'.
16. In every other case, move to COST SPLIT and remove the mark 'key customer'.

### State COST SPLIT
1. If the file has the mark 'meter doubt' and the generator was moved to another site than agreed, move to DAMAGE CHECK and add the mark 'disputed' and remove the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less.
2. If the file does not have the mark 'shared cost' and someone on site swapped a part of the machine, move to WRITE-OFF REVIEW and add the mark 'shared cost'.
3. If the extra run hours reported in this event is more than 120 and the hour meter was set back or replaced during the hire, move to RETURNED. Exception: this rule does not apply if the agreed value of the hire job is more than 9,000 EUR.
4. If the extra run hours reported in this event is 120 or less and the agreed value of the hire job is more than 5,000 EUR and the file does not have the mark 'shared cost', stay in COST SPLIT.
5. If the file has the mark 'key customer', move to DAMAGE CHECK and add the mark 'disputed' and remove the mark 'key customer'. Exception: this rule does not apply if someone on site swapped a part of the machine.
6. If the cost named in this event is 900 EUR or less and the file has the mark 'key customer' and the extra run hours reported in this event is more than 10, move to DAMAGE CHECK and add the mark 'disputed' and remove the mark 'key customer'.
7. If the file has the mark 'key customer' and the file has the mark 'meter doubt', move to WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less.
8. If the file has the mark 'key customer', stay in COST SPLIT.
9. If the file does not have the mark 'meter doubt' and the generator was moved to another site than agreed and the fuel type is 'gas', move to WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
10. If the file does not have the mark 'disputed', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
11. If the file does not have the mark 'meter doubt', stay in COST SPLIT. Exception: this rule does not apply if the service plan is 'full'.
12. If the agreed value of the hire job is 9,000 EUR or less and the hour meter was set back or replaced during the hire, move to DAMAGE CHECK and add the mark 'disputed' and remove the mark 'key customer'.
13. If the number of generators on the job is more than 7, move to RETURNED.
14. If the file does not have the mark 'deposit kept' and the extra run hours reported in this event is more than 10, move to DAMAGE CHECK and add the mark 'disputed' and remove the mark 'key customer'.
15. In every other case, stay in COST SPLIT.

### State WRITE-OFF REVIEW
1. If the hour meter was set back or replaced during the hire and someone on site swapped a part of the machine, move to DAMAGE CHECK. Exception: this rule does not apply if the cost named in this event is 3,500 EUR or less.
2. If the file has the mark 'meter doubt', move to COST SPLIT.
3. If the hour meter was set back or replaced during the hire and the distance to the site in km is more than 250, move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the file does not have the mark 'disputed'.
4. If the cost named in this event is more than 250 EUR and this event is a 'phone call' and someone on site swapped a part of the machine, move to PARKED and add the mark 'disputed'.
5. If the file does not have the mark 'disputed' and a power cut during the hire caused the customer a loss, move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the generator was moved to another site than agreed.
6. If the file does not have the mark 'deposit kept', stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'.
7. If a power cut during the hire caused the customer a loss and the fuel type is 'HVO' and the cost named in this event is more than 2,000 EUR, move to DAMAGE CHECK. Exception: this rule does not apply if this event is a 'return slip'.
8. If the hour meter was set back or replaced during the hire and the agreed value of the hire job is more than 1,500 EUR, move to PARKED and add the mark 'disputed'.
9. If the distance to the site in km is 250 or less and the generator was moved to another site than agreed, move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is 4 or less.
10. If this event is a 'workshop note' and the file has the mark 'disputed', stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'.
11. If the generator was moved to another site than agreed, stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'meter reading'.
12. If the file has the mark 'key customer' and the number of generators on the job is 11 or less and the distance to the site in km is more than 250, stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'.
13. If the distance to the site in km is 250 or less and the agreed value of the hire job is 5,000 EUR or less and a power cut during the hire caused the customer a loss, stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'shared cost'.
14. If the file has the mark 'key customer', move to COST SPLIT.
15. In every other case, stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'.

### State PARKED
1. If the customer group is 'hospital' and the file does not have the mark 'meter doubt', move to COST SPLIT and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'phone call'.
2. If the generator was moved to another site than agreed and the extra run hours reported in this event is 40 or less, move to COST SPLIT and add the mark 'disputed'.
3. If the file has the mark 'deposit kept' and the hour meter was set back or replaced during the hire, move to RETURNED and add the mark 'deposit kept' and remove the mark 'meter doubt'. Exception: this rule does not apply if the file has the mark 'shared cost'.
4. If the file does not have the mark 'key customer' and someone on site swapped a part of the machine, stay in PARKED and add the mark 'deposit kept'.
5. If the hour meter was set back or replaced during the hire and someone on site swapped a part of the machine, move to RETURNED and add the mark 'deposit kept' and remove the mark 'meter doubt'. Exception: this rule does not apply if the agreed value of the hire job is 5,000 EUR or less.
6. If the distance to the site in km is more than 80, stay in PARKED and add the mark 'deposit kept'.
7. If the fuel type is 'HVO' and the file has the mark 'key customer' and the file does not have the mark 'deposit kept', move to RETURNED and add the mark 'deposit kept' and remove the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is more than 11.
8. If the extra run hours reported in this event is 80 or less and the service plan is 'full' and the generator was moved to another site than agreed, stay in PARKED and add the mark 'deposit kept'.
9. If the file does not have the mark 'shared cost' and the file does not have the mark 'meter doubt', move to COST SPLIT and add the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
10. If someone on site swapped a part of the machine and the file has the mark 'shared cost' and the agreed value of the hire job is more than 16,000 EUR, stay in PARKED and add the mark 'deposit kept'.
11. If the file has the mark 'disputed' and someone on site swapped a part of the machine and the file does not have the mark 'deposit kept', move to COST SPLIT and add the mark 'disputed'. Exception: this rule does not apply if the file has the mark 'shared cost'.
12. If the fuel type is 'gas', stay in PARKED and add the mark 'deposit kept'.
13. If the extra run hours reported in this event is 40 or less, move to RETURNED and add the mark 'deposit kept' and remove the mark 'meter doubt'. Exception: this rule does not apply if the agreed value of the hire job is 9,000 EUR or less.
14. If this event is a 'return slip', move to RETURNED and add the mark 'deposit kept' and remove the mark 'meter doubt'.
15. If the number of generators on the job is 7 or less and the file has the mark 'deposit kept' and the file has the mark 'key customer', move to COST SPLIT and add the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
16. In every other case, stay in PARKED and add the mark 'deposit kept'.