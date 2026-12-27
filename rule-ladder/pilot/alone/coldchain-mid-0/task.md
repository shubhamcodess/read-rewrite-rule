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

# FILES

## File 1
- declared value of the load: 87,052 EUR
- number of pallets: 16
- months the shipper has been under contract: 41
- transport lane: sea
- cover type: named-peril
- cargo group: fish

EVENT 1
- kind of event: inspection
- amount named in this event: 12,706 EUR
- days since the previous event: 2
- note: "The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Called back, no answer first time. The full set of readings is available, and the unit was never rebooted during the trip. The goods passed through the hands of an outside logistics provider en route. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor."

EVENT 2
- kind of event: inspection
- amount named in this event: 19,426 EUR
- days since the previous event: 33
- note: "The logger's event history shows no stop or start commands en route. Weather was fine all day. The goods passed through the hands of an outside logistics provider en route."

EVENT 3
- kind of event: inspection
- amount named in this event: 11,750 EUR
- days since the previous event: 18
- note: "The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. Called back, no answer first time. The goods passed through the hands of an outside logistics provider en route."

EVENT 4
- kind of event: report
- amount named in this event: 6,924 EUR
- days since the previous event: 0
- note: "Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. The surveyor observed that the seal on the reefer doors had been forced open prior to arrival. The driver admits to having reset the temperature recorder at a rest stop. Photos are on the shared drive."

EVENT 5
- kind of event: report
- amount named in this event: 9,715 EUR
- days since the previous event: 15
- note: "Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. Contact person is on leave until Monday."

EVENT 6
- kind of event: call
- amount named in this event: 6,269 EUR
- days since the previous event: 24
- note: "Copy of the CMR attached. The trailer was received with its seal in place and in good order. The logger was started once at loading and stopped once at delivery. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. There was no transfer to another haulier and no stop at an external warehouse."

## File 2
- declared value of the load: 24,999 EUR
- number of pallets: 40
- months the shipper has been under contract: 36
- transport lane: rail
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 10,625 EUR
- days since the previous event: 15
- note: "Paperwork came in one bundle. The recording begins again from zero partway along the route because the unit was restarted. The driver had been made aware of the refrigeration fault by our team before the first pallet came off."

EVENT 2
- kind of event: call
- amount named in this event: 17,425 EUR
- days since the previous event: 10
- note: "Contact person is on leave until Monday. The goods passed through the hands of an outside logistics provider en route."

EVENT 3
- kind of event: call
- amount named in this event: 7,293 EUR
- days since the previous event: 18
- note: "The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. File checked against the booking. Unloading was completed before anyone raised the cooling fault with the driver."

EVENT 4
- kind of event: document
- amount named in this event: 3,611 EUR
- days since the previous event: 26
- note: "During transit the cargo was transferred to a different company's vehicle. Warehouse staff noted at check-in that the bolt seal had been sawn through. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading. The logger's event history shows no stop or start commands en route. Contact person is on leave until Monday."

EVENT 5
- kind of event: report
- amount named in this event: 11,048 EUR
- days since the previous event: 6
- note: "The logger's event history shows no stop or start commands en route. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Dock was busy, sorry for the short note. The surveyor confirms that the container seal showed no sign of cutting or tampering on arrival."

EVENT 6
- kind of event: call
- amount named in this event: 9,152 EUR
- days since the previous event: 13
- note: "The temperature deviation was discovered only after the driver had departed, so the driver was never warned. Paperwork came in one bundle."

## File 3
- declared value of the load: 13,398 EUR
- number of pallets: 31
- months the shipper has been under contract: 44
- transport lane: rail
- cover type: extended
- cargo group: vaccines

EVENT 1
- kind of event: document
- amount named in this event: 19,285 EUR
- days since the previous event: 39
- note: "The surveyor observed that the seal on the reefer doors had been forced open prior to arrival. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. The recording begins again from zero partway along the route because the unit was restarted. Copy of the CMR attached."

EVENT 2
- kind of event: inspection
- amount named in this event: 14,356 EUR
- days since the previous event: 11
- note: "File checked against the booking. We notified the driver of the temperature deviation as soon as the doors were opened, ahead of unloading. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. No one reset or switched off the temperature recorder between origin and destination."

EVENT 3
- kind of event: inspection
- amount named in this event: 16,208 EUR
- days since the previous event: 22
- note: "Copy of the CMR attached. The temperature deviation was discovered only after the driver had departed, so the driver was never warned. The carrier confirms that no outside firm was involved in transport or storage en route."

EVENT 4
- kind of event: inspection
- amount named in this event: 12,000 EUR
- days since the previous event: 3
- note: "Warehouse staff noted at check-in that the bolt seal had been sawn through. Photos are on the shared drive. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading."

