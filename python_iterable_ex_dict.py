# Given a list: [("name", "Elie"), ("job", "Instructor")], create a
# dictionary that looks like this: {'job': 'Instructor', 'name': 'Elie'} (
# Note: The order does not matter).
lst = [("name", "Elie"), ("job", "Instructor")]
d = dict()
for t in lst:
    d[t[0]] = t[1]
print(d)

# Given two lists: ["CA", "NJ", "RI"] and ["California", "New Jersey",
# "Rhode Island"], return a dictionary that looks like this: {'CA':
# 'California', 'NJ': 'New Jersey', 'RI': 'Rhode Island'}.
lst1 = ["CA", "NJ", "RI"]
lst2 = ["California", "New Jersey", "Rhode Island"]
new_dict = dict()
for i in range(3):
    new_dict[lst1[i]] = lst2[i]
print(new_dict)

# Create a dictionary where the keys are vowels in the alphabet and the
# values are 0. Your dictionary should look like this: {'a': 0, 'e': 0,
# 'i': 0, 'o': 0, 'u': 0}. (Do not use the fromkeys method).
vowels = 'aeiou'
vowel_dict = dict()
for vowel in vowels:
    vowel_dict[vowel] = 0
print(vowel_dict)

# Create a dictionary where the key is the position of the letter in the
# alphabet, and the value is the letter itself. You should return something
# like this:
alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
dict_alphabet = dict()
for index in range(len(alphabet)):
    dict_alphabet[alphabet[index]] = index + 1
print(dict_alphabet)

# Super Bonus:
# Given the string c, return a dictionary where the keys are
# vowels, and the values are the count of each vowel in the string. Your
# dictionary should look like this: {'a': 2, 'e': 3, 'i': 0, 'o': 1, 'u': 1}.
vowels = 'aeiou'
word = "awesome sauce"
new_dict_v = dict()
for v in vowels:
    if v in word:
        new_dict_v[v] = word.count(v)
print(new_dict_v)
