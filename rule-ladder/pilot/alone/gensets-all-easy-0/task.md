# Closing hire jobs for site generators
A firm hires out generators to building sites and events. Each hire job has fixed details and receives events over time (a return slip, a workshop note, a phone call, a meter reading).

How to read the rules: a file starts in RETURNED with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. Marks stay until a rule removes them. Moving to PARKED from PARKED (staying there) also counts as being moved into it.

### State RETURNED
1. If the generator was moved to another site than agreed and a power cut during the hire caused the customer a loss, stay in RETURNED.
2. If the extra run hours reported in this event is 120 or less, move to WRITE-OFF REVIEW.
3. In every other case, move to PARKED.

### State WRITE-OFF REVIEW
1. If the fuel type is 'gas', stay in WRITE-OFF REVIEW.
2. If the hour meter was set back or replaced during the hire and this event is a 'meter reading', move to PARKED.
3. In every other case, move to PARKED.

### State PARKED
1. If this event is a 'phone call' and dirty or wrong fuel was found in the tank, move to WRITE-OFF REVIEW.
2. If a power cut during the hire caused the customer a loss and the number of generators on the job is more than 2, move to WRITE-OFF REVIEW.
3. In every other case, move to RETURNED.

# FILES

## File 1
- agreed value of the hire job: 16,909 EUR
- number of generators on the job: 5
- distance to the site in km: 30
- customer group: festival
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 2,226 EUR
- extra run hours reported in this event: 33
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: yes

EVENT 2
- kind of event: workshop note
- cost named in this event: 38 EUR
- extra run hours reported in this event: 179
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: phone call
- cost named in this event: 3,166 EUR
- extra run hours reported in this event: 174
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

## File 2
- agreed value of the hire job: 20,084 EUR
- number of generators on the job: 16
- distance to the site in km: 354
- customer group: film crew
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: phone call
- cost named in this event: 5,621 EUR
- extra run hours reported in this event: 171
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: meter reading
- cost named in this event: 5,151 EUR
- extra run hours reported in this event: 132
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 3
- kind of event: phone call
- cost named in this event: 1,277 EUR
- extra run hours reported in this event: 32
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

## File 3
- agreed value of the hire job: 8,999 EUR
- number of generators on the job: 4
- distance to the site in km: 369
- customer group: festival
- service plan: none
- fuel type: gas

EVENT 1
- kind of event: meter reading
- cost named in this event: 249 EUR
- extra run hours reported in this event: 106
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: yes

EVENT 2
- kind of event: meter reading
- cost named in this event: 5,746 EUR
- extra run hours reported in this event: 107
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: return slip
- cost named in this event: 5,205 EUR
- extra run hours reported in this event: 39
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

## File 4
- agreed value of the hire job: 15,581 EUR
- number of generators on the job: 1
- distance to the site in km: 387
- customer group: hospital
- service plan: full
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 2,144 EUR
- extra run hours reported in this event: 72
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: yes

EVENT 2
- kind of event: meter reading
- cost named in this event: 594 EUR
- extra run hours reported in this event: 2
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: meter reading
- cost named in this event: 1,020 EUR
- extra run hours reported in this event: 102
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

## File 5
- agreed value of the hire job: 13,050 EUR
- number of generators on the job: 1
- distance to the site in km: 13
- customer group: film crew
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 216 EUR
- extra run hours reported in this event: 133
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: workshop note
- cost named in this event: 890 EUR
- extra run hours reported in this event: 137
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 3
- kind of event: meter reading
- cost named in this event: 1,887 EUR
- extra run hours reported in this event: 193
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

## File 6
- agreed value of the hire job: 22,032 EUR
- number of generators on the job: 8
- distance to the site in km: 127
- customer group: builder
- service plan: none
- fuel type: gas

EVENT 1
- kind of event: return slip
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 126
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: yes

EVENT 2
- kind of event: phone call
- cost named in this event: 347 EUR
- extra run hours reported in this event: 84
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: meter reading
- cost named in this event: 489 EUR
- extra run hours reported in this event: 182
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

## File 7
- agreed value of the hire job: 16,000 EUR
- number of generators on the job: 15
- distance to the site in km: 314
- customer group: festival
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: return slip
- cost named in this event: 4,972 EUR
- extra run hours reported in this event: 9
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: workshop note
- cost named in this event: 5,145 EUR
- extra run hours reported in this event: 145
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 3
- kind of event: return slip
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 50
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

## File 8
- agreed value of the hire job: 15,731 EUR
- number of generators on the job: 7
- distance to the site in km: 333
- customer group: film crew
- service plan: full
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 3,189 EUR
- extra run hours reported in this event: 25
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: meter reading
- cost named in this event: 5,015 EUR
- extra run hours reported in this event: 98
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: return slip
- cost named in this event: 5,850 EUR
- extra run hours reported in this event: 155
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

## File 9
- agreed value of the hire job: 362 EUR
- number of generators on the job: 5
- distance to the site in km: 362
- customer group: hospital
- service plan: full
- fuel type: gas

EVENT 1
- kind of event: phone call
- cost named in this event: 4,521 EUR
- extra run hours reported in this event: 135
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: yes

EVENT 2
- kind of event: phone call
- cost named in this event: 460 EUR
- extra run hours reported in this event: 16
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 3
- kind of event: return slip
- cost named in this event: 2,000 EUR
- extra run hours reported in this event: 9
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

