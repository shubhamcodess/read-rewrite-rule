# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the generator was moved to another site than agreed and a power cut during the hire caused the customer a loss, stay in RETURNED.
2. If the extra run hours reported in this event is 120 or less, move to WRITE-OFF REVIEW.
3. In every other case, move to PARKED.

### State WRITE-OFF REVIEW
1. If the fuel type is 'gas', stay in WRITE-OFF REVIEW.
2. If the hour meter was set back or replaced during the hire and this event is a 'meter reading', move to PARKED.
3. In every other case, move to PARKED.

### State PARKED
1. If this event is a 'phone call' and dirty or wrong fuel was found in the tank, move to WRITE-OFF REVIEW.
2. If a power cut during the hire caused the customer a loss and the number of generators on the job is more than 2, move to WRITE-OFF REVIEW.
3. In every other case, move to RETURNED.