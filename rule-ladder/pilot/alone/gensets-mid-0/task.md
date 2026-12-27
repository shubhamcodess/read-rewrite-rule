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

# FILES

## File 1
- agreed value of the hire job: 15,283 EUR
- number of generators on the job: 3
- distance to the site in km: 196
- customer group: hospital
- service plan: full
- fuel type: HVO

EVENT 1
- kind of event: phone call
- cost named in this event: 4,955 EUR
- extra run hours reported in this event: 76
- note: "There is no evidence that the hour counter was altered while on hire. The generator was found at a farm across the county, not at the agreed building site. The customer does not dispute the damage charge and has consented to payment. Job card attached. The laboratory report confirms that the fuel left in the tank was not diesel but heating oil."

EVENT 2
- kind of event: phone call
- cost named in this event: 4,396 EUR
- extra run hours reported in this event: 121
- note: "The laboratory report confirms that the fuel left in the tank was not diesel but heating oil. During the hire the unit was transported to a location other than the contracted one. Keys are on the board. There is no evidence that the hour counter was altered while on hire."

EVENT 3
- kind of event: workshop note
- cost named in this event: 4,287 EUR
- extra run hours reported in this event: 191
- note: "We confirmed that the running time display was wound back before the machine was returned. The customer does not dispute the damage charge and has consented to payment. Checked against the hire sheet. We checked whether the generator had been relocated, and it had not been."

EVENT 4
- kind of event: workshop note
- cost named in this event: 250 EUR
- extra run hours reported in this event: 189
- note: "The customer's driver filled the tank with the wrong fuel, and we found it at collection. Checked against the hire sheet. We confirmed that the running time display was wound back before the machine was returned. Their manager stated that they will not be paying for repairs to the canopy."

EVENT 5
- kind of event: workshop note
- cost named in this event: 108 EUR
- extra run hours reported in this event: 160
- note: "During the hire the unit was transported to a location other than the contracted one. There is no evidence that the hour counter was altered while on hire. Paint scratched on one corner, normal wear."

EVENT 6
- kind of event: return slip
- cost named in this event: 4,845 EUR
- extra run hours reported in this event: 80
- note: "The hirer acknowledged responsibility for the broken door and will settle the repair bill. The seal on the hour meter was unbroken, and the reading is genuine. Job card attached."

## File 2
- agreed value of the hire job: 3,818 EUR
- number of generators on the job: 6
- distance to the site in km: 279
- customer group: hospital
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 5,349 EUR
- extra run hours reported in this event: 72
- note: "Called back, no answer first time. During the hire a new hour counter was installed, so the old reading no longer continues."

EVENT 2
- kind of event: meter reading
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 51
- note: "Their accounts department has issued a purchase order to cover the damage repairs. The correct fuel was used throughout the hire and the tank came back clean. Paint scratched on one corner, normal wear. The hour meter ran continuously and was never set back. The customer used the set at an unapproved address after taking it away from the agreed site."

EVENT 3
- kind of event: phone call
- cost named in this event: 3,501 EUR
- extra run hours reported in this event: 148
- note: "The hirer returned the damage form unsigned with a letter refusing any charge. A controller software update during the hire wiped the hour meter, which restarted from zero. During the hire the unit was transported to a location other than the contracted one. Yard was busy, sorry for the short note."

EVENT 4
- kind of event: phone call
- cost named in this event: 5,101 EUR
- extra run hours reported in this event: 10
- note: "The correct fuel was used throughout the hire and the tank came back clean. The hirer returned the damage form unsigned with a letter refusing any charge. Checked against the hire sheet. A controller software update during the hire wiped the hour meter, which restarted from zero."

EVENT 5
- kind of event: workshop note
- cost named in this event: 111 EUR
- extra run hours reported in this event: 38
- note: "The hirer returned the damage form unsigned with a letter refusing any charge. Keys are on the board. We checked for water in the fuel and there was none. Tracking data shows no movement away from the agreed site at any time. During the hire a new hour counter was installed, so the old reading no longer continues."

EVENT 6
- kind of event: meter reading
- cost named in this event: 1,561 EUR
- extra run hours reported in this event: 190
- note: "Their accounts department has issued a purchase order to cover the damage repairs. During the hire the unit was transported to a location other than the contracted one. Paint scratched on one corner, normal wear."

## File 3
- agreed value of the hire job: 12,888 EUR
- number of generators on the job: 11
- distance to the site in km: 46
- customer group: builder
- service plan: full
- fuel type: gas

EVENT 1
- kind of event: phone call
- cost named in this event: 5,376 EUR
- extra run hours reported in this event: 130
- note: "We confirmed that the running time display was wound back before the machine was returned. The set remained chained in its original position until our driver collected it. Their accounts department has issued a purchase order to cover the damage repairs. Called back, no answer first time."

EVENT 2
- kind of event: workshop note
- cost named in this event: 3,894 EUR
- extra run hours reported in this event: 175
- note: "The seal on the hour meter was unbroken, and the reading is genuine. Keys are on the board. The hirer returned the damage form unsigned with a letter refusing any charge."

