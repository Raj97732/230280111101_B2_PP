import re
s = "aeiou"
print("Total Vowel:",len(re.findall('[aeiou]',s,re.IGNORECASE)))
