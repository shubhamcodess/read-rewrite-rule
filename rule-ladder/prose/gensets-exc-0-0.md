# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the agreed value of the hire job is 5,000 EUR or less, move to DAMAGE CHECK.
2. If the file does not have the mark 'shared cost' and the file has the mark 'key customer', move to WRITE-OFF REVIEW and add the mark 'meter doubt'.
3. If the generator was moved to another site than agreed and this event is a 'workshop note', move to DAMAGE CHECK.
4. If this event is a 'meter reading' and the hour meter was set back or replaced during the hire, move to PARKED.
5. If this event is a 'phone call' and the service plan is 'standard', move to WRITE-OFF REVIEW and add the mark 'meter doubt'.
6. If the distance to the site in km is 80 or less and the file does not have the mark 'key customer', stay in RETURNED and add the mark 'key customer'.
7. If the distance to the site in km is 250 or less, move to DAMAGE CHECK.
8. In every other case, move to PARKED.

### State DAMAGE CHECK
1. If the extra run hours reported in this event is more than 120 and the customer group is 'builder', move to WRITE-OFF REVIEW.
2. If the file has the mark 'meter doubt', move to WRITE-OFF REVIEW.
3. If the file has the mark 'disputed' and the extra run hours reported in this event is more than 40, move to METER REVIEW and add the mark 'meter doubt'.
4. If the extra run hours reported in this event is 80 or less, move to METER REVIEW.
5. If the file does not have the mark 'key customer' and this event is a 'meter reading', move to PARKED.
6. If the file does not have the mark 'key customer', move to PARKED.
7. If the distance to the site in km is more than 150 and the file does not have the mark 'shared cost', move to WRITE-OFF REVIEW.
8. In every other case, move to RETURNED and remove the mark 'deposit kept'.

### State METER REVIEW
1. If the file has the mark 'key customer' and the number of generators on the job is 11 or less, stay in METER REVIEW and add the mark 'disputed'.
2. If the agreed value of the hire job is more than 16,000 EUR and the file does not have the mark 'key customer', move to WRITE-OFF REVIEW.
3. If the number of generators on the job is more than 7, move to WRITE-OFF REVIEW.
4. If the file does not have the mark 'key customer' and the agreed value of the hire job is 5,000 EUR or less, stay in METER REVIEW and add the mark 'disputed'.
5. If the extra run hours reported in this event is 120 or less, move to WRITE-OFF REVIEW.
6. If this event is a 'meter reading', move to DAMAGE CHECK and add the mark 'disputed'.
7. If this event is a 'return slip' and the file does not have the mark 'key customer', move to WRITE-OFF REVIEW.
8. In every other case, move to DAMAGE CHECK and add the mark 'disputed'.

### State WRITE-OFF REVIEW
1. If the number of generators on the job is 2 or less, move to DAMAGE CHECK and add the mark 'meter doubt'.
2. If the distance to the site in km is 150 or less and the file does not have the mark 'key customer', move to DAMAGE CHECK and add the mark 'meter doubt'.
3. If the agreed value of the hire job is 5,000 EUR or less and the file does not have the mark 'shared cost', stay in WRITE-OFF REVIEW and add the mark 'disputed'.
4. If the distance to the site in km is more than 30 and someone on site swapped a part of the machine, move to RETURNED and add the mark 'key customer'.
5. If the cost named in this event is more than 900 EUR and the customer agrees to pay for the damage, move to RETURNED and add the mark 'key customer'.
6. If the number of generators on the job is 7 or less and the file has the mark 'key customer', move to RETURNED and add the mark 'key customer'.
7. If the customer agrees to pay for the damage, move to PARKED and add the mark 'deposit kept'.
8. In every other case, move to PARKED and add the mark 'deposit kept'.

### State PARKED
1. If the distance to the site in km is 80 or less, move to DAMAGE CHECK.
2. If the file has the mark 'deposit kept' and the file has the mark 'key customer', move to DAMAGE CHECK.
3. If this event is a 'return slip', move to RETURNED and add the mark 'key customer'.
4. If the file has the mark 'key customer' and someone on site swapped a part of the machine, move to RETURNED and add the mark 'key customer'.
5. If the agreed value of the hire job is more than 1,500 EUR and the file has the mark 'meter doubt', move to RETURNED and add the mark 'key customer'.
6. If the hour meter was set back or replaced during the hire, move to RETURNED and add the mark 'key customer'.
7. If the number of generators on the job is 11 or less, stay in PARKED and add the mark 'key customer'.
8. In every other case, stay in PARKED and add the mark 'key customer'.