EVENT 3
- kind of event: phone call
- cost named in this event: 2,356 EUR
- extra run hours reported in this event: 88
- note: "Job card attached. The laboratory report confirms that the fuel left in the tank was not diesel but heating oil. The customer admitted that the hour counter had been cleared while they had the set."

EVENT 4
- kind of event: return slip
- cost named in this event: 3,264 EUR
- extra run hours reported in this event: 108
- note: "The remote monitoring data matches the hour meter exactly, so it was not tampered with. Job card attached. The correct fuel was used throughout the hire and the tank came back clean."

EVENT 5
- kind of event: workshop note
- cost named in this event: 1,359 EUR
- extra run hours reported in this event: 176
- note: "During the hire the unit was transported to a location other than the contracted one. Inspection result: tank contents failed the cleanliness check because of mud and water. Keys are on the board."

EVENT 6
- kind of event: meter reading
- cost named in this event: 941 EUR
- extra run hours reported in this event: 28
- note: "There is no evidence that the hour counter was altered while on hire. Checked against the hire sheet. During the hire the unit was transported to a location other than the contracted one."

## File 4
- agreed value of the hire job: 22,911 EUR
- number of generators on the job: 5
- distance to the site in km: 4
- customer group: builder
- service plan: none
- fuel type: diesel

EVENT 1
- kind of event: return slip
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 83
- note: "The unit was used only at the address stated in the hire agreement. Job card attached. No agreement was reached; the customer firmly rejects the claim for damage. We confirmed that the running time display was wound back before the machine was returned."

EVENT 2
- kind of event: phone call
- cost named in this event: 5,029 EUR
- extra run hours reported in this event: 105
- note: "Checked against the hire sheet. The hour meter ran continuously and was never set back. Customer replied to our damage report: "Agreed, please add the repair to our final invoice.". The laboratory report confirms that the fuel left in the tank was not diesel but heating oil."

EVENT 3
- kind of event: workshop note
- cost named in this event: 912 EUR
- extra run hours reported in this event: 87
- note: "The hirer acknowledged responsibility for the broken door and will settle the repair bill. Our driver confirmed that the generator had been shifted from the contracted yard to the customer's quarry. The hour meter ran continuously and was never set back. Photos are on the shared drive."

EVENT 4
- kind of event: phone call
- cost named in this event: 429 EUR
- extra run hours reported in this event: 5
- note: "Photos are on the shared drive. Our technician confirmed that the tank interior was spotless and the diesel was good. The hour meter ran continuously and was never set back. Tracking data shows no movement away from the agreed site at any time."

EVENT 5
- kind of event: return slip
- cost named in this event: 900 EUR
- extra run hours reported in this event: 19
- note: "The customer's driver filled the tank with the wrong fuel, and we found it at collection. The generator was found at a farm across the county, not at the agreed building site. Job card attached. We confirmed that the running time display was wound back before the machine was returned. Customer replied to our damage report: "Agreed, please add the repair to our final invoice."."

EVENT 6
- kind of event: meter reading
- cost named in this event: 250 EUR
- extra run hours reported in this event: 11
- note: "Inspection result: tank contents failed the cleanliness check because of mud and water. We checked whether the generator had been relocated, and it had not been. We asked the customer to pay for the damage and they said no. Called back, no answer first time."

## File 5
- agreed value of the hire job: 16,000 EUR
- number of generators on the job: 15
- distance to the site in km: 150
- customer group: film crew
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: return slip
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 139
- note: "We checked whether the generator had been relocated, and it had not been. The customer's driver filled the tank with the wrong fuel, and we found it at collection. Their accounts department has issued a purchase order to cover the damage repairs. Paint scratched on one corner, normal wear."

EVENT 2
- kind of event: return slip
- cost named in this event: 5,657 EUR
- extra run hours reported in this event: 154
- note: "Called back, no answer first time. The generator was found at a farm across the county, not at the agreed building site."

EVENT 3
- kind of event: workshop note
- cost named in this event: 3,974 EUR
- extra run hours reported in this event: 119
- note: "Checked against the hire sheet. The customer admitted that the hour counter had been cleared while they had the set. The customer used the set at an unapproved address after taking it away from the agreed site. The customer does not dispute the damage charge and has consented to payment."

EVENT 4
- kind of event: workshop note
- cost named in this event: 2,222 EUR
- extra run hours reported in this event: 148
- note: "Photos are on the shared drive. The generator was found at a farm across the county, not at the agreed building site."

EVENT 5
- kind of event: workshop note
- cost named in this event: 2,723 EUR
- extra run hours reported in this event: 144
- note: "The seal on the hour meter was unbroken, and the reading is genuine. Contact person is on leave until Monday. The hirer returned the damage form unsigned with a letter refusing any charge. Our technician confirmed that the tank interior was spotless and the diesel was good."

EVENT 6
- kind of event: phone call
- cost named in this event: 2,895 EUR
- extra run hours reported in this event: 109
- note: "Job card attached. The laboratory found the tank sample to be within specification in every respect. Customer replied to our damage report: "Agreed, please add the repair to our final invoice.". The customer used the set at an unapproved address after taking it away from the agreed site."

## File 6
- agreed value of the hire job: 21,905 EUR
- number of generators on the job: 16
- distance to the site in km: 351
- customer group: festival
- service plan: none
- fuel type: gas

