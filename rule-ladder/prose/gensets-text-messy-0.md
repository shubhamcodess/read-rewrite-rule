# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the file does not have the mark 'deposit kept' and the agreed value of the hire job is 1,500 EUR or less, move to WRITE-OFF REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the file does not have the mark 'meter doubt'.
2. If dirty or wrong fuel was found in the tank, move to METER REVIEW and add the mark 'meter doubt'.
3. If the agreed value of the hire job is 5,000 EUR or less and this event is a 'return slip', move to WRITE-OFF REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the cost named in this event is more than 2,000 EUR.
4. If the cost named in this event is more than 250 EUR and the number of generators on the job is more than 7, move to WRITE-OFF REVIEW and add the mark 'key customer'.
5. If someone on site swapped a part of the machine and the file has the mark 'meter doubt', move to WRITE-OFF REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less.
6. If the agreed value of the hire job is more than 5,000 EUR and this event is a 'phone call', move to WRITE-OFF REVIEW and add the mark 'key customer'.
7. If the file does not have the mark 'disputed', stay in RETURNED. Exception: this rule does not apply if the number of generators on the job is more than 2.
8. In every other case, move to METER REVIEW and add the mark 'meter doubt'.

### State DAMAGE CHECK
1. If the distance to the site in km is 80 or less and someone on site swapped a part of the machine, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the service plan is 'standard'.
2. If the cost named in this event is 900 EUR or less and the file has the mark 'shared cost', move to PARKED and add the mark 'meter doubt' and remove the mark 'key customer'.
3. If the agreed value of the hire job is 16,000 EUR or less, move to PARKED and add the mark 'meter doubt' and remove the mark 'key customer'. Exception: this rule does not apply if the distance to the site in km is 250 or less.
4. If the generator was moved to another site than agreed, move to PARKED and add the mark 'key customer'.
5. If the service plan is 'standard', move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if this event is a 'workshop note'.
6. If this event is a 'phone call', move to WRITE-OFF REVIEW.
7. If the distance to the site in km is 250 or less, move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if someone on site swapped a part of the machine.
8. In every other case, move to PARKED and add the mark 'key customer'.

### State METER REVIEW
1. If the number of generators on the job is more than 11, move to DAMAGE CHECK. Exception: this rule does not apply if the service plan is 'standard'.
2. If the fuel type is 'gas', move to WRITE-OFF REVIEW.
3. If this event is a 'meter reading', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the agreed value of the hire job is more than 1,500 EUR.
4. If the file has the mark 'meter doubt' and the customer group is 'festival', move to DAMAGE CHECK.
5. If the extra run hours reported in this event is more than 40, stay in METER REVIEW. Exception: this rule does not apply if this event is a 'meter reading'.
6. If the cost named in this event is more than 250 EUR and this event is a 'meter reading', stay in METER REVIEW.
7. If the generator was moved to another site than agreed, stay in METER REVIEW. Exception: this rule does not apply if the distance to the site in km is more than 150.
8. In every other case, move to WRITE-OFF REVIEW.

### State WRITE-OFF REVIEW
1. If the generator was moved to another site than agreed, stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if the fuel type is 'diesel'.
2. If the file has the mark 'key customer', move to DAMAGE CHECK.
3. If the file has the mark 'shared cost' and the file has the mark 'disputed', move to DAMAGE CHECK. Exception: this rule does not apply if someone on site swapped a part of the machine.
4. If the customer agrees to pay for the damage, move to RETURNED.
5. If the number of generators on the job is 11 or less and the cost named in this event is 2,000 EUR or less, stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if someone on site swapped a part of the machine.
6. If the number of generators on the job is 11 or less, move to RETURNED.
7. If the distance to the site in km is more than 150, stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'phone call'.
8. In every other case, stay in WRITE-OFF REVIEW and add the mark 'shared cost' and remove the mark 'deposit kept'.

### State PARKED
1. If the cost named in this event is 2,000 EUR or less and the customer agrees to pay for the damage, move to WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if this event is a 'phone call'.
2. If the customer agrees to pay for the damage and the file has the mark 'deposit kept', move to RETURNED.
3. If the agreed value of the hire job is more than 5,000 EUR, move to WRITE-OFF REVIEW and add the mark 'disputed'. Exception: this rule does not apply if someone on site swapped a part of the machine.
4. If the customer group is 'film crew', move to METER REVIEW.
5. If the file has the mark 'key customer' and the number of generators on the job is more than 11, move to RETURNED. Exception: this rule does not apply if the agreed value of the hire job is 9,000 EUR or less.
6. If dirty or wrong fuel was found in the tank and the agreed value of the hire job is 16,000 EUR or less, stay in PARKED and add the mark 'deposit kept'.
7. If the generator was moved to another site than agreed, move to METER REVIEW. Exception: this rule does not apply if the fuel type is 'diesel'.
8. In every other case, move to METER REVIEW.