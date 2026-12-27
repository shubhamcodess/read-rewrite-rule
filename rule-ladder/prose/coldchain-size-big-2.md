# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file has the mark 'shared fault' and the file has the mark 'late notice', move to LIABILITY and add the mark 'shared fault'. Exception: this rule does not apply if the months the shipper has been under contract is 6 or less.
2. If another company handled the goods on the way and the door seal was found broken or cut on arrival, move to LIABILITY and add the mark 'shared fault'.
3. If the file does not have the mark 'repeat claimant', move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the file has the mark 'logger gap'.
4. If the months the shipper has been under contract is 6 or less and the days since the previous event is more than 7, move to COLD CHECK and add the mark 'late notice'.
5. If the receiver refused to take the goods and the amount named in this event is more than 4,000 EUR, move to EVIDENCE and add the mark 'shared fault'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
6. If the declared value of the load is more than 25,000 EUR and the door seal was found broken or cut on arrival, move to EVIDENCE and add the mark 'shared fault'.
7. If the days since the previous event is more than 14 and this event is a 'inspection', move to COLD CHECK and add the mark 'late notice'. Exception: this rule does not apply if the transport lane is 'sea'.
8. In every other case, move to COLD CHECK and add the mark 'late notice'.

### State EVIDENCE
1. If the file has the mark 'late notice' and the number of pallets is more than 20, move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if this event is a 'document'.
2. If the declared value of the load is more than 60,000 EUR and the file does not have the mark 'repeat claimant', move to ON HOLD and add the mark 'capped'.
3. If another company handled the goods on the way and the months the shipper has been under contract is more than 6, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the amount named in this event is 1,500 EUR or less.
4. If the number of pallets is 20 or less and the transport lane is 'air', move to SENIOR REVIEW and add the mark 'capped'.
5. If the amount named in this event is 1,500 EUR or less and the declared value of the load is 40,000 EUR or less, move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the receiver refused to take the goods.
6. If the file does not have the mark 'repeat claimant' and this event is a 'inspection', stay in EVIDENCE and add the mark 'late notice'.
7. If this event is a 'report' and the door seal was found broken or cut on arrival, move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the number of pallets is 20 or less.
8. In every other case, stay in EVIDENCE and add the mark 'late notice'.

### State COLD CHECK
1. If the days since the previous event is more than 14, move to SENIOR REVIEW and remove the mark 'repeat claimant'. Exception: this rule does not apply if the file has the mark 'logger gap'.
2. If the declared value of the load is 10,000 EUR or less and the cover type is 'named-peril', stay in COLD CHECK and remove the mark 'logger gap'.
3. If this event is a 'call' and the file has the mark 'capped', move to RECOVERY and add the mark 'late notice'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
4. If this event is a 'document' and the number of pallets is more than 20, move to VALUATION and add the mark 'repeat claimant'.
5. If another company handled the goods on the way and the file has the mark 'logger gap', move to RECOVERY and add the mark 'late notice'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
6. If the temperature logger was restarted during the trip and the declared value of the load is more than 40,000 EUR, stay in COLD CHECK and remove the mark 'logger gap'.
7. If the door seal was found broken or cut on arrival, move to SENIOR REVIEW and remove the mark 'repeat claimant'. Exception: this rule does not apply if the months the shipper has been under contract is 24 or less.
8. In every other case, move to RECOVERY and add the mark 'late notice'.

### State LIABILITY
1. If the temperature logger was restarted during the trip and the file has the mark 'capped', move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the cargo group is 'dairy'.
2. If the amount named in this event is 1,500 EUR or less and the declared value of the load is 10,000 EUR or less, stay in LIABILITY.
3. If this event is a 'call' and the temperature logger was restarted during the trip, stay in LIABILITY. Exception: this rule does not apply if the file does not have the mark 'late notice'.
4. If the number of pallets is 12 or less and the receiver refused to take the goods, move to OFFER.
5. If the declared value of the load is 25,000 EUR or less and the file has the mark 'capped', stay in LIABILITY. Exception: this rule does not apply if the file has the mark 'repeat claimant'.
6. If another company handled the goods on the way and the temperature logger was restarted during the trip, move to INTAKE and add the mark 'logger gap'.
7. If the door seal was found broken or cut on arrival and the amount named in this event is 4,000 EUR or less, move to INTAKE and add the mark 'logger gap'. Exception: this rule does not apply if the declared value of the load is 40,000 EUR or less.
8. In every other case, move to OFFER.

