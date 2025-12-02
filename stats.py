def count_words(text):
    words = text.split()
    return len(words)

def count_char(text):
    dict_chars = {}

    for char in text:
        if char.lower() in dict_chars:
            dict_chars[char.lower()] += 1
        else:
            dict_chars[char.lower()] = 1
    return dict_chars

def sorted_dict(d):
    report = []

    for c in d:
       dict_2 = {}
       dict_2["char"] = c
       dict_2["num"] = d[c]
       report.append(dict_2)
       report.sort(key=lambda x: x["num"], reverse=True)
    return report