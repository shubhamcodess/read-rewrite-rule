You get one method to write, in plain Java 17, no libraries outside java.*:

public final class Rules {
  // fields: names below. events: in order; numbers are Integer, facts are Boolean, "kind" is String.
  // returns: final state, then "|", then the marks in alphabetical order joined with ","   e.g. "ON HOLD|capped,late notice" or "INTAKE|"
  public static String run(java.util.Map<String,Object> fields, java.util.List<java.util.Map<String,Object>> events)
}
fields keys: "declared_value" (declared value of the load), "pallets" (number of pallets), "contract_months" (months the shipper has been under contract), "lane" (transport lane), "cover" (cover type), "cargo" (cargo group)
event keys: "kind", "amount" (amount named in this event), "gap_days" (days since the previous event), "driver_warned" (true if: the driver was told about the cold problem before unloading), "logger_reset" (true if: the temperature logger was restarted during the trip), "seal_broken" (true if: the door seal was found broken or cut on arrival), "third_party" (true if: another company handled the goods on the way)

# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the file has the mark 'late notice' and the months the shipper has been under contract is more than 12, stay in INTAKE and add the mark 'capped'. Exception: this rule does not apply if the transport lane is 'air'.
2. If another company handled the goods on the way, move to RECOVERY and add the mark 'repeat claimant' and remove the mark 'shared fault'.
3. If the file does not have the mark 'late notice', move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if this event is a 'call'.
4. If the file does not have the mark 'shared fault' and this event is a 'report', move to RECOVERY and add the mark 'repeat claimant' and remove the mark 'shared fault'.
5. If the driver was told about the cold problem before unloading and this event is a 'inspection', move to ON HOLD and add the mark 'logger gap'. Exception: this rule does not apply if the number of pallets is 20 or less.
6. If the file has the mark 'late notice' and the cargo group is 'fish', move to ON HOLD and add the mark 'logger gap'.
7. If the driver was told about the cold problem before unloading and the number of pallets is more than 30, move to RECOVERY and add the mark 'repeat claimant' and remove the mark 'shared fault'. Exception: this rule does not apply if the cover type is 'extended'.
8. In every other case, move to VALUATION and add the mark 'capped'.

### State LIABILITY
1. If the cargo group is 'dairy' and the file has the mark 'repeat claimant', move to RECOVERY and add the mark 'late notice'. Exception: this rule does not apply if the amount named in this event is more than 8,000 EUR.
2. If the file has the mark 'repeat claimant' and this event is a 'inspection', move to INTAKE and add the mark 'repeat claimant'.
3. If the transport lane is 'road', move to ON HOLD and add the mark 'capped'. Exception: this rule does not apply if the months the shipper has been under contract is 12 or less.
4. If the temperature logger was restarted during the trip and the number of pallets is more than 30, move to INTAKE and add the mark 'repeat claimant'.
5. If the temperature logger was restarted during the trip, stay in LIABILITY. Exception: this rule does not apply if the file has the mark 'late notice'.
6. If the file has the mark 'late notice', move to INTAKE and add the mark 'repeat claimant'.
7. If the door seal was found broken or cut on arrival and this event is a 'report', stay in LIABILITY. Exception: this rule does not apply if the file does not have the mark 'repeat claimant'.
8. In every other case, move to ON HOLD and add the mark 'capped'.

### State VALUATION
1. If the months the shipper has been under contract is more than 24 and the cover type is 'basic', move to INTAKE. Exception: this rule does not apply if the file has the mark 'logger gap'.
2. If this event is a 'call' and the file does not have the mark 'logger gap', move to INTAKE.
3. If the file has the mark 'late notice' and the temperature logger was restarted during the trip, move to RECOVERY. Exception: this rule does not apply if another company handled the goods on the way.
4. If the amount named in this event is 4,000 EUR or less and this event is a 'inspection', move to RECOVERY.
5. If the file has the mark 'capped' and the declared value of the load is 60,000 EUR or less, move to RECOVERY. Exception: this rule does not apply if the months the shipper has been under contract is 24 or less.
6. If another company handled the goods on the way and the months the shipper has been under contract is more than 24, move to INTAKE.
7. If the file does not have the mark 'logger gap' and the days since the previous event is 7 or less, move to INTAKE. Exception: this rule does not apply if the months the shipper has been under contract is more than 24.
8. In every other case, stay in VALUATION and add the mark 'logger gap'.

### State RECOVERY
1. If the file has the mark 'logger gap', move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if the temperature logger was restarted during the trip.
2. If the declared value of the load is more than 40,000 EUR and this event is a 'call', stay in RECOVERY and add the mark 'logger gap'.
3. If the file does not have the mark 'logger gap', move to VALUATION. Exception: this rule does not apply if the cover type is 'extended'.
4. If the file does not have the mark 'late notice' and the transport lane is 'sea', move to LIABILITY and add the mark 'late notice' and remove the mark 'capped'.
5. If the declared value of the load is more than 40,000 EUR and the file does not have the mark 'late notice', move to INTAKE and add the mark 'late notice'. Exception: this rule does not apply if another company handled the goods on the way.
6. If the cargo group is 'vaccines', move to LIABILITY and add the mark 'late notice' and remove the mark 'capped'.
7. If the door seal was found broken or cut on arrival, move to VALUATION. Exception: this rule does not apply if the file does not have the mark 'late notice'.
8. In every other case, move to LIABILITY and add the mark 'late notice' and remove the mark 'capped'.

### State ON HOLD
1. If the temperature logger was restarted during the trip, move to LIABILITY. Exception: this rule does not apply if the file has the mark 'late notice'.
2. If the transport lane is 'air' and another company handled the goods on the way, stay in ON HOLD.
3. If the file does not have the mark 'logger gap' and the file has the mark 'repeat claimant', move to RECOVERY and add the mark 'logger gap' and remove the mark 'late notice'. Exception: this rule does not apply if the number of pallets is more than 20.
4. If the file has the mark 'capped' and the cover type is 'extended', stay in ON HOLD.
5. If the months the shipper has been under contract is more than 36, stay in ON HOLD. Exception: this rule does not apply if the declared value of the load is more than 40,000 EUR.
6. If the months the shipper has been under contract is more than 36, move to LIABILITY.
7. If this event is a 'call', move to RECOVERY and add the mark 'logger gap' and remove the mark 'late notice'. Exception: this rule does not apply if the declared value of the load is more than 40,000 EUR.
8. In every other case, move to RECOVERY and add the mark 'logger gap' and remove the mark 'late notice'.