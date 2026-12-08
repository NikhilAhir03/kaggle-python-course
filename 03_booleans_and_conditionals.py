# Kaggle Learn - Python
# Exercise 3: Booleans and Conditionals


# Question 1: sign of a number (-1, 0 or 1)
def sign(x):
    if x > 0:
        return 1
    elif x < 0:
        return -1
    else:
        return 0


print(sign(-5), sign(0), sign(7))


# Question 2: use "candy" (singular) when there is only one
def to_smash(total_candies):
    """Return the number of leftover candies that must be smashed after distributing
    the given number of candies evenly between 3 friends.

    >>> to_smash(91)
    1
    """
    print("Splitting", total_candies, "candy" if total_candies == 1 else "candies")
    return total_candies % 3


to_smash(91)
to_smash(1)


# Question 3: find inputs where the buggy function gives the wrong answer
def prepared_for_weather(have_umbrella, rain_level, have_hood, is_workday):
    # Buggy: "not" only applies to "rain_level > 0", not to the whole
    # "rain_level > 0 and is_workday" condition.
    return have_umbrella or rain_level < 5 and have_hood or not rain_level > 0 and is_workday


# No rain and not a workday, so I'm fine, but the function says False.
have_umbrella = False
rain_level = 0.0
have_hood = False
is_workday = False
print(prepared_for_weather(have_umbrella, rain_level, have_hood, is_workday))


# Question 4: the same behaviour as is_negative, in one line
def concise_is_negative(number):
    return number < 0


print(concise_is_negative(-3), concise_is_negative(3))


# Question 5a: all three toppings
def wants_all_toppings(ketchup, mustard, onion):
    return ketchup and mustard and onion


# Question 5b: no toppings at all
def wants_plain_hotdog(ketchup, mustard, onion):
    return not (ketchup or mustard or onion)


# Question 5c: ketchup or mustard, but not both
def exactly_one_sauce(ketchup, mustard, onion):
    return (ketchup and not mustard) or (mustard and not ketchup)


print(wants_all_toppings(True, True, True), wants_plain_hotdog(False, False, False),
      exactly_one_sauce(True, False, True))


# Question 6: exactly one topping (int(True) is 1, int(False) is 0)
def exactly_one_topping(ketchup, mustard, onion):
    return (int(ketchup) + int(mustard) + int(onion)) == 1


print(exactly_one_topping(True, False, False), exactly_one_topping(True, True, False))


# Question 7 (optional): blackjack strategy
# Always hit on 11 or less (can't go bust). Also hit on 12-16 when the
# dealer's card is 7 or more, because the dealer is likely to reach 17+.
# In Kaggle's simulation this won 42.4% of 50,000 games.
def should_hit(dealer_total, player_total, player_low_aces, player_high_aces):
    return player_total <= 11 or (player_total <= 16 and dealer_total >= 7)


print(should_hit(10, 15, 0, 0), should_hit(5, 15, 0, 0))
