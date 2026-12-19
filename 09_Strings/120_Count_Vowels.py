# 120_Count_Vowels
text=input('Enter text: ').lower()
print('Vowel count:',sum(ch in 'aeiou' for ch in text))
