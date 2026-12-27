"""Two invented business domains. Nothing here comes from a real company."""
PACKS = {
 "coldchain": {
  "title": "Claims on chilled freight",
  "intro": "An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).",
  "states": ["INTAKE","EVIDENCE","COLD CHECK","LIABILITY","VALUATION","SENIOR REVIEW","ON HOLD","OFFER","RECOVERY"],
  "nums": [["declared_value","declared value of the load","EUR",2000,90000,[10000,25000,40000,60000]],
           ["pallets","number of pallets","",1,40,[5,12,20,30]],
           ["contract_months","months the shipper has been under contract","",0,60,[6,12,24,36]]],
  "enums": [["lane","transport lane",["road","rail","air","sea"]],
            ["cover","cover type",["basic","extended","named-peril"]],
            ["cargo","cargo group",["vaccines","dairy","flowers","fish"]]],
  "ev_nums": [["amount","amount named in this event","EUR",0,20000,[1500,4000,8000,12000]],
              ["gap_days","days since the previous event","",0,40,[3,7,14,21]]],
  "ev_kind": ["report","document","call","inspection"],
  "marks": ["late notice","logger gap","shared fault","repeat claimant","capped"],
  "holdname": "ON HOLD",
  "facts": {
   "seal_broken": "the door seal was found broken or cut on arrival",
   "driver_warned": "the driver was told about the cold problem before unloading",
   "salvage_sold": "part of the damaged goods has already been sold on",
   "logger_reset": "the temperature logger was restarted during the trip",
   "receiver_refused": "the receiver refused to take the goods",
   "third_party": "another company handled the goods on the way"}},
 "gensets": {
  "title": "Closing hire jobs for site generators",
  "intro": "A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).",
  "states": ["RETURNED","FUEL CHECK","DAMAGE CHECK","METER REVIEW","COST SPLIT","MANAGER REVIEW","PARKED","READY TO BILL","WRITE-OFF REVIEW"],
  "nums": [["job_value","agreed value of the hire job","EUR",300,24000,[1500,5000,9000,16000]],
           ["units","number of generators on the job","",1,16,[2,4,7,11]],
           ["site_km","distance to the site in km","",1,400,[30,80,150,250]]],
  "enums": [["customer","customer group",["builder","festival","hospital","film crew"]],
            ["plan","service plan",["none","standard","full"]],
            ["fuel","fuel type",["diesel","HVO","gas"]]],
  "ev_nums": [["cost","cost named in this event","EUR",0,6000,[250,900,2000,3500]],
              ["run_hours","extra run hours reported in this event","",0,200,[10,40,80,120]]],
  "ev_kind": ["return slip","workshop note","phone call","meter reading"],
  "marks": ["disputed","meter doubt","shared cost","key customer","deposit kept"],
  "holdname": "PARKED",
  "facts": {
   "tank_dirty": "dirty or wrong fuel was found in the tank",
   "customer_accepts": "the customer agrees to pay for the damage",
   "part_swapped": "someone on site swapped a part of the machine",
   "meter_reset": "the hour meter was set back or replaced during the hire",
   "moved_site": "the generator was moved to another site than agreed",
   "outage_harm": "a power cut during the hire caused the customer a loss"}},
}
CELLS = {}
base = dict(size="mid", checks=8, memory=1, exc=1, text="clear")
CELLS["mid"] = base
for k, vs in dict(size=["small","big"], checks=[3,16], memory=[0,2], exc=[0,3], text=["fields","messy"]).items():
    for v in vs: CELLS[f"{k}-{v}"] = {**base, k: v}
CELLS["all-easy"] = dict(size="small", checks=3, memory=0, exc=0, text="fields")
CELLS["all-hard"] = dict(size="big", checks=16, memory=2, exc=3, text="messy")
SIZE = {"small": (3, 3), "mid": (5, 6), "big": (9, 12)}   # states, steps
CELLS["extreme"] = dict(size="huge", checks=32, memory=2, exc=3, text="messy")   # added after the big chat model got every all-hard file right
SIZE["huge"] = (9, 30)
CELLS["sensible"] = dict(size="big", checks=8, memory=2, exc=2, text="messy")   # written by hand so that the rules make business sense
