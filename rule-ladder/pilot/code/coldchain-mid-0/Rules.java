import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeSet;

public final class Rules {
  private static final String INTAKE = "INTAKE", LIABILITY = "LIABILITY", VALUATION = "VALUATION",
      RECOVERY = "RECOVERY", ON_HOLD = "ON HOLD";
  private static final String LATE = "late notice", CAPPED = "capped", REPEAT = "repeat claimant",
      SHARED = "shared fault", GAP = "logger gap";

  private final int value, pallets, months;
  private final String lane, cover, cargo;
  private String state = INTAKE;
  private final Set<String> marks = new TreeSet<>();

  private Rules(Map<String, Object> f) {
    value = num(f, "declared_value");
    pallets = num(f, "pallets");
    months = num(f, "contract_months");
    lane = str(f, "lane");
    cover = str(f, "cover");
    cargo = str(f, "cargo");
  }

  public static String run(Map<String, Object> fields, List<Map<String, Object>> events) {
    Rules r = new Rules(fields);
    for (Map<String, Object> e : events) r.step(e);
    return r.state + "|" + String.join(",", r.marks);
  }

  private void step(Map<String, Object> e) {
    String kind = str(e, "kind");
    int amount = num(e, "amount"), gapDays = num(e, "gap_days");
    boolean warned = fact(e, "driver_warned"), reset = fact(e, "logger_reset"),
        seal = fact(e, "seal_broken"), third = fact(e, "third_party");
    switch (state) {
      case INTAKE -> intake(kind, warned, third);
      case LIABILITY -> liability(kind, amount, reset, seal);
      case VALUATION -> valuation(kind, amount, gapDays, reset, third);
      case RECOVERY -> recovery(kind, reset, seal, third);
      case ON_HOLD -> onHold(kind, reset, third);
      default -> throw new IllegalStateException(state);
    }
  }

  private void intake(String kind, boolean warned, boolean third) {
    boolean late = has(LATE), shared = has(SHARED);
    if (late && months > 12 && !lane.equals("air")) {                       // 1
      go(INTAKE, CAPPED, null);
    } else if (third) {                                                     // 2
      go(RECOVERY, REPEAT, SHARED);
    } else if (!late && !kind.equals("call")) {                             // 3
      go(ON_HOLD, GAP, null);
    } else if (!shared && kind.equals("report")) {                          // 4
      go(RECOVERY, REPEAT, SHARED);
    } else if (warned && kind.equals("inspection") && !(pallets <= 20)) {   // 5
      go(ON_HOLD, GAP, null);
    } else if (late && cargo.equals("fish")) {                              // 6
      go(ON_HOLD, GAP, null);
    } else if (warned && pallets > 30 && !cover.equals("extended")) {       // 7
      go(RECOVERY, REPEAT, SHARED);
    } else {                                                                // 8
      go(VALUATION, CAPPED, null);
    }
  }

  private void liability(String kind, int amount, boolean reset, boolean seal) {
    boolean late = has(LATE), repeat = has(REPEAT);
    if (cargo.equals("dairy") && repeat && !(amount > 8000)) {              // 1
      go(RECOVERY, LATE, null);
    } else if (repeat && kind.equals("inspection")) {                       // 2
      go(INTAKE, REPEAT, null);
    } else if (lane.equals("road") && !(months <= 12)) {                    // 3
      go(ON_HOLD, CAPPED, null);
    } else if (reset && pallets > 30) {                                     // 4
      go(INTAKE, REPEAT, null);
    } else if (reset && !late) {                                            // 5
      go(LIABILITY, null, null);
    } else if (late) {                                                      // 6
      go(INTAKE, REPEAT, null);
    } else if (seal && kind.equals("report") && repeat) {                   // 7
      go(LIABILITY, null, null);
    } else {                                                                // 8
      go(ON_HOLD, CAPPED, null);
    }
  }

  private void valuation(String kind, int amount, int gapDays, boolean reset, boolean third) {
    boolean late = has(LATE), gap = has(GAP), capped = has(CAPPED);
    if (months > 24 && cover.equals("basic") && !gap) {                     // 1
      go(INTAKE, null, null);
    } else if (kind.equals("call") && !gap) {                               // 2
      go(INTAKE, null, null);
    } else if (late && reset && !third) {                                   // 3
      go(RECOVERY, null, null);
    } else if (amount <= 4000 && kind.equals("inspection")) {               // 4
      go(RECOVERY, null, null);
    } else if (capped && value <= 60000 && !(months <= 24)) {               // 5
      go(RECOVERY, null, null);
    } else if (third && months > 24) {                                      // 6
      go(INTAKE, null, null);
    } else if (!gap && gapDays <= 7 && !(months > 24)) {                    // 7
      go(INTAKE, null, null);
    } else {                                                                // 8
      go(VALUATION, GAP, null);
    }
  }

  private void recovery(String kind, boolean reset, boolean seal, boolean third) {
    boolean late = has(LATE), gap = has(GAP);
    if (gap && !reset) {                                                    // 1
      go(INTAKE, LATE, null);
    } else if (value > 40000 && kind.equals("call")) {                      // 2
      go(RECOVERY, GAP, null);
    } else if (!gap && !cover.equals("extended")) {                         // 3
      go(VALUATION, null, null);
    } else if (!late && lane.equals("sea")) {                               // 4
      go(LIABILITY, LATE, CAPPED);
    } else if (value > 40000 && !late && !third) {                          // 5
      go(INTAKE, LATE, null);
    } else if (cargo.equals("vaccines")) {                                  // 6
      go(LIABILITY, LATE, CAPPED);
    } else if (seal && late) {                                              // 7
      go(VALUATION, null, null);
    } else {                                                                // 8
      go(LIABILITY, LATE, CAPPED);
    }
  }

  private void onHold(String kind, boolean reset, boolean third) {
    boolean late = has(LATE), gap = has(GAP), repeat = has(REPEAT), capped = has(CAPPED);
    if (reset && !late) {                                                   // 1
      go(LIABILITY, null, null);
    } else if (lane.equals("air") && third) {                               // 2
      go(ON_HOLD, null, null);
    } else if (!gap && repeat && !(pallets > 20)) {                         // 3
      go(RECOVERY, GAP, LATE);
    } else if (capped && cover.equals("extended")) {                        // 4
      go(ON_HOLD, null, null);
    } else if (months > 36 && !(value > 40000)) {                           // 5
      go(ON_HOLD, null, null);
    } else if (months > 36) {                                               // 6
      go(LIABILITY, null, null);
    } else if (kind.equals("call") && !(value > 40000)) {                   // 7
      go(RECOVERY, GAP, LATE);
    } else {                                                                // 8
      go(RECOVERY, GAP, LATE);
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
