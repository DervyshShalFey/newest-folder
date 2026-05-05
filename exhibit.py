text = input('text')
char1 = input('char1')
char2 = input('char2')
trigger = 0
for i in text:
    if trigger == 0:
        if i.lower() == char1.lower():
            trigger = 1
        else:
            print(i, end = '')

    elif trigger == 1:
        if i.lower() == char2.lower():
            trigger = 2

    elif trigger == 2:
        print(i, end = '')


