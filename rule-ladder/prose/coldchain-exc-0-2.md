# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the number of pallets is 12 or less and the amount named in this event is more than 4,000 EUR, move to ON HOLD and add the mark 'late notice' and remove the mark 'shared fault'.
2. If the file has the mark 'logger gap' and the temperature logger was restarted during the trip, move to RECOVERY and add the mark 'late notice'.
3. If the cargo group is 'flowers' and the declared value of the load is more than 60,000 EUR, move to ON HOLD and add the mark 'late notice' and remove the mark 'shared fault'.
4. If the file has the mark 'capped' and the temperature logger was restarted during the trip, stay in INTAKE.
5. If the cover type is 'extended' and the cargo group is 'vaccines', stay in INTAKE.
6. If the file has the mark 'shared fault', stay in INTAKE.
7. If the file has the mark 'capped', move to RECOVERY and add the mark 'late notice'.
8. In every other case, move to COLD CHECK.

### State COLD CHECK
1. If the file has the mark 'late notice' and part of the damaged goods has already been sold on, stay in COLD CHECK and add the mark 'logger gap'.
2. If the temperature logger was restarted during the trip and the driver was told about the cold problem before unloading, move to RECOVERY and add the mark 'shared fault'.
3. If the temperature logger was restarted during the trip and the file does not have the mark 'repeat claimant', stay in COLD CHECK and add the mark 'logger gap'.
4. If the days since the previous event is more than 7 and the file does not have the mark 'logger gap', move to LIABILITY.
5. If the file does not have the mark 'capped' and the months the shipper has been under contract is 24 or less, move to RECOVERY and add the mark 'shared fault'.
6. If the declared value of the load is 10,000 EUR or less and the file does not have the mark 'capped', move to LIABILITY.
7. If this event is a 'document' and the transport lane is 'road', stay in COLD CHECK and add the mark 'logger gap'.
8. In every other case, move to INTAKE and add the mark 'logger gap'.

### State LIABILITY
1. If the file has the mark 'late notice' and the receiver refused to take the goods, move to COLD CHECK.
2. If the file does not have the mark 'late notice' and this event is a 'call', move to INTAKE and add the mark 'capped'.
3. If the temperature logger was restarted during the trip and the months the shipper has been under contract is 24 or less, move to COLD CHECK.
4. If the cover type is 'extended', stay in LIABILITY and add the mark 'late notice'.
5. If the driver was told about the cold problem before unloading and the file does not have the mark 'logger gap', move to RECOVERY.
6. If the number of pallets is more than 12, move to INTAKE and add the mark 'capped'.
7. If the months the shipper has been under contract is more than 24 and the file does not have the mark 'shared fault', move to RECOVERY.
8. In every other case, move to COLD CHECK.

### State RECOVERY
1. If the number of pallets is more than 5 and the months the shipper has been under contract is 6 or less, move to ON HOLD and add the mark 'late notice'.
2. If the transport lane is 'sea', move to ON HOLD and add the mark 'late notice'.
3. If the transport lane is 'rail' and the declared value of the load is 10,000 EUR or less, stay in RECOVERY and add the mark 'late notice'.
4. If the declared value of the load is 40,000 EUR or less, stay in RECOVERY and add the mark 'late notice'.
5. If the file has the mark 'logger gap', move to ON HOLD and add the mark 'late notice'.
6. If the file does not have the mark 'logger gap' and this event is a 'report', move to ON HOLD and add the mark 'late notice'.
7. If the days since the previous event is 7 or less and the declared value of the load is more than 25,000 EUR, move to INTAKE and add the mark 'capped'.
8. In every other case, move to ON HOLD and add the mark 'late notice'.

### State ON HOLD
1. If the months the shipper has been under contract is more than 24, move to LIABILITY.
2. If the file does not have the mark 'shared fault' and the months the shipper has been under contract is 6 or less, move to RECOVERY.
3. If this event is a 'inspection' and the file does not have the mark 'repeat claimant', move to LIABILITY.
4. If the amount named in this event is 8,000 EUR or less, move to RECOVERY.
5. If the file does not have the mark 'repeat claimant' and the months the shipper has been under contract is 12 or less, move to RECOVERY.
6. If the declared value of the load is more than 40,000 EUR and this event is a 'call', move to LIABILITY.
7. If the declared value of the load is 40,000 EUR or less and the days since the previous event is 21 or less, move to RECOVERY.
8. In every other case, move to RECOVERY.