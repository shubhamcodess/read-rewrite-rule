# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the extra run hours reported in this event is 120 or less and the agreed value of the hire job is more than 5,000 EUR, move to FUEL CHECK.
2. If the agreed value of the hire job is 16,000 EUR or less and someone on site swapped a part of the machine, move to PARKED.
3. In every other case, move to PARKED.

### State FUEL CHECK
1. If the generator was moved to another site than agreed and dirty or wrong fuel was found in the tank, move to RETURNED.
2. If the cost named in this event is more than 250 EUR and the distance to the site in km is 150 or less, move to RETURNED.
3. In every other case, move to PARKED.

### State PARKED
1. If the extra run hours reported in this event is more than 80, move to FUEL CHECK.
2. If the distance to the site in km is more than 250, stay in PARKED.
3. In every other case, stay in PARKED.