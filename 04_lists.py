# Kaggle Learn - Python
# Exercise 4: Lists


# Question 1: second element of a list, or None if there isn't one
def select_second(L):
    """Return the second element of the given list. If the list has no second
    element, return None.
    """
    return L[1] if len(L) >= 2 else None


print(select_second([10, 20, 30]), select_second([10]))


# Question 2: captain (second name) of the worst team (last team in the list)
def losing_team_captain(teams):
    """Given a list of teams, where each team is a list of names, return the 2nd player
    (captain) from the last listed team
    """
    return teams[-1][1]


teams = [["Coach A", "Captain A", "Player"], ["Coach B", "Captain B", "Player"]]
print(losing_team_captain(teams))


# Question 3: Purple Shell - swap the first and last racers (changes the list in place)
def purple_shell(racers):
    """Given a list of racers, set the first place racer (at the front of the list) to last
    place and vice versa.

    >>> r = ["Mario", "Bowser", "Luigi"]
    >>> purple_shell(r)
    >>> r
    ["Luigi", "Bowser", "Mario"]
    """
    racers[0], racers[-1] = racers[-1], racers[0]


r = ["Mario", "Bowser", "Luigi"]
purple_shell(r)
print(r)

# Question 4: list lengths
a = [1, 2, 3]          # 3 items
b = [1, [2, 3]]        # 2 items: 1 and the inner list [2, 3]
c = []                 # empty list
d = [1, 2, 3][1:]      # slice from index 1 -> [2, 3]
lengths = [3, 2, 0, 2]
print(lengths == [len(a), len(b), len(c), len(d)])


# Question 5: fashionably late = arrived in the second half, but not last
def fashionably_late(arrivals, name):
    """Given an ordered list of arrivals to the party and a name, return whether the guest
    with that name was fashionably late.
    """
    order = arrivals.index(name)
    return order >= len(arrivals) / 2 and order != len(arrivals) - 1


party_attendees = ['Adela', 'Fleda', 'Owen', 'May', 'Mona', 'Gilbert', 'Ford']
print([guest for guest in party_attendees if fashionably_late(party_attendees, guest)])