### State VALUATION
1. If the amount named in this event is 12,000 EUR or less, move to RECOVERY and add the mark 'capped'. Exception: this rule does not apply if the number of pallets is more than 5.
2. If another company handled the goods on the way and the file has the mark 'capped', move to COLD CHECK and add the mark 'logger gap' and remove the mark 'late notice'.
3. If the months the shipper has been under contract is 36 or less and the file has the mark 'shared fault', move to RECOVERY and add the mark 'capped'. Exception: this rule does not apply if the file has the mark 'capped'.
4. If the file has the mark 'shared fault' and the number of pallets is more than 30, move to LIABILITY and add the mark 'repeat claimant'.
5. If the file has the mark 'capped' and the temperature logger was restarted during the trip, move to RECOVERY and add the mark 'capped'. Exception: this rule does not apply if the file does not have the mark 'logger gap'.
6. If the file has the mark 'capped' and the receiver refused to take the goods, move to LIABILITY and add the mark 'repeat claimant'.
7. If the file has the mark 'shared fault' and the file has the mark 'late notice', move to LIABILITY and add the mark 'repeat claimant'. Exception: this rule does not apply if the declared value of the load is more than 10,000 EUR.
8. In every other case, move to LIABILITY and add the mark 'repeat claimant'.

### State SENIOR REVIEW
1. If the door seal was found broken or cut on arrival and the receiver refused to take the goods, move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if the declared value of the load is 10,000 EUR or less.
2. If the file has the mark 'repeat claimant' and the file has the mark 'shared fault', move to ON HOLD.
3. If this event is a 'report' and the cargo group is 'dairy', stay in SENIOR REVIEW and add the mark 'capped'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
4. If the amount named in this event is more than 12,000 EUR, move to ON HOLD.
5. If this event is a 'call', stay in SENIOR REVIEW and add the mark 'capped'. Exception: this rule does not apply if the days since the previous event is more than 14.
6. If the file does not have the mark 'capped' and the file has the mark 'logger gap', move to LIABILITY and add the mark 'capped'.
7. If the temperature logger was restarted during the trip and this event is a 'inspection', move to LIABILITY and add the mark 'capped'. Exception: this rule does not apply if the transport lane is 'air'.
8. In every other case, stay in SENIOR REVIEW and add the mark 'capped'.

### State OFFER
1. If the number of pallets is 12 or less and the days since the previous event is 3 or less, move to RECOVERY. Exception: this rule does not apply if the receiver refused to take the goods.
2. If this event is a 'inspection' and the file does not have the mark 'capped', move to LIABILITY and remove the mark 'late notice'.
3. If the number of pallets is more than 20, move to LIABILITY and remove the mark 'late notice'. Exception: this rule does not apply if this event is a 'inspection'.
4. If this event is a 'call' and the number of pallets is 20 or less, stay in OFFER.
5. If the file has the mark 'shared fault' and the cover type is 'basic', stay in OFFER. Exception: this rule does not apply if the file does not have the mark 'capped'.
6. If the cover type is 'extended' and the file has the mark 'late notice', move to SENIOR REVIEW and add the mark 'logger gap'.
7. If the file does not have the mark 'capped', stay in OFFER. Exception: this rule does not apply if the temperature logger was restarted during the trip.
8. In every other case, move to SENIOR REVIEW and add the mark 'logger gap'.

### State RECOVERY
1. If the door seal was found broken or cut on arrival and the days since the previous event is 14 or less, move to OFFER. Exception: this rule does not apply if another company handled the goods on the way.
2. If the amount named in this event is more than 8,000 EUR and this event is a 'report', move to VALUATION.
3. If the temperature logger was restarted during the trip and the cover type is 'extended', move to EVIDENCE and add the mark 'shared fault' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the months the shipper has been under contract is more than 12.
4. If the declared value of the load is more than 40,000 EUR, move to EVIDENCE and add the mark 'shared fault' and remove the mark 'repeat claimant'.
5. If the temperature logger was restarted during the trip, move to SENIOR REVIEW. Exception: this rule does not apply if the declared value of the load is 10,000 EUR or less.
6. If the door seal was found broken or cut on arrival, move to SENIOR REVIEW.
7. If the file has the mark 'logger gap' and the file does not have the mark 'capped', move to VALUATION. Exception: this rule does not apply if another company handled the goods on the way.
8. In every other case, move to VALUATION.

### State ON HOLD
1. If the declared value of the load is more than 10,000 EUR and the file has the mark 'shared fault', move to EVIDENCE and add the mark 'logger gap'. Exception: this rule does not apply if the door seal was found broken or cut on arrival.
2. If the receiver refused to take the goods, move to INTAKE.
3. If the transport lane is 'air', move to VALUATION. Exception: this rule does not apply if the declared value of the load is 40,000 EUR or less.
4. If the cover type is 'named-peril' and another company handled the goods on the way, move to VALUATION.
5. If the file has the mark 'logger gap', move to RECOVERY and add the mark 'capped' and remove the mark 'repeat claimant'. Exception: this rule does not apply if the cargo group is 'vaccines'.
6. If the file has the mark 'shared fault' and the cover type is 'named-peril', move to INTAKE.
7. If the file has the mark 'capped', move to INTAKE. Exception: this rule does not apply if the days since the previous event is more than 14.
8. In every other case, move to RECOVERY and add the mark 'capped' and remove the mark 'repeat claimant'.