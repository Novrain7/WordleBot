def score_word(a, b):
    pattern = ''
    for i in range(len(a)):
        if a[i] in b:
            if a[i] == b[i]:
                pattern += 'g'
            else:
                pattern += 'y'
        else:   pattern += '-'
    return pattern

print(score_word('slate', 'abate'))