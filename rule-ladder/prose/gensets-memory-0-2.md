# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If this event is a 'meter reading' and the distance to the site in km is more than 250, move to WRITE-OFF REVIEW. Exception: this rule does not apply if the extra run hours reported in this event is 40 or less.
2. If the cost named in this event is 250 EUR or less, move to PARKED.
3. If the generator was moved to another site than agreed and this event is a 'return slip', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the distance to the site in km is 250 or less.
4. If the fuel type is 'gas' and the cost named in this event is more than 250 EUR, move to COST SPLIT.
5. If the distance to the site in km is more than 80 and the service plan is 'full', stay in RETURNED. Exception: this rule does not apply if the customer group is 'hospital'.
6. If the agreed value of the hire job is more than 9,000 EUR, move to COST SPLIT.
7. If the number of generators on the job is more than 11 and the customer agrees to pay for the damage, move to COST SPLIT. Exception: this rule does not apply if this event is a 'return slip'.
8. In every other case, move to MANAGER REVIEW.

### State COST SPLIT
1. If the cost named in this event is more than 900 EUR and this event is a 'meter reading', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the generator was moved to another site than agreed.
2. If the customer group is 'film crew' and this event is a 'phone call', move to PARKED.
3. If the customer agrees to pay for the damage and the number of generators on the job is 11 or less, stay in COST SPLIT. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
4. If this event is a 'phone call' and the generator was moved to another site than agreed, move to WRITE-OFF REVIEW.
5. If the number of generators on the job is more than 11 and a power cut during the hire caused the customer a loss, move to PARKED. Exception: this rule does not apply if the distance to the site in km is 150 or less.
6. If the number of generators on the job is 11 or less and the customer group is 'hospital', stay in COST SPLIT.
7. If the fuel type is 'diesel' and the number of generators on the job is more than 7, stay in COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed.
8. In every other case, move to PARKED.

### State MANAGER REVIEW
1. If someone on site swapped a part of the machine and the number of generators on the job is more than 4, move to COST SPLIT. Exception: this rule does not apply if the distance to the site in km is 80 or less.
2. If the generator was moved to another site than agreed and the fuel type is 'gas', move to PARKED.
3. If the cost named in this event is more than 250 EUR, move to PARKED. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
4. If the cost named in this event is 900 EUR or less and the agreed value of the hire job is 9,000 EUR or less, move to WRITE-OFF REVIEW.
5. If the customer group is 'festival' and the agreed value of the hire job is more than 1,500 EUR, move to PARKED. Exception: this rule does not apply if the number of generators on the job is more than 2.
6. If the cost named in this event is more than 2,000 EUR and the service plan is 'none', stay in MANAGER REVIEW.
7. If this event is a 'return slip' and the fuel type is 'diesel', move to WRITE-OFF REVIEW. Exception: this rule does not apply if the customer agrees to pay for the damage.
8. In every other case, stay in MANAGER REVIEW.

### State WRITE-OFF REVIEW
1. If the generator was moved to another site than agreed, move to MANAGER REVIEW. Exception: this rule does not apply if the agreed value of the hire job is more than 1,500 EUR.
2. If the number of generators on the job is more than 11 and this event is a 'phone call', move to COST SPLIT.
3. If the customer group is 'builder' and the number of generators on the job is 4 or less, stay in WRITE-OFF REVIEW. Exception: this rule does not apply if the service plan is 'standard'.
4. If the extra run hours reported in this event is 40 or less and the generator was moved to another site than agreed, move to COST SPLIT.
5. If the cost named in this event is 3,500 EUR or less, move to MANAGER REVIEW. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
6. If the customer agrees to pay for the damage, move to RETURNED.
7. If someone on site swapped a part of the machine, move to RETURNED. Exception: this rule does not apply if the number of generators on the job is more than 4.
8. In every other case, move to COST SPLIT.

### State PARKED
1. If this event is a 'workshop note' and the customer agrees to pay for the damage, stay in PARKED. Exception: this rule does not apply if the customer group is 'hospital'.
2. If the distance to the site in km is 30 or less and this event is a 'phone call', move to MANAGER REVIEW.
3. If the number of generators on the job is 4 or less and the cost named in this event is more than 900 EUR, move to MANAGER REVIEW. Exception: this rule does not apply if the agreed value of the hire job is 16,000 EUR or less.
4. If this event is a 'workshop note', stay in PARKED.
5. If a power cut during the hire caused the customer a loss and the extra run hours reported in this event is 120 or less, move to MANAGER REVIEW. Exception: this rule does not apply if the customer agrees to pay for the damage.
6. If the generator was moved to another site than agreed, move to MANAGER REVIEW.
7. If the fuel type is 'HVO' and a power cut during the hire caused the customer a loss, stay in PARKED. Exception: this rule does not apply if the cost named in this event is more than 3,500 EUR.
8. In every other case, stay in PARKED.