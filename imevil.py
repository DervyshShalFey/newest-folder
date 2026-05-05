text = input('Write your EVIL text:')
punct = ['.', ',', '!', '?']
punctforstrip = ', '.join(punct)
#тут без списків не розумію як, вибачте
split = text.split()
for i in range(len(split)):
    if split[i].lower().strip(punctforstrip) == 'evil':
        split[i] = split[i].upper()

print(' '.join(split))