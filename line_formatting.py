print("\nA new line before")
print("One print\nTwo new lines")
print("Extra new line after\n")


#using \t to add a tab
print("\nOne Print\n\tOne Tab")

#Using pretty print (pprint)
long_list = list(range(10))
print(long_list)

from pprint import pprint
pprint(long_list)