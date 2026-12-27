# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If this event is a 'call' and the file has the mark 'repeat claimant', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if part of the damaged goods has already been sold on.
2. If the driver was told about the cold problem before unloading, move to ON HOLD and add the mark 'capped'.
3. If the file does not have the mark 'capped', move to OFFER and remove the mark 'capped'. Exception: this rule does not apply if part of the damaged goods has already been sold on.
4. If the cargo group is 'vaccines', move to ON HOLD and add the mark 'capped'.
5. If the temperature logger was restarted during the trip and the file has the mark 'shared fault' and the amount named in this event is more than 12,000 EUR, move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'inspection'.
6. If the file does not have the mark 'shared fault', move to VALUATION and add the mark 'shared fault'.
7. If the amount named in this event is 8,000 EUR or less, move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
8. If this event is a 'report' and the file has the mark 'capped', stay in INTAKE.
9. If another company handled the goods on the way and the cargo group is 'flowers' and part of the damaged goods has already been sold on, move to RECOVERY. Exception: this rule does not apply if the cover type is 'named-peril'.
10. If the cargo group is 'fish', move to RECOVERY.
11. If the declared value of the load is 25,000 EUR or less, move to OFFER and remove the mark 'capped'. Exception: this rule does not apply if another company handled the goods on the way.
12. If the number of pallets is more than 20 and the file does not have the mark 'repeat claimant', move to ON HOLD and add the mark 'capped'.
13. If the temperature logger was restarted during the trip and the days since the previous event is more than 21, move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the file does not have the mark 'capped'.
14. If the file does not have the mark 'repeat claimant', move to OFFER and remove the mark 'capped'.
15. If the file has the mark 'capped' and part of the damaged goods has already been sold on, stay in INTAKE. Exception: this rule does not apply if the temperature logger was restarted during the trip.
16. In every other case, move to VALUATION and add the mark 'shared fault'.

### State VALUATION
1. If another company handled the goods on the way, move to RECOVERY. Exception: this rule does not apply if the file has the mark 'capped'.
2. If part of the damaged goods has already been sold on and the number of pallets is more than 12, move to INTAKE.
3. If the file has the mark 'repeat claimant', move to RECOVERY. Exception: this rule does not apply if the declared value of the load is more than 60,000 EUR.
4. If the declared value of the load is 10,000 EUR or less and the file has the mark 'capped', move to ON HOLD and add the mark 'capped'.
5. If the cargo group is 'dairy' and another company handled the goods on the way, move to RECOVERY. Exception: this rule does not apply if part of the damaged goods has already been sold on.
6. If this event is a 'call', move to ON HOLD and add the mark 'capped'.
7. If the cargo group is 'fish' and the days since the previous event is 14 or less, move to RECOVERY. Exception: this rule does not apply if this event is a 'document'.
8. If the cover type is 'named-peril' and the driver was told about the cold problem before unloading, move to INTAKE.
9. If the declared value of the load is more than 40,000 EUR and the driver was told about the cold problem before unloading and the months the shipper has been under contract is more than 6, move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'capped'.
10. If part of the damaged goods has already been sold on and the file has the mark 'shared fault' and another company handled the goods on the way, move to OFFER and add the mark 'late notice'.
11. If this event is a 'document' and the file has the mark 'repeat claimant' and the number of pallets is more than 12, stay in VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the transport lane is 'sea'.
12. If the days since the previous event is more than 3 and the temperature logger was restarted during the trip and another company handled the goods on the way, stay in VALUATION and add the mark 'shared fault'.
13. If this event is a 'document', move to INTAKE. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
14. If the file does not have the mark 'late notice' and the file does not have the mark 'capped', stay in VALUATION and add the mark 'shared fault'.
15. If the cover type is 'basic' and the file does not have the mark 'repeat claimant', move to RECOVERY. Exception: this rule does not apply if the driver was told about the cold problem before unloading.
16. In every other case, stay in VALUATION and add the mark 'shared fault'.

### State OFFER
1. If this event is a 'inspection', move to RECOVERY. Exception: this rule does not apply if the number of pallets is 12 or less.
2. If the cover type is 'extended', move to ON HOLD and add the mark 'shared fault'.
3. If this event is a 'inspection', move to ON HOLD and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'shared fault'.
4. If another company handled the goods on the way, move to VALUATION and add the mark 'shared fault'.
5. If the file has the mark 'capped' and this event is a 'call', move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the transport lane is 'rail'.
6. If the declared value of the load is more than 25,000 EUR, stay in OFFER and add the mark 'repeat claimant'.
7. If this event is a 'call' and the temperature logger was restarted during the trip, move to RECOVERY. Exception: this rule does not apply if the file has the mark 'capped'.
8. If part of the damaged goods has already been sold on and the declared value of the load is 40,000 EUR or less, stay in OFFER and add the mark 'repeat claimant'.
9. If this event is a 'report' and the file does not have the mark 'capped', stay in OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the months the shipper has been under contract is 36 or less.
10. If this event is a 'inspection' and the months the shipper has been under contract is more than 6, move to RECOVERY.
11. If the driver was told about the cold problem before unloading and this event is a 'report' and the file has the mark 'capped', move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the number of pallets is 20 or less.
12. If the driver was told about the cold problem before unloading and the number of pallets is more than 30, move to INTAKE.
13. If the file does not have the mark 'late notice' and the file does not have the mark 'capped', move to INTAKE. Exception: this rule does not apply if the amount named in this event is 4,000 EUR or less.
14. If the days since the previous event is more than 21 and the number of pallets is 12 or less, move to RECOVERY.
15. If the driver was told about the cold problem before unloading and the declared value of the load is 10,000 EUR or less, move to INTAKE. Exception: this rule does not apply if the file does not have the mark 'capped'.
16. In every other case, stay in OFFER and add the mark 'repeat claimant'.

