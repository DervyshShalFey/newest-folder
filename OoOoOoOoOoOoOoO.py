example = input('Enter ur phrase ig(and dont u dare enter special characters!!!):')

example = example.replace(' ', '').lower()

if example == example[::-1]:
    print('THIS IS a palindrome!')
else:
    print('No')