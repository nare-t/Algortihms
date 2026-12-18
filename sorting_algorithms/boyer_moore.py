def boyer_moore(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))

    last = {}
    for i in range(len(pattern)):
        last[pattern[i]] = i

    positions = []
    start = 0
    while start <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0 and pattern[j] == text[start + j]:
            j -= 1

        if j < 0:
            positions.append(start)
            start += 1
        else:
            letter = text[start + j]
            start += max(1, j - last.get(letter, -1))
    return positions


text = "ababa"
pattern = "aba"
print(boyer_moore(text, pattern))
