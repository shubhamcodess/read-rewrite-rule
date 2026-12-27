# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the hour meter was set back or replaced during the hire and a power cut during the hire caused the customer a loss, move to COST SPLIT. Exception: this rule does not apply if the agreed value of the hire job is 1,500 EUR or less.
2. If a power cut during the hire caused the customer a loss and the agreed value of the hire job is more than 1,500 EUR, move to PARKED and add the mark 'disputed'.
3. If the file does not have the mark 'key customer' and the extra run hours reported in this event is 40 or less, move to COST SPLIT. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
4. If the distance to the site in km is more than 30 and the file does not have the mark 'meter doubt', move to COST SPLIT and add the mark 'disputed' and remove the mark 'meter doubt'.
5. If the hour meter was set back or replaced during the hire and the file does not have the mark 'shared cost', move to PARKED and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is more than 11.
6. If the agreed value of the hire job is more than 5,000 EUR and the hour meter was set back or replaced during the hire, move to COST SPLIT.
7. If this event is a 'meter reading', move to COST SPLIT. Exception: this rule does not apply if the generator was moved to another site than agreed.
8. In every other case, move to COST SPLIT.

### State COST SPLIT
1. If this event is a 'meter reading', move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
2. If a power cut during the hire caused the customer a loss and the file has the mark 'disputed', move to PARKED and add the mark 'meter doubt'.
3. If the extra run hours reported in this event is 40 or less and the file does not have the mark 'meter doubt', move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
4. If the hour meter was set back or replaced during the hire and the service plan is 'full', move to PARKED and add the mark 'shared cost'.
5. If the generator was moved to another site than agreed and this event is a 'phone call', move to PARKED. Exception: this rule does not apply if the service plan is 'full'.
6. If the file does not have the mark 'shared cost' and this event is a 'return slip', move to PARKED and add the mark 'meter doubt'.
7. If the hour meter was set back or replaced during the hire, move to PARKED. Exception: this rule does not apply if the cost named in this event is 900 EUR or less.
8. In every other case, move to PARKED and add the mark 'meter doubt'.

### State PARKED
1. If a power cut during the hire caused the customer a loss, move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the distance to the site in km is 250 or less.
2. If the extra run hours reported in this event is more than 120, move to COST SPLIT and add the mark 'meter doubt'.
3. If the cost named in this event is 3,500 EUR or less and the service plan is 'full', move to COST SPLIT and add the mark 'meter doubt'. Exception: this rule does not apply if this event is a 'workshop note'.
4. If a power cut during the hire caused the customer a loss and the service plan is 'full', move to COST SPLIT.
5. If the extra run hours reported in this event is 120 or less and this event is a 'meter reading', move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the number of generators on the job is 2 or less.
6. If the hour meter was set back or replaced during the hire, move to COST SPLIT.
7. If this event is a 'workshop note' and the service plan is 'standard', move to RETURNED and add the mark 'disputed'. Exception: this rule does not apply if the cost named in this event is more than 2,000 EUR.
8. In every other case, move to COST SPLIT.