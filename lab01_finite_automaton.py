"""
Տեքստում փնտրում ենք բոլոր այն տեղերը, որտեղից սկսվում է տրված բառը։
Նախ կազմում ենք աղյուսակ, որը ցույց է տալիս, թե ամեն նոր տառից հետո բառի
սկզբից քանի տառ է համընկնում։ Հետո մեկ անգամ անցնում ենք տեքստով։
Ամբողջ բառը գտնելիս պահում ենք նրա սկզբի դիրքը և շարունակում որոնումը։
Օրինակ՝ «ababa» տեքստում «aba»-ն սկսվում է 0 և 2 դիրքերից։
"""

def build_transitions(pattern):

    alphabet = set(pattern)
    transitions = []
    for state in range(len(pattern) + 1):
        row = {}
        for letter in alphabet:
            word = pattern[:state] + letter

            length = min(len(word), len(pattern))
            while not word.endswith(pattern[:length]):
                length -= 1
            row[letter] = length
        transitions.append(row)
    return transitions


def find_matches(text, pattern):
    if pattern == "":
        return list(range(len(text) + 1))

    transitions = build_transitions(pattern)
    state = 0
    positions = []
    for i, letter in enumerate(text):

        state = transitions[state].get(letter, 0)
        if state == len(pattern):
            positions.append(i - len(pattern) + 1)
    return positions


print(find_matches("ababa", "aba"))
