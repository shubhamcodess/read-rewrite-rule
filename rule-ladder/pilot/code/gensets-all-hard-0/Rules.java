import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public final class Rules {

    private static final String DEPOSIT_KEPT = "deposit kept";
    private static final String KEY_CUSTOMER = "key customer";
    private static final String SHARED_COST = "shared cost";
    private static final String METER_DOUBT = "meter doubt";
    private static final String DISPUTED = "disputed";

    // fixed job details
    private final int value, units, km;
    private final String customer, plan, fuel;

    // file so far
    private String state = "RETURNED";
    private final TreeSet<String> marks = new TreeSet<>();
    private long total = 0;
    private int parked = 0; // times moved into PARKED before the current event

    // current event
    private int cost, hours;
    private boolean accepts, moved, harm, swapped;
    private boolean slip, note, phone, meter;

    // marks as they were before the current event
    private boolean deposit, key, shared, doubt, disputed;

    private Rules(Map<String, Object> f) {
        value = num(f, "job_value");
        units = num(f, "units");
        km = num(f, "site_km");
        customer = String.valueOf(f.get("customer"));
        plan = String.valueOf(f.get("plan"));
        fuel = String.valueOf(f.get("fuel"));
    }

    public static String run(Map<String, Object> fields, List<Map<String, Object>> events) {
        Rules r = new Rules(fields);
        for (Map<String, Object> e : events) {
            r.handle(e);
        }
        return r.state + "|" + String.join(",", r.marks);
    }

    private static int num(Map<String, Object> m, String k) {
        Object o = m.get(k);
        return o instanceof Number ? ((Number) o).intValue() : 0;
    }

    private static boolean fact(Map<String, Object> m, String k) {
        return Boolean.TRUE.equals(m.get(k));
    }

    private void handle(Map<String, Object> e) {
        String kind = String.valueOf(e.get("kind"));
        slip = kind.equals("return slip");
        note = kind.equals("workshop note");
        phone = kind.equals("phone call");
        meter = kind.equals("meter reading");
        cost = num(e, "cost");
        hours = num(e, "run_hours");
        accepts = fact(e, "customer_accepts");
        moved = fact(e, "moved_site");
        harm = fact(e, "outage_harm");
        swapped = fact(e, "part_swapped");
        total += cost;

        deposit = marks.contains(DEPOSIT_KEPT);
        key = marks.contains(KEY_CUSTOMER);
        shared = marks.contains(SHARED_COST);
        doubt = marks.contains(METER_DOUBT);
        disputed = marks.contains(DISPUTED);

        switch (state) {
            case "RETURNED": returned(); break;
            case "FUEL CHECK": fuelCheck(); break;
            case "DAMAGE CHECK": damageCheck(); break;
            case "METER REVIEW": meterReview(); break;
            case "COST SPLIT": costSplit(); break;
            case "MANAGER REVIEW": managerReview(); break;
            case "READY TO BILL": readyToBill(); break;
            case "WRITE-OFF REVIEW": writeOffReview(); break;
            case "PARKED": parkedState(); break;
            default: throw new IllegalStateException(state);
        }
    }

    /**
     * True if the rule is blocked by its exception: the exception holds, and it is not
     * cancelled by "does not count if", unless that in turn is cancelled by "is ignored if".
     */
    private static boolean blocked(boolean exception, boolean notCountIf, boolean ignoredIf) {
        return exception && !(notCountIf && !ignoredIf);
    }

    private void go(String to, String add, String remove) {
        state = to;
        if (remove != null) marks.remove(remove);
        if (add != null) marks.add(add);
        if (to.equals("PARKED")) parked++;
    }

    private void go(String to, String add) {
        go(to, add, null);
    }

    private void go(String to) {
        go(to, null, null);
    }

    private void returned() {
        // 1
        if (value > 9000 && harm && !blocked(slip, km > 80, swapped)) { go("METER REVIEW"); return; }
        // 2
        if (deposit && units <= 4) { go("DAMAGE CHECK"); return; }
        // 3
        if (km > 30 && accepts && !blocked(deposit, total > 8000, hours > 120)) { go("RETURNED"); return; }
        // 4
        if (key) { go("RETURNED"); return; }
        // 5
        if (km > 250 && !blocked(plan.equals("none"), phone, customer.equals("film crew"))) { go("FUEL CHECK", DISPUTED); return; }
        // 6
        if (!shared && phone) { go("DAMAGE CHECK"); return; }
        // 7
        if (hours > 40 && total > 8000 && !key && !blocked(!doubt, !deposit, !shared)) { go("METER REVIEW"); return; }
        // 8
        if (!shared && total > 6000 && swapped) { go("FUEL CHECK", DISPUTED); return; }
        // 9
        if (moved && customer.equals("builder") && !blocked(cost > 3500, total > 6000, harm)) { go("FUEL CHECK", DISPUTED); return; }
        // 10
        if (!doubt && km > 80) { go("FUEL CHECK", DISPUTED); return; }
        // 11
        if (harm && customer.equals("hospital") && moved) { go("RETURNED"); return; }
        // 12
        if (swapped && cost > 2000) { go("DAMAGE CHECK"); return; }
        // 13
        if (cost > 900 && !blocked(total > 4000, harm, false)) { go("METER REVIEW"); return; }
        // 14
        if (swapped) { go("FUEL CHECK", DISPUTED); return; }
        // 15
        if (moved && customer.equals("festival") && !blocked(hours > 80, units > 7, slip)) { go("FUEL CHECK", DISPUTED); return; }
        // 16
        go("FUEL CHECK", DISPUTED);
    }

    private void fuelCheck() {
        // 1
        if (parked >= 2 && key && !blocked(total > 6000, accepts, hours <= 40)) { go("PARKED", KEY_CUSTOMER); return; }
        // 2
        if (parked >= 1 && total > 8000 && cost > 3500) { go("PARKED", KEY_CUSTOMER); return; }
        // 3
        if (shared && !blocked(total > 4000, note, km > 250)) { go("PARKED", KEY_CUSTOMER); return; }
        // 4
        if (accepts) { go("METER REVIEW", KEY_CUSTOMER, DEPOSIT_KEPT); return; }
        // 5
        if (phone && !blocked(disputed, !deposit, swapped)) { go("PARKED", KEY_CUSTOMER); return; }
        // 6
        if (swapped) { go("FUEL CHECK"); return; }
        // 7
        if (!doubt && !blocked(total > 8000, value <= 16000, hours > 80)) { go("PARKED", KEY_CUSTOMER); return; }
        // 8
        if (meter && !deposit) { go("PARKED", KEY_CUSTOMER); return; }
        // 9
        if (plan.equals("none") && !blocked(shared, units > 11, harm)) { go("METER REVIEW", KEY_CUSTOMER, DEPOSIT_KEPT); return; }
        // 10
        if (value > 9000) { go("FUEL CHECK"); return; }
        // 11
        if (fuel.equals("diesel") && !shared && disputed) { go("FUEL CHECK"); return; }
        // 12
        if (plan.equals("standard") && !blocked(value > 1500, !key, units <= 7)) { go("FUEL CHECK"); return; }
        // 13
        if (fuel.equals("HVO")) { go("FUEL CHECK"); return; }
        // 14
        go("FUEL CHECK");
    }

    private void damageCheck() {
        // 1
        if (!key && value > 16000 && !blocked(disputed, units > 2, harm)) { go("DAMAGE CHECK", METER_DOUBT, KEY_CUSTOMER); return; }
        // 2
        if (plan.equals("full") && total > 4000) { go("READY TO BILL", SHARED_COST); return; }
        // 3
        if (total > 8000 && doubt && !blocked(units > 2, parked >= 1, fuel.equals("diesel"))) { go("FUEL CHECK"); return; }
        // 4
        if (disputed && key) { go("DAMAGE CHECK", METER_DOUBT, KEY_CUSTOMER); return; }
        // 5
        if (cost > 2000 && !blocked(moved, plan.equals("standard"), doubt)) { go("COST SPLIT"); return; }
        // 6
        if (accepts && !doubt) { go("READY TO BILL", SHARED_COST); return; }
        // 7
        if (cost > 2000 && total > 4000 && !blocked(hours <= 120, units > 4, !doubt)) { go("METER REVIEW", null, SHARED_COST); return; }
        // 8
        if (value <= 9000) { go("READY TO BILL", SHARED_COST); return; }
        // 9
        if (!key && !blocked(km > 30, !doubt, deposit)) { go("DAMAGE CHECK", METER_DOUBT, KEY_CUSTOMER); return; }
        // 10
        if (key && deposit) { go("DAMAGE CHECK", METER_DOUBT, KEY_CUSTOMER); return; }
        // 11
        if (cost > 250 && !blocked(meter, disputed, units > 2)) { go("COST SPLIT"); return; }
        // 12
        if (total > 4000 && shared) { go("READY TO BILL", SHARED_COST); return; }
        // 13
        if (disputed && !shared && !blocked(!deposit, units <= 11, harm)) { go("COST SPLIT"); return; }
        // 14
        if (swapped) { go("READY TO BILL", SHARED_COST); return; }
        // 15
        go("COST SPLIT");
    }

    private void meterReview() {
        // 1
        if (km > 30 && note && !blocked(shared, accepts, hours > 40)) { go("READY TO BILL", DISPUTED); return; }
        // 2
        if (total > 8000 && plan.equals("standard")) { go("WRITE-OFF REVIEW", SHARED_COST); return; }
        // 3
        if (deposit && !blocked(slip, hours <= 120, accepts)) { go("MANAGER REVIEW", DISPUTED); return; }
        // 4
        if (parked >= 1 && units > 4) { go("FUEL CHECK", SHARED_COST); return; }
        // 5
        if (!disputed && moved && !blocked(total > 4000, harm, meter)) { go("METER REVIEW", null, DEPOSIT_KEPT); return; }
        // 6
        if (slip) { go("WRITE-OFF REVIEW", SHARED_COST); return; }
        // 7
        if (phone && !blocked(km > 30, moved, swapped)) { go("FUEL CHECK", SHARED_COST); return; }
        // 8
        if (km > 250) { go("WRITE-OFF REVIEW", SHARED_COST); return; }
        // 9
        if (accepts && key && !blocked(cost > 250, total > 6000, !shared)) { go("MANAGER REVIEW", DISPUTED); return; }
        // 10
        if (accepts && value > 5000) { go("WRITE-OFF REVIEW", SHARED_COST); return; }
        // 11
        if (total > 8000 && hours > 120 && !blocked(units <= 4, !doubt, km <= 80)) { go("FUEL CHECK", SHARED_COST); return; }
        // 12
        if (cost > 250) { go("WRITE-OFF REVIEW", SHARED_COST); return; }
        // 13
        if (total > 8000) { go("METER REVIEW", null, DEPOSIT_KEPT); return; }
        // 14
        go("WRITE-OFF REVIEW", SHARED_COST);
    }

    private void costSplit() {
        // 1
        if (hours <= 40 && !deposit && !blocked(!disputed, units > 2, note)) { go("COST SPLIT"); return; }
        // 2
        if (meter && units <= 2) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 3
        if (km <= 80 && total > 4000 && !blocked(harm, phone, deposit)) { go("COST SPLIT"); return; }
        // 4
        if (parked >= 1 && moved) { go("COST SPLIT"); return; }
        // 5
        if (hours > 80 && swapped && !blocked(!deposit, total > 4000, moved)) { go("COST SPLIT"); return; }
        // 6
        if (deposit && km > 150) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 7
        if (units > 7 && harm && !blocked(value <= 16000, hours > 80, parked >= 3)) { go("PARKED"); return; }
        // 8
        if (value <= 1500 && cost > 900) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 9
        if (hours > 80 && km > 80 && !plan.equals("none")) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 10
        if (swapped) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 11
        if (!key && !shared && !blocked(cost > 250, units <= 11, accepts)) { go("COST SPLIT"); return; }
        // 12
        if (value <= 16000 && accepts) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 13
        if (hours > 80 && !blocked(plan.equals("none"), !disputed, accepts)) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 14
        if (customer.equals("festival") && !doubt && plan.equals("full")) { go("COST SPLIT"); return; }
        // 15
        if (hours <= 120 && !blocked(plan.equals("standard"), !key, !disputed)) { go("PARKED"); return; }
        // 16
        go("COST SPLIT");
    }

    private void managerReview() {
        // 1
        if (cost > 2000 && swapped && accepts && !blocked(!disputed, value > 16000, units > 4)) { go("RETURNED"); return; }
        // 2
        if (accepts && !key) { go("COST SPLIT", DEPOSIT_KEPT); return; }
        // 3
        if (km <= 250 && !blocked(cost > 900, value <= 9000, disputed)) { go("MANAGER REVIEW", METER_DOUBT); return; }
        // 4
        if (moved) { go("RETURNED"); return; }
        // 5
        if (value <= 16000 && cost <= 3500 && !blocked(swapped, deposit, fuel.equals("gas"))) { go("RETURNED"); return; }
        // 6
        if (units > 2 && value <= 5000) { go("MANAGER REVIEW", METER_DOUBT); return; }
        // 7
        if (!deposit && swapped && cost > 900 && !blocked(units > 7, meter, fuel.equals("HVO"))) { go("COST SPLIT", DEPOSIT_KEPT); return; }
        // 8
        if (meter && harm) { go("DAMAGE CHECK", KEY_CUSTOMER); return; }
        // 9
        if (harm && !blocked(parked >= 2, hours > 10, phone)) { go("MANAGER REVIEW", METER_DOUBT); return; }
        // 10
        if (doubt) { go("DAMAGE CHECK", KEY_CUSTOMER); return; }
        // 11
        if (swapped && harm && !blocked(km <= 250, !doubt, key)) { go("COST SPLIT", DEPOSIT_KEPT); return; }
        // 12
        if (key && cost > 250) { go("COST SPLIT", DEPOSIT_KEPT); return; }
        // 13
        if (phone && !blocked(shared, !key, plan.equals("full"))) { go("DAMAGE CHECK", KEY_CUSTOMER); return; }
        // 14
        if (hours > 80 && !key) { go("RETURNED"); return; }
        // 15
        if (parked >= 1 && !doubt && !(cost <= 2000)) { go("MANAGER REVIEW", METER_DOUBT); return; }
        // 16
        go("COST SPLIT", DEPOSIT_KEPT);
    }

    private void readyToBill() {
        // 1
        if (swapped && !blocked(moved, hours > 10, customer.equals("hospital"))) { go("WRITE-OFF REVIEW"); return; }
        // 2
        if (moved && units <= 11) { go("COST SPLIT"); return; }
        // 3
        if (harm && deposit && !blocked(!doubt, accepts, phone)) { go("WRITE-OFF REVIEW"); return; }
        // 4
        if (units <= 4 && accepts && total > 8000) { go("MANAGER REVIEW", KEY_CUSTOMER); return; }
        // 5
        if (plan.equals("none") && fuel.equals("diesel") && !blocked(hours <= 40, total > 8000, disputed)) { go("MANAGER REVIEW", KEY_CUSTOMER); return; }
        // 6
        if (fuel.equals("HVO") && cost <= 2000) { go("COST SPLIT"); return; }
        // 7
        if (total > 6000 && moved && !blocked(disputed, harm, value > 16000)) { go("COST SPLIT"); return; }
        // 8
        if (hours <= 10) { go("WRITE-OFF REVIEW"); return; }
        // 9
        if (disputed && total > 8000 && !blocked(value > 16000, fuel.equals("gas"), units <= 4)) { go("COST SPLIT"); return; }
        // 10
        if (moved) { go("MANAGER REVIEW", KEY_CUSTOMER); return; }
        // 11
        if (total > 6000 && !doubt && accepts && !blocked(deposit, km > 80, !key)) { go("COST SPLIT"); return; }
        // 12
        if (km <= 80 && hours > 40) { go("WRITE-OFF REVIEW"); return; }
        // 13
        if (phone && !blocked(total > 6000, plan.equals("none"), shared)) { go("COST SPLIT"); return; }
        // 14
        if (slip) { go("COST SPLIT"); return; }
        // 15
        if (!key && harm && value > 16000 && !blocked(total > 6000, !doubt, cost > 3500)) { go("WRITE-OFF REVIEW"); return; }
        // 16
        go("MANAGER REVIEW", KEY_CUSTOMER);
    }

    private void writeOffReview() {
        // 1
        if (deposit && swapped && !blocked(!key, cost <= 2000, slip)) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 2
        if (plan.equals("standard") && doubt && shared) { go("DAMAGE CHECK"); return; }
        // 3
        if (swapped && km > 30 && !blocked(!shared, meter, plan.equals("none"))) { go("COST SPLIT", null, DISPUTED); return; }
        // 4
        if (accepts && disputed && cost <= 250) { go("READY TO BILL"); return; }
        // 5
        if (key && !blocked(harm, shared, hours > 120)) { go("READY TO BILL"); return; }
        // 6
        if (value <= 9000) { go("COST SPLIT", null, DISPUTED); return; }
        // 7
        if (!doubt && hours > 10 && !blocked(cost <= 900, units > 11, km <= 250)) { go("DAMAGE CHECK"); return; }
        // 8
        if (units > 4 && km <= 250) { go("READY TO BILL"); return; }
        // 9
        if (swapped && !blocked(deposit, units > 2, customer.equals("hospital"))) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 10
        if (accepts) { go("READY TO BILL"); return; }
        // 11
        if (km <= 150 && !key && !blocked(deposit, hours > 40, !doubt)) { go("COST SPLIT", null, DISPUTED); return; }
        // 12
        if (units <= 7 && hours > 80) { go("DAMAGE CHECK"); return; }
        // 13
        if (!shared && harm && !blocked(total > 8000, slip, !deposit)) { go("DAMAGE CHECK"); return; }
        // 14
        if (!doubt && slip && harm) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 15
        if (value > 1500 && !deposit && !blocked(hours <= 80, !disputed, units <= 4)) { go("WRITE-OFF REVIEW", DEPOSIT_KEPT); return; }
        // 16
        go("READY TO BILL");
    }

    private void parkedState() {
        // 1
        if (key && !blocked(value > 9000, hours > 120, parked >= 3)) { go("PARKED"); return; }
        // 2
        if (accepts && moved) { go("MANAGER REVIEW"); return; }
        // 3
        if (units > 4 && total > 8000 && !blocked(key, harm, phone)) { go("PARKED"); return; }
        // 4
        if (units > 11 && !deposit) { go("PARKED"); return; }
        // 5
        if (cost > 900 && !blocked(moved, units > 7, meter)) { go("RETURNED", KEY_CUSTOMER); return; }
        // 6
        if (units <= 11 && parked >= 3) { go("RETURNED", KEY_CUSTOMER); return; }
        // 7
        if (total > 6000 && meter && !blocked(shared, km <= 80, !disputed)) { go("MANAGER REVIEW"); return; }
        // 8
        if (km <= 150 && swapped) { go("PARKED"); return; }
        // 9
        if (total > 4000 && parked >= 1 && !blocked(km > 80, meter, disputed)) { go("MANAGER REVIEW"); return; }
        // 10
        if (parked >= 2) { go("PARKED"); return; }
        // 11
        if (!deposit && !blocked(key, accepts, plan.equals("none"))) { go("MANAGER REVIEW"); return; }
        // 12
        if (shared && km <= 250) { go("PARKED"); return; }
        // 13
        if (disputed && !blocked(cost <= 2000, !deposit, fuel.equals("diesel"))) { go("RETURNED", KEY_CUSTOMER); return; }
        // 14
        if (km <= 250 && total > 6000) { go("MANAGER REVIEW"); return; }
        // 15
        go("MANAGER REVIEW");
    }
}
