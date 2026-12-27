# Claims on chilled freight
An insurer of chilled freight works through claims. Each claim file has fixed details and receives events over time (a report, a document, a call, an inspection).

How to read the rules: a file starts in INTAKE with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to ON HOLD from ON HOLD (staying there) also counts as being moved into it.

### State INTAKE
1. If the cargo group is 'flowers', stay in INTAKE.
2. If the temperature logger was restarted during the trip, move to ON HOLD.
3. In every other case, move to ON HOLD.

### State VALUATION
1. If this event is a 'call', move to ON HOLD.
2. If the transport lane is 'sea' and the declared value of the load is 60,000 EUR or less, move to ON HOLD.
3. In every other case, stay in VALUATION.

### State ON HOLD
1. If this event is a 'document', move to VALUATION.
2. If the months the shipper has been under contract is 24 or less, move to INTAKE.
3. In every other case, stay in ON HOLD.

# FILES

## File 1
- declared value of the load: 66,032 EUR
- number of pallets: 22
- months the shipper has been under contract: 11
- transport lane: sea
- cover type: named-peril
- cargo group: vaccines

EVENT 1
- kind of event: inspection
- amount named in this event: 385 EUR
- days since the previous event: 38
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: document
- amount named in this event: 17,114 EUR
- days since the previous event: 28
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: inspection
- amount named in this event: 3,082 EUR
- days since the previous event: 31
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

## File 2
- declared value of the load: 60,000 EUR
- number of pallets: 38
- months the shipper has been under contract: 6
- transport lane: road
- cover type: named-peril
- cargo group: flowers

EVENT 1
- kind of event: call
- amount named in this event: 4,332 EUR
- days since the previous event: 30
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: call
- amount named in this event: 7,999 EUR
- days since the previous event: 21
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: inspection
- amount named in this event: 8,588 EUR
- days since the previous event: 24
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 3
- declared value of the load: 17,192 EUR
- number of pallets: 26
- months the shipper has been under contract: 37
- transport lane: air
- cover type: basic
- cargo group: dairy

EVENT 1
- kind of event: call
- amount named in this event: 7,229 EUR
- days since the previous event: 2
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: inspection
- amount named in this event: 9,162 EUR
- days since the previous event: 8
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: call
- amount named in this event: 10,270 EUR
- days since the previous event: 21
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

## File 4
- declared value of the load: 38,768 EUR
- number of pallets: 33
- months the shipper has been under contract: 5
- transport lane: rail
- cover type: named-peril
- cargo group: vaccines

EVENT 1
- kind of event: report
- amount named in this event: 18,226 EUR
- days since the previous event: 21
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: document
- amount named in this event: 4,001 EUR
- days since the previous event: 19
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: call
- amount named in this event: 12,000 EUR
- days since the previous event: 9
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 5
- declared value of the load: 40,000 EUR
- number of pallets: 27
- months the shipper has been under contract: 4
- transport lane: rail
- cover type: extended
- cargo group: dairy

EVENT 1
- kind of event: inspection
- amount named in this event: 546 EUR
- days since the previous event: 15
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 2
- kind of event: inspection
- amount named in this event: 562 EUR
- days since the previous event: 7
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: report
- amount named in this event: 3,005 EUR
- days since the previous event: 1
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

## File 6
- declared value of the load: 51,568 EUR
- number of pallets: 13
- months the shipper has been under contract: 4
- transport lane: sea
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: report
- amount named in this event: 1,020 EUR
- days since the previous event: 21
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 2
- kind of event: document
- amount named in this event: 8,999 EUR
- days since the previous event: 26
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: document
- amount named in this event: 810 EUR
- days since the previous event: 0
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 7
- declared value of the load: 75,665 EUR
- number of pallets: 10
- months the shipper has been under contract: 44
- transport lane: air
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: report
- amount named in this event: 2,792 EUR
- days since the previous event: 11
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: document
- amount named in this event: 1,683 EUR
- days since the previous event: 34
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

EVENT 3
- kind of event: report
- amount named in this event: 6,208 EUR
- days since the previous event: 38
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 8
- declared value of the load: 82,767 EUR
- number of pallets: 6
- months the shipper has been under contract: 6
- transport lane: air
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: document
- amount named in this event: 4,008 EUR
- days since the previous event: 0
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

EVENT 2
- kind of event: inspection
- amount named in this event: 4,001 EUR
- days since the previous event: 31
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: inspection
- amount named in this event: 16,733 EUR
- days since the previous event: 36
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

## File 9
- declared value of the load: 9,003 EUR
- number of pallets: 31
- months the shipper has been under contract: 3
- transport lane: sea
- cover type: extended
- cargo group: dairy

EVENT 1
- kind of event: document
- amount named in this event: 5,727 EUR
- days since the previous event: 32
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 2
- kind of event: document
- amount named in this event: 6,379 EUR
- days since the previous event: 21
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: inspection
- amount named in this event: 16,705 EUR
- days since the previous event: 17
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 10
- declared value of the load: 80,923 EUR
- number of pallets: 19
- months the shipper has been under contract: 34
- transport lane: air
- cover type: basic
- cargo group: dairy

