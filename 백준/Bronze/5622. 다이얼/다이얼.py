lang = input()

change = {
    **dict.fromkeys('ABC',2),
    **dict.fromkeys('DEF',3),
    **dict.fromkeys('GHI',4),
    **dict.fromkeys('JKL',5),
    **dict.fromkeys('MNO',6),
    **dict.fromkeys('PQRS',7),
    **dict.fromkeys('TUV',8),
    **dict.fromkeys('WXYZ',9)
}

result = sum(change[x]+1 for x in lang)

print(result)