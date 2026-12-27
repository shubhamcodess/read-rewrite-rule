"""Keyword and pattern rules that decide which facts a free-text note states.

facts_in(note, domain, wanted) -> {fact: bool}

How it works
  1. clean the text: lower case, drop apostrophes, expand common shorthand
  2. split it into sentences, and look at each sentence alone (a few rules
     also look at the sentence that follows)
  3. a fact holds if a pattern matches and the match is not negated, only
     planned, taken back, or about some other load / machine
"""
import re

# --------------------------------------------------------------------------
# Text clean-up
# --------------------------------------------------------------------------

SHORTHAND = {
    "w/o": "without", "drvr": "driver", "drv": "driver", "cust": "customer",
    "custs": "customers", "cnee": "consignee", "consig": "consignment",
    "rcvr": "receiver", "recvr": "receiver", "plt": "pallet", "plts": "pallets",
    "plt's": "pallets", "pllts": "pallets", "hr": "hour", "hrs": "hours",
    "mtr": "meter", "tmp": "temperature", "temp": "temperature",
    "temps": "temperature", "tmps": "temperature", "rcdr": "recorder",
    "rstd": "restarted", "rst": "reset", "dmg": "damage", "dmgd": "damaged",
    "dam": "damaged", "chrg": "charge", "chg": "charge", "slvg": "salvage",
    "rej": "rejected", "rejd": "rejected", "pd": "paid", "arr": "arrival",
    "inv": "invoice", "genny": "generator", "gennie": "generator",
    "genset": "generator", "gennies": "generators", "jenny": "generator",
    "subd": "subcontracted", "subbed": "subcontracted",
    "subbie": "subcontractor", "subby": "subcontractor",
    "swopped": "swapped", "swpd": "swapped", "repl": "replaced",
    "batt": "battery", "alt": "alternator", "dsl": "diesel",
    "derv": "diesel", "addr": "address", "del": "delivery", "n": "and",
    "bn": "been", "brkn": "broken", "brk": "broken", "unldg": "unloading",
    "unload'g": "unloading", "b4": "before", "bfr": "before", "thru": "through",
    "contam": "contaminated", "smpl": "sample", "ctrl": "control",
    "nowt": "nothing", "owt": "anything", "summat": "something",
    "wouldn": "wouldnt", "didn": "didnt", "ok'd": "approved", "okd": "approved",
    "okayed": "approved", "rd": "road", "whse": "warehouse", "whs": "warehouse",
    "w": "with", "wi": "with", "yr": "year", "wk": "week", "ltd": "",
    "acpt": "accept", "acc": "accepts", "refd": "refused", "ref'd": "refused",
}

# Phrases that hold a negative word but negate nothing that matters here.
HARMLESS = re.compile(
    r"\bno (doubt|question|surprise|wonder|idea|quibbles?|arguments?|fuss|"
    r"issues?|problems?|worries|dispute|messing|hesitation|longer than|"
    r"offence|joke|lie|kidding)\b"
    r"|\bnot (only|just|surprisingly|long|sure|happy|pleased|best pleased|"
    r"impressed|great|good|ideal|disput\w+|deny\w*|argu\w+)\b"
    r"|\b(isnt|wasnt|werent|arent|dont|didnt|doesnt|wont|cant|couldnt) "
    r"(disput\w*|deny\w*|argu\w*|contest\w*|happy|pleased|sure|realise|realize|"
    r"know (how|why|who|when|what)|believe|deny it|help but|need telling|"
    r"mention|say when|ask|tell us|bother asking|think to)\b"
    r"|\bwithout (telling|asking|informing|notifying|permission|consent|notice|"
    r"authori[sz]ation|approval|a word|warning|(our|my|any|prior|written) "
    r"(\w+ )?(permission|consent|knowledge|okay|ok|say so|approval|agreement|"
    r"authori[sz]ation|notice|warning))\b"
    r"|\b(next to|almost|for) nothing\b|\bnever (mind|seen (anything|the like|so)|known)\b")

NEARLY_COUNT = re.compile(
    r"\b(nearly|almost) (?=(half|a |all|every|two|three|four|five|six|\d|"
    r"immediately|certainly|definitely|empty|full))")

SENTENCE_OPENERS = (
    "The|A|An|Our|We|There|This|That|He|She|They|It|Its|Was|Were|Had|Has|No|"
    "Nobody|None|All|Before|After|On|At|In|Driver|Customer|Cust|Client|"
    "Receiver|Consignee|Seal|Logger|Pallets|Tracker|Site|Meter|Note|Please|"
    "Thanks|Regards|Hi|Hello|Also|Then|Subcontractor|Genny|Generator|Fuel")


def _split(note):
    text = note.replace("\u2019", "'").replace("\u2018", "'").replace("`", "'")
    text = re.sub(r"[\u2013\u2014]", " - ", text)
    # "PO no. to follow", "approx. 4", "e.g. this": the dot ends nothing
    text = re.sub(r"\b(PO|order|ref|serial|job|seal|unit|bay) no\.", r"\1 number", text, flags=re.I)
    text = re.sub(r"\b(approx|e\.g|i\.e|vs|mr|mrs|ms|dept)\.", r"\1", text, flags=re.I)
    # a missing full stop between two joined remarks
    text = re.sub(r"(?<=[a-z0-9]) (?=(?:%s) [a-z])" % SENTENCE_OPENERS, "\n", text)
    parts = re.split(r"(?<=[.!?;])\s+|\s*\n+\s*", text)
    return [p for p in parts if p.strip()]


def _clean(sentence):
    s = sentence.lower()
    s = re.sub(r"\bw/o\b", "without", s)
    s = re.sub(r"\bw/\s*", "with ", s)
    s = s.replace("&", " and ").replace("'", "").replace('"', "")
    s = re.sub(r"[()\[\]*_]", " ", s)
    s = re.sub(r"[a-z0-9]+", lambda m: SHORTHAND.get(m.group(), m.group()), s)
    s = re.sub(r"\bhours (?=(meter|clock|counter)\b)", "hour ", s)
    s = re.sub(r"\bhourmeter\b", "hour meter", s)
    s = re.sub(r"\bback[- ]?on\b", "back on", s)
    s = re.sub(r"\b(round|around) the clock\b|\bo ?clock\b", " ", s)
    s = re.sub(r"(?<=[a-z])-(?=[a-z])", " ", s)
    s = HARMLESS.sub(" ", s)
    s = NEARLY_COUNT.sub("", s)
    return re.sub(r"\s+", " ", s).strip()


# --------------------------------------------------------------------------
# Shared checks
# --------------------------------------------------------------------------

NEGATED = re.compile(
    r"\b(no|not|none|never|nobodys?|noone|no ones|nothing|neither|nor|without|cannot|"
    r"didnt|wasnt|isnt|hasnt|havent|hadnt|werent|doesnt|dont|wont|couldnt|cant|"
    r"aint|arent|wouldnt|shouldnt|zero (sign|trace|evidence)|free (of|from)|"
    r"clear of|rather than|instead of|denie[sd]|deny|denying|ruled out|"
    r"far from being|failed to|yet to)\b")

NOT_REAL = re.compile(
    r"\b((was|were|is|are|been|had been) (all |just )?(going|about|hoping|planning|"
    r"intending|ready|tempted|thinking (of|about))( to)?|gonna|(want|ask|plan|"
    r"intend|hop|attempt)(ed|ped) to|wanting to|asking to|tried to|trying to|meant to|meaning to|forgot to|threaten\w*|"
    r"considered|talked (about|of)|talk of|nearly|almost|close to|worried|afraid|"
    r"fear(ed|s)|whether|(?<!as )if|unless|in case|might|may|could have|"
    r"would have|(?<!it )(?<!she )should have|supposedly|will be|to be|expected to|"
    r"suspected|assumed)\b")

# The whole remark is taken back, or is about something else.
OTHER_THING = re.compile(
    r"\b(but|though|although|yes|yeah|yep|only|no|except) ?,? ?(that|those|this|"
    r"that one|thats)( (was|were|is|are|had been))? (the|a|an|our|ours|us|me|"
    r"last|on|from|for|with|at|down to|before|after|another|someone|"
    r"in (our|the|a|another|last)|just|only|years|months|weeks|yesterdays)\b"
    r"|\b(belongs?|refers?|referring|relates?|related|applies|applied) to\b"
    r"|\bconcern(s|ed|ing) (a|an|the|another|some)( \w+)? (different|other|another|earlier|previous|separate|\w+ load|\w+ job)\b"
    r"|\b(is|was|are|were|meant|thats) (all )?(for|about|on|from) (the|a|an|another) "
    r"(\w+ ){0,3}(job|load|one|set|hire|trip|truck|trailer|lorry|run|order|"
    r"delivery|claim|biscuits|consignment|shipment|unit|machine|generator|contract)\b"
    r"(?! (we|in question|above))"
    r"|\bnot (on |for |from |about |with |in )?(this|our|ours|the present|the current) "
    r"(one|trip|load|set|truck|job|time|hire|trailer|run|lorry|consignment|"
    r"shipment|generator|machine|unit|delivery|case|claim)\b"
    r"|\bnot (this|our (load|set|truck|one|trailer|generator|consignment|"
    r"shipment|pallets|goods|customer|machine))\b(?!.*\b(this is|fitted|stuck)\b)"
    r"|\bwrong (truck|trailer|load|set|serial|machine|job|file|sheet|generator|"
    r"note|ticket|lorry|report|photo|photos|paperwork|line|unit|order|customer)\b"
    r"|\b(last|previous) (years?|months?|weeks?|seasons?|summers?) "
    r"(hire|photos?|load|trip|job|run|delivery|claim|one|shipment|report)\b"
    r"|\b(earlier|previous|separate|older) (claim|hire|load|trip|"
    r"shipment|delivery|consignment|job)\b"
    r"|\bnext bay\b|\breturn leg\b|\bnext door\b")

