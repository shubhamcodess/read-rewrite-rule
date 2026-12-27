# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the temperature logger was restarted during the trip and the declared value of the load is more than 10,000 EUR and the number of pallets is more than 5, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the file does not have the mark 'capped'.
2. If the file has the mark 'shared fault', stay in INTAKE and add the mark 'repeat claimant'.
3. If another company handled the goods on the way, move to ON HOLD and add the mark 'late notice' and remove the mark 'logger gap'. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
4. If this event is a 'inspection', move to VALUATION.
5. If the cover type is 'named-peril' and part of the damaged goods has already been sold on and the amount named in this event is more than 12,000 EUR, move to VALUATION. Exception: this rule does not apply if the transport lane is 'rail'.
6. If the months the shipper has been under contract is 24 or less and this event is a 'report' and the days since the previous event is 14 or less, move to ON HOLD and add the mark 'late notice' and remove the mark 'logger gap'.
7. If the temperature logger was restarted during the trip and the transport lane is 'sea', move to VALUATION. Exception: this rule does not apply if the days since the previous event is more than 7.
8. If part of the damaged goods has already been sold on and the number of pallets is 5 or less and the transport lane is 'air', move to RECOVERY and remove the mark 'late notice'.
9. If the amount named in this event is 8,000 EUR or less and the temperature logger was restarted during the trip, move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the transport lane is 'air'.
10. If the file has the mark 'repeat claimant' and the amount named in this event is more than 12,000 EUR, move to OFFER and add the mark 'shared fault'.
11. If the number of pallets is more than 5 and the file does not have the mark 'shared fault', move to RECOVERY and remove the mark 'late notice'. Exception: this rule does not apply if the receiver refused to take the goods.
12. If this event is a 'document', stay in INTAKE and add the mark 'repeat claimant'.
13. If another company handled the goods on the way and the file has the mark 'repeat claimant', move to OFFER and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is 6 or less.
14. If the declared value of the load is more than 60,000 EUR, stay in INTAKE and add the mark 'repeat claimant'.
15. If the file does not have the mark 'shared fault' and the number of pallets is 5 or less and the temperature logger was restarted during the trip, move to ON HOLD and add the mark 'late notice' and remove the mark 'logger gap'. Exception: this rule does not apply if the cover type is 'basic'.
16. In every other case, move to OFFER and add the mark 'shared fault'.

### State VALUATION
1. If the days since the previous event is more than 14 and the number of pallets is more than 12 and the file does not have the mark 'repeat claimant', move to ON HOLD and remove the mark 'capped'. Exception: this rule does not apply if the file has the mark 'late notice'.
2. If the days since the previous event is more than 7 and the file has the mark 'repeat claimant' and the file has the mark 'shared fault', move to RECOVERY.
3. If the file has the mark 'shared fault', move to INTAKE and add the mark 'late notice' and remove the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'document'.
4. If the number of pallets is more than 20, stay in VALUATION and add the mark 'late notice'.
5. If the temperature logger was restarted during the trip and another company handled the goods on the way, move to ON HOLD and remove the mark 'capped'. Exception: this rule does not apply if this event is a 'inspection'.
6. If the file has the mark 'capped', stay in VALUATION and add the mark 'late notice'.
7. If the file has the mark 'repeat claimant', move to RECOVERY. Exception: this rule does not apply if this event is a 'report'.
8. If the file has the mark 'late notice' and this event is a 'call', move to ON HOLD and remove the mark 'capped'.
9. If the temperature logger was restarted during the trip and the file does not have the mark 'logger gap', move to ON HOLD and remove the mark 'capped'. Exception: this rule does not apply if the file has the mark 'late notice'.
10. If this event is a 'call' and the receiver refused to take the goods, move to INTAKE and add the mark 'late notice' and remove the mark 'repeat claimant'.
11. If the amount named in this event is more than 4,000 EUR and the receiver refused to take the goods and the declared value of the load is more than 40,000 EUR, move to ON HOLD and remove the mark 'capped'. Exception: this rule does not apply if the file has the mark 'shared fault'.
12. If this event is a 'report' and the transport lane is 'air', move to RECOVERY.
13. If the file has the mark 'late notice' and the cover type is 'named-peril', stay in VALUATION and add the mark 'late notice'.
14. If the declared value of the load is more than 40,000 EUR and the days since the previous event is more than 3, move to RECOVERY.
15. If the declared value of the load is more than 25,000 EUR, move to RECOVERY. Exception: this rule does not apply if the file has the mark 'shared fault'.
16. In every other case, move to RECOVERY.