EVENT 5
- kind of event: call
- amount named in this event: 3,395 EUR
- days since the previous event: 22
- note: "The driver had been made aware of the refrigeration fault by our team before the first pallet came off. The driver admits to having reset the temperature recorder at a rest stop. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. Only one company, the contracted carrier, had the goods from loading to delivery. Contact person is on leave until Monday."

EVENT 6
- kind of event: call
- amount named in this event: 3,412 EUR
- days since the previous event: 3
- note: "Photographs taken at check-in show the bolt seal fully closed and undamaged. Device history lists a stop command followed by a new start command while the truck was between the two depots. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. File checked against the booking."

## File 4
- declared value of the load: 14,201 EUR
- number of pallets: 6
- months the shipper has been under contract: 54
- transport lane: rail
- cover type: extended
- cargo group: vaccines

EVENT 1
- kind of event: report
- amount named in this event: 11,314 EUR
- days since the previous event: 22
- note: "Contact person is on leave until Monday. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. The seal applied at loading was no longer intact when the vehicle was received at destination. During transit the cargo was transferred to a different company's vehicle."

EVENT 2
- kind of event: report
- amount named in this event: 3,955 EUR
- days since the previous event: 4
- note: "Contact person is on leave until Monday. The recording begins again from zero partway along the route because the unit was restarted."

EVENT 3
- kind of event: inspection
- amount named in this event: 14,178 EUR
- days since the previous event: 31
- note: "Only one company, the contracted carrier, had the goods from loading to delivery. Copy of the CMR attached. Device history lists a stop command followed by a new start command while the truck was between the two depots."

EVENT 4
- kind of event: call
- amount named in this event: 15,599 EUR
- days since the previous event: 5
- note: "Called back, no answer first time. No notice of the cold chain problem was given to the driver, either before or during unloading. The surveyor confirms that the container seal showed no sign of cutting or tampering on arrival."

EVENT 5
- kind of event: inspection
- amount named in this event: 11,034 EUR
- days since the previous event: 29
- note: "The full set of readings is available, and the unit was never rebooted during the trip. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading. During transit the cargo was transferred to a different company's vehicle. Weather was fine all day. The seal applied at loading was no longer intact when the vehicle was received at destination."

EVENT 6
- kind of event: inspection
- amount named in this event: 4,936 EUR
- days since the previous event: 5
- note: "The logger's event history shows no stop or start commands en route. The goods passed through the hands of an outside logistics provider en route. No notice of the cold chain problem was given to the driver, either before or during unloading. File checked against the booking."

## File 5
- declared value of the load: 62,484 EUR
- number of pallets: 17
- months the shipper has been under contract: 3
- transport lane: road
- cover type: named-peril
- cargo group: fish

EVENT 1
- kind of event: report
- amount named in this event: 13,788 EUR
- days since the previous event: 2
- note: "The logger's event history shows no stop or start commands en route. Dock was busy, sorry for the short note. The seal had not been broken or cut at any point before the delivery was received. The temperature deviation was discovered only after the driver had departed, so the driver was never warned. All handling between collection and delivery was carried out by our own staff."

EVENT 2
- kind of event: call
- amount named in this event: 15,971 EUR
- days since the previous event: 7
- note: "Paperwork came in one bundle. During transit the cargo was transferred to a different company's vehicle. No notice of the cold chain problem was given to the driver, either before or during unloading. The full set of readings is available, and the unit was never rebooted during the trip."

EVENT 3
- kind of event: call
- amount named in this event: 12,000 EUR
- days since the previous event: 35
- note: "Paperwork came in one bundle. Photographs taken at check-in show the bolt seal fully closed and undamaged. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. The recording begins again from zero partway along the route because the unit was restarted."

EVENT 4
- kind of event: report
- amount named in this event: 10,832 EUR
- days since the previous event: 23
- note: "The goods passed through the hands of an outside logistics provider en route. Called back, no answer first time. The logger was started once at loading and stopped once at delivery. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading."

EVENT 5
- kind of event: inspection
- amount named in this event: 3,625 EUR
- days since the previous event: 22
- note: "Contact person is on leave until Monday. The driver had been made aware of the refrigeration fault by our team before the first pallet came off."

EVENT 6
- kind of event: inspection
- amount named in this event: 17,178 EUR
- days since the previous event: 16
- note: "Device history lists a stop command followed by a new start command while the truck was between the two depots. Contact person is on leave until Monday. The carrier confirms that no outside firm was involved in transport or storage en route. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor."

## File 6
- declared value of the load: 38,109 EUR
- number of pallets: 30
- months the shipper has been under contract: 18
- transport lane: air
- cover type: named-peril
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 17,972 EUR
- days since the previous event: 22
- note: "Called back, no answer first time. The driver admits to having reset the temperature recorder at a rest stop."