EVENT 1
- kind of event: phone call
- cost named in this event: 899 EUR
- extra run hours reported in this event: 40
- note: "Photos are on the shared drive. The set remained chained in its original position until our driver collected it."

EVENT 2
- kind of event: meter reading
- cost named in this event: 5,168 EUR
- extra run hours reported in this event: 5
- note: "Customer replied to our damage report: "Agreed, please add the repair to our final invoice.". The unit was used only at the address stated in the hire agreement. Checked against the hire sheet."

EVENT 3
- kind of event: return slip
- cost named in this event: 1,691 EUR
- extra run hours reported in this event: 11
- note: "There is no evidence that the hour counter was altered while on hire. Keys are on the board. Microbial growth was present throughout the fuel tank when the unit came back to the depot."

EVENT 4
- kind of event: return slip
- cost named in this event: 5,814 EUR
- extra run hours reported in this event: 80
- note: "The hirer returned the damage form unsigned with a letter refusing any charge. Photos are on the shared drive. During the hire the unit was transported to a location other than the contracted one."

EVENT 5
- kind of event: workshop note
- cost named in this event: 832 EUR
- extra run hours reported in this event: 177
- note: "The hour meter ran continuously and was never set back. The customer does not dispute the damage charge and has consented to payment. Tracking data shows no movement away from the agreed site at any time. The correct fuel was used throughout the hire and the tank came back clean. Photos are on the shared drive."

EVENT 6
- kind of event: meter reading
- cost named in this event: 2,163 EUR
- extra run hours reported in this event: 66
- note: "The hirer returned the damage form unsigned with a letter refusing any charge. Tracking data shows no movement away from the agreed site at any time. A controller software update during the hire wiped the hour meter, which restarted from zero. The laboratory found the tank sample to be within specification in every respect. Contact person is on leave until Monday."

## File 7
- agreed value of the hire job: 18,576 EUR
- number of generators on the job: 3
- distance to the site in km: 105
- customer group: film crew
- service plan: full
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 10
- note: "Called back, no answer first time. We checked whether the generator had been relocated, and it had not been. The remote monitoring data matches the hour meter exactly, so it was not tampered with."

EVENT 2
- kind of event: workshop note
- cost named in this event: 901 EUR
- extra run hours reported in this event: 144
- note: "Contact person is on leave until Monday. The customer used the set at an unapproved address after taking it away from the agreed site. The remote monitoring data matches the hour meter exactly, so it was not tampered with. The hirer acknowledged responsibility for the broken door and will settle the repair bill."

EVENT 3
- kind of event: workshop note
- cost named in this event: 5,044 EUR
- extra run hours reported in this event: 43
- note: "We checked whether the generator had been relocated, and it had not been. Keys are on the board. The customer does not dispute the damage charge and has consented to payment. Microbial growth was present throughout the fuel tank when the unit came back to the depot."

EVENT 4
- kind of event: workshop note
- cost named in this event: 1,850 EUR
- extra run hours reported in this event: 93
- note: "During the hire the unit was transported to a location other than the contracted one. The remote monitoring data matches the hour meter exactly, so it was not tampered with. Keys are on the board."

EVENT 5
- kind of event: workshop note
- cost named in this event: 4,252 EUR
- extra run hours reported in this event: 191
- note: "Our driver confirmed that the generator had been shifted from the contracted yard to the customer's quarry. Photos are on the shared drive. We checked for water in the fuel and there was none. Their accounts department has issued a purchase order to cover the damage repairs."

EVENT 6
- kind of event: phone call
- cost named in this event: 2,069 EUR
- extra run hours reported in this event: 168
- note: "The customer used the set at an unapproved address after taking it away from the agreed site. The customer admitted that the hour counter had been cleared while they had the set. Inspection result: tank contents failed the cleanliness check because of mud and water. Their manager stated that they will not be paying for repairs to the canopy. Yard was busy, sorry for the short note."

## File 8
- agreed value of the hire job: 3,962 EUR
- number of generators on the job: 16
- distance to the site in km: 66
- customer group: festival
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: return slip
- cost named in this event: 3,499 EUR
- extra run hours reported in this event: 21
- note: "The hirer acknowledged responsibility for the broken door and will settle the repair bill. There is no evidence that the hour counter was altered while on hire. The generator was found at a farm across the county, not at the agreed building site. Microbial growth was present throughout the fuel tank when the unit came back to the depot. Paint scratched on one corner, normal wear."

EVENT 2
- kind of event: return slip
- cost named in this event: 1,465 EUR
- extra run hours reported in this event: 153
- note: "Customer replied to our damage report: "Agreed, please add the repair to our final invoice.". The customer's driver filled the tank with the wrong fuel, and we found it at collection. Called back, no answer first time. The remote monitoring data matches the hour meter exactly, so it was not tampered with."

EVENT 3
- kind of event: return slip
- cost named in this event: 900 EUR
- extra run hours reported in this event: 97
- note: "Keys are on the board. A controller software update during the hire wiped the hour meter, which restarted from zero. The customer's driver filled the tank with the wrong fuel, and we found it at collection."

EVENT 4
- kind of event: workshop note
- cost named in this event: 1,660 EUR
- extra run hours reported in this event: 33
- note: "The customer does not dispute the damage charge and has consented to payment. Paint scratched on one corner, normal wear."

