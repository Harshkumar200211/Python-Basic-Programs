# 048_Character_Type
character=input('Enter one character: ')
if len(character)!=1:
    print('Enter exactly one character')
elif character.isalpha():
    print('Alphabet')
elif character.isdigit():
    print('Digit')
else:
    print('Special character')
