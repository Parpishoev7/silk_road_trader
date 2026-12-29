# Jailoo Herder - COMP 1071 Final Project
# A text trading game set in the pastures of Naryn region.
# Buy animals and goods where they are cheap, sell them where they are
# expensive, and finish 30 days with as much money as possible.

import random
from pathlib import Path

# Always use the score file next to this Python script.
SCORE_FILE = Path(__file__).resolve().parent / "high_scores.txt"

# ---------------- Game data ----------------
TOWNS = ["Kochkor", "Son-Kul", "Naryn", "At-Bashy", "Kel-Suu"]

# Prices in som. Each good is cheap in some places and expensive in others.
BASE_PRICES = {
    "Kochkor":  {"sheep": 45, "horses": 85,  "kumys": 14, "wool": 30},
    "Son-Kul":  {"sheep": 30, "horses": 70,  "kumys": 8,  "wool": 18},
    "Naryn":    {"sheep": 40, "horses": 95,  "kumys": 12, "wool": 22},
    "At-Bashy": {"sheep": 35, "horses": 110, "kumys": 16, "wool": 15},
    "Kel-Suu":  {"sheep": 55, "horses": 75,  "kumys": 20, "wool": 25},
}

MAX_DAYS = 30
CARGO_LIMIT = 20


# Create a new player dictionary with starting values.
def new_player(name):
    return {
        "name": name,
        "coins": 500,
        "day": 1,
        "town": "Naryn",
        "cargo": {"sheep": 0, "horses": 0, "kumys": 0, "wool": 0},
    }


# Print the day, place, money and herd/goods of the player.
def show_status(player):
    print(f"\n--- Day {player['day']} of {MAX_DAYS} | {player['town']} ---")
    print(f"Som: {player['coins']}")
    used = sum(player["cargo"].values())
    print(f"Herd and goods ({used}/{CARGO_LIMIT}):", end=" ")
    for item, amount in player["cargo"].items():
        print(f"{item}={amount}", end=" ")
    print()


# Bonus challenge 2: ASCII map showing the route and the player's place.
def show_map(player):
    parts = []
    for town in TOWNS:
        if town == player["town"]:
            parts.append(f"[{town}]")
        else:
            parts.append(town)
    print("Map: " + " --- ".join(parts))


# ---------------- Market ----------------

# Make new prices for a place (up to 20% higher or lower than the base price).
def make_prices(town):
    prices = {}
    for item, base in BASE_PRICES[town].items():
        change = random.uniform(0.8, 1.2)
        prices[item] = round(base * change)
    return prices


# Print the prices of the market in the given place.
def show_market(town, prices):
    print(f"\nMarket in {town}:")
    for item, price in prices.items():
        print(f"  {item:<8} {price:>4} som")


# Keep asking until the user types a whole number that is 0 or more.
def ask_number(message):
    while True:
        try:
            number = int(input(message))
            if number < 0:
                print("Please enter 0 or more.")
            else:
                return number
        except ValueError:
            print("That is not a number. Try again.")


# ---------------- Buying and selling ----------------

# Let the player buy goods if they have enough som and space.
def buy(player, prices):
    item = input("What do you want to buy? ").strip().lower()
    if item not in prices:
        print("This market does not sell that.")
        return
    amount = ask_number(f"How many {item}? ")
    cost = amount * prices[item]
    space_left = CARGO_LIMIT - sum(player["cargo"].values())
    if cost > player["coins"]:
        print("You do not have enough som.")
    elif amount > space_left:
        print(f"You can only take {space_left} more.")
    else:
        player["coins"] -= cost
        player["cargo"][item] += amount
        print(f"You bought {amount} {item} for {cost} som.")


# Let the player sell goods they own at the current market price.
def sell(player, prices):
    item = input("What do you want to sell? ").strip().lower()
    if item not in prices:
        print("This market does not buy that.")
        return
    have = player["cargo"][item]
    if have == 0:
        print(f"You do not have any {item}.")
        return
    amount = ask_number(f"How many {item}? (you have {have}) ")
    if amount > have:
        print(f"You only have {have} {item}.")
    else:
        earned = amount * prices[item]
        player["coins"] += earned
        player["cargo"][item] -= amount
        print(f"You sold {amount} {item} for {earned} som.")


# ---------------- Travel and road events ----------------

# Move the player to another place. Returns True if the player travelled.
def travel(player):
    print("\nWhere do you want to go?")
    for number, town in enumerate(TOWNS, start=1):
        print(f"  {number}. {town}")
    choice = ask_number("Place number: ")
    if choice < 1 or choice > len(TOWNS):
        print("There is no place with that number.")
        return False

    new_town = TOWNS[choice - 1]
    if new_town == player["town"]:
        print("You are already here.")
        return False

    days = abs(TOWNS.index(new_town) - TOWNS.index(player["town"]))
    player["day"] += days
    player["town"] = new_town
    print(f"You ride for {days} day(s) and arrive in {new_town}.")
    road_event(player)
    return True