EVENT 5
- kind of event: workshop note
- cost named in this event: 1,071 EUR
- extra run hours reported in this event: 198
- note: "Keys are on the board."

EVENT 6
- kind of event: phone call
- cost named in this event: 1,862 EUR
- extra run hours reported in this event: 119
- note: "The hirer acknowledged responsibility for the broken door and will settle the repair bill. Contact person is on leave until Monday. The customer's driver filled the tank with the wrong fuel, and we found it at collection. The set remained chained in its original position until our driver collected it."

## File 9
- agreed value of the hire job: 940 EUR
- number of generators on the job: 6
- distance to the site in km: 136
- customer group: builder
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 5,429 EUR
- extra run hours reported in this event: 148
- note: "Checked against the hire sheet. Our technician confirmed that the tank interior was spotless and the diesel was good. Customer replied to our damage report: "Agreed, please add the repair to our final invoice."."

EVENT 2
- kind of event: phone call
- cost named in this event: 5,156 EUR
- extra run hours reported in this event: 162
- note: "The correct fuel was used throughout the hire and the tank came back clean. Contact person is on leave until Monday. The customer does not dispute the damage charge and has consented to payment. We confirmed that the running time display was wound back before the machine was returned."

EVENT 3
- kind of event: workshop note
- cost named in this event: 5,842 EUR
- extra run hours reported in this event: 38
- note: "Paint scratched on one corner, normal wear. The generator was found at a farm across the county, not at the agreed building site. Microbial growth was present throughout the fuel tank when the unit came back to the depot. The remote monitoring data matches the hour meter exactly, so it was not tampered with. The customer does not dispute the damage charge and has consented to payment."

EVENT 4
- kind of event: meter reading
- cost named in this event: 2,014 EUR
- extra run hours reported in this event: 110
- note: "We asked the customer to pay for the damage and they said no. Checked against the hire sheet. During the hire a new hour counter was installed, so the old reading no longer continues. Microbial growth was present throughout the fuel tank when the unit came back to the depot."

EVENT 5
- kind of event: workshop note
- cost named in this event: 899 EUR
- extra run hours reported in this event: 11
- note: "The customer's driver filled the tank with the wrong fuel, and we found it at collection. No agreement was reached; the customer firmly rejects the claim for damage. During the hire a new hour counter was installed, so the old reading no longer continues. Checked against the hire sheet."

EVENT 6
- kind of event: workshop note
- cost named in this event: 134 EUR
- extra run hours reported in this event: 148
- note: "The unit was used only at the address stated in the hire agreement. We confirmed that the running time display was wound back before the machine was returned. Called back, no answer first time. Our technician confirmed that the tank interior was spotless and the diesel was good."

## File 10
- agreed value of the hire job: 8,143 EUR
- number of generators on the job: 3
- distance to the site in km: 123
- customer group: festival
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 169 EUR
- extra run hours reported in this event: 40
- note: "The unit was used only at the address stated in the hire agreement. The seal on the hour meter was unbroken, and the reading is genuine. The customer does not dispute the damage charge and has consented to payment. Job card attached. The customer's driver filled the tank with the wrong fuel, and we found it at collection."

EVENT 2
- kind of event: return slip
- cost named in this event: 4,779 EUR
- extra run hours reported in this event: 109
- note: "The generator was found at a farm across the county, not at the agreed building site. The laboratory report confirms that the fuel left in the tank was not diesel but heating oil. Keys are on the board. During the hire a new hour counter was installed, so the old reading no longer continues."

EVENT 3
- kind of event: meter reading
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 113
- note: "The customer does not dispute the damage charge and has consented to payment. We checked for water in the fuel and there was none. Contact person is on leave until Monday. Our driver confirmed that the generator had been shifted from the contracted yard to the customer's quarry. During the hire a new hour counter was installed, so the old reading no longer continues."

EVENT 4
- kind of event: workshop note
- cost named in this event: 4,100 EUR
- extra run hours reported in this event: 80
- note: "The customer's driver filled the tank with the wrong fuel, and we found it at collection. Tracking data shows no movement away from the agreed site at any time. We asked the customer to pay for the damage and they said no. Job card attached."

EVENT 5
- kind of event: workshop note
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 130
- note: "We asked the customer to pay for the damage and they said no. Paint scratched on one corner, normal wear. A controller software update during the hire wiped the hour meter, which restarted from zero. Our driver confirmed that the generator had been shifted from the contracted yard to the customer's quarry. The laboratory found the tank sample to be within specification in every respect."

EVENT 6
- kind of event: phone call
- cost named in this event: 900 EUR
- extra run hours reported in this event: 41
- note: "The set remained chained in its original position until our driver collected it. The seal on the hour meter was unbroken, and the reading is genuine. Keys are on the board. The hirer returned the damage form unsigned with a letter refusing any charge."

## File 11
- agreed value of the hire job: 22,327 EUR
- number of generators on the job: 13
- distance to the site in km: 85
- customer group: builder
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 5,858 EUR
- extra run hours reported in this event: 120
- note: "The hirer acknowledged responsibility for the broken door and will settle the repair bill. Job card attached. Inspection result: tank contents failed the cleanliness check because of mud and water. During the hire the unit was transported to a location other than the contracted one. We confirmed that the running time display was wound back before the machine was returned."

