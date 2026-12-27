import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeSet;

public final class Rules {
  private static final String RETURNED = "RETURNED", FUEL_CHECK = "FUEL CHECK",
      METER_REVIEW = "METER REVIEW", COST_SPLIT = "COST SPLIT", PARKED = "PARKED";
  private static final String SHARED = "shared cost", DOUBT = "meter doubt", KEY = "key customer",
      DEPOSIT = "deposit kept", DISPUTED = "disputed";

  private final int value, units, km;
  private final String customer, plan, fuel;
  private String state = RETURNED;
  private final Set<String> marks = new TreeSet<>();

  private Rules(Map<String, Object> f) {
    value = num(f, "job_value");
    units = num(f, "units");
    km = num(f, "site_km");
    customer = str(f, "customer");
    plan = str(f, "plan");
    fuel = str(f, "fuel");
  }

  public static String run(Map<String, Object> fields, List<Map<String, Object>> events) {
    Rules r = new Rules(fields);
    for (Map<String, Object> e : events) r.step(e);
    return r.state + "|" + String.join(",", r.marks);
  }

  private void step(Map<String, Object> e) {
    String kind = str(e, "kind");
    int cost = num(e, "cost"), hours = num(e, "run_hours");
    boolean accepts = fact(e, "customer_accepts"), reset = fact(e, "meter_reset"),
        moved = fact(e, "moved_site"), dirty = fact(e, "tank_dirty");
    switch (state) {
      case RETURNED -> returned(cost, hours, moved, dirty);
      case FUEL_CHECK -> fuelCheck(kind, hours, accepts, reset, moved, dirty);
      case METER_REVIEW -> meterReview(kind, cost, accepts, dirty);
      case COST_SPLIT -> costSplit(kind, accepts, moved);
      case PARKED -> parked(kind, accepts, reset, moved, dirty);
      default -> throw new IllegalStateException(state);
    }
  }

  private void returned(int cost, int hours, boolean moved, boolean dirty) {
    boolean shared = has(SHARED), doubt = has(DOUBT), key = has(KEY);
    if (fuel.equals("gas") && !shared) {                                    // 1
      go(COST_SPLIT, SHARED, null);
    } else if (plan.equals("full")) {                                       // 2
      go(PARKED, DOUBT, null);
    } else if (!doubt && cost <= 3500 && !dirty) {                          // 3
      go(RETURNED, null, null);
    } else if (key) {                                                       // 4
      go(PARKED, DOUBT, null);
    } else if (customer.equals("hospital") && moved && !(value > 5000)) {   // 5
      go(PARKED, DOUBT, null);
    } else if (value > 1500 && doubt) {                                     // 6
      go(FUEL_CHECK, null, null);
    } else if (value <= 1500 && !shared && !(hours <= 120)) {               // 7
      go(FUEL_CHECK, null, null);
    } else {                                                                // 8
      go(PARKED, DOUBT, null);
    }
  }

  private void fuelCheck(String kind, int hours, boolean accepts, boolean reset, boolean moved,
      boolean dirty) {
    boolean shared = has(SHARED), deposit = has(DEPOSIT), disputed = has(DISPUTED);
    if (customer.equals("builder") && !reset) {                             // 1
      go(PARKED, KEY, null);
    } else if (km > 250 && shared) {                                        // 2
      go(FUEL_CHECK, SHARED, null);
    } else if (accepts && !kind.equals("meter reading")) {                  // 3
      go(METER_REVIEW, DEPOSIT, null);
    } else if (dirty && units <= 11) {                                      // 4
      go(FUEL_CHECK, SHARED, null);
    } else if (deposit && !(hours > 80)) {                                  // 5
      go(METER_REVIEW, DEPOSIT, null);
    } else if (units <= 7) {                                                // 6
      go(METER_REVIEW, DEPOSIT, null);
    } else if (!disputed && moved && !(hours <= 10)) {                      // 7
      go(FUEL_CHECK, SHARED, null);
    } else {                                                                // 8
      go(FUEL_CHECK, SHARED, null);
    }
  }

