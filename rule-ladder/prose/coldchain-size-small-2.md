# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the number of pallets is more than 5, move to RECOVERY and add the mark 'late notice'. Exception: this rule does not apply if the receiver refused to take the goods.
2. If the cover type is 'named-peril' and the months the shipper has been under contract is 24 or less, move to ON HOLD and add the mark 'repeat claimant'.
3. If the file has the mark 'logger gap', stay in INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is 5 or less.
4. If the receiver refused to take the goods and the number of pallets is 20 or less, stay in INTAKE and add the mark 'logger gap'.
5. If the number of pallets is 5 or less and this event is a 'call', move to RECOVERY and add the mark 'shared fault'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
6. If the file has the mark 'logger gap' and the declared value of the load is 25,000 EUR or less, move to RECOVERY and add the mark 'late notice'.
7. If part of the damaged goods has already been sold on and this event is a 'inspection', move to RECOVERY and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
8. In every other case, move to ON HOLD and add the mark 'repeat claimant'.

### State RECOVERY
1. If this event is a 'call' and the door seal was found broken or cut on arrival, move to INTAKE. Exception: this rule does not apply if the file has the mark 'shared fault'.
2. If the months the shipper has been under contract is 36 or less and the temperature logger was restarted during the trip, move to ON HOLD and add the mark 'shared fault'.
3. If the declared value of the load is 40,000 EUR or less and the number of pallets is 20 or less, move to INTAKE. Exception: this rule does not apply if the temperature logger was restarted during the trip.
4. If the months the shipper has been under contract is 24 or less and this event is a 'call', stay in RECOVERY and add the mark 'capped'.
5. If the receiver refused to take the goods and the cargo group is 'dairy', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the days since the previous event is more than 21.
6. If this event is a 'document' and the number of pallets is more than 30, stay in RECOVERY and add the mark 'capped'.
7. If the file has the mark 'logger gap', move to INTAKE. Exception: this rule does not apply if the transport lane is 'road'.
8. In every other case, move to INTAKE and add the mark 'logger gap'.

### State ON HOLD
1. If the days since the previous event is more than 3 and this event is a 'call', stay in ON HOLD and remove the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is 12 or less.
2. If the number of pallets is 30 or less and the receiver refused to take the goods, move to INTAKE and add the mark 'repeat claimant' and remove the mark 'logger gap'.
3. If this event is a 'document', move to INTAKE and add the mark 'repeat claimant' and remove the mark 'logger gap'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
4. If the temperature logger was restarted during the trip and the cargo group is 'vaccines', stay in ON HOLD and remove the mark 'shared fault'.
5. If the declared value of the load is more than 10,000 EUR and the file does not have the mark 'capped', move to RECOVERY. Exception: this rule does not apply if this event is a 'call'.
6. If the file does not have the mark 'late notice' and the declared value of the load is 40,000 EUR or less, move to RECOVERY.
7. If the temperature logger was restarted during the trip, move to RECOVERY. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
8. In every other case, move to INTAKE.