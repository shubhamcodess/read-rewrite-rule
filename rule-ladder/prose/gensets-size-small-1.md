# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If this event is a 'phone call' and the agreed value of the hire job is more than 16,000 EUR, move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
2. If the file does not have the mark 'deposit kept' and the extra run hours reported in this event is 40 or less, move to DAMAGE CHECK and add the mark 'shared cost'.
3. If this event is a 'workshop note' and dirty or wrong fuel was found in the tank, stay in RETURNED and add the mark 'meter doubt'. Exception: this rule does not apply if the distance to the site in km is more than 80.
4. If the cost named in this event is 900 EUR or less and the file does not have the mark 'deposit kept', move to DAMAGE CHECK and add the mark 'shared cost'.
5. If this event is a 'meter reading' and the number of generators on the job is 2 or less, move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'shared cost'.
6. If the cost named in this event is more than 900 EUR and the number of generators on the job is more than 4, move to PARKED.
7. If the file does not have the mark 'disputed', move to DAMAGE CHECK and add the mark 'shared cost'. Exception: this rule does not apply if someone on site swapped a part of the machine.
8. In every other case, move to DAMAGE CHECK and add the mark 'shared cost'.

### State DAMAGE CHECK
1. If this event is a 'phone call' and the customer group is 'hospital', move to PARKED. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
2. If the agreed value of the hire job is 5,000 EUR or less and the file has the mark 'key customer', move to PARKED and add the mark 'shared cost'.
3. If the number of generators on the job is more than 7 and dirty or wrong fuel was found in the tank, stay in DAMAGE CHECK and add the mark 'key customer' and remove the mark 'shared cost'. Exception: this rule does not apply if this event is a 'meter reading'.
4. If the generator was moved to another site than agreed and the cost named in this event is more than 900 EUR, stay in DAMAGE CHECK and add the mark 'key customer' and remove the mark 'shared cost'.
5. If the number of generators on the job is 11 or less and this event is a 'return slip', move to PARKED. Exception: this rule does not apply if the file has the mark 'shared cost'.
6. If the distance to the site in km is more than 80 and a power cut during the hire caused the customer a loss, move to RETURNED.
7. If a power cut during the hire caused the customer a loss and the file does not have the mark 'disputed', move to PARKED. Exception: this rule does not apply if the file does not have the mark 'shared cost'.
8. In every other case, move to PARKED and add the mark 'shared cost'.

### State PARKED
1. If the extra run hours reported in this event is more than 80 and the cost named in this event is 900 EUR or less, move to DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the distance to the site in km is more than 30.
2. If the file has the mark 'shared cost' and someone on site swapped a part of the machine, move to DAMAGE CHECK and remove the mark 'meter doubt'.
3. If the file does not have the mark 'deposit kept' and dirty or wrong fuel was found in the tank, move to RETURNED. Exception: this rule does not apply if a power cut during the hire caused the customer a loss.
4. If the number of generators on the job is more than 2 and the distance to the site in km is 30 or less, move to RETURNED.
5. If the file does not have the mark 'shared cost' and the agreed value of the hire job is 16,000 EUR or less, move to RETURNED. Exception: this rule does not apply if this event is a 'meter reading'.
6. If the extra run hours reported in this event is 10 or less and the file does not have the mark 'shared cost', stay in PARKED and remove the mark 'meter doubt'.
7. If the extra run hours reported in this event is 40 or less and the file has the mark 'shared cost', move to DAMAGE CHECK and remove the mark 'meter doubt'. Exception: this rule does not apply if the number of generators on the job is more than 11.
8. In every other case, move to DAMAGE CHECK and remove the mark 'meter doubt'.