# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If this event is a 'call' and the days since the previous event is 14 or less, move to ON HOLD. Exception: this rule does not apply if the months the shipper has been under contract is 24 or less.
2. If the months the shipper has been under contract is 12 or less and the transport lane is 'sea', move to ON HOLD.
3. If the receiver refused to take the goods and the amount named in this event is more than 4,000 EUR, move to ON HOLD. Exception: this rule does not apply if this event is a 'inspection'.
4. If the cargo group is 'vaccines' and this event is a 'report', stay in INTAKE.
5. If the cover type is 'basic', stay in INTAKE. Exception: this rule does not apply if the days since the previous event is 14 or less.
6. If the number of pallets is 20 or less and another company handled the goods on the way, stay in INTAKE.
7. If the cover type is 'basic', stay in INTAKE. Exception: this rule does not apply if the temperature logger was restarted during the trip.
8. In every other case, move to LIABILITY.

### State EVIDENCE
1. If the declared value of the load is 25,000 EUR or less and the cover type is 'named-peril', move to RECOVERY. Exception: this rule does not apply if this event is a 'call'.
2. If the months the shipper has been under contract is 24 or less and the declared value of the load is 10,000 EUR or less, move to RECOVERY.
3. If the number of pallets is more than 30, move to RECOVERY. Exception: this rule does not apply if the receiver refused to take the goods.
4. If the number of pallets is 12 or less and this event is a 'report', move to RECOVERY.
5. If the driver was told about the cold problem before unloading and the number of pallets is more than 5, stay in EVIDENCE. Exception: this rule does not apply if another company handled the goods on the way.
6. If the temperature logger was restarted during the trip, move to LIABILITY.
7. If the driver was told about the cold problem before unloading and another company handled the goods on the way, move to RECOVERY. Exception: this rule does not apply if the transport lane is 'air'.
8. In every other case, move to LIABILITY.

### State LIABILITY
1. If this event is a 'inspection' and the days since the previous event is 14 or less, move to INTAKE. Exception: this rule does not apply if the months the shipper has been under contract is more than 36.
2. If the temperature logger was restarted during the trip, move to INTAKE.
3. If another company handled the goods on the way and the transport lane is 'rail', move to ON HOLD. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
4. If the receiver refused to take the goods, move to RECOVERY.
5. If the amount named in this event is 8,000 EUR or less and the months the shipper has been under contract is more than 24, move to RECOVERY. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
6. If the number of pallets is 30 or less, move to RECOVERY.
7. If the days since the previous event is 7 or less, move to RECOVERY. Exception: this rule does not apply if this event is a 'report'.
8. In every other case, stay in LIABILITY.

### State RECOVERY
1. If the cargo group is 'flowers' and the number of pallets is more than 30, move to EVIDENCE. Exception: this rule does not apply if the amount named in this event is 1,500 EUR or less.
2. If the temperature logger was restarted during the trip and another company handled the goods on the way, move to EVIDENCE.
3. If the declared value of the load is 60,000 EUR or less and this event is a 'document', move to LIABILITY. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less.
4. If the temperature logger was restarted during the trip, move to ON HOLD.
5. If the amount named in this event is 1,500 EUR or less, move to ON HOLD. Exception: this rule does not apply if the declared value of the load is 40,000 EUR or less.
6. If the declared value of the load is 60,000 EUR or less, move to ON HOLD.
7. If the days since the previous event is more than 3 and the months the shipper has been under contract is more than 36, move to LIABILITY. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less.
8. In every other case, move to EVIDENCE.

### State ON HOLD
1. If the months the shipper has been under contract is more than 24 and the receiver refused to take the goods, move to LIABILITY. Exception: this rule does not apply if the number of pallets is 12 or less.
2. If this event is a 'document', move to RECOVERY.
3. If this event is a 'report' and the temperature logger was restarted during the trip, stay in ON HOLD. Exception: this rule does not apply if the number of pallets is more than 5.
4. If another company handled the goods on the way and the days since the previous event is more than 21, stay in ON HOLD.
5. If the days since the previous event is more than 3, move to LIABILITY. Exception: this rule does not apply if the receiver refused to take the goods.
6. If this event is a 'call', stay in ON HOLD.
7. If the receiver refused to take the goods and the number of pallets is 30 or less, move to LIABILITY. Exception: this rule does not apply if this event is a 'report'.
8. In every other case, stay in ON HOLD.