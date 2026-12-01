def caesar(text, shift):
    letters = "abcdefghijklmnopqrstuvwxyz"
    result = ""
    for i in text:
        if i.lower() in letters:
            n = letters.find(i.lower())
            n += shift
            n %= len(letters)
            if i.isupper(): result += letters[n].upper()
            else: result += letters[n]
        else: result += i
    return result

def break_caesar(ciphertext):
    best = ""
    best_score = -1
    for i in range(-25, 0):
        result = caesar(ciphertext, i)
        score = sum(result.count(c) for c in "etaoin")
        if score > best_score:
            best = result
            best_score = score
    return best
