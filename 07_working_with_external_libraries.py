# Kaggle Learn - Python
# Exercise 7: Working with External Libraries


# Question 1: tidy up Jimmy's slot machine graph (a matplotlib Axes object)
def prettify_graph(graph):
    """Modify the given graph according to Jimmy's requests: add a title, make the y-axis
    start at 0, label the y-axis. (And, if you're feeling ambitious, format the tick marks
    as dollar amounts using the "$" symbol.)
    """
    graph.set_title("Results of 500 slot machine pulls")
    # Make the y-axis start at 0
    graph.set_ylim(bottom=0)
    # Label the y-axis
    graph.set_ylabel("Balance")
    # Bonus: show the y-axis numbers as dollar amounts, e.g. $200
    ticks = graph.get_yticks()
    graph.set_yticks(ticks)
    graph.set_yticklabels(['${}'.format(int(amt)) for amt in ticks])


# Question 2: fix Luigi's bug
# The inner loop reused the variable name i, which overwrote the outer loop's
# counter. Later, racers[i] and the warning message used the wrong value, and
# with the full dataset i became a string, causing a TypeError.
# Renaming the inner loop variable to item fixes it.
def best_items(racers):
    """Given a list of racer dictionaries, return a dictionary mapping items to the number
    of times those items were picked up by racers who finished in first place.
    """
    winner_item_counts = {}
    for i in range(len(racers)):
        # The i'th racer dictionary
        racer = racers[i]
        # We're only interested in racers who finished in first
        if racer['finish'] == 1:
            for item in racer['items']:
                # Add one to the count for this item (adding it to the dict if necessary)
                if item not in winner_item_counts:
                    winner_item_counts[item] = 0
                winner_item_counts[item] += 1

        # Data quality issues :/ Print a warning about racers with no name set. We'll take care of it later.
        if racer['name'] is None:
            print("WARNING: Encountered racer with unknown name on iteration {}/{} (racer = {})".format(
                i + 1, len(racers), racer['name'])
            )
    return winner_item_counts


sample = [
    {'name': 'Peach', 'items': ['green shell', 'banana', 'green shell'], 'finish': 3},
    {'name': 'Bowser', 'items': ['green shell'], 'finish': 1},
    {'name': None, 'items': ['mushroom'], 'finish': 2},
    {'name': 'Toad', 'items': ['green shell', 'mushroom'], 'finish': 1},
]
print(best_items(sample))


# Question 3: does hand_1 beat hand_2 in blackjack?
def hand_total(hand):
    """Return the best total for a hand, counting an ace as 11 if that doesn't go over 21."""
    total = 0
    for card in hand:
        if card == 'A':
            total += 1
        elif card in ['J', 'Q', 'K']:
            total += 10
        else:
            total += int(card)
    # At most one ace can usefully count as 11 (two would be 22)
    if 'A' in hand and total + 10 <= 21:
        total += 10
    return total


def blackjack_hand_greater_than(hand_1, hand_2):
    """
    Return True if hand_1 beats hand_2, and False otherwise.

    In order for hand_1 to beat hand_2 the following must be true:
    - The total of hand_1 must not exceed 21
    - The total of hand_1 must exceed the total of hand_2 OR hand_2's total must exceed 21
    """
    total_1 = hand_total(hand_1)
    total_2 = hand_total(hand_2)
    return total_1 <= 21 and (total_1 > total_2 or total_2 > 21)


print(blackjack_hand_greater_than(['K'], ['3', '4']))       # True
print(blackjack_hand_greater_than(['K'], ['10']))           # False
print(blackjack_hand_greater_than(['K', 'K', '2'], ['3']))  # False
print(hand_total(['A', 'A', '9']), hand_total(['A', 'A', '9', '3']))  # 21 14

if __name__ == "__main__":
    # Try Question 1 on a simple stand-in graph (Jimmy's real graph comes from Kaggle)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, graph = plt.subplots()
    graph.plot([200, 150, 120, 90, 60])
    prettify_graph(graph)
    print([label.get_text() for label in graph.get_yticklabels()])