EVENT 2
- kind of event: report
- amount named in this event: 8,000 EUR
- days since the previous event: 14
- note: "No one reset or switched off the temperature recorder between origin and destination. The seal had not been broken or cut at any point before the delivery was received. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Paperwork came in one bundle."

EVENT 3
- kind of event: document
- amount named in this event: 18,469 EUR
- days since the previous event: 34
- note: "Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. Warehouse staff noted at check-in that the bolt seal had been sawn through. The goods passed through the hands of an outside logistics provider en route. No one reset or switched off the temperature recorder between origin and destination. File checked against the booking."

EVENT 4
- kind of event: call
- amount named in this event: 1,500 EUR
- days since the previous event: 7
- note: "File checked against the booking. The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten."

EVENT 5
- kind of event: inspection
- amount named in this event: 8,001 EUR
- days since the previous event: 2
- note: "The driver admits to having reset the temperature recorder at a rest stop. Photos are on the shared drive. There was no transfer to another haulier and no stop at an external warehouse. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor."

EVENT 6
- kind of event: call
- amount named in this event: 17,737 EUR
- days since the previous event: 33
- note: "Photos are on the shared drive. The seal had not been broken or cut at any point before the delivery was received. Only one company, the contracted carrier, had the goods from loading to delivery. No one reset or switched off the temperature recorder between origin and destination."

## File 7
- declared value of the load: 77,515 EUR
- number of pallets: 17
- months the shipper has been under contract: 60
- transport lane: road
- cover type: basic
- cargo group: vaccines

EVENT 1
- kind of event: report
- amount named in this event: 10,879 EUR
- days since the previous event: 22
- note: "Copy of the CMR attached. The driver admits to having reset the temperature recorder at a rest stop. There was no transfer to another haulier and no stop at an external warehouse. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading."

EVENT 2
- kind of event: inspection
- amount named in this event: 16,830 EUR
- days since the previous event: 20
- note: "Weather was fine all day. The goods passed through the hands of an outside logistics provider en route. No one reset or switched off the temperature recorder between origin and destination."

EVENT 3
- kind of event: inspection
- amount named in this event: 3,774 EUR
- days since the previous event: 6
- note: "The driver admits to having reset the temperature recorder at a rest stop. Weather was fine all day. The surveyor confirms that the container seal showed no sign of cutting or tampering on arrival."

EVENT 4
- kind of event: document
- amount named in this event: 602 EUR
- days since the previous event: 20
- note: "Copy of the CMR attached. Warehouse staff noted at check-in that the bolt seal had been sawn through. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading. Only one company, the contracted carrier, had the goods from loading to delivery. Device history lists a stop command followed by a new start command while the truck was between the two depots."

EVENT 5
- kind of event: call
- amount named in this event: 3,689 EUR
- days since the previous event: 2
- note: "Dock was busy, sorry for the short note. Unloading was completed before anyone raised the cooling fault with the driver. Device history lists a stop command followed by a new start command while the truck was between the two depots."

EVENT 6
- kind of event: document
- amount named in this event: 18,859 EUR
- days since the previous event: 26
- note: "An independent cross-docking company reloaded the pallets midway through the journey. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Copy of the CMR attached."

## File 8
- declared value of the load: 54,832 EUR
- number of pallets: 21
- months the shipper has been under contract: 53
- transport lane: air
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: report
- amount named in this event: 13,426 EUR
- days since the previous event: 40
- note: "The recording begins again from zero partway along the route because the unit was restarted. The goods passed through the hands of an outside logistics provider en route. Photos are on the shared drive."

EVENT 2
- kind of event: document
- amount named in this event: 1,838 EUR
- days since the previous event: 32
- note: "The surveyor observed that the seal on the reefer doors had been forced open prior to arrival. Copy of the CMR attached. The recording begins again from zero partway along the route because the unit was restarted. Only one company, the contracted carrier, had the goods from loading to delivery."

EVENT 3
- kind of event: call
- amount named in this event: 16,062 EUR
- days since the previous event: 23
- note: "There was no transfer to another haulier and no stop at an external warehouse. Dock was busy, sorry for the short note. The seal applied at loading was no longer intact when the vehicle was received at destination. Unloading was completed before anyone raised the cooling fault with the driver."

EVENT 4
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 2
- note: "File checked against the booking. The goods passed through the hands of an outside logistics provider en route. The driver admits to having reset the temperature recorder at a rest stop. The driver signed a note confirming they had been told about the cold chain problem before unloading started."

