# 129_Anagram_Check
first=input('First word or phrase: ').replace(' ','').lower()
second=input('Second word or phrase: ').replace(' ','').lower()
print('Anagrams' if sorted(first)==sorted(second) else 'Not anagrams')
