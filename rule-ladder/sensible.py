"""One claim process written by hand, so the rules make business sense. Invented; the random machines are the main test, this one checks that the result isn't an artefact of odd rules."""
import json, re
from ladder import *
P = PACKS["coldchain"]
SRC = """
INTAKE
gap_days>14 -> EVIDENCE +late notice | unless contract_months>36 | logger_reset
receiver_refused & kind=report -> COLD CHECK
seal_broken -> LIABILITY | unless receiver_refused
declared_value>60000 & cover=basic -> SENIOR REVIEW | unless contract_months>24
salvage_sold & !mark:capped -> ON HOLD +capped
kind=document & gap_days<=7 -> COLD CHECK
else -> EVIDENCE
EVIDENCE
logger_reset & !mark:logger gap -> COLD CHECK +logger gap
mark:late notice & gap_days>21 -> ON HOLD | unless total>16000
kind=document & cargo=vaccines -> SENIOR REVIEW | unless driver_warned | mark:logger gap
kind=inspection -> COLD CHECK
seal_broken & third_party -> LIABILITY +shared fault
amount>8000 & kind=call -> ON HOLD | unless contract_months>12
else -> EVIDENCE
COLD CHECK
logger_reset & cargo=vaccines -> SENIOR REVIEW +logger gap
driver_warned & !third_party -> LIABILITY | unless mark:logger gap | seal_broken
driver_warned & third_party -> LIABILITY +shared fault
mark:logger gap & kind=report -> EVIDENCE -logger gap | unless holds>=2
receiver_refused & pallets>20 -> LIABILITY
kind=inspection & gap_days<=7 -> VALUATION | unless mark:late notice
total>24000 -> SENIOR REVIEW
else -> LIABILITY
LIABILITY
cover=named-peril & !seal_broken -> OFFER +capped | unless driver_warned
third_party & lane=sea -> VALUATION +shared fault
mark:shared fault & amount>4000 -> SENIOR REVIEW | unless cover=extended | mark:repeat claimant
mark:late notice & cover=basic -> OFFER +capped | unless driver_warned | gap_days>21
seal_broken -> VALUATION
kind=call -> ON HOLD | unless contract_months>24
else -> VALUATION
VALUATION
salvage_sold & !mark:capped -> LIABILITY +capped
declared_value>40000 & amount>8000 -> SENIOR REVIEW | unless mark:capped
total>32000 & !mark:repeat claimant -> SENIOR REVIEW +repeat claimant
mark:shared fault & kind=document -> OFFER | unless receiver_refused
pallets<=5 & amount<=1500 -> OFFER
kind=inspection -> COLD CHECK | unless mark:logger gap
gap_days>21 -> ON HOLD
else -> OFFER
SENIOR REVIEW
mark:repeat claimant & mark:late notice -> ON HOLD | unless cargo=vaccines
kind=inspection & driver_warned -> VALUATION -shared fault
holds>=2 -> OFFER +capped | unless total>32000
kind=document & !logger_reset -> VALUATION | unless mark:logger gap | contract_months>36
seal_broken & lane=road -> LIABILITY
amount>12000 -> SENIOR REVIEW +repeat claimant
else -> VALUATION
ON HOLD
kind=call & gap_days<=3 -> ON HOLD
kind=document & mark:logger gap -> EVIDENCE -logger gap
kind=document -> COLD CHECK | unless mark:late notice | contract_months>12
gap_days>21 & !mark:capped -> OFFER +capped
receiver_refused -> LIABILITY
holds>=3 -> SENIOR REVIEW
else -> EVIDENCE
OFFER
kind=call & amount>4000 -> VALUATION | unless mark:capped
salvage_sold & !mark:shared fault -> LIABILITY +shared fault
third_party & mark:capped -> SENIOR REVIEW
kind=document & total>24000 -> SENIOR REVIEW | unless contract_months>36
gap_days>21 -> ON HOLD
driver_warned & mark:late notice -> LIABILITY -late notice
else -> OFFER
"""
N = {x[0] for x in P["nums"]}; EN = {x[0] for x in P["ev_nums"]}
def at(s):
    s = s.strip()
    if s.startswith("mark:"): return dict(t="mark", m=s[5:], on=True)
    if s.startswith("!mark:"): return dict(t="mark", m=s[6:], on=False)
    if s.startswith("total>"): return dict(t="total", v=int(s[6:]))
    if s.startswith("holds>="): return dict(t="holds", v=int(s[7:]))
    if s.startswith("kind="): return dict(t="kind", v=s[5:])
    m = re.match(r"(\w+)(>|<=)(\d+)$", s)
    if m: return dict(t="num", src="rec" if m[1] in N else "ev", f=m[1], op=m[2], v=int(m[3]))
    m = re.match(r"(\w+)=(.+)$", s)
    if m: return dict(t="enum", f=m[1], v=m[2])
    if s.startswith("!"): return dict(t="nofact", f=s[1:])
    assert s in P["facts"], s; return dict(t="fact", f=s)
m = dict(id="coldchain-sensible-0", pack="coldchain", cell="sensible", states=[], hold="ON HOLD", money="amount", facts=sorted(P["facts"]), steps=12, rules={}, moves={})
for l in SRC.strip().split("\n"):
    if "->" not in l: s = l.strip(); m["states"].append(s); m["rules"][s] = []; continue
    c, r = l.split("->"); parts = [x.strip() for x in r.split("|")]; mv = re.match(r"([A-Z ]+?)(?: ([+-])(.+))?$", parts[0])
    do = dict(to=mv[1].strip(), set=[mv[3]] if mv[2] == "+" else [], clear=[mv[3]] if mv[2] == "-" else [])
    m["rules"][s].append({"if": [] if c.strip() == "else" else [at(a) for a in c.split("&")], "unless": [at(p.replace("unless ", "")) for p in parts[1:]], "do": do})
for s in m["states"]:
    for r in m["rules"][s]:
        assert r["do"]["to"] in m["rules"]
        if r["do"] not in m["moves"].setdefault(s, []): m["moves"][s].append(r["do"])
json.dump(m, open("machines/coldchain-sensible-0.json", "w"), indent=1)
