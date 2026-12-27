# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file has the mark 'deposit kept', move to METER REVIEW. Exception: this rule does not apply if the extra run hours reported in this event is 80 or less.
2. If the file has the mark 'disputed' and the extra run hours reported in this event is 40 or less, stay in RETURNED and add the mark 'disputed' and remove the mark 'meter doubt'.
3. If a power cut during the hire caused the customer a loss, stay in RETURNED and add the mark 'disputed' and remove the mark 'meter doubt'. Exception: this rule does not apply if the fuel type is 'HVO'.
4. If this event is a 'phone call' and the service plan is 'full', move to PARKED and add the mark 'disputed'.
5. If the generator was moved to another site than agreed, move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
6. If the customer group is 'builder', move to METER REVIEW.
7. If the number of generators on the job is more than 11, move to METER REVIEW. Exception: this rule does not apply if the cost named in this event is more than 250 EUR.
8. In every other case, move to PARKED and add the mark 'disputed'.

### State DAMAGE CHECK
1. If the fuel type is 'gas' and the hour meter was set back or replaced during the hire, move to WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
2. If the file has the mark 'meter doubt', move to WRITE-OFF REVIEW and add the mark 'shared cost'.
3. If a power cut during the hire caused the customer a loss, stay in DAMAGE CHECK and remove the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'key customer'.
4. If the generator was moved to another site than agreed, move to METER REVIEW.
5. If the hour meter was set back or replaced during the hire and the file has the mark 'deposit kept', move to WRITE-OFF REVIEW and add the mark 'shared cost'. Exception: this rule does not apply if the number of generators on the job is 11 or less.
6. If the file has the mark 'key customer' and the extra run hours reported in this event is more than 80, stay in DAMAGE CHECK and remove the mark 'key customer'.
7. If the file does not have the mark 'deposit kept' and a power cut during the hire caused the customer a loss, move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the distance to the site in km is more than 80.
8. In every other case, move to RETURNED.

### State METER REVIEW
1. If the agreed value of the hire job is more than 16,000 EUR and the hour meter was set back or replaced during the hire, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the distance to the site in km is more than 250.
2. If the file has the mark 'deposit kept' and the number of generators on the job is 11 or less, stay in METER REVIEW and remove the mark 'deposit kept'.
3. If the service plan is 'none', stay in METER REVIEW and remove the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'return slip'.
4. If the generator was moved to another site than agreed, move to PARKED.
5. If the extra run hours reported in this event is 80 or less, move to PARKED. Exception: this rule does not apply if the service plan is 'none'.
6. If this event is a 'return slip' and the agreed value of the hire job is more than 9,000 EUR, stay in METER REVIEW and remove the mark 'deposit kept'.
7. If a power cut during the hire caused the customer a loss and the file does not have the mark 'meter doubt', move to PARKED. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
8. In every other case, move to WRITE-OFF REVIEW.

### State WRITE-OFF REVIEW
1. If the hour meter was set back or replaced during the hire, stay in WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less.
2. If the number of generators on the job is 2 or less and the file has the mark 'disputed', move to PARKED and add the mark 'disputed'.
3. If the file has the mark 'meter doubt' and the distance to the site in km is 80 or less, move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if this event is a 'meter reading'.
4. If the file has the mark 'shared cost', move to METER REVIEW and add the mark 'key customer'.
5. If this event is a 'phone call' and the file has the mark 'deposit kept', move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'key customer'.
6. If this event is a 'return slip' and the file has the mark 'disputed', move to DAMAGE CHECK.
7. If the agreed value of the hire job is 1,500 EUR or less and the cost named in this event is more than 250 EUR, move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the generator was moved to another site than agreed.
8. In every other case, move to METER REVIEW and add the mark 'key customer'.

### State PARKED
1. If the customer group is 'film crew' and the hour meter was set back or replaced during the hire, stay in PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'workshop note'.
2. If this event is a 'meter reading', stay in PARKED and add the mark 'meter doubt'.
3. If the file has the mark 'deposit kept' and the file does not have the mark 'key customer', move to DAMAGE CHECK and add the mark 'key customer'. Exception: this rule does not apply if the service plan is 'none'.
4. If the cost named in this event is 2,000 EUR or less and the file does not have the mark 'meter doubt', move to DAMAGE CHECK and add the mark 'key customer'.
5. If the file has the mark 'meter doubt', stay in PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
6. If this event is a 'phone call' and the agreed value of the hire job is 5,000 EUR or less, move to DAMAGE CHECK and add the mark 'key customer'.
7. If the file does not have the mark 'key customer' and the file does not have the mark 'shared cost', move to WRITE-OFF REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the distance to the site in km is more than 150.
8. In every other case, move to WRITE-OFF REVIEW and add the mark 'deposit kept'.