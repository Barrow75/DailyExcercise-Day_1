from collections import Counter

# get user input
RandomWord = input("Type Words Here: ").lower()

# make strings into list
new_list = RandomWord.split()
print(new_list)

# find duplicate elements in the list
duplicate_words = Counter(new_list)
#

# print out ONLY duplicate words

'''
# regular loop list
duplicates = {}

for keys, freq in duplicate_words.items():
    if freq > 1:
        duplicates[keys] = freq
print(duplicates)
'''

duplicates = {keys: freq for keys, freq in duplicate_words.items() if freq > 1}
print(duplicates)