EVENT 5
- kind of event: document
- amount named in this event: 16,185 EUR
- days since the previous event: 31
- note: "The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. Dock was busy, sorry for the short note. The trailer was received with its seal in place and in good order. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. The records show that a second carrier took custody of the goods before final delivery."

EVENT 6
- kind of event: report
- amount named in this event: 9,497 EUR
- days since the previous event: 3
- note: "No notice of the cold chain problem was given to the driver, either before or during unloading. The records show that a second carrier took custody of the goods before final delivery. The seal had not been broken or cut at any point before the delivery was received. Copy of the CMR attached."

## File 9
- declared value of the load: 18,782 EUR
- number of pallets: 21
- months the shipper has been under contract: 5
- transport lane: sea
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: document
- amount named in this event: 4,635 EUR
- days since the previous event: 6
- note: "Warehouse staff noted at check-in that the bolt seal had been sawn through. During transit the cargo was transferred to a different company's vehicle. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading. Called back, no answer first time."

EVENT 2
- kind of event: call
- amount named in this event: 7,752 EUR
- days since the previous event: 36
- note: "Copy of the CMR attached. The records show that a second carrier took custody of the goods before final delivery. Photographs taken at check-in show the bolt seal fully closed and undamaged. Unloading was completed before anyone raised the cooling fault with the driver. The logger's event history shows no stop or start commands en route."

EVENT 3
- kind of event: call
- amount named in this event: 8,000 EUR
- days since the previous event: 3
- note: "The seal had not been broken or cut at any point before the delivery was received. The records show that a second carrier took custody of the goods before final delivery. Photos are on the shared drive. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. The logger's event history shows no stop or start commands en route."

EVENT 4
- kind of event: report
- amount named in this event: 19,471 EUR
- days since the previous event: 27
- note: "Dock was busy, sorry for the short note. The recording begins again from zero partway along the route because the unit was restarted. The temperature deviation was discovered only after the driver had departed, so the driver was never warned."

EVENT 5
- kind of event: report
- amount named in this event: 6,411 EUR
- days since the previous event: 33
- note: "The seal applied at loading was no longer intact when the vehicle was received at destination. Copy of the CMR attached."

EVENT 6
- kind of event: document
- amount named in this event: 13,315 EUR
- days since the previous event: 6
- note: "File checked against the booking. The seal applied at loading was no longer intact when the vehicle was received at destination. The driver signed a note confirming they had been told about the cold chain problem before unloading started."

## File 10
- declared value of the load: 46,806 EUR
- number of pallets: 30
- months the shipper has been under contract: 58
- transport lane: sea
- cover type: extended
- cargo group: dairy

EVENT 1
- kind of event: inspection
- amount named in this event: 6,939 EUR
- days since the previous event: 29
- note: "Copy of the CMR attached. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. The surveyor confirms that the container seal showed no sign of cutting or tampering on arrival."

EVENT 2
- kind of event: inspection
- amount named in this event: 18,369 EUR
- days since the previous event: 38
- note: "Contact person is on leave until Monday. The seal had not been broken or cut at any point before the delivery was received. The recording begins again from zero partway along the route because the unit was restarted."

EVENT 3
- kind of event: inspection
- amount named in this event: 2,007 EUR
- days since the previous event: 8
- note: "The surveyor observed that the seal on the reefer doors had been forced open prior to arrival. Weather was fine all day. The goods passed through the hands of an outside logistics provider en route."

EVENT 4
- kind of event: call
- amount named in this event: 13,697 EUR
- days since the previous event: 13
- note: "Photos are on the shared drive. The records show that a second carrier took custody of the goods before final delivery. No notice of the cold chain problem was given to the driver, either before or during unloading. The surveyor observed that the seal on the reefer doors had been forced open prior to arrival."

EVENT 5
- kind of event: call
- amount named in this event: 2,089 EUR
- days since the previous event: 14
- note: "Only one company, the contracted carrier, had the goods from loading to delivery. Called back, no answer first time. No one reset or switched off the temperature recorder between origin and destination. Unloading was completed before anyone raised the cooling fault with the driver."

EVENT 6
- kind of event: inspection
- amount named in this event: 14,501 EUR
- days since the previous event: 0
- note: "The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading. Photos are on the shared drive. Warehouse staff noted at check-in that the bolt seal had been sawn through. The records show that a second carrier took custody of the goods before final delivery."

## File 11
- declared value of the load: 9,999 EUR
- number of pallets: 12
- months the shipper has been under contract: 36
- transport lane: rail
- cover type: basic
- cargo group: fish

EVENT 1
- kind of event: inspection
- amount named in this event: 1,500 EUR
- days since the previous event: 14
- note: "The driver signed a note confirming they had been told about the cold chain problem before unloading started. The logger's event history shows no stop or start commands en route. During transit the cargo was transferred to a different company's vehicle. Weather was fine all day. The seal applied at loading was no longer intact when the vehicle was received at destination."