EVENT 2
- kind of event: phone call
- cost named in this event: 5,647 EUR
- extra run hours reported in this event: 94
- note: "The remote monitoring data matches the hour meter exactly, so it was not tampered with. Photos are on the shared drive. We checked whether the generator had been relocated, and it had not been."

EVENT 3
- kind of event: return slip
- cost named in this event: 5,131 EUR
- extra run hours reported in this event: 81
- note: "The customer's driver filled the tank with the wrong fuel, and we found it at collection. During the hire the unit was transported to a location other than the contracted one. Called back, no answer first time. Their manager stated that they will not be paying for repairs to the canopy. The customer admitted that the hour counter had been cleared while they had the set."

EVENT 4
- kind of event: workshop note
- cost named in this event: 1,733 EUR
- extra run hours reported in this event: 70
- note: "Our technician confirmed that the tank interior was spotless and the diesel was good. We asked the customer to pay for the damage and they said no. We confirmed that the running time display was wound back before the machine was returned. Checked against the hire sheet."

EVENT 5
- kind of event: phone call
- cost named in this event: 1,539 EUR
- extra run hours reported in this event: 27
- note: "Customer replied to our damage report: "Agreed, please add the repair to our final invoice.". The seal on the hour meter was unbroken, and the reading is genuine. The correct fuel was used throughout the hire and the tank came back clean. Paint scratched on one corner, normal wear."

EVENT 6
- kind of event: workshop note
- cost named in this event: 1,560 EUR
- extra run hours reported in this event: 63
- note: "During the hire a new hour counter was installed, so the old reading no longer continues. The laboratory found the tank sample to be within specification in every respect. The set remained chained in its original position until our driver collected it. Keys are on the board."

## File 12
- agreed value of the hire job: 14,454 EUR
- number of generators on the job: 2
- distance to the site in km: 181
- customer group: festival
- service plan: none
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 249 EUR
- extra run hours reported in this event: 83
- note: "Photos are on the shared drive. We confirmed that the running time display was wound back before the machine was returned. The laboratory found the tank sample to be within specification in every respect."

EVENT 2
- kind of event: return slip
- cost named in this event: 2,074 EUR
- extra run hours reported in this event: 180
- note: "The hirer acknowledged responsibility for the broken door and will settle the repair bill. Paint scratched on one corner, normal wear. Tracking data shows no movement away from the agreed site at any time."

EVENT 3
- kind of event: workshop note
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 139
- note: "The unit was used only at the address stated in the hire agreement. Their accounts department has issued a purchase order to cover the damage repairs. Inspection result: tank contents failed the cleanliness check because of mud and water. Keys are on the board."

EVENT 4
- kind of event: return slip
- cost named in this event: 632 EUR
- extra run hours reported in this event: 65
- note: "The laboratory found the tank sample to be within specification in every respect. We checked whether the generator had been relocated, and it had not been. Paint scratched on one corner, normal wear."

EVENT 5
- kind of event: meter reading
- cost named in this event: 3,847 EUR
- extra run hours reported in this event: 161
- note: "The laboratory found the tank sample to be within specification in every respect. Checked against the hire sheet."

EVENT 6
- kind of event: workshop note
- cost named in this event: 3,366 EUR
- extra run hours reported in this event: 81
- note: "Contact person is on leave until Monday. The customer admitted that the hour counter had been cleared while they had the set. The generator was found at a farm across the county, not at the agreed building site. Inspection result: tank contents failed the cleanliness check because of mud and water."

## File 13
- agreed value of the hire job: 1,139 EUR
- number of generators on the job: 3
- distance to the site in km: 276
- customer group: festival
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 3,105 EUR
- extra run hours reported in this event: 194
- note: "Our technician confirmed that the tank interior was spotless and the diesel was good. Checked against the hire sheet. The customer does not dispute the damage charge and has consented to payment."

EVENT 2
- kind of event: meter reading
- cost named in this event: 2,021 EUR
- extra run hours reported in this event: 77
- note: "Their accounts department has issued a purchase order to cover the damage repairs. Job card attached. We checked whether the generator had been relocated, and it had not been."

EVENT 3
- kind of event: return slip
- cost named in this event: 3,354 EUR
- extra run hours reported in this event: 153
- note: "Inspection result: tank contents failed the cleanliness check because of mud and water. The generator was found at a farm across the county, not at the agreed building site. Checked against the hire sheet. The hirer returned the damage form unsigned with a letter refusing any charge. The customer admitted that the hour counter had been cleared while they had the set."

EVENT 4
- kind of event: return slip
- cost named in this event: 5,180 EUR
- extra run hours reported in this event: 30
- note: "Checked against the hire sheet. The customer used the set at an unapproved address after taking it away from the agreed site. The customer admitted that the hour counter had been cleared while they had the set."

EVENT 5
- kind of event: meter reading
- cost named in this event: 4,077 EUR
- extra run hours reported in this event: 198
- note: "Called back, no answer first time. The generator was found at a farm across the county, not at the agreed building site. The hirer acknowledged responsibility for the broken door and will settle the repair bill. The customer's driver filled the tank with the wrong fuel, and we found it at collection."