### State RECOVERY
1. If the cargo group is 'dairy' and the months the shipper has been under contract is more than 6 and this event is a 'report', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'shared fault'.
2. If the driver was told about the cold problem before unloading and the file does not have the mark 'late notice' and the file has the mark 'capped', move to OFFER and add the mark 'repeat claimant'.
3. If the file has the mark 'capped' and the transport lane is 'road' and the file has the mark 'repeat claimant', stay in RECOVERY. Exception: this rule does not apply if this event is a 'inspection'.
4. If the file does not have the mark 'logger gap' and the file has the mark 'capped', move to OFFER and add the mark 'repeat claimant'.
5. If the driver was told about the cold problem before unloading and the months the shipper has been under contract is more than 6 and part of the damaged goods has already been sold on, stay in RECOVERY. Exception: this rule does not apply if the declared value of the load is 40,000 EUR or less.
6. If this event is a 'report' and the transport lane is 'road', move to INTAKE and add the mark 'capped'.
7. If the file has the mark 'shared fault', move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if part of the damaged goods has already been sold on.
8. If another company handled the goods on the way, move to INTAKE and add the mark 'capped'.
9. If the months the shipper has been under contract is more than 24 and the driver was told about the cold problem before unloading, stay in RECOVERY. Exception: this rule does not apply if this event is a 'inspection'.
10. If the cover type is 'named-peril' and the file does not have the mark 'logger gap', move to OFFER and add the mark 'repeat claimant'.
11. If the transport lane is 'rail', stay in RECOVERY. Exception: this rule does not apply if the temperature logger was restarted during the trip.
12. If the temperature logger was restarted during the trip and the amount named in this event is 8,000 EUR or less, stay in RECOVERY.
13. If the file does not have the mark 'logger gap' and this event is a 'document', stay in RECOVERY. Exception: this rule does not apply if the temperature logger was restarted during the trip.
14. If this event is a 'document', move to INTAKE and add the mark 'capped'.
15. If the file does not have the mark 'late notice' and the months the shipper has been under contract is 36 or less, move to INTAKE and add the mark 'capped'. Exception: this rule does not apply if the days since the previous event is 7 or less.
16. In every other case, move to OFFER and add the mark 'repeat claimant'.

### State ON HOLD
1. If the transport lane is 'road' and the file does not have the mark 'logger gap', move to RECOVERY and remove the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'capped'.
2. If the number of pallets is more than 12, move to OFFER and add the mark 'repeat claimant'.
3. If the driver was told about the cold problem before unloading, move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'shared fault'.
4. If the file has the mark 'capped' and the temperature logger was restarted during the trip, move to VALUATION and add the mark 'shared fault'.
5. If this event is a 'call' and part of the damaged goods has already been sold on, stay in ON HOLD and add the mark 'shared fault' and remove the mark 'late notice'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
6. If the file does not have the mark 'repeat claimant' and the number of pallets is more than 5, stay in ON HOLD and add the mark 'shared fault' and remove the mark 'late notice'.
7. If the file has the mark 'shared fault' and another company handled the goods on the way and the months the shipper has been under contract is more than 36, move to RECOVERY and remove the mark 'logger gap'.
8. If the months the shipper has been under contract is 36 or less and this event is a 'inspection', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the cargo group is 'vaccines'.
9. If part of the damaged goods has already been sold on, move to VALUATION and add the mark 'shared fault'.
10. If the driver was told about the cold problem before unloading and the declared value of the load is more than 10,000 EUR and the amount named in this event is more than 1,500 EUR, move to RECOVERY and remove the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
11. If this event is a 'call' and the file has the mark 'shared fault', move to VALUATION and add the mark 'shared fault'.
12. If the cargo group is 'dairy', move to OFFER and add the mark 'repeat claimant'. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less.
13. If another company handled the goods on the way and the transport lane is 'air', move to OFFER and add the mark 'repeat claimant'.
14. If the months the shipper has been under contract is more than 36, move to VALUATION and add the mark 'shared fault'.
15. In every other case, move to RECOVERY and remove the mark 'logger gap'.