EVENT 2
- kind of event: document
- amount named in this event: 7,455 EUR
- days since the previous event: 31
- note: "The logger's event history shows no stop or start commands en route. The goods passed through the hands of an outside logistics provider en route. The temperature deviation was discovered only after the driver had departed, so the driver was never warned. Dock was busy, sorry for the short note."

EVENT 3
- kind of event: report
- amount named in this event: 11,835 EUR
- days since the previous event: 14
- note: "An independent cross-docking company reloaded the pallets midway through the journey. Called back, no answer first time. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading."

EVENT 4
- kind of event: report
- amount named in this event: 3,178 EUR
- days since the previous event: 13
- note: "Photos are on the shared drive. The goods passed through the hands of an outside logistics provider en route. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Warehouse staff noted at check-in that the bolt seal had been sawn through."

EVENT 5
- kind of event: report
- amount named in this event: 10,198 EUR
- days since the previous event: 10
- note: "Called back, no answer first time. The goods passed through the hands of an outside logistics provider en route. The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. Warehouse staff noted at check-in that the bolt seal had been sawn through."

EVENT 6
- kind of event: call
- amount named in this event: 13,481 EUR
- days since the previous event: 36
- note: "File checked against the booking. The logger's event history shows no stop or start commands en route. Unloading was completed before anyone raised the cooling fault with the driver. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor."

## File 12
- declared value of the load: 20,757 EUR
- number of pallets: 28
- months the shipper has been under contract: 40
- transport lane: air
- cover type: named-peril
- cargo group: fish

EVENT 1
- kind of event: report
- amount named in this event: 13,262 EUR
- days since the previous event: 32
- note: "Copy of the CMR attached. Unloading was completed before anyone raised the cooling fault with the driver. The logger's event history shows no stop or start commands en route. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. All handling between collection and delivery was carried out by our own staff."

EVENT 2
- kind of event: report
- amount named in this event: 82 EUR
- days since the previous event: 3
- note: "The temperature deviation was discovered only after the driver had departed, so the driver was never warned. Contact person is on leave until Monday. Warehouse staff noted at check-in that the bolt seal had been sawn through."

EVENT 3
- kind of event: call
- amount named in this event: 14,938 EUR
- days since the previous event: 20
- note: "File checked against the booking. The seal applied at loading was no longer intact when the vehicle was received at destination. The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. The temperature deviation was discovered only after the driver had departed, so the driver was never warned. An independent cross-docking company reloaded the pallets midway through the journey."

EVENT 4
- kind of event: call
- amount named in this event: 19,667 EUR
- days since the previous event: 35
- note: "An independent cross-docking company reloaded the pallets midway through the journey. File checked against the booking. No notice of the cold chain problem was given to the driver, either before or during unloading. The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. Warehouse staff noted at check-in that the bolt seal had been sawn through."

EVENT 5
- kind of event: call
- amount named in this event: 9,352 EUR
- days since the previous event: 26
- note: "The recording begins again from zero partway along the route because the unit was restarted. Warehouse staff noted at check-in that the bolt seal had been sawn through. Contact person is on leave until Monday. Unloading was completed before anyone raised the cooling fault with the driver."

EVENT 6
- kind of event: document
- amount named in this event: 13,834 EUR
- days since the previous event: 13
- note: "The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. There was no transfer to another haulier and no stop at an external warehouse. Contact person is on leave until Monday. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Warehouse staff noted at check-in that the bolt seal had been sawn through."

## File 13
- declared value of the load: 87,174 EUR
- number of pallets: 22
- months the shipper has been under contract: 12
- transport lane: sea
- cover type: named-peril
- cargo group: fish

EVENT 1
- kind of event: inspection
- amount named in this event: 1,829 EUR
- days since the previous event: 33
- note: "Device history lists a stop command followed by a new start command while the truck was between the two depots. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. Warehouse staff noted at check-in that the bolt seal had been sawn through. During transit the cargo was transferred to a different company's vehicle. Weather was fine all day."

EVENT 2
- kind of event: call
- amount named in this event: 11,379 EUR
- days since the previous event: 29
- note: "An independent cross-docking company reloaded the pallets midway through the journey. The full set of readings is available, and the unit was never rebooted during the trip. Weather was fine all day."

EVENT 3
- kind of event: call
- amount named in this event: 13,810 EUR
- days since the previous event: 4
- note: "Unloading was completed before anyone raised the cooling fault with the driver. Copy of the CMR attached."

EVENT 4
- kind of event: inspection
- amount named in this event: 10,584 EUR
- days since the previous event: 26
- note: "The trailer was received with its seal in place and in good order. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. All handling between collection and delivery was carried out by our own staff. Photos are on the shared drive."