EVENT 6
- kind of event: phone call
- cost named in this event: 3,191 EUR
- extra run hours reported in this event: 184
- note: "Job card attached. During the hire the unit was transported to a location other than the contracted one. Microbial growth was present throughout the fuel tank when the unit came back to the depot."

## File 14
- agreed value of the hire job: 23,258 EUR
- number of generators on the job: 5
- distance to the site in km: 241
- customer group: festival
- service plan: full
- fuel type: gas

EVENT 1
- kind of event: return slip
- cost named in this event: 836 EUR
- extra run hours reported in this event: 8
- note: "The hirer acknowledged responsibility for the broken door and will settle the repair bill. The customer used the set at an unapproved address after taking it away from the agreed site. The correct fuel was used throughout the hire and the tank came back clean. The remote monitoring data matches the hour meter exactly, so it was not tampered with. Called back, no answer first time."

EVENT 2
- kind of event: meter reading
- cost named in this event: 3,127 EUR
- extra run hours reported in this event: 4
- note: "Job card attached. The seal on the hour meter was unbroken, and the reading is genuine. The hirer acknowledged responsibility for the broken door and will settle the repair bill."

EVENT 3
- kind of event: phone call
- cost named in this event: 3,445 EUR
- extra run hours reported in this event: 37
- note: "The laboratory report confirms that the fuel left in the tank was not diesel but heating oil. The customer admitted that the hour counter had been cleared while they had the set. Tracking data shows no movement away from the agreed site at any time. Photos are on the shared drive."

EVENT 4
- kind of event: meter reading
- cost named in this event: 5,844 EUR
- extra run hours reported in this event: 112
- note: "Yard was busy, sorry for the short note. The generator was found at a farm across the county, not at the agreed building site. The correct fuel was used throughout the hire and the tank came back clean. The hour meter ran continuously and was never set back. We asked the customer to pay for the damage and they said no."

EVENT 5
- kind of event: return slip
- cost named in this event: 1,951 EUR
- extra run hours reported in this event: 103
- note: "Their manager stated that they will not be paying for repairs to the canopy. The seal on the hour meter was unbroken, and the reading is genuine. Our driver confirmed that the generator had been shifted from the contracted yard to the customer's quarry. Yard was busy, sorry for the short note."

EVENT 6
- kind of event: meter reading
- cost named in this event: 1,320 EUR
- extra run hours reported in this event: 60
- note: "Their manager stated that they will not be paying for repairs to the canopy. The laboratory found the tank sample to be within specification in every respect. We checked whether the generator had been relocated, and it had not been. Keys are on the board. We confirmed that the running time display was wound back before the machine was returned."

## File 15
- agreed value of the hire job: 4,918 EUR
- number of generators on the job: 12
- distance to the site in km: 380
- customer group: hospital
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: workshop note
- cost named in this event: 2,793 EUR
- extra run hours reported in this event: 13
- note: "Their manager stated that they will not be paying for repairs to the canopy. Job card attached. The correct fuel was used throughout the hire and the tank came back clean. Tracking data shows no movement away from the agreed site at any time."

EVENT 2
- kind of event: return slip
- cost named in this event: 5,532 EUR
- extra run hours reported in this event: 69
- note: "The laboratory report confirms that the fuel left in the tank was not diesel but heating oil. The customer used the set at an unapproved address after taking it away from the agreed site. The customer does not dispute the damage charge and has consented to payment. Paint scratched on one corner, normal wear."

EVENT 3
- kind of event: workshop note
- cost named in this event: 1,995 EUR
- extra run hours reported in this event: 46
- note: "Tracking data shows no movement away from the agreed site at any time. Called back, no answer first time. During the hire a new hour counter was installed, so the old reading no longer continues. Our technician confirmed that the tank interior was spotless and the diesel was good. Customer replied to our damage report: "Agreed, please add the repair to our final invoice."."

EVENT 4
- kind of event: phone call
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 40
- note: "Checked against the hire sheet. During the hire the unit was transported to a location other than the contracted one. The hirer acknowledged responsibility for the broken door and will settle the repair bill."

EVENT 5
- kind of event: workshop note
- cost named in this event: 3,270 EUR
- extra run hours reported in this event: 64
- note: "The customer used the set at an unapproved address after taking it away from the agreed site. We confirmed that the running time display was wound back before the machine was returned. We checked for water in the fuel and there was none. Contact person is on leave until Monday."

EVENT 6
- kind of event: meter reading
- cost named in this event: 5,606 EUR
- extra run hours reported in this event: 100
- note: "Microbial growth was present throughout the fuel tank when the unit came back to the depot. We confirmed that the running time display was wound back before the machine was returned. No agreement was reached; the customer firmly rejects the claim for damage. Photos are on the shared drive. Tracking data shows no movement away from the agreed site at any time."

## File 16
- agreed value of the hire job: 13,733 EUR
- number of generators on the job: 11
- distance to the site in km: 201
- customer group: builder
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 3,435 EUR
- extra run hours reported in this event: 148
- note: "Photos are on the shared drive. The customer does not dispute the damage charge and has consented to payment. The laboratory found the tank sample to be within specification in every respect. The seal on the hour meter was unbroken, and the reading is genuine."