# Something random may happen on the road.
def road_event(player):
    chance = random.random()
    if chance < 0.15:
        # Wolves attack the flock (replaces "bandits").
        if player["cargo"]["sheep"] > 0:
            lost = min(3, player["cargo"]["sheep"])
            player["cargo"]["sheep"] -= lost
            print(f"Wolves! They attack at night and take {lost} sheep.")
        else:
            print("Wolves howl in the hills, but you have no sheep to lose.")
    elif chance < 0.25:
        # Early snow (replaces "storm").
        player["day"] += 1
        print("Early snow closes the pass! You lose one extra day.")
    elif chance < 0.32:
        gift = random.randint(20, 60)
        player["coins"] += gift
        print(f"You help a shepherd find his lost lamb. He gives you {gift} som.")
    elif chance < 0.40:
        # Our event 1: the sun makes some kumys go sour.
        sour_kumys(player)
    elif chance < 0.46:
        # Our event 2: invited to a toi (celebration), get a sheep as a gift.
        space_left = CARGO_LIMIT - sum(player["cargo"].values())
        if space_left > 0:
            player["cargo"]["sheep"] += 1
            print("You are invited to a toi in a yurt. The host gives you a sheep!")
        else:
            print("You are invited to a toi. You eat beshbarmak and ride on.")
    elif chance < 0.50:
        # Our event 3: at-chabysh horse race, win prize money.
        prize = random.randint(30, 80)
        player["coins"] += prize
        print(f"You join an at-chabysh horse race and win {prize} som!")


# Hot sun spoils up to 3 kumys the player carries.
def sour_kumys(player):
    if player["cargo"]["kumys"] == 0:
        print("The sun is very hot today. Good thing you carry no kumys.")
        return
    lost = min(3, player["cargo"]["kumys"])
    player["cargo"]["kumys"] -= lost
    print(f"The hot sun turns {lost} kumys sour. You pour it away.")


# ---------------- Score and high scores ----------------

# Return the som plus the value of all goods at the current prices.
def final_score(player, prices):
    score = player["coins"]
    for item, amount in player["cargo"].items():
        score += amount * prices[item]
    return score


# Add the player's name and score to the high score file.
def save_score(name, score):
    try:
        # Start on a fresh line if an old file is missing its final newline.
        needs_newline = False
        if SCORE_FILE.exists() and SCORE_FILE.stat().st_size > 0:
            with SCORE_FILE.open("rb") as file:
                file.seek(-1, 2)
                needs_newline = file.read(1) not in (b"\n", b"\r")

        with SCORE_FILE.open("a", encoding="utf-8") as file:
            if needs_newline:
                file.write("\n")
            file.write(f"{name},{score}\n")
        print(f"Score saved to: {SCORE_FILE}")
    except OSError as error:
        print(f"Could not save your score: {error}")


# Read the high score file and print the top 5 herders.
def show_high_scores():
    scores = []
    try:
        with SCORE_FILE.open("r", encoding="utf-8", errors="replace") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    name, score = line.rsplit(",", 1)
                    name = name.strip()
                    if name:
                        scores.append((int(score), name))
                except ValueError:
                    continue  # skip malformed lines
    except FileNotFoundError:
        print("No high scores yet. Finish a game or choose Quit to save one.")
        return
    except OSError as error:
        print(f"Could not read high scores: {error}")
        return

    if not scores:
        print("No valid high scores yet. Finish a game or choose Quit to save one.")
        return

    scores.sort(reverse=True)
    print("\n=== Top 5 Herders ===")
    for rank, (score, name) in enumerate(scores[:5], start=1):
        print(f"{rank}. {name:<12} {score} som")


# ---------------- Main game ----------------

# Run the whole game: welcome, menu loop, final score.
def main():
    print(r"""
+--------------------------------------------------+
|                   JAILOO HERDER                  |
|             Life on the summer pastures          |
|                                                  |
|                   .-~~~~~~-.                     |
|                .-(          '-.                  |
|               (                )    __           |
|              (                  )--(oo)          |
|               (                )    \/           |
|                '-.__________.-'                  |
|                    ||    ||                      |
|                    ^^    ^^                      |
|                                                  |
|     BUY LOW  /  TRAVEL THE JAILOO  /  SELL HIGH  |
+--------------------------------------------------+
""")
    name = input("What is your name, herder? ").strip()
    # A comma in the name would break the high score file, so remove it.
    name = name.replace(",", "")
    if name == "":
        name = "Stranger"
    player = new_player(name)
    print(f"Welcome, {name}! You start in Naryn with {player['coins']} som.")
    print(f"You have {MAX_DAYS} days. Buy cheap, sell expensive!")

    prices = make_prices(player["town"])

    while player["day"] <= MAX_DAYS:
        show_status(player)
        show_map(player)
        print("1. Market  2. Buy  3. Sell  4. Travel  5. Quit  6. High scores")
        choice = input("> ").strip()
        if choice == "1":
            show_market(player["town"], prices)
        elif choice == "2":
            buy(player, prices)
        elif choice == "3":
            sell(player, prices)
        elif choice == "4":
            if travel(player):
                prices = make_prices(player["town"])
        elif choice == "5":
            break
        elif choice == "6":
            show_high_scores()
        else:
            print("Please choose 1 to 6.")

    score = final_score(player, prices)
    print(f"\nThe journey is over! Your fortune: {score} som.")
    save_score(name, score)
    show_high_scores()


if __name__ == "__main__":
    main()