EVENT 5
- kind of event: document
- amount named in this event: 6,174 EUR
- days since the previous event: 38
- note: "Weather was fine all day. No one reset or switched off the temperature recorder between origin and destination. The trailer was received with its seal in place and in good order. The records show that a second carrier took custody of the goods before final delivery."

EVENT 6
- kind of event: inspection
- amount named in this event: 10,443 EUR
- days since the previous event: 26
- note: "The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. We notified the driver of the temperature deviation as soon as the doors were opened, ahead of unloading. Weather was fine all day."

## File 14
- declared value of the load: 69,678 EUR
- number of pallets: 17
- months the shipper has been under contract: 40
- transport lane: road
- cover type: extended
- cargo group: fish

EVENT 1
- kind of event: call
- amount named in this event: 8,883 EUR
- days since the previous event: 10
- note: "Photos are on the shared drive. The logger was started once at loading and stopped once at delivery. An independent cross-docking company reloaded the pallets midway through the journey."

EVENT 2
- kind of event: inspection
- amount named in this event: 6,415 EUR
- days since the previous event: 4
- note: "The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. Copy of the CMR attached. The goods passed through the hands of an outside logistics provider en route."

EVENT 3
- kind of event: call
- amount named in this event: 2,686 EUR
- days since the previous event: 37
- note: "The seal had not been broken or cut at any point before the delivery was received. Contact person is on leave until Monday."

EVENT 4
- kind of event: document
- amount named in this event: 19,320 EUR
- days since the previous event: 3
- note: "The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Weather was fine all day. Only one company, the contracted carrier, had the goods from loading to delivery."

EVENT 5
- kind of event: document
- amount named in this event: 16,909 EUR
- days since the previous event: 29
- note: "The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. An independent cross-docking company reloaded the pallets midway through the journey. Unloading was completed before anyone raised the cooling fault with the driver. Copy of the CMR attached. Device history lists a stop command followed by a new start command while the truck was between the two depots."

EVENT 6
- kind of event: call
- amount named in this event: 12,001 EUR
- days since the previous event: 13
- note: "The driver had been made aware of the refrigeration fault by our team before the first pallet came off. The trailer was received with its seal in place and in good order. Copy of the CMR attached. During transit the cargo was transferred to a different company's vehicle. The logger was started once at loading and stopped once at delivery."

## File 15
- declared value of the load: 9,605 EUR
- number of pallets: 10
- months the shipper has been under contract: 45
- transport lane: rail
- cover type: named-peril
- cargo group: dairy

EVENT 1
- kind of event: call
- amount named in this event: 18,378 EUR
- days since the previous event: 22
- note: "Photos are on the shared drive. The logger's event history shows no stop or start commands en route. The carrier confirms that no outside firm was involved in transport or storage en route. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. The surveyor observed that the seal on the reefer doors had been forced open prior to arrival."

EVENT 2
- kind of event: report
- amount named in this event: 18,571 EUR
- days since the previous event: 3
- note: "The surveyor confirms that the container seal showed no sign of cutting or tampering on arrival. The driver signed a note confirming they had been told about the cold chain problem before unloading started. Photos are on the shared drive."

EVENT 3
- kind of event: call
- amount named in this event: 2,950 EUR
- days since the previous event: 9
- note: "The surveyor confirms that the container seal showed no sign of cutting or tampering on arrival. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Contact person is on leave until Monday. The goods passed through the hands of an outside logistics provider en route. The logger's event history shows no stop or start commands en route."

EVENT 4
- kind of event: report
- amount named in this event: 2,487 EUR
- days since the previous event: 7
- note: "The recording begins again from zero partway along the route because the unit was restarted. Unloading was completed before anyone raised the cooling fault with the driver. Contact person is on leave until Monday."

EVENT 5
- kind of event: report
- amount named in this event: 14,669 EUR
- days since the previous event: 39
- note: "The surveyor observed that the seal on the reefer doors had been forced open prior to arrival. Contact person is on leave until Monday. The full set of readings is available, and the unit was never rebooted during the trip. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range."

EVENT 6
- kind of event: report
- amount named in this event: 1,500 EUR
- days since the previous event: 0
- note: "The full set of readings is available, and the unit was never rebooted during the trip. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. Dock was busy, sorry for the short note."

## File 16
- declared value of the load: 28,250 EUR
- number of pallets: 35
- months the shipper has been under contract: 12
- transport lane: rail
- cover type: extended
- cargo group: vaccines