OTHER_VEHICLE = re.compile(
    r"\b(of|from|on|for|to|in|about|at|with|was|were|is) (the |a |an )?(other|"
    r"different|another) (truck|trailer|load|set|generator|machine|lorry|"
    r"shipment|consignment|trip|unit|hire|container|vehicle|run)\b")

TAKEN_BACK = re.compile(
    r"\bthought\b.*\b(turned out|turns out|but|actually|just|only|until|"
    r"wasnt|isnt|wrong|then)\b"
    r"|\b(looked like|looked as|seemed|appeared|assumed|we feared|panicked)\b.*"
    r"\b(turned out|turns out|but (it|its|they|on|was|once)|actually|only)\b"
    r"|\bturn(ed|s) out (it |they |he |she |to )?(was |were |be |is |its )?"
    r"(just|only|fine|ok|okay|nothing|not|wasnt|a (mistake|mix|misread|false|"
    r"smudge|shadow|typo)|all (right|fine|good)|i (was|had)|wrong|the wrong)\b"
    r"|\b(withdrawn|withdrew|retracted|took (it|that) back|taken back|"
    r"false alarm|mistaken|(put|wrote|noted|ticked|logged|reported|entered) .{0,40}(by mistake|in error)|never got (done|round|around)|slipped (my|our|his|her|their) minds?|misread|"
    r"misheard|mix(ed)? (it |them |this |that |these )?up|crossed wires|"
    r"got (it|that) wrong|ignore (that|this|my)|scrap that|disregard|typo|"
    r"called off|fell through|never happened|came to nothing|"
    r"changed (his|her|their) minds?)\b"
    r"|\bsorry,? (wrong|that|ignore|mixed|my|i |not|its not|no)\b")

TAKES_BACK_LAST = re.compile(
    r"^(sorry\b|correction\b|scrap that|ignore (that|this)|edit\b|no wait|"
    r"wait no|actually,? (no|that|it was(nt| not)|its not)|"
    r"turn(ed|s) out (it|that|i|they)?.{0,30}\b(wrong|fine|just|only|not|wasnt)\b|"
    r"false alarm|(but |no,? )?(that|this) (was|is|turned out)( to be)? (the|a|an|on|for|"
    r"from|last|our|about|wrong|not true)\b|my mistake|not (true|this one)|"
    r"wrong (truck|load|set|job|trailer))")

CLAUSE_BREAK = re.compile(
    r"[,:;]| - |\b(but|so|because|cos|cause|although|though|however|yet|"
    r"whereas|while|then|when|except|and (we|he|she|they|it|then|had|has|the|"
    r"our|now|is|was))\b")


def _clause_start(s, pos):
    start = 0
    for m in CLAUSE_BREAK.finditer(s, 0, pos):
        start = m.end()
    return start


def _dropped(s, i, sentences, skip=()):
    """Sentence is a question, taken back, or about something else."""
    if s.endswith("?"):
        return True
    if TAKEN_BACK.search(s) and "back" not in skip:
        return True
    if OTHER_THING.search(s) and "other" not in skip:
        return True
    if OTHER_VEHICLE.search(s) and "vehicle" not in skip:
        return True
    return i + 1 < len(sentences) and bool(TAKES_BACK_LAST.search(sentences[i + 1]))


def _says(pattern, s, neg=True, hyp=True):
    """A match of pattern that is neither negated nor only planned."""
    for m in pattern.finditer(s):
        start = _clause_start(s, m.start())
        scope = s[start:m.end()]
        if neg and NEGATED.search(scope):
            continue
        if hyp and NOT_REAL.search(scope):
            continue
        return True
    return False


def _rx(*parts):
    return re.compile("|".join("(?:%s)" % p for p in parts))


# --------------------------------------------------------------------------
# Cold chain
# --------------------------------------------------------------------------

SEAL = r"\b(seals?|tag|security (tag|bolt|cable|wire)|bolt seal|cable tie)\b"
BROKE = (r"\b(broken|broke|cut|severed|snapped|smashed|tampered|missing|gone|"
         r"ripped|torn|sheared|damaged|compromised|breached|forced|hanging|"
         r"dangling|popped|undone|clipped|snipped|sawn|open|opened|loose|"
         r"prised|pried|violated|shattered|cracked|removed|split|busted|bust|"
         r"interfered with|in (two|half|halves|bits|pieces|shreds|2)|"
         r"on the (floor|ground|bumper|deck|step))\b")

SEAL_POS = _rx(
    SEAL + r"[^:;]{0,70}?" + BROKE,
    r"\b(broken|severed|snapped|cut|damaged|tampered|torn|missing|smashed|"
    r"compromised|sheared|breached|bust|busted) (\w+ ){0,3}seals?\b",
    r"\bseals? (damage|breakage|tampering|breach|violation)\b",
    r"\b(damage|breakage|tampering) (to|with|of) (\w+ ){0,3}seals?\b",
    r"\b(someone|somebody|they|thieves|whoever) (had |has |have |d )?(already )?"
    r"(cut|broken|snapped|opened|snipped|smashed|broke|removed|been at) (\w+ ){0,3}(seal|tag|lock|doors)\b",
    r"\b(it|thing|remains|what was left)\b.{0,30}\b(dangling|hanging|swinging)\b"
    r".{0,25}\b(hasp|door|doors|handle|catch|latch|lock|thread|bar)\b")
SEAL_POS_ANY = _rx(  # negative words are part of the meaning
    r"\bbeaten us to it\b",
    r"\b(got|been) (there|at it|in) before us\b",
    r"\b(didnt|dont|never|no) need (for |of )?(the |to |my |any )?(\w+ )?(cutters?|snips|cut)\b",
    r"\bdoors? (were |was |are |is |had been )?(being )?(tied|wired|taped|roped|"
    r"held|strapped|bungeed) (up |shut|closed|together|with)",
    r"\bseals?\b.{0,25}\b(wasnt|not|isnt|no longer|werent|hardly|nowhere near) "
    r"(\w+ )?(intact|whole|in one piece|there|unbroken|attached|on it)\b",
    r"\b(no|without (a|any|its)) (\w+ )?seal (on|left|in place|at all|whatsoever|when|fitted)\b",
    r"\bdoors? (were |was )?(already |found )(open|unsealed|unlocked|ajar)\b")
SEAL_VETO = _rx(
    r"(?<!not )(?<!wasnt )(?<!isnt )(?<!no longer )(?<!werent )(?<!hardly )"
    r"(?<!be )(?<!been )\b(intact|undamaged|unbroken|untouched|untampered|in one piece|"
    r"in good order|unopened|solid|whole and|all whole|still whole|it was whole|"
    r"was whole|good as new|undisturbed)\b",
    r"\b(cut|removed|broken|snipped|opened|taken off|clipped|broke) (off )?by "
    r"(our|us|me|the (receiver|warehouse|dock|clerk|gate|consignee|foreman|supervisor)|customs)\b",
    r"\b(we|i|our (own )?(\w+ )?\w+|"
    r"customs|warehouse (staff|lads))( then| both| had| have| only)? (cut|removed|broke|snipped|"
    r"clipped|took off|opened) (off )?(the|it|that|its|their|this)\b",
    r"\b(gasket|rubber|tail ?lift)\b",
    r"\bseals? (was|were|is) (fine|ok|okay|good|perfect|on|there)\b",
    r"\bnumbers? (tallied|matched|matches|agreed) and (it was |seal )?(fine|ok|good)\b")