EVENT 1
- kind of event: report
- amount named in this event: 1,500 EUR
- days since the previous event: 21
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 2
- kind of event: inspection
- amount named in this event: 8,362 EUR
- days since the previous event: 8
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: inspection
- amount named in this event: 1,499 EUR
- days since the previous event: 35
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

## File 11
- declared value of the load: 25,006 EUR
- number of pallets: 17
- months the shipper has been under contract: 39
- transport lane: air
- cover type: named-peril
- cargo group: vaccines

EVENT 1
- kind of event: call
- amount named in this event: 1,500 EUR
- days since the previous event: 26
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: document
- amount named in this event: 16,331 EUR
- days since the previous event: 14
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: call
- amount named in this event: 4,956 EUR
- days since the previous event: 8
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

## File 12
- declared value of the load: 37,936 EUR
- number of pallets: 30
- months the shipper has been under contract: 2
- transport lane: sea
- cover type: extended
- cargo group: flowers

EVENT 1
- kind of event: inspection
- amount named in this event: 3,626 EUR
- days since the previous event: 7
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

EVENT 2
- kind of event: document
- amount named in this event: 3,999 EUR
- days since the previous event: 27
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: document
- amount named in this event: 724 EUR
- days since the previous event: 9
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 13
- declared value of the load: 64,554 EUR
- number of pallets: 20
- months the shipper has been under contract: 11
- transport lane: air
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 2,882 EUR
- days since the previous event: 11
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: call
- amount named in this event: 16,928 EUR
- days since the previous event: 35
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: report
- amount named in this event: 3,089 EUR
- days since the previous event: 40
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 14
- declared value of the load: 60,000 EUR
- number of pallets: 17
- months the shipper has been under contract: 23
- transport lane: air
- cover type: named-peril
- cargo group: dairy

EVENT 1
- kind of event: call
- amount named in this event: 3,719 EUR
- days since the previous event: 40
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 2
- kind of event: document
- amount named in this event: 10,572 EUR
- days since the previous event: 39
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: inspection
- amount named in this event: 761 EUR
- days since the previous event: 36
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 15
- declared value of the load: 70,160 EUR
- number of pallets: 28
- months the shipper has been under contract: 24
- transport lane: rail
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 8,000 EUR
- days since the previous event: 13
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

EVENT 2
- kind of event: document
- amount named in this event: 4,000 EUR
- days since the previous event: 8
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: call
- amount named in this event: 12,285 EUR
- days since the previous event: 32
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 16
- declared value of the load: 45,430 EUR
- number of pallets: 16
- months the shipper has been under contract: 12
- transport lane: sea
- cover type: extended
- cargo group: dairy

EVENT 1
- kind of event: report
- amount named in this event: 10,583 EUR
- days since the previous event: 16
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 2
- kind of event: document
- amount named in this event: 19,600 EUR
- days since the previous event: 10
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: inspection
- amount named in this event: 735 EUR
- days since the previous event: 11
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

## File 17
- declared value of the load: 31,417 EUR
- number of pallets: 6
- months the shipper has been under contract: 30
- transport lane: rail
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: document
- amount named in this event: 4,863 EUR
- days since the previous event: 14
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: report
- amount named in this event: 19,407 EUR
- days since the previous event: 30
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 3
- kind of event: inspection
- amount named in this event: 10,663 EUR
- days since the previous event: 13
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

## File 18
- declared value of the load: 70,487 EUR
- number of pallets: 34
- months the shipper has been under contract: 1
- transport lane: air
- cover type: extended
- cargo group: dairy

EVENT 1
- kind of event: call
- amount named in this event: 5,022 EUR
- days since the previous event: 2
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 2
- kind of event: call
- amount named in this event: 4,369 EUR
- days since the previous event: 32
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: document
- amount named in this event: 7,379 EUR
- days since the previous event: 38
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

## File 19
- declared value of the load: 8,725 EUR
- number of pallets: 19
- months the shipper has been under contract: 24
- transport lane: road
- cover type: basic
- cargo group: vaccines

EVENT 1
- kind of event: document
- amount named in this event: 2,054 EUR
- days since the previous event: 29
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 2
- kind of event: document
- amount named in this event: 7,499 EUR
- days since the previous event: 5
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

EVENT 3
- kind of event: call
- amount named in this event: 2,136 EUR
- days since the previous event: 33
- fact list:
  - the temperature logger was restarted during the trip: no
  - the receiver refused to take the goods: yes
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: no

## File 20
- declared value of the load: 25,000 EUR
- number of pallets: 23
- months the shipper has been under contract: 23
- transport lane: sea
- cover type: named-peril
- cargo group: vaccines

EVENT 1
- kind of event: call
- amount named in this event: 12,730 EUR
- days since the previous event: 4
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: yes
  - another company handled the goods on the way: yes

EVENT 2
- kind of event: document
- amount named in this event: 3,804 EUR
- days since the previous event: 37
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no

EVENT 3
- kind of event: inspection
- amount named in this event: 18,641 EUR
- days since the previous event: 13
- fact list:
  - the temperature logger was restarted during the trip: yes
  - the receiver refused to take the goods: no
  - the door seal was found broken or cut on arrival: no
  - another company handled the goods on the way: no