EVENT 1
- kind of event: document
- amount named in this event: 17,371 EUR
- days since the previous event: 20
- note: "Device history lists a stop command followed by a new start command while the truck was between the two depots. The seal had not been broken or cut at any point before the delivery was received. Dock was busy, sorry for the short note. The records show that a second carrier took custody of the goods before final delivery. No notice of the cold chain problem was given to the driver, either before or during unloading."

EVENT 2
- kind of event: inspection
- amount named in this event: 4,000 EUR
- days since the previous event: 11
- note: "Contact person is on leave until Monday. Device history lists a stop command followed by a new start command while the truck was between the two depots."

EVENT 3
- kind of event: document
- amount named in this event: 10,269 EUR
- days since the previous event: 12
- note: "Contact person is on leave until Monday. The surveyor observed that the seal on the reefer doors had been forced open prior to arrival."

EVENT 4
- kind of event: report
- amount named in this event: 18,143 EUR
- days since the previous event: 19
- note: "Only one company, the contracted carrier, had the goods from loading to delivery. Copy of the CMR attached. The seal had not been broken or cut at any point before the delivery was received. The logger was started once at loading and stopped once at delivery."

EVENT 5
- kind of event: call
- amount named in this event: 9,250 EUR
- days since the previous event: 12
- note: "Photos are on the shared drive. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading. The trailer was received with its seal in place and in good order."

EVENT 6
- kind of event: report
- amount named in this event: 6,958 EUR
- days since the previous event: 13
- note: "During transit the cargo was transferred to a different company's vehicle. Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. Photos are on the shared drive. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor."

## File 17
- declared value of the load: 9,999 EUR
- number of pallets: 6
- months the shipper has been under contract: 3
- transport lane: sea
- cover type: basic
- cargo group: dairy

EVENT 1
- kind of event: report
- amount named in this event: 6,381 EUR
- days since the previous event: 20
- note: "The trailer was received with its seal in place and in good order. All handling between collection and delivery was carried out by our own staff. Dock was busy, sorry for the short note."

EVENT 2
- kind of event: call
- amount named in this event: 3,101 EUR
- days since the previous event: 25
- note: "Photos are on the shared drive. The logger was started once at loading and stopped once at delivery. All handling between collection and delivery was carried out by our own staff."

EVENT 3
- kind of event: document
- amount named in this event: 3,999 EUR
- days since the previous event: 27
- note: "Warehouse staff noted at check-in that the bolt seal had been sawn through. The records show that a second carrier took custody of the goods before final delivery. File checked against the booking. Unloading was completed before anyone raised the cooling fault with the driver."

EVENT 4
- kind of event: report
- amount named in this event: 17,096 EUR
- days since the previous event: 2
- note: "The logger's event history shows no stop or start commands en route. Called back, no answer first time. There was no transfer to another haulier and no stop at an external warehouse. The seal had not been broken or cut at any point before the delivery was received. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading."

EVENT 5
- kind of event: report
- amount named in this event: 16,476 EUR
- days since the previous event: 2
- note: "There was no transfer to another haulier and no stop at an external warehouse. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. No notice of the cold chain problem was given to the driver, either before or during unloading. Dock was busy, sorry for the short note. The logger was started once at loading and stopped once at delivery."

EVENT 6
- kind of event: report
- amount named in this event: 13,392 EUR
- days since the previous event: 32
- note: "The driver signed a note confirming they had been told about the cold chain problem before unloading started. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. File checked against the booking. All handling between collection and delivery was carried out by our own staff. Device history lists a stop command followed by a new start command while the truck was between the two depots."

## File 18
- declared value of the load: 50,963 EUR
- number of pallets: 30
- months the shipper has been under contract: 50
- transport lane: air
- cover type: extended
- cargo group: dairy

EVENT 1
- kind of event: report
- amount named in this event: 15,680 EUR
- days since the previous event: 19
- note: "Copy of the CMR attached. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. During transit the cargo was transferred to a different company's vehicle. The surveyor observed that the seal on the reefer doors had been forced open prior to arrival. The logger was started once at loading and stopped once at delivery."

EVENT 2
- kind of event: inspection
- amount named in this event: 16,072 EUR
- days since the previous event: 25
- note: "The recording begins again from zero partway along the route because the unit was restarted. The driver states, and the dock supervisor agrees, that the temperature was not mentioned before unloading. Paperwork came in one bundle."

EVENT 3
- kind of event: inspection
- amount named in this event: 6,511 EUR
- days since the previous event: 4
- note: "The full set of readings is available, and the unit was never rebooted during the trip. File checked against the booking. We notified the driver of the temperature deviation as soon as the doors were opened, ahead of unloading. There was no transfer to another haulier and no stop at an external warehouse."