def seal_broken(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or SEAL_VETO.search(s):
            continue
        if _says(SEAL_POS, s) or _says(SEAL_POS_ANY, s, neg=False):
            return True
    return False


TELL = re.compile(
    r"\b(told|tell|telling|informed|warned|notified|advised|alerted|briefed|"
    r"show(ed|n|ing)|(made|making) (\w+ ){0,3}aware|(was|were|well|fully) aware|knew|"
    r"let (\w+ ){1,3}know|(verbal|written|oral) (\w+ )?(notice|warning)|"
    r"(received|given|gave|had|got) (\w+ ){0,3}(notice|warning|heads up)|"
    r"heads up|flagged|pointed out|mentioned|said|says|(had|have) (a )?(quick )?"
    r"(words?|chat)|spoke|acknowledged|signed|read (\w+ ){0,3}out|saw|seen|watched|"
    r"explained|raised|stood|collared|rang|called|confronted|looked at|was present|witnessed|were present|heard)\b")
DRIVER = re.compile(r"\b(driver|drivers|haulier|trucker|him|he|his|mate|pal|bloke|chap|"
                    r"fella|lad driving|her|she|wagon man|lorry man)\b")
WARM = re.compile(
    r"\b(temperatures?|warm\w*|hot|heat\w*|cold|cool\w*|chill\w*|sauna|oven|"
    r"degrees?|deg|probe\w*|readings?|thermometer|reefer|fridge|refrigerat\w*|"
    r"melt\w*|thaw\w*|defrost\w*|cooked|packed up|overheat\w*|toast\w*|boiling|sweat\w*|tropical|greenhouse|"
    r"roasting|baking|the number|the display|plus \d+|\d+ ?c)\b")
UNLOAD = (r"(unload|offload|discharg|tip(ped|ping|\b)|mov(ed|ing)|touch|lift|"
          r"forklift|(a |one |first |single |any )pallet|took|taken|came off|"
          r"come off|off the|empt|anything|start|began|begin|crate|box|"
          r"a thing|broke the load|work)")
BEFORE = _rx(
    r"\b(before|prior to|ahead of|in advance of)\b.{0,40}\b" + UNLOAD,
    r"\bbefore ?hand\b", r"\bin advance\b",
    r"\bstill (\w+ )?(loaded|full|on (the|his|board)|aboard|inside|in the (truck|trailer|back))\b",
    r"\bnothing (was|had|has|had been|been|had come|came|yet)?.{0,12}\b(off|moved|unloaded|touched)\b",
    r"\b(not|without) (a|one|even one|a single|even a) .{0,12}(pallet|box|crate|case)",
    r"\b(hadnt|havent|not|didnt|nobody had) (even )?(yet )?(started|touched|moved|unloaded|taken|begun|laid|start)\b",
    r"\b(only|and) (then|after that)\b", r"\bonly .{0,40}\b(after|afterwards|once)\b",
    r"\bthen (we|the lads|they|i|the forklift|and only|started|got) .{0,25}" + UNLOAD,
    r"\bthen (unloaded|tipped|started|offloaded)\b",
    r"\b(unloading|tipping|offloading) (only )?(started|began|commenced|came) (\w+ )?(after|later|afterwards)")
THEN_UNLOADED = re.compile(
    r"^(and )?(only )?(then|after that|afterwards|that was before|this was before|"
    r"all (this )?before|all that before|only after|unloading (only )?(started|began)|"
    r"we (only )?(started|unloaded|tipped)|nothing (was|had)|not a (single )?pallet|"
    r"hadnt|before (we|any|the|unloading))\b")
NOT_TOLD = _rx(
    r"\b(not|never|wasnt|werent|nobody|no one|noone|didnt|hadnt|havent|without|"
    r"forgot to|failed to|neglected to|should have|should of|none of (us|them)|"
    r"neither|omitted to|isnt|cannot|cant say (we|i)|unaware)\b[^,;]{0,45}\b(told|tell|inform\w*|"
    r"warn\w*|notif\w*|aware|said|say|mention\w*|notice|knew|know|advis\w*|"
    r"alert\w*|shown|showed|show|flag\w*|spoke|speak|word|let|raised)\b",
    r"\bno (\w+ )?(record|evidence|proof|sign|note|warning|notice|word|mention|heads up|one told|one said)\b",
    r"\bunaware\b", r"\bkept (it )?quiet\b", r"\bin the dark\b",
    r"\buntil\b.{0,50}\b(empt\w*|unloaded|finished|off|done|afterwards|after|later|gone|out)\b",
    r"\b(told|informed|warned|notified|knew|found out|learned|learnt|heard|advised|shown|showed)\b"
    r"[^,;]{0,45}\b(after|once|when)\b[^,;]{0,30}\b(unload\w*|empt\w*|tipped|off|done|finished|out|left|gone)\b",
    r"\bfound out\b.{0,25}\b(after|later|from)\b",
    r"\b(already|by then|too late)\b.{0,20}\b(empt\w*|unloaded|tipped|off|done|finished|too late|gone)\b",
    r"\bnot the driver\b", r"\btoo late\b", r"\bnever (came up|got (mentioned|a mention|raised))\b", r"\bafter(wards)? (we|the lads|they) (had |d )?(unloaded|emptied|tipped|finished)")


def driver_warned(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or NOT_TOLD.search(s):
            continue
        if not (TELL.search(s) and DRIVER.search(s) and WARM.search(s)):
            continue
        t = TELL.search(s)
        if NOT_REAL.search(s[_clause_start(s, t.start()):t.end()]):
            continue
        if BEFORE.search(s):
            return True
        if i + 1 < len(sents) and THEN_UNLOADED.search(sents[i + 1]):
            return True
        if i and re.search(r"^(this|that) was before|^before (we|any|unloading)", sents[i - 1]):
            return True
    return False


TRADE = (r"(farmers?|processors?|traders?|jam|juice|markets?|buyers?|dealers?|"
         r"merchants?|factory|feed|pet ?food|cannery|canners?|soup|outlet|"
         r"wholesalers?|salvage|discount\w*|stallholders?|stall|butchers?|bakery|"
         r"brewery|cider|(\w+ )?makers?|producers?|manufacturers?|recyclers?|smoothie|pulp|puree|scrap|auction|jobbers?|clearance|"
         r"caterers?|broker|grocers?|shop|bloke|fella|chap|guy|man|firm|people|lot down)")
STUFF = (r"(pallets?|stuff|some|part|portion|third|half|quarter|boxes|cases|"
         r"crates|goods|load|lot|stock|fruit|consignment|cargo|bits?|few|"
         r"several|percent|tonnes?|kilos?|what we could|produce|cartons|trays|"
         r"meat|fish|veg|salvage|it)")
SOLD_POS = _rx(
    r"\b(salvage|sale) (proceeds|money|income|receipts?)\b.{0,40}\b(received|came in|paid|banked|credited|of \d)", r"\bgot rid of .{0,40}\bto (a|the|some|an)\b",
    r"\boff our hands (for|cheap)\b",
    r"\b(?<!be )(?<!being )(re)?sold\b",
    r"\b(flogged|auctioned|offloaded (?=.{0,40}\b(to|cheap|for)\b)|"
    r"disposed of (by|through) (\w+ )?sale|disposed of .{0,30}\b(to|sale)\b)",
    r"\bshifted .{0,50}\b(to|cheap|for)\b",
    r"\b(let|knocked) .{0,30}\b(go|out) (to|for|cheap|at)\b",
    r"\b" + STUFF + r"\b.{0,45}\b(went|gone|been|sent|off) (off )?to (the |a |an |some |our )?"
    r"(\w+ ){0,3}" + TRADE + r"\b",
    r"\b(purchased|bought|snapped up|taken|collected) by (a |the |some |an )?(\w+ ){0,3}" + TRADE,
    r"\bpurchased by\b",
    TRADE + r"\b.{0,45}\b(bought|purchased|had (it|them|some|a few|the)|took|taken|"
    r"has (taken|had|bought|paid|collected)|collected|paid|came for|picked (\w+ )?up)\b.{0,50}",
    r"\b(salvage|partial|part) sale (\w+ ){0,3}(completed|done|went through|made|took place|closed)\b",
    r"\b(got|had|took|made) (\w+ ){0,4}(quid|cash|money|pounds|euros|£|\d+) (\w+ ){0,2}for (\w+ ){0,3}" + STUFF,
    r"\b(paid|got) (us |me )?(cash|cheap|scrap price)\b",
    r"\bbought (\w+ ){0,3}(damaged|soft|warm|spoil\w+|affected|bad|ruined)\b")
SOLD_VETO = _rx(
    r"\b(will|would|to|could|can|might|should|may|cannot|cant) be (re)?sold\b",
    r"\b(being|get|getting) sold\b", r"\b(hop\w+|want\w*|try\w*|plan\w*|need|looking|going) to (sell|shift|flog)\b",
    r"\bin principle\b", r"\bnext (week|month)\b", r"\btomorrow\b", r"\blined up\b",
    r"\b(pulled|backed|dropped) out\b", r"\bnot the (damaged|affected|bad|warm|soft|spoil\w+|ruined)\b",
    r"\b(only|just) (the |some )?(good|sound|undamaged|unaffected|healthy)\b",
    r"\b(its|is|are|remains?|remain) (all )?still (all )?(here|in (our|the))\b(?<!rest)",
    r"\ball (still )?(here|in our (cold store|chiller|yard))\b",
    r"\b(donated|gave (it|them|some) away|food ?bank|for free|charity|landfill|"
    r"dumped|skipped|incinerat\w+)\b(?!.*\bsold\b)",
    r"\b(offer(ed)?|quote|bid) (from|by|of)\b(?!.*\b(sold|accepted|took|collected)\b)",
    r"\b(sold|sale) .{0,20}\b(undamaged|sound|good|unaffected|other) (stock|pallets|ones|goods|half|part|fruit)\b")


def salvage_sold(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or SOLD_VETO.search(s):
            continue
        if re.search(r"\b(reject\w*|refus\w*|driver|subcontract\w*)\b", s) and "sold" not in s:
            continue
        if _says(SOLD_POS, s):
            return True
    return False


LOGGER = re.compile(
    r"\b(loggers?|recorder|recordings?( device)?|data ?logger|thermograph|monitor|"
    r"data file|device|printout|print out|graph|chart|trace|log|button|"
    r"temperature (unit|tracker|probe|record\w*|data|curve)|files?|readings?|"
    r"memory|sensor|tracker|bleep\w*|beep\w*)\b")
RESET_POS = _rx(
    r"\b(began|started|opened|created|starting|beginning) (a |another )(\w+ )?(new|fresh|second|separate|another) (recording|file|log|trace|run|session)\b",
    r"\b(re ?start(ed|s|ing)?|re ?set(s|ting)?|re ?boot(ed|s)?|re ?initiali[sz]ed|re ?activated|re ?armed|re ?launched)\b",
    r"\b(switched|turned|powered|shut|knocked|flicked|went) (\w+ ){0,3}(off|down) (and|then) (\w+ ){0,4}(on|up|again)\b",
    r"\b(switched|turned|powered|shut) .{0,25}\b(off|down)\b.{0,30}\b(back on|on again|again)\b",
    r"\boff and (back )?on( again)?\b", r"\bpower cycled?\b",
    r"\b(stopped|stops|paused|killed) .{0,45}\b(started|starts|began|begins|kicks|went|came|fired) (\w+ ){0,3}(again|off|up|over|back|afresh|later|on)\b",
    r"\bstart(s|ed)? (\w+ ){0,3}(again|over|afresh|from scratch|anew)\b",
    r"\b(wiped|cleared|erased)\b",
    r"\b(second|new|fresh|another|separate) (recording|file|log|trace|run|session|record)\b.{0,40}\b(start\w*|creat\w*|began|begins|open\w*|kick\w*|halfway|mid\w*|en route|border|transit|journey|trip|later)\b",
    r"\b(two|2|three|3) (\w+ )?(files|recordings|logs|traces|records|graphs|charts|sessions|printouts)\b",
    r"\b(count\w*|readings?|clock|number\w*|sequence|index)\b.{0,30}\b((back|go|goes|went) to|jumps? (back )?to|starts? (again )?(at|from)|drops? to|again from) (number )?(1|one|zero|0|nothing|the start)\b",
    r"\b(batter(y|ies)|plug|power)\b.{0,50}\b(out|unplugged|off)\b.{0,50}\b(back|again)\b",
    r"\b(pulled|took|whipped|popped|taken) (\w+ ){0,3}batter(y|ies)\b.{0,60}\b(back|again)\b",
    r"\b(held|pressed|pushed|hit|leaned on|holding|pressing) (down )?(the |its |that )?(\w+ )?button\b",
    r"\b(printout|print out|log|logger|file|trace|graph|chart|recording|record|data|readings?)\b.{0,12}\b(only )?(starts|begins|started|began|picks up|kicks in)\b"
    r".{0,45}\b(ferry|port|border|halfway|half way|mid\w*|motorway|services|en route|on the road|hours (after|later|into)|instead|part way)\b")
RESET_VETO = _rx(
    r"\bbefore .{0,30}\b(was |were |got |been )(loaded|dispatched|sent out|collected)\b", r"\bat (our|the) (own )?(depot|yard|base|office)\b",
    r"\bbefore (we |the |they |it |he )?(\w+ )?(load\w*|depart\w*|left|leaving|doors|trip|journey|set off|setting off|start of|collection|pick ?up|goods)\b",
    r"\bprior to (loading|departure|the (trip|journey))\b",
    r"\bafter (\w+ )?(delivery|unloading|arrival|the (trip|journey)|it (was|had) (been )?(delivered|unloaded))\b",
    r"\bin (our|the) (yard|office|workshop)\b", r"\b(without|no) (any )?(interruption|break|gap)s?\b",
    r"\b(ran|recorded|running|went) (straight|right|all the way|clean) through\b",
    r"\buninterrupted\b", r"\bcontinuous(ly)?\b", r"\bleave it alone\b", r"\bleft it alone\b",
    r"\b(downloaded|copied|exported|saved|printed|sent) (it |them |the \w+ )?(twice|two times|again)\b",
    r"\bsame (single )?(recording|file|data)\b", r"\bempty trailer\b", r"\bhour meter\b",
    r"\b(fridge|reefer|phone|sat ?nav|computer|tablet|engine)( unit)? (was |got |had been |had to be )?(re ?set|re ?started|re ?booted)\b")


def logger_reset(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or RESET_VETO.search(s):
            continue
        context = s
        if i and not LOGGER.search(s):
            context = sents[i - 1] + " " + s if LOGGER.search(sents[i - 1]) and \
                re.search(r"\b(it|he|she|they)\b", s) else s
        battery = re.search(r"\bbatter(y|ies)\b", s)
        if (LOGGER.search(context) or battery) and _says(RESET_POS, s):
            return True
    return False


REFUSE_POS = _rx(
    r"\b(refus(ed|es|ing|al)|reject(ed|s|ing|ion)|declin(ed|es|ing))\b",
    r"\b(turned|turning|sent|sending|knocked|waved) (\w+ ){0,5}(away|round|around|back|packing|home)\b",
    r"\bturned down (the |our |this )?(\w+ )?(goods|load|delivery|consignment|shipment|pallets|lot)\b",
    r"\bget (it|that|this|them|your \w+) (\w+ )?(off|out|away|back)\b",
    r"\bbounced\b", r"\b(told|asked|ordered) (\w+ ){1,3}to (take|get|turn|clear|sling|go|bring|drive) .{0,40}\b(back|away|off|round|home|hook|elsewhere|lost)\b",
    r"\b(whole lot|lot|load|everything|all of it|all|goods|pallets|truck|consignment|shipment) (\w+ ){0,4}(back (in|at|with|on) (our|the|us)|came (straight |right )?back|returned to (us|sender|our|the))\b",
    r"\b(slammed|shut|closed) (the |their )?(\w+ )?(doors?|gates?)\b")
REFUSE_POS_ANY = _rx(
    r"\b(wouldnt|wont|not|didnt|refused|never|werent|unwilling) (\w+ ){0,3}"
    r"(take|taking|accept|accepting|have it|have them|having it|having any|touch|let (him|her|it|us|the)|"
    r"unload|give (him|her|us)|open (the )?(doors?|gates?|bay)|sign for (it|the (goods|load|pallets|lot)|any|them))\b ?"
    r"(?!(photos|the call|no for|long|any notice|pictures))",
    r"\b(not|no) (a )?chance\b", r"\b(didnt|dont|doesnt) want (to know|it|any|them|the (goods|load|lot|stuff|pallets))\b",
    r"\bwanted (nothing|none|no part)\b", r"\b(accepted|took) (nothing|none|not one|zero)\b",
    r"\bnot (been )?accepted\b", r"\bnone (of it |of them |of the \w+ )?(was |were )?(accepted|taken in)\b",
    r"\b(said|says) (no|nope|no way|no thanks|forget it)\b(?=.{0,60}\b(gate|bay|dock|load|pallets?|truck|back|door)\b)")
REFUSE_VETO = _rx(
    r"(?<!not )(?<!not been )(?<!never )(?<!wasnt )(?<!werent )(?<!nothing )(?<!none )(?<!been )\baccepted (?!(nothing|none|not))",
    r"\b(took|taken|taking) (every|it all|them all|all|the lot|the whole|full|the entire|it in|them in|in full)\b",
    r"\btook delivery\b", r"\bin full\b", r"\b(put|placed) .{0,20}(in|into) (stock|store|the (chiller|fridge))\b",
    r"\bsigned for (all|every|the|it|everything|them)\b", r"\bin their (fridge|chiller|store|cold store|stock|warehouse)\b",
    r"\b(refused|declined|wouldnt|didnt|not) (to )?(sign|pay|give|comment|help|wait|talk|speak|say|answer|tell|let us (see|photo\w*))\b"
    r"(?! for (it|the goods|the load|them))(?! (him|her|us) a bay)",
    r"\bin the end\b.{0,40}\b(took|accept\w*|signed|let|gave in|agreed|put|kept)\b",
    r"\b(but|then) .{0,30}\b(took it|took them|accepted|gave in|relented|came round)\b",
    r"\bdriver (refused|declined|wouldnt|rejected)\b", r"\b(insurer|insurance|surveyor|claim) .{0,20}(refus|reject|declin)",
    r"\b(refus|reject|declin)\w* (the |our |my |any |his )?(claim|offer|invoice|quote|compensation|responsibility|liability|blame|request)\b",
    r"\b(customs|border|ferry|port)\b.{0,20}\b(refus|reject|turned)")


def receiver_refused(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or REFUSE_VETO.search(s):
            continue
        if re.search(r"\b(seal|logger|recorder|probe|battery|salvage|sold|subcontract\w*)\b", s) \
                and not re.search(r"\b(refus|reject|declin)", s):
            continue
        if _says(REFUSE_POS, s) or _says(REFUSE_POS_ANY, s, neg=False):
            return True
    return False


FIRM = (r"(company|companies|haulage|haulier|hauliers|carrier|firm|firms|outfit|"
        r"operator|contractor|transporter|transport|courier|freight\w*|"
        r"forwarder|logistics|business|provider|crew|mob|lot)")
THIRD_POS = _rx(
    r"\b(another|different|second|outside|external|separate|other|third(?! of)|"
    r"independent|local|new|unknown|rival|foreign|partner) (\w+ ){0,3}" + FIRM + r"\b",
    r"\bthird ?part(y|ies)\b", r"\bsub ?contract(ed|or|ors|ing)\b", r"\b(farmed|jobbed|contracted|hired) (\w+ )?out\b", r"\boutsourced\b",
    r"\b(someone|somebody) elses? (\w+ ){0,2}(truck|lorry|trailer|cold|warehouse|depot|store|yard|driver|shed|wagon|fridge|chiller|unit)\b",
    r"\bsomeone else (carried|took|ran|drove|did|handled|finished|hauled|had|stored)\b",
    r"\b(handed|passed|gave|given|transferred|farmed|switched|entrusted) (\w+ ){0,4}(on |over |out |off )?to (a|an|another|the|some|my|our|his) (\w+ ){0,4}(firm|haulier|carrier|company|outfit|mates?|partner|courier|agent|lads|agency|operator|contractor|forwarder)\b",
    r"\b(mates?|friends?|partners?|cousins|brothers) (\w+ )?(firm|lorry|truck|company|outfit|trailer|wagon|van)\b",
    r"\b(got|hired|paid|used|called in|roped in|brought in|borrowed) (\w+ ){0,5}(haulier|carrier|outfit|firm|company|subcontractor|courier|lads|crew)\b",
    r"\b(two|2|three|3|second|extra|different) (\w+ )?(stamps?|carriers|hauliers|companies|firms|cmrs?|logos?)\b",
    r"\b(with|in|on) (his|their|her) own (wagon|truck|lorry|trailer|van|fridge van)\b",
    r"\b(agency|freelance|self employed) (driver|truck|lorry)\b",
    r"\b(relay(ed)?|transhipped|trans shipped|reloaded|cross docked) .{0,40}\b(by|onto|to|with) (a|an|another|someone|their|the) (\w+ ){0,3}(truck|lorry|trailer|haulier|firm|company|carrier|wagon)\b")
THIRD_POS_ANY = _rx(
    r"\b(wasnt|isnt|not|werent|never|aint) (one of )?(our|ours|us)\b (own )?(\w+ )?(lorry|truck|driver|vehicle|trailer|wagon|van|lads|people|who)\b",
    r"\b(lorry|truck|driver|wagon|trailer|vehicle) (\w+ ){0,5}(wasnt|isnt|not|werent|aint) (one of )?ours\b")
THIRD_VETO = _rx(
    r"\b(did|do|ran|run|drove|carried|took|finished) (it|the \w+( \w+)?|everything|them|that) ourselves\b",
    r"\bone of (ours|our own|our lads|our drivers)\b", r"\bsole custody\b", r"\bsame (company|firm|outfit|haulier|owner)\b",
    r"\b(nobody|no one|noone|none) else\b", r"\bour own (depot|people|yard|driver (did|and|took|ran|drove|carried|covered)|lads|fleet|vehicle|trucks?|lorry|staff)\b(?! .{0,25}\b(until|as far as|to the))",
    r"\b(never|didnt|failed to) (show|showed|turn|turned|came|come|arrive|arrived|needed|used)\b",
    r"\b(cancelled|stood down|not needed|wasnt needed|werent needed)\b",
    r"\bstayed (on|with|in) (our|the same|us)\b", r"\bis for the\b", r"\bdoor to door\b(?=.*\bour)",
    r"\b(sold|buyer|bought|purchas\w+|salvage)\b", r"\bpart of (our|the same) group\b",
    r"\b(quote|quoted|price|asked) (from|for|around)?\b.{0,20}\b(but|in the end)\b")


def third_party(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents, skip=("vehicle",)) or THIRD_VETO.search(s):
            continue
        if _says(THIRD_POS, s) or _says(THIRD_POS_ANY, s, neg=False):
            return True
    return False


# --------------------------------------------------------------------------
# Generator hire
# --------------------------------------------------------------------------

FUEL = re.compile(r"\b(fuel|diesel|(?<!fish )(?<!water )(?<!septic )tanks?|filler|drained|draining|siphon\w*|"
                  r"syphon\w*|sample[ds]?|jar|filters?|fuel lines?|red|dipped|dipstick|bowl)\b")
DIRT_POS = _rx(
    r"\b(contaminat\w+|dirty|filthy|manky|minging|rank|polluted|water(ed)?|watery|sediment|petrol|gasoline|unleaded|"
    r"gunk|sludge|sludgy|rust\w*|sand|sandy|grit\w*|muck|mucky|crud|slime|slimy|"
    r"algae|diesel bug|bugs?|cooking oil|chip fat|veg(etable)? oil|heating oil|kerosene|paraffin|"
    r"adblue|cloudy|murky|debris|particles|mud|muddy|silt|jelly|emulsi\w+|scum|dirt|"
    r"soil|sugar|brown|black|orange|lumpy|lumps|discolou?red|foreign (matter|material|bodies)|swimming|crap|filth|green pump)\b",
    r"\b(wrong|incorrect|unsuitable|bad|off spec|unapproved) (\w+ )?(fuel|stuff|grade|diesel|liquid|juice|type)\b",
    r"\b(like|looked like|colou?r of|looks like|more like) (\w+ ){0,2}(choc\w*|milk\w*|tea|coffee|soup|gravy|treacle|cola|beer|swamp|ditch|pond|porridge|custard)\b",
    r"\b(topped|filled) (\w+ ){0,3}(up )?(with|from) (the )?(petrol|unleaded|kerosene|wrong)\b",
    r"\b(half|mostly|full of|more) (water|muck|gunk|sludge|rust|crud|petrol)\b")
DIRT_POS_ANY = _rx(
    r"\b(fuel|diesel|sample|tank)\b.{0,25}\b(not|wasnt|isnt|far from|anything but|nowhere near) (\w+ )?(clean|clear|right|diesel|pure)\b",
    r"\b(isnt|wasnt|not|never) (\w+ )?diesel (in|that|at all|whatever)\b",
    r"\bfailed (the |its |our )?(\w+ )?(test|check|sample)s?\b")
DIRT_VETO = _rx(
    r"(?<!not )(?<!wasnt )(?<!isnt )(?<!from )(?<!but )(?<!near )\b(clean|clear) (diesel|fuel|sample|as|on|and|bill|when|at|throughout)\b",
    r"\b(came back|tested|sampled|ran|run|came out|was|is|were|all|perfectly|still|nice and|found to be|tank|diesel|fuel) (clean|clear|spotless|spot on|pure)\b(?!( \w+){0,2} (out|of water))",
    r"\b(passed|correct|right) (\w+ )?(all|every|the test|test|checks?|grade|fuel|type)\b",
    r"\b(diesel|fuel|tank)s? (is |was |itself )?(fine|ok|okay|good|spot on|perfect|great|as it should be)\b",
    r"\b(rain|water|mud|dirt|muck) (was )?(only |just )?(on|round|around|outside) (the )?(\w+ )?(cap|canopy|lid|outside|casing|bodywork|trailer)\b",
    r"\bnothing (got|went|found its way) in\b", r"\bbefore any (went|got|was|had)\b", r"\bno (sign|trace|evidence|hint)s? of\b",
    r"\b(milking|cooling|radiator|coolant|water pump|water tank|flood\w*)\b(?!.*\b(fuel|diesel)\b)",
    r"\b(air|oil) filters?\b(?!.*\b(fuel|diesel|tank)\b)")


def tank_dirty(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or DIRT_VETO.search(s):
            continue
        near = FUEL.search(s) or re.search(
            r"\b(petrol|unleaded|heating oil|kerosene|paraffin|cooking oil|chip fat|adblue)\b.{0,30}\b(in|into)\b", s) or (
            i and FUEL.search(sents[i - 1]) and re.search(r"^(it|came|full|half|there|looked|smelt|smelled|stank|was)\b", s))
        if near and (_says(DIRT_POS, s) or _says(DIRT_POS_ANY, s, neg=False)):
            return True
    return False


PAYISH = (r"(pay|paying|cover|covering|liab\w*|charges?|costs?|repairs?|invoice\w*|"
          r"bill|billed|bear|responsib\w*|damages?|quote|blame|fault|foot|settle|stand)")
ACCEPT_POS = _rx(
    r"\bagree[sd]? .{0,40}\bto be (charged|billed|invoiced)\b", r"\b(hes|shes|theyre|they are|he is|she is|customer is|client is) (\w+ )?paying for\b",
    r"\b(agree[sd]?|agreeing|accept(s|ed|ing)?|approve[sd]?|authori[sz]e[sd]?|willing|"
    r"happy|ok|okay|content|offer(s|ed|ing)?|promise[sd]?|undertak\w+|undertook|"
    r"prepared|committed|consent\w*|acknowledge[sd]?|admit(s|ted)?|take|takes|took|taking|taken|"
    r"assume[sd]?|good for|fine|signed( off)?|confirmed)\b.{0,55}\b" + PAYISH + r"\b",
    r"\b(will|ll|theyll|hell|shell|going to|gonna|insists? on|insisted on|said to|does|would|to) (\w+ )?(pay|cover|settle|foot|bear|stump up|cough up|stand)\b(?! (the |their |his )?(hire|rent))",
    r"\b(pay|pays|paid|paying|cough\w*|stump\w*|fork\w*) (\w+ ){0,3}(for|towards) (the |any |all |it|that|this|our )?(\w+ ){0,2}(damage|repairs?|dent|panel|canopy|breakage|it|that|lot|bill)\b",
    r"\b(stick|put|add|bung|chuck|whack|slap|pop|shove) (it|that|the \w+|this|them) (\w+ )?(on|onto|to) (the|his|her|their|my|our) (\w+ )?(bill|account|invoice|tab|card|slate)\b",
    r"\bfair (cop|enough|dos)\b", r"\b(see|do) (us|you|me) right\b",
    r"\b(its|thats|this ones|this is|its all|that ones|all) (\w+ )?(on|down to) (us|them|me|him|her)\b",
    r"\b(send|bill|invoice|email|ping|fire) (it |them |us |him |her |me |over |across |through |the |a |their )*(\w+ )?(invoice|bill|quote|damage|repair|office|direct|for)\b",
    r"\bgo ahead (and|with) (the |to )?(invoice|bill|charge|repair)\w*\b",
    r"\b(held|holding|hold|put|puts|holds) (his|her|their) hands? up\b", r"\bowned up to (the )?(damage|dent|scrape|knock)\b",
    r"\b(his|her|their|my|our) (own )?(fault|bad|doing|mess)\b",
    r"\bcharge (it|them|him|her|us|me|their|his|our|my)\b", r"\bmake (it|good) (good|the damage)\b",
    r"\bknock it off (the|their|his|her) deposit\b", r"\b(take|keep|deduct) (it |the \w+ )?(from|out of|off)? ?(the|their|his|her|my|our) deposit\b")
ACCEPT_VETO = _rx(
    r"\b(refus\w+|disput\w+|reject\w*|den(y|ies|ied|ying)|declin\w+|contest\w*|"
    r"withdr\w+|argu(es|ed|ing)|challeng\w+)\b",
    r"\b(not|wont|never|doesnt|dont|didnt|isnt|arent|wasnt|cant|nor|no) (\w+ ){0,4}"
    r"(pay|paying|paid|cover|covering|accept\w*|agree\w*|liable|responsible|liability|charged|theirs|down to|have it|having it|our fault|his fault|their fault|her fault|a penny)\b",
    r"\bnot (for |towards )(the |any |our )?(\w+ )?(damage|repairs?|dent|panel|canopy)\b", r"\b(laughed|hung up|whistle)\b",
    r"\bnot (a|one) (penny|cent|euro|pound|rupee|dime)\b", r"\bno way\b", r"\bnothing to do with\b",
    r"\b(there|like that|already dented|damaged) (at|on|before|when it) (delivery|arrived|came|the hire|it)\b",
    r"\b(was|were) (already )?(there|like that) (already|before|when)\b",
    r"\b(yet to|waiting for|awaiting|still waiting|havent heard|no (answer|reply|response)|think\w* (about|it over)|get back to us|depends|only if|subject to)\b",
    r"\b(we|well|our insurer|insurance|our (company|firm)) (will |ll |agreed to |have to |had to )?(pay|cover|absorb|swallow|write)\b",
    r"\b(refund\w*|cancel\w*|fuel bill|hours?|hour meter)\b(?!.*\b(damage|repair|dent)\b)")
HIRE_ONLY = re.compile(r"\b(hire|rental|rent|fuel|delivery|transport|collection|extension) (\w+ )?(invoice|bill|charges?|fees?|costs?|period)\b")
DAMAGE = re.compile(r"\b(damage[sd]?|repairs?|dent\w*|bash\w*|scrap\w+|scratch\w*|broken|panel|canopy|crack\w*|smash\w*|bent|door|knock|revers\w+|dropped|breakage)\b")


def customer_accepts(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents, skip=("back",)) or ACCEPT_VETO.search(s):
            continue
        if re.search(r"\b(withdrawn|changed (his|her|their) minds?|took (it|that) back|scrap that|false alarm)\b", s):
            continue
        if HIRE_ONLY.search(s) and not DAMAGE.search(s):
            continue
        # a change of heart in the next sentence
        if i + 1 < len(sents) and re.search(
                r"\b(rang back|called back|since then|now (says|refus\w+|disput\w+)|changed (his|her|their) minds?|withdr\w+|backed out)\b", sents[i + 1]):
            continue
        for m in ACCEPT_POS.finditer(s):
            scope = s[_clause_start(s, m.start()):m.end()]
            if NEGATED.search(scope) or re.search(r"\b(whether|(?<!as )if|unless|asked (him|her|them|the \w+) to|need\w* to|should|has to|have to|must|told (him|her|them) to|wants? us to|expect\w*)\b", scope):
                continue
            if re.search(r"\bconfirmed\b", m.group()) and not re.search(r"\b(pay|cover|liab|responsib|foot|settle)", m.group()):
                continue
            if re.search(r"^(took|taken|take|takes|taking|fine|signed)\b", m.group()) and not re.search(
                    r"\b(liab|responsib|blame|charge|cost|bill|pay|damage (form|charge|report)|cover)", m.group()):
                continue
            return True
    return False


PART = (r"(batter(y|ies)|starters?|alternators?|regulators?|avr|(fan |drive |alternator )?belts?|"
        r"controllers?|(?<!green )(?<!petrol )(?<!water )pumps?|injectors?|(fuel |oil |air )?filters?|radiators?|(starter |fan )?motors?|"
        r"parts?|components?|solenoids?|ignition|control (board|panel|unit)|circuit boards?|pcb|"
        r"fuses?|hoses?|governor|turbo|exhaust|silencer|wheels?|tyres?|breakers?|sockets?|"
        r"leads|cables?|glow plugs?|spark plugs?|thermostat|gaskets?|relays?|capacitor|"
        r"fuel cap|filler cap|bearings?|rotor|stator|sensor|display|screen|"
        r"alarm|jockey wheel|tow ?hitch|engine)")
SWAP = (r"(replaced|replacing|exchanged|swapped|swapping|swap|changed|changing|switched|fitted|fitting|substituted|"
        r"stuck|whipped|robbed|nicked|pinched|bodged|installed|traded|sorted|"
        r"replacement|cannibali[sz]ed|stripped|(took|taken|had) (\w+ ){0,3}(off|out|away)|"
        r"put (\w+ ){0,3}(in|on|one|his|their|own)|new|cheapo|aftermarket|second ?hand|knock ?off|pattern|"
        r"non genuine|generic|unbranded|removed|slung|popped|bunged|lobbed|shoved|wired in|spare)")
SWAP_POS = _rx(
    r"\b" + SWAP + r"\b.{0,60}?\b" + PART + r"\b",
    r"\b" + PART + r"\b.{0,60}?\b" + SWAP + r"\b",
    r"\b(different|another|someone elses|somebody elses|foreign|odd|strange) (\w+ ){0,2}" + PART + r"\b",
    r"\b" + PART + r"\b.{0,40}\b(different (make|brand|one|serial|model|type)|off (his|their|a|another) (van|digger|truck|machine|tractor|car))\b")
SWAP_POS_ANY = _rx(
    r"\b(not|isnt|aint|wasnt|arent|never) (one of )?(ours?|the one|the same|what) (\w+ ){0,3}?" + PART + r"\b",
    r"\b" + PART + r"\b.{0,45}\b(not|isnt|aint|wasnt|arent|never was|no longer) (ours|our|the one|the same|what we|original|genuine|the original)\b",
    r"\b" + PART + r"\b.{0,30}\b(dont|doesnt|didnt|not|wont|no longer) (match|tally|agree|correspond)\w*\b",
    r"\bserials?\b.{0,40}\b(dont|doesnt|didnt|not|wont) (match|tally|agree|correspond)\w*\b(?=.*\b" + PART + r"\b)")
SWAP_VETO = _rx(
    r"\bstuck (a|the) (hose|pump) in\b",
    r"\b(we|i|us|our (own )?(technician|engineer|fitter|mechanic|workshop|guys|lads|lad|team|man|service \w+))"
    r"( had| have| then| already| later| ourselves|d)* (replaced|swapped|changed|fitted|put|installed|stuck|did|exchanged)\b",
    r"\b(replaced|changed|swapped|fitted|installed|done|exchanged|carried out) by (us|our (own )?(technician|engineer|fitter|mechanic|workshop|team|guys|lads))\b",
    r"\bin (the|our) (workshop|yard|depot)\b", r"\bbefore (it (went|was|left)|the hire|hire|delivery|we (sent|delivered)|she went)\b",
    r"\b(are|all|is|were|was|still|has its|with its|has the|every) (\w+ )?(the )?originals?\b(?! \w+ (missing|gone|removed|replaced|swapped))",
    r"\ball (\w+ )?match\w*\b", r"\bserials? .{0,60}\b(match|matches|matched|tally|tallied)\b(?<!dont match)(?<!doesnt match)(?<!not match)(?<!didnt match)(?<!dont tally)(?<!doesnt tally)",
    r"\bleft (it|them|well) alone\b", r"\b(said|told them|told him|told her) no\b",
    r"\bnever touched (our|the generator|ours|it)\b", r"\b(its|theyre|is|are|all) ours\b",
    r"\bon their own (digger|machine|dumper|truck|van|tractor|kit|excavator|plant|generator|compressor)\b",
    r"\b(hour|hours|running hours) ?(meter|clock|counter)?\b.{0,20}\b(new|replaced|changed|swapped|fitted|stuck|sealed)\b",
    r"\b(new|replaced|changed|swapped|stick|stuck|fitted) (\w+ ){0,3}(hour )?(meter|clock)\b",
    r"\b(bill|invoice|liab\w*|pay for the (damage|repair))\b", r"\b(petrol|contaminated|sludge|sediment|gunk)\b(?!.*\b(swapped|replaced|exchanged)\b)")


def part_swapped(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or SWAP_VETO.search(s):
            continue
        if _says(SWAP_POS, s) or _says(SWAP_POS_ANY, s, neg=False):
            return True
    return False


METER = (r"((hour|hours|running|run) ?(hours )?(meter|clock|counter|reading|count|gauge)s?|meters?|clocks?|counters?|"
         r"running hours|run hours|engine hours|recorded hours|total hours|hours reading|hours (on|showing|shown)|odometer|the hours|hours)")
METER_POS = _rx(
    r"\b" + METER + r"\b.{0,70}?\b(re ?set|re ?setting|(set|wound|turned|rolled|put|gone|went|knocked|dialled|run|spun) (\w+ )?back\w*|zeroed|zero|0+|noughts?|nil|"
    r"replaced|swapped|exchanged|changed|renewed|lower|less|fewer|tampered|fiddled|messed|"
    r"tweaked|altered|manipulated|adjusted|wiped|cleared|backwards|"
    r"dropped|shrunk|gone down|went down|started (again|over|from)|starts (again|over|from)|new one|different (one|meter))\b",
    r"\b(re ?set|zeroed|wound back|turned back|rolled back|set back|replaced|swapped|changed|"
    r"tampered with|fiddled( with)?|messed with|altered|been at|got at|new|replacement|different|wound|fiddling) (\w+ ){0,3}" + METER + r"\b(?! (later|on site|of|after|before|a day|per))",
    r"\b(less|fewer|lower) (\w+ ){0,2}(hours|reading|now)\b.{0,60}\b(than|when|at)\b",
    r"\b(younger|fresher) (\w+ ){0,3}than\b", r"\bclocked (it|her|the (generator|set|machine)|back)\b",
    r"\bbeen clocked\b", r"\bback to (all )?(zero|noughts?|0+)\b",
    r"\b(lost|losing|dropped|shed) (\w+ ){0,3}hours\b(?=.*\b(meter|clock|counter|reading)\b)")
METER_POS_ANY = _rx(
    r"\b" + METER + r"\b.{0,40}\b(dont|doesnt|didnt|not) (add up|make sense|tally|follow on|match)\b",
    r"\b(isnt|not|aint) (the |our )?(same |original )?(hour )?(meter|clock) (we|that|it|she)\b",
    r"\b" + METER + r"\b.{0,25}\b(not|isnt|aint) (ours|the (one|original|same))\b")
METER_VETO = _rx(
    r"\b(asked|wanted|told|begged) (us|me|him|them) to\b.{0,60}\b(refus\w+|said no|didnt|wouldnt|declin\w+)\b", r"\bhours? (all )?(add|adds|tally|tallies) up\b",
    r"\b(trip|day|daily|service) (counter|meter|clock)\b", r"\bin (our|the) (workshop|yard|depot)\b",
    r"\bbefore (the |this )?(hire|it (went|left)|delivery|we (sent|delivered)|she went|rental)\b",
    r"\bafter (the hire|we collected|collection|it came back|return)\b",
    r"\bfollows? on (correctly|fine|properly|ok)\b", r"\b(total|totals|hours) (\w+ )?(are|is) (right|correct|fine|ok)\b",
    r"\b(checked again|rechecked|double checked|re checked)\b.*\b(fine|ok|right|correct)\b",
    r"\b(old|original) (one|meter|hour meter|clock) (is )?still\b", r"\bstill (counting|on and|fitted|sealed)\b",
    r"\b(fuel|electric\w*|water|power|kwh|parking) (meter|gauge)\b", r"\bas expected\b",
    r"\b(within|over|under|exceed\w*|extra|more than) (\w+ ){0,2}(agreed|allowed|contract\w*|allowance)\b",
    r"\boil\b.{0,20}\b(changed|change)\b", r"\bbattery\b(?!.*\b(meter|clock|counter)\b)",
    r"\b(ran|run|for|after|within|every|lasted|down for|off for|out for) (\w+ ){0,2}hours\b(?!.*\b(meter|clock|counter|reading)\b)",
    r"\b(power|generator|freezer|freezers) .{0,30}\bhours\b(?!.*\b(meter|clock|counter|reading|less|fewer|lower|than)\b)")


READING_OUT = re.compile(
    r"\b(\d+)\b[^,;\d]{0,30}\b(out|went out|left|delivery|delivered|dropped|start|sent)\b"
    r"|\b(out|delivery|delivered|start|had|was) (\w+ ){0,3}(\d+)\b")
READING_BACK = re.compile(
    r"\b(\d+)\b[^,;\d]{0,30}\b(back|now|return|returned|collection|pick ?up|end)\b"
    r"|\b(says|reads|shows|showing|reading|back|now|return|collection|pick ?up) (\w+ ){0,3}(\d+)\b")


def _reads_lower(s):
    """'310 out, 95 back': the reading at return is below the one at delivery."""
    if not re.search(r"\b(hours?|meter|clocks?|counter)\b", s):
        return False
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)
    out, back = READING_OUT.search(s), READING_BACK.search(s)
    if not out or not back:
        return False
    first = [int(g) for g in out.groups() if g and g.isdigit()]
    last = [int(g) for g in back.groups() if g and g.isdigit()]
    return last[0] < first[0]


def meter_reset(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or METER_VETO.search(s):
            continue
        if _says(METER_POS, s) or _says(METER_POS_ANY, s, neg=False) or _reads_lower(s):
            return True
    return False


PLACE = (r"(sites?|address|location|job|project|place|town|city|village|yard|"
         r"premises|venue|farm|field|postcode|plot|building site|estate|unit|"
         r"county|state|warehouse|festival|wedding|property|depot|factory|event|"
         r"side of (the )?(town|river|city|county))")
ELSE = r"(another|a different|different|second|other|new|unknown|unlisted|separate|neighbouring|nearby|next)"
MOVE = (r"(moved|moving|relocated|relocating|transferred|transferring|shifted|"
        r"shifting|towed|towing|taken|took|taking|trailered|dragged|hauled|transported|"
        r"carted|sent|lent|loaned|shipped|driven|drove|lugged|borrowed|swapped it|"
        r"ended up|turned up|found|running|sitting|working|humming|chugging|"
        r"parked|collected|collect|pick(ed|ing)? (it |her |the \w+ )?up|recovered|retrieved|"
        r"pinging|pinged|shows|showed|showing|located|traced|tracked|whisked|used|using|went|gone|been|was|is|had it|had her|send|sending|now|redeployed|wheeled|popped)")
MOVE_POS = _rx(
    r"\b(site|address|location|place|postcode) (other than|different (from|to|than))\b",
    r"\b(moved|dragged|towed|shifted|carted|hauled|took|taken|lent|trailered|wheeled|relocated) (it |her |the \w+ )?(\w+ )?(over|across|off|out|down|up|round)? ?to (the|a|an|his|her|their|some) (\w+ ){0,3}(farm|quarry|festival|yard|house|place|school|church|venue|depot|harbour|port|wedding|pub|marina|beach|factory|job|project|field)\b",
    r"\bshould have been (at|on|in)\b", r"\b(at|on|in) (our|their|his|her) other (\w+ )?(yard|site|place|job|farm|depot|project|premises)\b",
    r"\b" + MOVE + r"\b.{0,60}?\b(at|to|from|in|on|over|down|up|near|their|his|her|onto)\b.{0,20}?\b" + ELSE + r" (\w+ ){0,2}" + PLACE + r"\b",
    r"\b(moved|relocated|transferred|shifted|towed|taken|took|carted|dragged|hauled|moving|sent|ended up|running|working|sitting|found|using|used|collected|picked up)\b.{0,40}\b(elsewhere|somewhere else|off site|offsite|miles away|across town|down the road|up the road|over the (road|river|border|bridge))\b",
    r"\b(collect\w*|pick\w* up|pickup|picked|recover\w*|fetch\w*|found|sat|sitting|running)\b.{0,30}\b(from|at|in|on) (the |a |an |some )?.{0,30}\b(not|instead of|rather than) (at |in |on |from )?(the|where|what|our)\b",
    r"\b(tracker|gps|tracking|beacon)\b.{0,50}\b(another|next|different|other|miles|wrong|elsewhere|across|outside|\d+ (km|miles|k))\b",
    r"\b(its|been|shes|gone|went|was|is|sat|now) (\w+ )?(down|up|over|out|off)? ?(at |to |in |on )?(the|their|his|a|some) (\w+ ){0,2}(job|site|place|farm|project|yard|festival|venue)\b.{0,30}\b(since|for (a|the last|two|days|weeks)|now|instead|all week|last week|already)\b",
    r"\b(moved|moving|relocat\w+|shift\w+|tow\w+|transfer\w+|took|taken) (it|the \w+|her|our \w+|them)\b.{0,50}\b(permission|without|agree\w*|contract|telling|asking)\b(?=.*\b(site|address|place|project|job|location|town)\b)")
MOVE_POS_ANY = _rx(
    r"\b(address|site|location|place|postcode) (that (is|was) |which (is|was) )?not (\w+ )?(listed|named|agreed|in|on|shown|stated|covered|mentioned|authori[sz]ed)\b",
    r"\b(collect\w*|pick\w* (it )?up|fetch\w*|recover\w*|found) .{0,40}\b(instead of|rather than) (at |from )?(the|where)\b",
    r"\bnowhere near (the |our |that )?(\w+ )?(site|address|location|place)\b",
    r"\b(no (generator|sign of (it|her|the \w+)|machine|set|kit)|nothing there|(generator|set|machine|it|she) (wasnt|isnt|not) (there|at the|on the|on site))\b"
    r".{0,120}\b(been|moved|gone|taken|took|job|other|another|shifted|lent|loaned|borrowed|town|down the|up the|over|sent)\b",
    r"\b(collect\w*|pick\w* up|picked|found|recover\w*|running|sitting)\b.{0,50}\b(not|isnt|wasnt|instead of) (the |at the |on the )?(one |address |site |place |\w+ )?(\w+ )?(on|in|like|from) (the |our )?(contract|paperwork|ticket|agreement|order|docket|hire)\b",
    r"\b(isnt|not|wasnt) (at |on )?(the )?(site|address|place|location) (we|on the|in the|agreed|it was|named|stated)\b",
    r"\bnot at the (agreed|contract\w*|stated|named|right|delivery) (site|address|location|place)\b")
MOVE_VETO = _rx(
    r"\bstay(ed|s) (put|at|on|where|there|in)\b", r"\bnever (left|moved|budged|went)\b",
    r"\b(ask\w*|enquir\w+|inquir\w+) (about|if|whether)\b", r"\b(did not|didnt|hasnt|had not|hadnt|not) (leave|left|move|moved|budge)\b",
    r"\b(same|contract|contracted|agreed) (address|site|building|yard|location|place|plot|premises)\b(?=.*\b(throughout|still|where|all|whole|never|on)\b)(?<!not the same site)",
    r"\bstill (the|at the|on the|within) (same |agreed )?(address|site|location|plot|contract)\b",
    r"\b(we|i) (said|told (them|him|her)) no\b", r"\bround the (back|side|corner of the same)\b",
    r"\bsame (building|yard|plot|field|premises|site)\b",
    r"\btracker (was |is |had been )?(on the wrong|faulty|wrong|playing up|out)\b",
    r"\bglitch\w*\b", r"\bstood (next to|beside|by) (it|her)\b",
    r"\b(we|our (driver|lads|team|own)) (moved|relocated|shifted|took|transferred) (it|the \w+|her)\b(?! up)",
    r"\b(fitted|swapped|replaced|battery|starter|alternator|petrol|fuel|bill|invoice|liab\w*|lights? out)\b(?!.*\b(moved|relocated|towed|address)\b)",
    r"\b(our|their) (other|next) (hire|machine|generator|set)\b")


def moved_site(sents):
    for i, s in enumerate(sents):
        if _dropped(s, i, sents) or MOVE_VETO.search(s):
            continue
        if _says(MOVE_POS, s) or _says(MOVE_POS_ANY, s, neg=False):
            return True
        if i + 1 < len(sents) and re.search(r"\b(no (generator|sign of (it|her))|(wasnt|not) there)\b", s) \
                and re.search(r"\b(moved|other|another|been|shifted|took|taken|job|towed)\b", sents[i + 1]) \
                and not MOVE_VETO.search(sents[i + 1]):
            return True
    return False


OUT = re.compile(
    r"\b(power (cut|cuts|failure|failed|loss|outage|went|dropped|died|off|supply (failed|dropped|cut|stopped|went)|interruption|tripped|vanished|gone)|"
    r"loss of power|lost (all )?(power|electric\w*|supply)|outages?|black ?outs?|failed|failure|cut (out|off)|cutting out|died|dies|dead generator|"
    r"tripp(ed|ing)( out)?|stopped (\w+ )?(supplying|working|running|generating|overnight|in|during|mid)?|dropped out|conked( out)?|packed (in|up)|"
    r"lights (went |were )?(out|off)|(no|without) (juice|power|electric\w*|supply|lights)|shut (itself )?(down|off)|"
    r"gave up( the ghost)?|went (down|dead|dark|bang|pop|silent|quiet)|(generator|set|she|it) went off|broke down|"
    r"breakdown|stalled|stall|kaput|ran dry|croaked|spluttered|let (them|him|her|us) down|seized|unplanned stop|interruption)\b")
HARM_POS = _rx(
    r"\b(lost|lose|losing) (?!(power|electric|all power|supply|contact|the (key|plot|paperwork)))",
    r"\b(suffered|suffering|caus\w+|led to|resulted in|result was) .{0,30}\b(loss|losses|damage|cost\w*)\b",
    r"\b(loss|losses) (of (?!power)|worth|totall\w+|claimed)",
    r"\b(ruined|ruining|spoil(ed|t)|spoiling|gone off|went off (in|before|and)|rotted|rotten|wasted|written off|write off|destroyed|"
    r"thawed|melted|defrosted|curdled|perished|scrapped|fried|corrupted|out of pocket|suffocated|drowned)\b",
    r"\b(bin|binned|binning|skip|skipped|chuck\w*|threw|thrown|throw|dump\w*|pour\w*)\b",
    r"\b(cancel\w*|refund\w*|abandon\w*|postpone\w*|called (it )?off|walked (out|off)?|sent (\w+ ){0,3}home|send (\w+ ){0,3}home|"
    r"had to (shut|close|stop|scrap|evacuate|pay|rebook|hire|refund)|closed (early|for|the)|turn(ed|ing)? (\w+ ){0,3}away|missed (the|a|his|her|their) (\w+ )?(deadline|order|delivery|slot))\b",
    r"\b(servers?|computers?|equipment|stock|food|tills?|machines?|fridges?|freezers?|data|kit) (\w+ ){0,4}(damaged|ruined|wrecked|broken|lost|dead|bricked|blown|gone|knackered)\b",
    r"\bdamaged (the |their |his |her )?(servers?|computers?|equipment|stock|machines?)\b",
    r"\bdead (\w+ )?(fish|koi|birds?|chicks?|chickens?|stock|animals|plants|lobsters?|crabs?|prawns?)\b|\b(fish|koi|birds|chicks|chickens|lobsters|plants) (\w+ ){0,3}(dead|died)\b",
    r"\b(everyone|everybody|people|guests|punters|customers) (their|his|her) money back\b", r"\b(mush|slush|a write off|inedible|unsellable|unusable)\b",
    r"\bcost(ing)? (him|her|them|the customer|the hirer|the client) ", r"\b(want\w*|claim\w*|demand\w*|asking for|seeking) (\w+ ){0,3}(compensation|damages|for lost|for the lost)\b",
    r"\b(fuming|livid|in bits|in tears|gutted)\b")
HARM_VETO = _rx(
    r"\b(no|without|any) (\w+ )?(harm|loss|losses|damage|interruption|power cut|outage|cost|effect|impact)\b(?=.*)(?<!any warning)",
    r"\b(did not|didnt|hasnt|not|never) (\w+ )?(caus\w+|los[et]|suffer\w*|affect\w*|spoil\w*|damage\w*|cost)\b",
    r"\blost nothing\b", r"\bnothing (\w+ ){0,5}(lost|affected|damaged|spoil\w*|ruined|harmed|thrown)\b",
    r"\b(uninterrupted|continuous(ly)?|never (went off|failed|stopped|missed|dropped|cut|happened|lost))\b",
    r"\bon the mains\b", r"\b(thief|thieves|stolen|theft|burgl\w+)\b", r"\b(were|was) empty\b",
    r"\bran (sweet|fine|perfectly|like a dream|smooth\w*|all night)\b",
    r"\b(worried|afraid|feared|concern\w*|in case)\b", r"\b(meter|clock|counter|tracker|starter)\b(?!.*\b(refund|cancel|spoil|freezer|food|stock)\w*)",
    r"\b(no one|nobody) (\w+ )?(noticed|affected|minded)\b", r"\b(nothing|none) (of|was|were|got) .{0,30}(affected|lost|spoil\w*|damaged)\b",
    r"\b(backup|back up|ups|spare (generator|set)|batteries) (kicked|took|cut|held|kept|covered)\b",
    r"\bbefore (the hire|we delivered|our generator)\b", r"\bmains (failed|power|cut|went|outage)\b")


def outage_harm(sents):
    for i, s in enumerate(sents):
        out = OUT.search(s)
        if not out or _dropped(s, i, sents) or HARM_VETO.search(s):
            continue
        rest = s[:out.start()] + " ~ " + s[out.end():]
        if _says(HARM_POS, rest):
            return True
        if i + 1 < len(sents):
            nxt = sents[i + 1]
            if not HARM_VETO.search(nxt) and not _dropped(nxt, i + 1, sents) and _says(HARM_POS, nxt) \
                    and not re.search(r"\b(repair|dent|panel|canopy|battery|meter|petrol|tank)\b", nxt):
                return True
    return False


RULES = {
    "coldchain": {
        "seal_broken": seal_broken,
        "driver_warned": driver_warned,
        "salvage_sold": salvage_sold,
        "logger_reset": logger_reset,
        "receiver_refused": receiver_refused,
        "third_party": third_party,
    },
    "gensets": {
        "tank_dirty": tank_dirty,
        "customer_accepts": customer_accepts,
        "part_swapped": part_swapped,
        "meter_reset": meter_reset,
        "moved_site": moved_site,
        "outage_harm": outage_harm,
    },
}


def facts_in(note: str, domain: str, wanted: list[str]) -> dict[str, bool]:
    """Say, for each wanted fact, whether the note states that it happened."""
    rules = RULES[domain]
    sentences = [c for c in (_clean(p) for p in _split(note)) if c]
    return {fact: bool(rules[fact](sentences)) if fact in rules else False
            for fact in wanted}
