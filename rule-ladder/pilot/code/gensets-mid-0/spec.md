You get one method to write, in plain Java 17, no libraries outside java.*:

public final class Rules {
  // fields: names below. events: in order; numbers are Integer, facts are Boolean, "kind" is String.
  // returns: final state, then "|", then the marks in alphabetical order joined with ","   e.g. "ON HOLD|capped,late notice" or "INTAKE|"
  public static String run(java.util.Map<String,Object> fields, java.util.List<java.util.Map<String,Object>> events)
}
fields keys: "job_value" (agreed value of the hire job), "units" (number of generators on the job), "site_km" (distance to the site in km), "customer" (customer group), "plan" (service plan), "fuel" (fuel type)
event keys: "kind", "cost" (cost named in this event), "run_hours" (extra run hours reported in this event), "customer_accepts" (true if: the customer agrees to pay for the damage), "meter_reset" (true if: the hour meter was set back or replaced during the hire), "moved_site" (true if: the generator was moved to another site than agreed), "tank_dirty" (true if: dirty or wrong fuel was found in the tank)

# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the fuel type is 'gas', move to COST SPLIT and add the mark 'shared cost'. Exception: this rule does not apply if the file has the mark 'shared cost'.
2. If the service plan is 'full', move to PARKED and add the mark 'meter doubt'.
3. If the file does not have the mark 'meter doubt' and the cost named in this event is 3,500 EUR or less, stay in RETURNED. Exception: this rule does not apply if dirty or wrong fuel was found in the tank.
4. If the file has the mark 'key customer', move to PARKED and add the mark 'meter doubt'.
5. If the customer group is 'hospital' and the generator was moved to another site than agreed, move to PARKED and add the mark 'meter doubt'. Exception: this rule does not apply if the agreed value of the hire job is more than 5,000 EUR.
6. If the agreed value of the hire job is more than 1,500 EUR and the file has the mark 'meter doubt', move to FUEL CHECK.
7. If the agreed value of the hire job is 1,500 EUR or less and the file does not have the mark 'shared cost', move to FUEL CHECK. Exception: this rule does not apply if the extra run hours reported in this event is 120 or less.
8. In every other case, move to PARKED and add the mark 'meter doubt'.

### State FUEL CHECK
1. If the customer group is 'builder', move to PARKED and add the mark 'key customer'. Exception: this rule does not apply if the hour meter was set back or replaced during the hire.
2. If the distance to the site in km is more than 250 and the file has the mark 'shared cost', stay in FUEL CHECK and add the mark 'shared cost'.
3. If the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if this event is a 'meter reading'.
4. If dirty or wrong fuel was found in the tank and the number of generators on the job is 11 or less, stay in FUEL CHECK and add the mark 'shared cost'.
5. If the file has the mark 'deposit kept', move to METER REVIEW and add the mark 'deposit kept'. Exception: this rule does not apply if the extra run hours reported in this event is more than 80.
6. If the number of generators on the job is 7 or less, move to METER REVIEW and add the mark 'deposit kept'.
7. If the file does not have the mark 'disputed' and the generator was moved to another site than agreed, stay in FUEL CHECK and add the mark 'shared cost'. Exception: this rule does not apply if the extra run hours reported in this event is 10 or less.
8. In every other case, stay in FUEL CHECK and add the mark 'shared cost'.

### State METER REVIEW
1. If the distance to the site in km is 80 or less and the agreed value of the hire job is 5,000 EUR or less, stay in METER REVIEW. Exception: this rule does not apply if the file has the mark 'deposit kept'.
2. If the distance to the site in km is more than 250, move to COST SPLIT and add the mark 'disputed' and remove the mark 'deposit kept'.
3. If the cost named in this event is more than 900 EUR, stay in METER REVIEW. Exception: this rule does not apply if the service plan is 'standard'.
4. If the number of generators on the job is 11 or less, move to COST SPLIT and add the mark 'disputed' and remove the mark 'deposit kept'.
5. If the number of generators on the job is more than 4 and the customer agrees to pay for the damage, move to PARKED. Exception: this rule does not apply if this event is a 'workshop note'.
6. If the distance to the site in km is 250 or less and the agreed value of the hire job is 1,500 EUR or less, move to COST SPLIT and add the mark 'disputed' and remove the mark 'deposit kept'.
7. If dirty or wrong fuel was found in the tank and the distance to the site in km is more than 150, move to PARKED. Exception: this rule does not apply if this event is a 'return slip'.
8. In every other case, move to PARKED.

### State COST SPLIT
1. If the distance to the site in km is more than 150 and the number of generators on the job is more than 2, move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the customer group is 'festival'.
2. If this event is a 'meter reading' and the agreed value of the hire job is more than 16,000 EUR, move to FUEL CHECK.
3. If the customer agrees to pay for the damage, move to PARKED and add the mark 'deposit kept'. Exception: this rule does not apply if the fuel type is 'gas'.
4. If the file has the mark 'shared cost', stay in COST SPLIT and add the mark 'deposit kept'.
5. If the file has the mark 'meter doubt', stay in COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the generator was moved to another site than agreed.
6. If the number of generators on the job is 2 or less and the file has the mark 'deposit kept', move to METER REVIEW and add the mark 'key customer'.
7. If the fuel type is 'HVO', stay in COST SPLIT and add the mark 'deposit kept'. Exception: this rule does not apply if the file has the mark 'deposit kept'.
8. In every other case, move to RETURNED.

### State PARKED
1. If the distance to the site in km is more than 80 and the agreed value of the hire job is 5,000 EUR or less, move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the customer group is 'film crew'.
2. If the distance to the site in km is 150 or less and the customer agrees to pay for the damage, move to METER REVIEW and add the mark 'key customer'.
3. If dirty or wrong fuel was found in the tank and the generator was moved to another site than agreed, move to METER REVIEW and add the mark 'key customer'. Exception: this rule does not apply if the number of generators on the job is 11 or less.
4. If the hour meter was set back or replaced during the hire and this event is a 'return slip', move to METER REVIEW and add the mark 'key customer'.
5. If the service plan is 'none', move to COST SPLIT. Exception: this rule does not apply if this event is a 'workshop note'.
6. If the customer agrees to pay for the damage and the file has the mark 'shared cost', move to RETURNED and add the mark 'meter doubt' and remove the mark 'disputed'.
7. If this event is a 'return slip' and the number of generators on the job is more than 4, move to RETURNED and add the mark 'meter doubt' and remove the mark 'disputed'. Exception: this rule does not apply if the customer agrees to pay for the damage.
8. In every other case, stay in PARKED and add the mark 'meter doubt'.