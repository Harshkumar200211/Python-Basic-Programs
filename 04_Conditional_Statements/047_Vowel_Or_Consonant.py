# 047_Vowel_Or_Consonant
character=input('Enter one alphabet: ').lower()
if len(character)==1 and character.isalpha():
    print('Vowel' if character in 'aeiou' else 'Consonant')
else:
    print('Please enter a single alphabet')
