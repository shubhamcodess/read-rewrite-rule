# Harbour Bikes billing rules
A customer has an ordered list of hires in one week. Each hire has: day (1=Mon..7=Sun), minutes, bike ("city","cargo","electric"), returned_damaged (true/false), late_minutes. The customer has: tier ("none","silver","gold") and opening_credit in cents. Process hires in the given order and keep running state. All money is in whole cents.
1. Base price per started 30 minutes: city 150, cargo 260, electric 220. A hire of 0 minutes costs nothing and is skipped completely: no later rule applies and it counts nowhere.
2. On Saturday or Sunday the base price is raised by 20%, rounded down to a whole cent.
3. Tier discount on the price so far, rounded down in the customer's price (price after discount = floor): silver pays 90%, gold pays 80%. Gold doesn't get the discount on cargo bikes.
4. Every fourth counted hire of the week (4th, 8th, ...) has a price of 0 after rules 1 to 3, unless it is electric. An electric fourth hire is charged as normal.
5. Weekly cap: the running total of prices from rules 1 to 4 can't pass 3000 cents. If a hire would take it past 3000, charge only the part up to 3000. Hires returned damaged ignore the cap: they are charged in full and don't add to the capped total.
6. Late fee: 50 cents for each started 15 late minutes, at most 400 per hire. Late fees are outside the cap. Gold customers pay no late fee on their first late hire of the week.
7. A damaged return adds a 1200 fee, outside the cap. From the second damaged return in the week the fee is 2000.
8. After all hires, opening credit is taken off the total, never below 0. Credit can't be used against damage fees.
Result: the amount to pay in cents.