## File 10
- agreed value of the hire job: 17,581 EUR
- number of generators on the job: 5
- distance to the site in km: 74
- customer group: festival
- service plan: standard
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 4,086 EUR
- extra run hours reported in this event: 40
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: workshop note
- cost named in this event: 5,751 EUR
- extra run hours reported in this event: 45
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 3
- kind of event: return slip
- cost named in this event: 1,147 EUR
- extra run hours reported in this event: 81
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

## File 11
- agreed value of the hire job: 16,001 EUR
- number of generators on the job: 8
- distance to the site in km: 91
- customer group: builder
- service plan: none
- fuel type: HVO

EVENT 1
- kind of event: meter reading
- cost named in this event: 2,001 EUR
- extra run hours reported in this event: 120
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: meter reading
- cost named in this event: 3,996 EUR
- extra run hours reported in this event: 48
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: phone call
- cost named in this event: 1,948 EUR
- extra run hours reported in this event: 102
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

## File 12
- agreed value of the hire job: 18,196 EUR
- number of generators on the job: 12
- distance to the site in km: 202
- customer group: festival
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: phone call
- cost named in this event: 1,930 EUR
- extra run hours reported in this event: 168
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: return slip
- cost named in this event: 5,958 EUR
- extra run hours reported in this event: 74
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: workshop note
- cost named in this event: 5,576 EUR
- extra run hours reported in this event: 144
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

## File 13
- agreed value of the hire job: 4,776 EUR
- number of generators on the job: 3
- distance to the site in km: 54
- customer group: film crew
- service plan: none
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 3,500 EUR
- extra run hours reported in this event: 31
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: return slip
- cost named in this event: 1,301 EUR
- extra run hours reported in this event: 30
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: meter reading
- cost named in this event: 3,677 EUR
- extra run hours reported in this event: 58
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

## File 14
- agreed value of the hire job: 2,364 EUR
- number of generators on the job: 4
- distance to the site in km: 89
- customer group: film crew
- service plan: none
- fuel type: gas

EVENT 1
- kind of event: return slip
- cost named in this event: 3,741 EUR
- extra run hours reported in this event: 43
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: phone call
- cost named in this event: 901 EUR
- extra run hours reported in this event: 160
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: phone call
- cost named in this event: 4,391 EUR
- extra run hours reported in this event: 4
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

## File 15
- agreed value of the hire job: 21,243 EUR
- number of generators on the job: 8
- distance to the site in km: 168
- customer group: festival
- service plan: full
- fuel type: HVO

EVENT 1
- kind of event: workshop note
- cost named in this event: 1,395 EUR
- extra run hours reported in this event: 38
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: meter reading
- cost named in this event: 1,100 EUR
- extra run hours reported in this event: 10
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 3
- kind of event: phone call
- cost named in this event: 2,030 EUR
- extra run hours reported in this event: 5
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

## File 16
- agreed value of the hire job: 22,760 EUR
- number of generators on the job: 11
- distance to the site in km: 227
- customer group: hospital
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: return slip
- cost named in this event: 1,339 EUR
- extra run hours reported in this event: 56
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 2
- kind of event: meter reading
- cost named in this event: 5,329 EUR
- extra run hours reported in this event: 79
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: meter reading
- cost named in this event: 1,013 EUR
- extra run hours reported in this event: 71
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

## File 17
- agreed value of the hire job: 625 EUR
- number of generators on the job: 14
- distance to the site in km: 245
- customer group: builder
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: return slip
- cost named in this event: 2,135 EUR
- extra run hours reported in this event: 191
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: phone call
- cost named in this event: 1,999 EUR
- extra run hours reported in this event: 11
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 3
- kind of event: meter reading
- cost named in this event: 249 EUR
- extra run hours reported in this event: 164
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

## File 18
- agreed value of the hire job: 15,175 EUR
- number of generators on the job: 7
- distance to the site in km: 258
- customer group: hospital
- service plan: standard
- fuel type: HVO

EVENT 1
- kind of event: phone call
- cost named in this event: 900 EUR
- extra run hours reported in this event: 168
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 2
- kind of event: return slip
- cost named in this event: 900 EUR
- extra run hours reported in this event: 100
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: meter reading
- cost named in this event: 901 EUR
- extra run hours reported in this event: 149
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: yes

## File 19
- agreed value of the hire job: 15,654 EUR
- number of generators on the job: 16
- distance to the site in km: 320
- customer group: festival
- service plan: none
- fuel type: diesel

EVENT 1
- kind of event: meter reading
- cost named in this event: 5,613 EUR
- extra run hours reported in this event: 54
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 2
- kind of event: meter reading
- cost named in this event: 4,928 EUR
- extra run hours reported in this event: 101
- fact list:
  - the hour meter was set back or replaced during the hire: yes
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: meter reading
- cost named in this event: 4,120 EUR
- extra run hours reported in this event: 170
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: yes
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: no

## File 20
- agreed value of the hire job: 5,000 EUR
- number of generators on the job: 7
- distance to the site in km: 173
- customer group: hospital
- service plan: full
- fuel type: gas

EVENT 1
- kind of event: return slip
- cost named in this event: 1,101 EUR
- extra run hours reported in this event: 159
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes

EVENT 2
- kind of event: meter reading
- cost named in this event: 3,499 EUR
- extra run hours reported in this event: 145
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: yes
  - dirty or wrong fuel was found in the tank: no

EVENT 3
- kind of event: phone call
- cost named in this event: 734 EUR
- extra run hours reported in this event: 174
- fact list:
  - the hour meter was set back or replaced during the hire: no
  - the generator was moved to another site than agreed: no
  - a power cut during the hire caused the customer a loss: no
  - dirty or wrong fuel was found in the tank: yes