EVENT 4
- kind of event: document
- amount named in this event: 12,191 EUR
- days since the previous event: 30
- note: "The trailer was received with its seal in place and in good order. Photos are on the shared drive. The driver signed a note confirming they had been told about the cold chain problem before unloading started. The records show that a second carrier took custody of the goods before final delivery."

EVENT 5
- kind of event: report
- amount named in this event: 7,999 EUR
- days since the previous event: 15
- note: "Weather was fine all day."

EVENT 6
- kind of event: document
- amount named in this event: 3,269 EUR
- days since the previous event: 15
- note: "File checked against the booking. The carrier confirms that no outside firm was involved in transport or storage en route."

## File 19
- declared value of the load: 3,433 EUR
- number of pallets: 5
- months the shipper has been under contract: 4
- transport lane: sea
- cover type: basic
- cargo group: dairy

EVENT 1
- kind of event: report
- amount named in this event: 14,074 EUR
- days since the previous event: 21
- note: "The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. The driver had been made aware of the refrigeration fault by our team before the first pallet came off. During transit the cargo was transferred to a different company's vehicle. The seal applied at loading was no longer intact when the vehicle was received at destination. Photos are on the shared drive."

EVENT 2
- kind of event: document
- amount named in this event: 12,000 EUR
- days since the previous event: 19
- note: "The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. The driver signed a note confirming they had been told about the cold chain problem before unloading started. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. Paperwork came in one bundle. There was no transfer to another haulier and no stop at an external warehouse."

EVENT 3
- kind of event: inspection
- amount named in this event: 542 EUR
- days since the previous event: 10
- note: "Contact person is on leave until Monday. The delivery note is marked 'seal broken on arrival' and signed by the dock supervisor. An independent cross-docking company reloaded the pallets midway through the journey. The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. We notified the driver of the temperature deviation as soon as the doors were opened, ahead of unloading."

EVENT 4
- kind of event: document
- amount named in this event: 15,148 EUR
- days since the previous event: 21
- note: "No one reset or switched off the temperature recorder between origin and destination. We notified the driver of the temperature deviation as soon as the doors were opened, ahead of unloading. The seal applied at loading was no longer intact when the vehicle was received at destination. There was no transfer to another haulier and no stop at an external warehouse. File checked against the booking."

EVENT 5
- kind of event: call
- amount named in this event: 2,064 EUR
- days since the previous event: 30
- note: "The seal had not been broken or cut at any point before the delivery was received. Contact person is on leave until Monday. The temperature deviation was discovered only after the driver had departed, so the driver was never warned."

EVENT 6
- kind of event: inspection
- amount named in this event: 1,530 EUR
- days since the previous event: 6
- note: "File checked against the booking. We notified the driver of the temperature deviation as soon as the doors were opened, ahead of unloading. The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. The seal applied at loading was no longer intact when the vehicle was received at destination."

## File 20
- declared value of the load: 27,305 EUR
- number of pallets: 37
- months the shipper has been under contract: 47
- transport lane: sea
- cover type: basic
- cargo group: flowers

EVENT 1
- kind of event: call
- amount named in this event: 16,355 EUR
- days since the previous event: 38
- note: "All handling between collection and delivery was carried out by our own staff. Called back, no answer first time. Unloading was completed before anyone raised the cooling fault with the driver. The seal had not been broken or cut at any point before the delivery was received."

EVENT 2
- kind of event: report
- amount named in this event: 8,908 EUR
- days since the previous event: 19
- note: "The seal applied at loading was no longer intact when the vehicle was received at destination. Weather was fine all day."

EVENT 3
- kind of event: call
- amount named in this event: 12,000 EUR
- days since the previous event: 28
- note: "Paperwork came in one bundle. The logger was started once at loading and stopped once at delivery."

EVENT 4
- kind of event: inspection
- amount named in this event: 18,875 EUR
- days since the previous event: 21
- note: "The temperature logger was rebooted during the sea crossing, and the earlier readings were overwritten. An independent cross-docking company reloaded the pallets midway through the journey. Called back, no answer first time."

EVENT 5
- kind of event: call
- amount named in this event: 4,029 EUR
- days since the previous event: 5
- note: "The driver had been made aware of the refrigeration fault by our team before the first pallet came off. Device history lists a stop command followed by a new start command while the truck was between the two depots. Contact person is on leave until Monday. The surveyor observed that the seal on the reefer doors had been forced open prior to arrival."

EVENT 6
- kind of event: call
- amount named in this event: 844 EUR
- days since the previous event: 25
- note: "Prior to unloading, the quality officer advised the driver that the goods were outside the agreed temperature range. File checked against the booking. An independent cross-docking company reloaded the pallets midway through the journey. The surveyor observed that the seal on the reefer doors had been forced open prior to arrival. The full set of readings is available, and the unit was never rebooted during the trip."