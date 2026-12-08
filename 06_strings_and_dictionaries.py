# Kaggle Learn - Python
# Exercise 6: Strings and Dictionaries

# Question 0: string lengths
a = ""            # empty string -> 0
b = "it's ok"     # 7 characters
c = 'it\'s ok'    # the backslash escapes the quote, so still 7 characters
d = """hey"""     # triple quotes don't count -> 3
e = '\n'          # a newline is a single character -> 1
print([len(a), len(b), len(c), len(d), len(e)])


# Question 1: a valid zip code is exactly 5 digits
def is_valid_zip(zip_code):
    """Returns whether the input string is a valid (5 digit) zip code
    """
    return len(zip_code) == 5 and zip_code.isdigit()


print(is_valid_zip('12345'), is_valid_zip('1234'), is_valid_zip('1234a'))


# Question 2: find documents containing a keyword as a whole word
# (ignoring case and any trailing periods or commas)
def word_search(doc_list, keyword):
    """
    Takes a list of documents (each document is a string) and a keyword.
    Returns list of the index values into the original list for all documents
    containing the keyword.

    Example:
    doc_list = ["The Learn Python Challenge Casino.", "They bought a car", "Casinoville"]
    >>> word_search(doc_list, 'casino')
    >>> [0]
    """
    indices = []
    for i, doc in enumerate(doc_list):
        words = [word.rstrip('.,').lower() for word in doc.split()]
        if keyword.lower() in words:
            indices.append(i)
    return indices


doc_list = ["The Learn Python Challenge Casino.", "They bought a car", "Casinoville"]
print(word_search(doc_list, 'casino'))


# Question 3: search for several keywords at once, reusing word_search
def multi_word_search(doc_list, keywords):
    """
    Takes list of documents (each document is a string) and a list of keywords.
    Returns a dictionary where each key is a keyword, and the value is a list of indices
    (from doc_list) of the documents containing that keyword
    """
    return {keyword: word_search(doc_list, keyword) for keyword in keywords}


doc_list = ["The Learn Python Challenge Casino.", "They bought a car and a casino", "Casinoville"]
print(multi_word_search(doc_list, ['casino', 'they']))