### State OFFER
1. If the amount named in this event is 8,000 EUR or less and this event is a 'call', stay in OFFER. Exception: this rule does not apply if part of the damaged goods has already been sold on.
2. If the receiver refused to take the goods and this event is a 'call' and the amount named in this event is 12,000 EUR or less, move to INTAKE and add the mark 'shared fault'.
3. If the months the shipper has been under contract is 24 or less and the file does not have the mark 'shared fault', move to INTAKE and add the mark 'shared fault'. Exception: this rule does not apply if the receiver refused to take the goods.
4. If another company handled the goods on the way and the declared value of the load is 60,000 EUR or less and the file does not have the mark 'repeat claimant', stay in OFFER.
5. If the declared value of the load is more than 40,000 EUR, move to RECOVERY. Exception: this rule does not apply if the file has the mark 'late notice'.
6. If the amount named in this event is more than 4,000 EUR and this event is a 'report', stay in OFFER.
7. If the receiver refused to take the goods, move to INTAKE and add the mark 'shared fault'. Exception: this rule does not apply if another company handled the goods on the way.
8. If this event is a 'document' and another company handled the goods on the way and the file has the mark 'late notice', move to VALUATION and add the mark 'capped'.
9. If the file does not have the mark 'capped' and this event is a 'call', move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the declared value of the load is more than 25,000 EUR.
10. If the receiver refused to take the goods, move to RECOVERY.
11. If the file has the mark 'logger gap', move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the cover type is 'extended'.
12. If the file has the mark 'late notice' and this event is a 'document' and the file does not have the mark 'logger gap', move to VALUATION and add the mark 'capped'.
13. If the file has the mark 'shared fault' and the file does not have the mark 'capped', move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the cover type is 'extended'.
14. If the months the shipper has been under contract is more than 6 and another company handled the goods on the way, move to VALUATION and add the mark 'capped'.
15. If part of the damaged goods has already been sold on and the cover type is 'named-peril', move to INTAKE and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'inspection'.
16. In every other case, move to VALUATION and add the mark 'capped'.

### State RECOVERY
1. If the receiver refused to take the goods, stay in RECOVERY. Exception: this rule does not apply if the temperature logger was restarted during the trip.
2. If the file does not have the mark 'late notice', stay in RECOVERY.
3. If the declared value of the load is 10,000 EUR or less, move to VALUATION and add the mark 'capped'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
4. If the amount named in this event is more than 1,500 EUR and the file does not have the mark 'capped' and the cover type is 'named-peril', move to VALUATION and add the mark 'capped'.
5. If the file does not have the mark 'logger gap', stay in RECOVERY. Exception: this rule does not apply if the receiver refused to take the goods.
6. If the amount named in this event is more than 8,000 EUR and this event is a 'document', move to ON HOLD and add the mark 'logger gap'.
7. If this event is a 'call', stay in RECOVERY. Exception: this rule does not apply if the file does not have the mark 'logger gap'.
8. If this event is a 'call' and the cargo group is 'fish', move to ON HOLD and add the mark 'logger gap'.
9. If the file has the mark 'late notice' and the number of pallets is more than 5, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if another company handled the goods on the way.
10. If the file has the mark 'repeat claimant' and the receiver refused to take the goods, stay in RECOVERY.
11. If the file does not have the mark 'repeat claimant' and the file does not have the mark 'capped', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the amount named in this event is 12,000 EUR or less.
12. If this event is a 'inspection', move to ON HOLD and add the mark 'logger gap'.
13. If the days since the previous event is 21 or less, move to ON HOLD and add the mark 'logger gap'.
14. If the file has the mark 'late notice', move to INTAKE and add the mark 'logger gap'.
15. In every other case, move to VALUATION and add the mark 'capped'.

### State ON HOLD
1. If the file has the mark 'repeat claimant' and another company handled the goods on the way, stay in ON HOLD and remove the mark 'repeat claimant'. Exception: this rule does not apply if this event is a 'call'.
2. If this event is a 'document' and the temperature logger was restarted during the trip, stay in ON HOLD and remove the mark 'repeat claimant'.
3. If the declared value of the load is more than 60,000 EUR and the number of pallets is 12 or less, move to RECOVERY. Exception: this rule does not apply if this event is a 'document'.
4. If the temperature logger was restarted during the trip, move to OFFER and add the mark 'late notice' and remove the mark 'repeat claimant'.
5. If the transport lane is 'sea' and this event is a 'document', move to RECOVERY. Exception: this rule does not apply if part of the damaged goods has already been sold on.
6. If part of the damaged goods has already been sold on and the file does not have the mark 'shared fault', move to RECOVERY.
7. If the file does not have the mark 'capped' and the file does not have the mark 'logger gap', move to VALUATION and add the mark 'shared fault'. Exception: this rule does not apply if this event is a 'call'.
8. If the declared value of the load is 40,000 EUR or less and the amount named in this event is 4,000 EUR or less, stay in ON HOLD and remove the mark 'repeat claimant'.
9. If the declared value of the load is more than 10,000 EUR and the file does not have the mark 'repeat claimant', move to RECOVERY. Exception: this rule does not apply if the file has the mark 'late notice'.
10. If the months the shipper has been under contract is 12 or less, stay in ON HOLD and remove the mark 'repeat claimant'.
11. If the months the shipper has been under contract is 24 or less, move to OFFER and add the mark 'late notice' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the number of pallets is more than 30.
12. If the receiver refused to take the goods and this event is a 'call' and the file does not have the mark 'logger gap', stay in ON HOLD and remove the mark 'repeat claimant'.
13. If the file has the mark 'late notice', move to RECOVERY.
14. In every other case, stay in ON HOLD and remove the mark 'repeat claimant'.