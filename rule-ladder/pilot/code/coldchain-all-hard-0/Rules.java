import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public final class Rules {

    private static final String INTAKE = "INTAKE";
    private static final String EVIDENCE = "EVIDENCE";
    private static final String COLD_CHECK = "COLD CHECK";
    private static final String LIABILITY = "LIABILITY";
    private static final String VALUATION = "VALUATION";
    private static final String SENIOR_REVIEW = "SENIOR REVIEW";
    private static final String OFFER = "OFFER";
    private static final String RECOVERY = "RECOVERY";
    private static final String ON_HOLD = "ON HOLD";

    private static final String LATE = "late notice";
    private static final String SHARED = "shared fault";
    private static final String REPEAT = "repeat claimant";
    private static final String CAPPED = "capped";
    private static final String LOGGER = "logger gap";

    // fixed details of the file
    private final int value;
    private final int pallets;
    private final int months;
    private final boolean road, air, sea;
    private final boolean extended, basic, namedPeril;
    private final boolean fish, flowers, vaccines;

    // running data of the file
    private String state = INTAKE;
    private final TreeSet<String> marks = new TreeSet<>();
    private long total = 0;
    private int holds = 0; // times moved into ON HOLD before the current event

    // current event
    private boolean inspection, call, report, document;
    private int amount, gap;
    private boolean warned, sold, seal, third;

    // marks as they were before the current event
    private boolean late, shared, repeat, capped, logger;

    private Rules(Map<String, Object> f) {
        value = num(f, "declared_value");
        pallets = num(f, "pallets");
        months = num(f, "contract_months");
        Object lane = f.get("lane");
        road = "road".equals(lane);
        air = "air".equals(lane);
        sea = "sea".equals(lane);
        Object cover = f.get("cover");
        extended = "extended".equals(cover);
        basic = "basic".equals(cover);
        namedPeril = "named-peril".equals(cover);
        Object cargo = f.get("cargo");
        fish = "fish".equals(cargo);
        flowers = "flowers".equals(cargo);
        vaccines = "vaccines".equals(cargo);
    }

    public static String run(Map<String, Object> fields, List<Map<String, Object>> events) {
        Rules r = new Rules(fields);
        for (Map<String, Object> e : events) {
            r.handle(e);
        }
        return r.state + "|" + String.join(",", r.marks);
    }

    private static int num(Map<String, Object> m, String key) {
        Object o = m.get(key);
        return o instanceof Number ? ((Number) o).intValue() : 0;
    }

    private static boolean fact(Map<String, Object> m, String key) {
        return Boolean.TRUE.equals(m.get(key));
    }

    /** Rule is not blocked by "exception", which does not count if "unless", which is ignored if "ignoredIf". */
    private static boolean ok(boolean exception, boolean unless, boolean ignoredIf) {
        return !(exception && !(unless && !ignoredIf));
    }

    private void handle(Map<String, Object> e) {
        Object kind = e.get("kind");
        inspection = "inspection".equals(kind);
        call = "call".equals(kind);
        report = "report".equals(kind);
        document = "document".equals(kind);
        amount = num(e, "amount");
        gap = num(e, "gap_days");
        warned = fact(e, "driver_warned");
        sold = fact(e, "salvage_sold");
        seal = fact(e, "seal_broken");
        third = fact(e, "third_party");
        total += amount;

        late = marks.contains(LATE);
        shared = marks.contains(SHARED);
        repeat = marks.contains(REPEAT);
        capped = marks.contains(CAPPED);
        logger = marks.contains(LOGGER);

        String next;
        switch (state) {
            case INTAKE: next = intake(); break;
            case EVIDENCE: next = evidence(); break;
            case COLD_CHECK: next = coldCheck(); break;
            case LIABILITY: next = liability(); break;
            case VALUATION: next = valuation(); break;
            case SENIOR_REVIEW: next = seniorReview(); break;
            case OFFER: next = offer(); break;
            case RECOVERY: next = recovery(); break;
            case ON_HOLD: next = onHold(); break;
            default: throw new IllegalStateException(state);
        }
        if (next.equals(ON_HOLD)) {
            holds++;
        }
        state = next;
    }

    private String go(String next) {
        return next;
    }

    private String go(String next, String add) {
        marks.add(add);
        return next;
    }

    private String go(String next, String add, String remove) {
        marks.add(add);
        marks.remove(remove);
        return next;
    }

    private String goRemove(String next, String remove) {
        marks.remove(remove);
        return next;
    }

    private String intake() {
        // 1
        if (inspection && total > 24000 && ok(third, warned, months <= 12)) return go(EVIDENCE, SHARED);
        // 2
        if (call && months <= 36) return go(INTAKE, LATE);
        // 3
        if (repeat && !capped && report && ok(warned, !shared, value <= 25000)) return go(VALUATION, REPEAT);
        // 4
        if (late && warned) return go(EVIDENCE, SHARED);
        // 5
        if (document && ok(gap > 21, third, total > 24000)) return go(INTAKE, LATE);
        // 6
        if (value > 10000 && repeat && months <= 12) return go(VALUATION, REPEAT);
        // 7
        if (fish && ok(inspection, sold, third)) return go(INTAKE, LATE);
        // 8
        if (pallets > 5 && total > 16000) return go(EVIDENCE, SHARED);
        // 9
        if (report && gap > 3 && ok(late, third, value <= 25000)) return go(VALUATION, REPEAT);
        // 10
        if (amount > 12000 && months > 12) return go(VALUATION, REPEAT);
        // 11
        if (report && !repeat && ok(gap > 14, value > 10000, extended)) return go(EVIDENCE, SHARED);
        // 12
        if (fish) return go(VALUATION, REPEAT);
        // 13
        if (call && repeat && ok(months > 24, logger, gap > 21)) return go(INTAKE, LATE);
        // 14
        if (value > 60000 && seal) return go(INTAKE, LATE);
        // 15
        if (!repeat && warned && ok(seal, third, sea)) return go(INTAKE, LATE);
        // 16
        return go(INTAKE, LATE);
    }

    private String evidence() {
        // 1
        if (!capped && seal && call && ok(repeat, value > 25000, amount > 8000)) return go(COLD_CHECK, LOGGER, REPEAT);
        // 2
        if (shared && !logger) return go(LIABILITY, LATE);
        // 3
        if (!repeat && document && ok(!late, total > 32000, value > 25000)) return go(COLD_CHECK, LOGGER, REPEAT);
        // 4
        if (pallets <= 12) return goRemove(ON_HOLD, LATE);
        // 5
        if (third && ok(total > 24000, !logger, call)) return go(COLD_CHECK, LOGGER, REPEAT);
        // 6
        if (warned) return go(COLD_CHECK, LOGGER, REPEAT);
        // 7
        if (sold && ok(third, !repeat, !shared)) return go(COLD_CHECK, LOGGER, REPEAT);
        // 8
        if (value <= 25000) return goRemove(ON_HOLD, LATE);
        // 9
        if (!shared && ok(holds >= 1, !late, sea)) return goRemove(ON_HOLD, LATE);
        // 10
        if (!repeat && logger) return goRemove(ON_HOLD, LATE);
        // 11
        if (sold && ok(total > 24000, seal, report)) return goRemove(ON_HOLD, LATE);
        // 12
        if (!late && holds >= 1) return go(LIABILITY, LATE);
        // 13
        if (months <= 12 && repeat) return go(LIABILITY, LATE);
        // 14
        if (seal) return goRemove(ON_HOLD, LATE);
        // 15
        if (pallets > 30 && third && ok(amount > 1500, months > 36, gap <= 21)) return go(COLD_CHECK, LOGGER, REPEAT);
        // 16
        return go(EVIDENCE, LOGGER);
    }

    private String coldCheck() {
        // 1
        if (document && ok(seal, total > 16000, shared)) return go(ON_HOLD);
        // 2
        if (warned) return go(RECOVERY);
        // 3
        if (extended && ok(seal, flowers, report)) return go(SENIOR_REVIEW, CAPPED, LATE);
        // 4
        if (months <= 6) return go(ON_HOLD);
        // 5
        if (value > 60000 && inspection && ok(total > 24000, third, capped)) return go(SENIOR_REVIEW, CAPPED, LATE);
        // 6
        if (sold && late) return go(ON_HOLD);
        // 7
        if (total > 24000 && ok(value > 40000, months <= 12, gap <= 14)) return go(SENIOR_REVIEW, CAPPED, LATE);
        // 8
        if (sold) return go(COLD_CHECK, SHARED);
        // 9
        if (amount <= 1500 && ok(months > 36, third, gap > 7)) return go(OFFER, CAPPED);
        // 10
        if (logger && total > 32000) return go(OFFER, CAPPED);
        // 11
        if (seal && late) return go(ON_HOLD);
        // 12
        if (pallets > 12) return go(OFFER, CAPPED);
        // 13
        if (!shared && gap > 3) return go(COLD_CHECK, SHARED);
        // 14
        if (value <= 60000 && pallets <= 30) return go(OFFER, CAPPED);
        // 15
        return go(COLD_CHECK, SHARED);
    }

    private String liability() {
        // 1
        if (!late && total > 24000 && ok(sold, repeat, pallets > 30)) return go(VALUATION, LOGGER);
        // 2
        if (seal && late) return go(SENIOR_REVIEW, LATE);
        // 3
        if (third && total > 32000 && ok(!shared, extended, amount > 12000)) return go(INTAKE, LOGGER);
        // 4
        if (total > 16000 && warned) return go(LIABILITY, SHARED);
        // 5
        if (!late && !repeat && ok(months > 36, seal, amount <= 1500)) return go(LIABILITY, SHARED);
        // 6
        if (air && total > 16000) return go(VALUATION, LOGGER);
        // 7
        if (namedPeril && total > 32000 && ok(logger, months > 12, third)) return go(INTAKE, LOGGER);
        // 8
        if (third) return goRemove(COLD_CHECK, LOGGER);
        // 9
        if (document && ok(late, !capped, total > 32000)) return go(SENIOR_REVIEW, LATE);
        // 10
        if (inspection && pallets <= 30) return go(VALUATION, LOGGER);
        // 11
        if (capped && pallets > 5 && ok(amount > 1500, total > 16000, namedPeril)) return go(LIABILITY, SHARED);
        // 12
        if (repeat) return go(SENIOR_REVIEW, LATE);
        // 13
        if (months <= 24 && ok(total > 16000, pallets > 12, !capped)) return go(INTAKE, LOGGER);
        // 14
        if (value <= 60000 && logger) return goRemove(COLD_CHECK, LOGGER);
        // 15
        if (total > 32000 && shared && ok(value > 10000, vaccines, gap > 3)) return go(VALUATION, LOGGER);
        // 16
        return go(SENIOR_REVIEW, LATE);
    }

    private String valuation() {
        // 1
        if (logger && road && ok(total > 24000, warned, call)) return go(RECOVERY);
        // 2
        if (air && repeat && sold) return go(RECOVERY);
        // 3
        if (amount > 4000 && extended && third && ok(pallets > 5, sold, !logger)) return go(RECOVERY);
        // 4
        if (third && warned && document) return go(EVIDENCE, CAPPED, REPEAT);
        // 5
        if (sold && shared && ok(value <= 60000, call, seal)) return go(EVIDENCE, CAPPED, REPEAT);
        // 6
        if (seal && logger) return go(VALUATION, LOGGER);
        // 7
        if (total > 16000 && pallets > 30 && ok(gap <= 14, !repeat, sold)) return go(EVIDENCE, CAPPED, REPEAT);
        // 8
        if (total > 32000) return go(RECOVERY);
        // 9
        if (logger && ok(document, gap <= 14, pallets <= 12)) return go(VALUATION, LOGGER);
        // 10
        if (amount <= 12000 && total > 24000 && months > 36) return go(EVIDENCE, CAPPED, REPEAT);
        // 11
        if (flowers && ok(months > 36, value <= 25000, document)) return go(VALUATION, LOGGER);
        // 12
        if (basic && total > 24000) return go(VALUATION, LOGGER);
        // 13
        if (months > 6 && !late && ok(third, amount > 12000, logger)) return go(VALUATION, LOGGER);
        // 14
        if (!late && warned && !capped) return go(VALUATION, LOGGER);
        // 15
        if (repeat && value > 10000 && ok(third, basic, months <= 12)) return go(RECOVERY);
        // 16
        return go(EVIDENCE, CAPPED, REPEAT);
    }

    private String seniorReview() {
        // 1
        if (gap <= 3 && ok(inspection, !shared, seal)) return go(VALUATION);
        // 2
        if (seal && basic && road) return go(SENIOR_REVIEW);
        // 3
        if (shared && flowers && ok(warned, seal, sold)) return go(VALUATION);
        // 4
        if (capped) return go(RECOVERY, LOGGER, REPEAT);
        // 5
        if (sold && logger && ok(shared, pallets > 30, repeat)) return go(VALUATION);
        // 6
        if (pallets <= 20 && shared && holds >= 2) return go(SENIOR_REVIEW);
        // 7
        if (warned && ok(road, logger, call)) return go(VALUATION);
        // 8
        if (flowers && third) return go(OFFER, SHARED);
        // 9
        if (shared && months > 24 && ok(!repeat, gap > 7, air)) return go(VALUATION);
        // 10
        if (late && total > 16000) return go(VALUATION);
        // 11
        if (holds >= 3 && pallets <= 20 && document) return go(RECOVERY, LOGGER, REPEAT);
        // 12
        if (value > 25000) return go(OFFER, SHARED);
        // 13
        if (logger && gap > 21) return go(VALUATION);
        // 14
        if (amount > 12000 && !shared) return go(SENIOR_REVIEW);
        // 15
        return go(VALUATION);
    }

    private String offer() {
        // 1
        if (call && ok(repeat, seal, pallets <= 30)) return goRemove(OFFER, CAPPED);
        // 2
        if (value > 25000 && pallets > 30) return goRemove(OFFER, CAPPED);
        // 3
        if (shared && ok(warned, logger, holds >= 1)) return go(COLD_CHECK, SHARED);
        // 4
        if (pallets > 12 && capped) return go(EVIDENCE, LATE);
        // 5
        if (!late && ok(holds >= 1, value <= 10000, pallets <= 20)) return go(EVIDENCE, LATE);
        // 6
        if (road) return go(RECOVERY);
        // 7
        if (pallets <= 5 && late && ok(gap <= 14, basic, false)) return goRemove(OFFER, CAPPED);
        // 8
        if (late && shared) return go(EVIDENCE, LATE);
        // 9
        if (namedPeril && third) return go(EVIDENCE, LATE);
        // 10
        if (late && months > 24) return go(EVIDENCE, LATE);
        // 11
        if (third && ok(total > 24000, !shared, late)) return goRemove(OFFER, CAPPED);
        // 12
        if (call && logger && seal) return go(COLD_CHECK, SHARED);
        // 13
        if (logger && ok(pallets > 5, extended, false)) return goRemove(OFFER, CAPPED);
        // 14
        if (warned && pallets <= 30) return go(EVIDENCE, LATE);
        // 15
        return go(RECOVERY);
    }

    private String recovery() {
        // 1
        if (document && ok(!capped, logger, seal)) return go(LIABILITY, CAPPED);
        // 2
        if (report) return go(INTAKE, REPEAT);
        // 3
        if (inspection && road && ok(amount <= 4000, months > 24, sold)) return go(COLD_CHECK);
        // 4
        if (document) return go(INTAKE, REPEAT);
        // 5
        if (pallets <= 20 && capped && ok(!shared, holds >= 1, months > 36)) return go(OFFER, REPEAT);
        // 6
        if (inspection) return go(LIABILITY, CAPPED);
        // 7
        if (!repeat && ok(call, months > 36, value > 60000)) return go(OFFER, REPEAT);
        // 8
        if (value > 25000 && capped && late) return go(INTAKE, REPEAT);
        // 9
        if (months > 24 && ok(!capped, total > 24000, namedPeril)) return go(LIABILITY, CAPPED);
        // 10
        if (months <= 6) return go(LIABILITY, CAPPED);
        // 11
        if (pallets > 12 && ok(sold, months <= 36, amount > 8000)) return go(LIABILITY, CAPPED);
        // 12
        if (logger && total > 16000) return go(COLD_CHECK);
        // 13
        if (amount <= 8000 && !capped && !flowers) return go(OFFER, REPEAT);
        // 14
        if (!logger && months <= 36) return go(OFFER, REPEAT);
        // 15
        if (value > 10000 && ok(total > 16000, warned, false)) return go(INTAKE, REPEAT);
        // 16
        return go(INTAKE, REPEAT);
    }

    private String onHold() {
        // 1
        if (late && namedPeril && ok(amount <= 1500, warned, value <= 40000)) return go(RECOVERY);
        // 2
        if (inspection) return go(EVIDENCE);
        // 3
        if (capped && gap > 21 && shared && ok(value > 10000, !late, fish)) return go(ON_HOLD, SHARED, CAPPED);
        // 4
        if (!late && months <= 12) return go(EVIDENCE);
        // 5
        if (flowers && capped && !warned) return go(RECOVERY);
        // 6
        if (amount <= 4000) return go(SENIOR_REVIEW, LOGGER);
        // 7
        if (late && capped && ok(seal, sold, call)) return go(RECOVERY);
        // 8
        if (months > 36) return go(RECOVERY);
        // 9
        if (!capped && total > 24000 && ok(amount <= 12000, logger, sold)) return go(LIABILITY);
        // 10
        if (!repeat) return go(EVIDENCE);
        // 11
        if (pallets <= 30 && holds >= 1 && ok(total > 16000, capped, sold)) return go(RECOVERY);
        // 12
        if (warned) return go(SENIOR_REVIEW, LOGGER);
        // 13
        if (logger && ok(value > 25000, !capped, amount <= 8000)) return go(SENIOR_REVIEW, LOGGER);
        // 14
        if (sold && repeat && logger) return go(ON_HOLD, SHARED, CAPPED);
        // 15
        return go(SENIOR_REVIEW, LOGGER);
    }
}
