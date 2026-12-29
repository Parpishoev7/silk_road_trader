JAILOO HERDER

HOW TO PLAY
Run:  python silk_road.py
You are a herder who starts in Naryn with 500 som. You can take up to
20 animals and goods with you. You have 30 days. Each turn choose:
  1. Market - see today's prices here
  2. Buy    - type the name (sheep, horses, kumys, wool) and how many
  3. Sell   - type the name and how many
  4. Travel - pick a place number; each place along the route costs 1 day
              Route: Kochkor - Son-Kul - Naryn - At-Bashy - Kel-Suu
  5. Quit   - end the game early
Buy where things are cheap and sell where they are expensive. For example,
wool is cheap in At-Bashy and expensive in Kochkor; horses are cheap on
Son-Kul and expensive in At-Bashy. Prices change a little every time you
arrive. At the end your som plus the value of your herd and goods is
your score, saved to high_scores.txt (Top 5 is shown).

BONUS CHALLENGE
Challenge 2: ASCII map. Every turn the route is shown with the player's
place in brackets, e.g.  Kochkor --- Son-Kul --- [Naryn] --- At-Bashy --- Kel-Suu

ROAD EVENTS
From the assignment, changed to our world:
- Wolves: take up to 3 sheep from your flock.
- Early snow: closes the pass, you lose one extra day.
- Lost lamb: you help a shepherd and he gives you 20-60 som.
Our own events:
- Sour kumys: the hot sun spoils up to 3 kumys.
- Toi: you are invited to a celebration and the host gives you a sheep.
- At-chabysh: you win a horse race and get 30-80 som.


ONE PROBLEM AND HOW I SOLVED IT
If a player typed a comma in their name, the line in high_scores.txt had
three parts instead of two and show_high_scores crashed. We fixed it by
removing commas from the name in main() before saving.
