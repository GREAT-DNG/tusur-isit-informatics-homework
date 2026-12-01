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
