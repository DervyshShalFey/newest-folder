example = input('Uhhhhhhhhh, idk what to write here, i\'m sorry:')

fullstops = 0

threeinarowprevention = False #це типу для того щоб ... не рахувало як 3 речення
for character in example:
    if character=='.':
        if threeinarowprevention == False:
            fullstops+=1
            threeinarowprevention = True
    else:
        threeinarowprevention = False
#можна зробити через каунт, але якщо я е помиляюсь ми його на цей момент не вивчали

sentence = 'sentences'
be = 'are'
there = 'There'


if fullstops == 1:
    sentence = 'sentence'
    be = 'is'
print(there, be, fullstops, sentence, end = '.')