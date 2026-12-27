from collections import Counter
from pathlib import Path, PurePath

# accessing directory
access_directory = Path('C:/Users/vespe/Desktop')


suffix_list = []

for file in access_directory.iterdir():


    if file.is_file():
        if file.suffix:
            suffix_list.append(file.suffix)
        else:
            suffix_list.append("None")


suffix_list.sort()
print(suffix_list)

elements_in_list = Counter(suffix_list)
print(elements_in_list)

