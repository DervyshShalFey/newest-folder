x = input('Insert your text:')
y = input('Insert letters u want to exclude:')
x = x.split()
y = list(y)
n = len(y)
print(x)
print(y)

for i in x:
    for g in y:
        if g in i:
            break
        else:
            n -= 1
            if n == 0:
                print(i, end = ' ')
                break
    n = len(y)
