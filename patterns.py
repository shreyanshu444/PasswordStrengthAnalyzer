def leetspeak(word):
    table = str.maketrans({
        'a': '@',
        'e': '3',
        'i': '1',
        'o': '0',
        's': '$'
    })
    return word.translate(table)