EVENT 2
- kind of event: phone call
- cost named in this event: 251 EUR
- extra run hours reported in this event: 47
- note: "Keys are on the board. The hirer acknowledged responsibility for the broken door and will settle the repair bill. Inspection result: tank contents failed the cleanliness check because of mud and water."

EVENT 3
- kind of event: return slip
- cost named in this event: 1,275 EUR
- extra run hours reported in this event: 62
- note: "Their manager stated that they will not be paying for repairs to the canopy. The customer's driver filled the tank with the wrong fuel, and we found it at collection. Keys are on the board."

EVENT 4
- kind of event: meter reading
- cost named in this event: 2,307 EUR
- extra run hours reported in this event: 83
- note: "Inspection result: tank contents failed the cleanliness check because of mud and water. Yard was busy, sorry for the short note. We checked whether the generator had been relocated, and it had not been. We confirmed that the running time display was wound back before the machine was returned."

EVENT 5
- kind of event: phone call
- cost named in this event: 3,814 EUR
- extra run hours reported in this event: 23
- note: "The seal on the hour meter was unbroken, and the reading is genuine. Contact person is on leave until Monday. Our driver confirmed that the generator had been shifted from the contracted yard to the customer's quarry. Their accounts department has issued a purchase order to cover the damage repairs."

EVENT 6
- kind of event: workshop note
- cost named in this event: 4,258 EUR
- extra run hours reported in this event: 124
- note: "The set remained chained in its original position until our driver collected it. Our technician confirmed that the tank interior was spotless and the diesel was good. Their manager stated that they will not be paying for repairs to the canopy. Checked against the hire sheet."

## File 17
- agreed value of the hire job: 22,112 EUR
- number of generators on the job: 16
- distance to the site in km: 5
- customer group: festival
- service plan: standard
- fuel type: gas

EVENT 1
- kind of event: phone call
- cost named in this event: 4,825 EUR
- extra run hours reported in this event: 156
- note: "Tracking data shows no movement away from the agreed site at any time. Checked against the hire sheet. The customer does not dispute the damage charge and has consented to payment. Inspection result: tank contents failed the cleanliness check because of mud and water."

EVENT 2
- kind of event: return slip
- cost named in this event: 5,922 EUR
- extra run hours reported in this event: 195
- note: "We asked the customer to pay for the damage and they said no. Yard was busy, sorry for the short note. The unit was used only at the address stated in the hire agreement. We confirmed that the running time display was wound back before the machine was returned. The laboratory found the tank sample to be within specification in every respect."

EVENT 3
- kind of event: return slip
- cost named in this event: 1,427 EUR
- extra run hours reported in this event: 167
- note: "The remote monitoring data matches the hour meter exactly, so it was not tampered with. The customer used the set at an unapproved address after taking it away from the agreed site. Keys are on the board. The hirer returned the damage form unsigned with a letter refusing any charge."

EVENT 4
- kind of event: meter reading
- cost named in this event: 1,461 EUR
- extra run hours reported in this event: 81
- note: "Checked against the hire sheet. The hour meter ran continuously and was never set back. The set remained chained in its original position until our driver collected it. The customer's driver filled the tank with the wrong fuel, and we found it at collection."

EVENT 5
- kind of event: return slip
- cost named in this event: 900 EUR
- extra run hours reported in this event: 72
- note: "No agreement was reached; the customer firmly rejects the claim for damage. Our driver confirmed that the generator had been shifted from the contracted yard to the customer's quarry. Yard was busy, sorry for the short note."

EVENT 6
- kind of event: workshop note
- cost named in this event: 2,476 EUR
- extra run hours reported in this event: 81
- note: "The customer admitted that the hour counter had been cleared while they had the set. Inspection result: tank contents failed the cleanliness check because of mud and water. Yard was busy, sorry for the short note."

## File 18
- agreed value of the hire job: 2,363 EUR
- number of generators on the job: 13
- distance to the site in km: 187
- customer group: builder
- service plan: standard
- fuel type: gas

EVENT 1
- kind of event: return slip
- cost named in this event: 417 EUR
- extra run hours reported in this event: 119
- note: "The customer admitted that the hour counter had been cleared while they had the set. Customer replied to our damage report: "Agreed, please add the repair to our final invoice.". During the hire the unit was transported to a location other than the contracted one. Keys are on the board. The laboratory found the tank sample to be within specification in every respect."

EVENT 2
- kind of event: return slip
- cost named in this event: 1,289 EUR
- extra run hours reported in this event: 6
- note: "The hirer acknowledged responsibility for the broken door and will settle the repair bill. The laboratory report confirms that the fuel left in the tank was not diesel but heating oil. Checked against the hire sheet. The remote monitoring data matches the hour meter exactly, so it was not tampered with. The customer used the set at an unapproved address after taking it away from the agreed site."

EVENT 3
- kind of event: meter reading
- cost named in this event: 5,667 EUR
- extra run hours reported in this event: 107
- note: "The customer does not dispute the damage charge and has consented to payment. Our technician confirmed that the tank interior was spotless and the diesel was good. Paint scratched on one corner, normal wear. The customer admitted that the hour counter had been cleared while they had the set."