  private void meterReview(String kind, int cost, boolean accepts, boolean dirty) {
    boolean deposit = has(DEPOSIT);
    if (km <= 80 && value <= 5000 && !deposit) {                            // 1
      go(METER_REVIEW, null, null);
    } else if (km > 250) {                                                  // 2
      go(COST_SPLIT, DISPUTED, DEPOSIT);
    } else if (cost > 900 && !plan.equals("standard")) {                    // 3
      go(METER_REVIEW, null, null);
    } else if (units <= 11) {                                               // 4
      go(COST_SPLIT, DISPUTED, DEPOSIT);
    } else if (units > 4 && accepts && !kind.equals("workshop note")) {     // 5
      go(PARKED, null, null);
    } else if (km <= 250 && value <= 1500) {                                // 6
      go(COST_SPLIT, DISPUTED, DEPOSIT);
    } else if (dirty && km > 150 && !kind.equals("return slip")) {          // 7
      go(PARKED, null, null);
    } else {                                                                // 8
      go(PARKED, null, null);
    }
  }

  private void costSplit(String kind, boolean accepts, boolean moved) {
    boolean shared = has(SHARED), doubt = has(DOUBT), deposit = has(DEPOSIT);
    if (km > 150 && units > 2 && !customer.equals("festival")) {            // 1
      go(METER_REVIEW, KEY, null);
    } else if (kind.equals("meter reading") && value > 16000) {             // 2
      go(FUEL_CHECK, null, null);
    } else if (accepts && !fuel.equals("gas")) {                            // 3
      go(PARKED, DEPOSIT, null);
    } else if (shared) {                                                    // 4
      go(COST_SPLIT, DEPOSIT, null);
    } else if (doubt && !moved) {                                           // 5
      go(COST_SPLIT, DEPOSIT, null);
    } else if (units <= 2 && deposit) {                                     // 6
      go(METER_REVIEW, KEY, null);
    } else if (fuel.equals("HVO") && !deposit) {                            // 7
      go(COST_SPLIT, DEPOSIT, null);
    } else {                                                                // 8
      go(RETURNED, null, null);
    }
  }

  private void parked(String kind, boolean accepts, boolean reset, boolean moved, boolean dirty) {
    boolean shared = has(SHARED);
    if (km > 80 && value <= 5000 && !customer.equals("film crew")) {        // 1
      go(METER_REVIEW, KEY, null);
    } else if (km <= 150 && accepts) {                                      // 2
      go(METER_REVIEW, KEY, null);
    } else if (dirty && moved && !(units <= 11)) {                          // 3
      go(METER_REVIEW, KEY, null);
    } else if (reset && kind.equals("return slip")) {                       // 4
      go(METER_REVIEW, KEY, null);
    } else if (plan.equals("none") && !kind.equals("workshop note")) {      // 5
      go(COST_SPLIT, null, null);
    } else if (accepts && shared) {                                         // 6
      go(RETURNED, DOUBT, DISPUTED);
    } else if (kind.equals("return slip") && units > 4 && !accepts) {       // 7
      go(RETURNED, DOUBT, DISPUTED);
    } else {                                                                // 8
      go(PARKED, DOUBT, null);
    }
  }

  private boolean has(String mark) { return marks.contains(mark); }

  private void go(String next, String add, String remove) {
    state = next;
    if (add != null) marks.add(add);
    if (remove != null) marks.remove(remove);
  }

  private static int num(Map<String, Object> m, String key) {
    Object v = m.get(key);
    return v == null ? 0 : ((Number) v).intValue();
  }

  private static String str(Map<String, Object> m, String key) {
    Object v = m.get(key);
    return v == null ? "" : v.toString();
  }

  private static boolean fact(Map<String, Object> m, String key) {
    return Boolean.TRUE.equals(m.get(key));
  }
}