EVENT 4
- kind of event: meter reading
- cost named in this event: 1,944 EUR
- extra run hours reported in this event: 34
- note: "Yard was busy, sorry for the short note. A controller software update during the hire wiped the hour meter, which restarted from zero. The generator was found at a farm across the county, not at the agreed building site."

EVENT 5
- kind of event: return slip
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 48
- note: "The generator was found at a farm across the county, not at the agreed building site. The customer does not dispute the damage charge and has consented to payment. Microbial growth was present throughout the fuel tank when the unit came back to the depot. Paint scratched on one corner, normal wear. The hour meter ran continuously and was never set back."

EVENT 6
- kind of event: return slip
- cost named in this event: 198 EUR
- extra run hours reported in this event: 67
- note: "Our technician confirmed that the tank interior was spotless and the diesel was good. The customer used the set at an unapproved address after taking it away from the agreed site. A controller software update during the hire wiped the hour meter, which restarted from zero. Job card attached."

## File 19
- agreed value of the hire job: 1,246 EUR
- number of generators on the job: 1
- distance to the site in km: 79
- customer group: film crew
- service plan: none
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 3,451 EUR
- extra run hours reported in this event: 77
- note: "We checked whether the generator had been relocated, and it had not been. Microbial growth was present throughout the fuel tank when the unit came back to the depot. Paint scratched on one corner, normal wear. Customer replied to our damage report: "Agreed, please add the repair to our final invoice."."

EVENT 2
- kind of event: phone call
- cost named in this event: 250 EUR
- extra run hours reported in this event: 144
- note: "Inspection result: tank contents failed the cleanliness check because of mud and water. We asked the customer to pay for the damage and they said no. Paint scratched on one corner, normal wear. During the hire the unit was transported to a location other than the contracted one."

EVENT 3
- kind of event: meter reading
- cost named in this event: 3,697 EUR
- extra run hours reported in this event: 28
- note: "The generator was found at a farm across the county, not at the agreed building site. Paint scratched on one corner, normal wear. A controller software update during the hire wiped the hour meter, which restarted from zero. The correct fuel was used throughout the hire and the tank came back clean."

EVENT 4
- kind of event: return slip
- cost named in this event: 995 EUR
- extra run hours reported in this event: 167
- note: "Photos are on the shared drive. The set remained chained in its original position until our driver collected it. We asked the customer to pay for the damage and they said no. The seal on the hour meter was unbroken, and the reading is genuine."

EVENT 5
- kind of event: meter reading
- cost named in this event: 901 EUR
- extra run hours reported in this event: 120
- note: "The laboratory found the tank sample to be within specification in every respect. The seal on the hour meter was unbroken, and the reading is genuine. Their accounts department has issued a purchase order to cover the damage repairs. Contact person is on leave until Monday."

EVENT 6
- kind of event: phone call
- cost named in this event: 5,995 EUR
- extra run hours reported in this event: 53
- note: "No agreement was reached; the customer firmly rejects the claim for damage. Tracking data shows no movement away from the agreed site at any time. We checked for water in the fuel and there was none. Keys are on the board."

## File 20
- agreed value of the hire job: 12,297 EUR
- number of generators on the job: 4
- distance to the site in km: 20
- customer group: builder
- service plan: none
- fuel type: diesel

EVENT 1
- kind of event: phone call
- cost named in this event: 5,147 EUR
- extra run hours reported in this event: 132
- note: "Checked against the hire sheet. The remote monitoring data matches the hour meter exactly, so it was not tampered with."

EVENT 2
- kind of event: return slip
- cost named in this event: 3,797 EUR
- extra run hours reported in this event: 79
- note: "The customer used the set at an unapproved address after taking it away from the agreed site. Microbial growth was present throughout the fuel tank when the unit came back to the depot. Checked against the hire sheet. We asked the customer to pay for the damage and they said no."

EVENT 3
- kind of event: return slip
- cost named in this event: 900 EUR
- extra run hours reported in this event: 194
- note: "Our driver confirmed that the generator had been shifted from the contracted yard to the customer's quarry. A controller software update during the hire wiped the hour meter, which restarted from zero. Our technician confirmed that the tank interior was spotless and the diesel was good. Yard was busy, sorry for the short note."

EVENT 4
- kind of event: return slip
- cost named in this event: 469 EUR
- extra run hours reported in this event: 40
- note: "During the hire a new hour counter was installed, so the old reading no longer continues. We checked for water in the fuel and there was none. The customer does not dispute the damage charge and has consented to payment. Yard was busy, sorry for the short note. The customer used the set at an unapproved address after taking it away from the agreed site."

EVENT 5
- kind of event: return slip
- cost named in this event: 4,788 EUR
- extra run hours reported in this event: 193
- note: "Contact person is on leave until Monday. During the hire a new hour counter was installed, so the old reading no longer continues. The customer's driver filled the tank with the wrong fuel, and we found it at collection."

EVENT 6
- kind of event: phone call
- cost named in this event: 1,817 EUR
- extra run hours reported in this event: 161
- note: "Photos are on the shared drive. Our technician confirmed that the tank interior was spotless and the diesel was good. Tracking data shows no movement away from the agreed site at any time."