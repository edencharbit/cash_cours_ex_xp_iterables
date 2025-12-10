#   Given a list [1, 2, 3, 4], print out all the values in the list one by one.
lst_1 = [1, 2, 3, 4]
for num in lst_1:
    print(num)

# Given a list [1, 2, 3, 4], print out all the values in the list multiplied
# by 20.
lst_2 = [1, 2, 3, 4]
for num in lst_2:
    print(num * 20)

# Given a list ["Elie", "Tim", "Matt"], return a new list with only the
# first letter of each name: ["E", "T", "M"].
lst_3 = ["Elie", "Tim", "Matt"]
new_lst = []
for name in lst_3:
    new_lst.append(name[0])
print(new_lst)

# Given a list [1, 2, 3, 4, 5, 6], return a new list with all the even
# values: [2, 4, 6].
lst_4 = [1, 2, 3, 4, 5, 6]
print(lst_4[1::2])

# Given two lists [1, 2, 3, 4] and [3, 4, 5, 6], return a new list that
# contains only the values present in both lists: [3, 4].
lst_A = [1, 2, 3, 4]
lst_B = [3, 4, 5, 6]
lst_C = []
for i in range(len(lst_A)):
    if lst_A[i] in lst_B:
        lst_C.append(lst_A[i])
print(lst_C)

# Given a list of words ["Elie", "Tim", "Matt"], return a new list with each
# word reversed and in lowercase: ["eile", "mit", "ttam"].
lst_name = ["Elie", "Tim", "Matt"]
lst_name_new = []
for n in lst_name:
    rev_new_name = n.lower()[::-1]
    lst_name_new.append(rev_new_name)
print(lst_name_new)

# Given two strings "first" and "third", return a new list of the letters
# that are present in both strings: ["i", "r", "t"].
str1 = "first"
str2 = "third"
lst3 = []
for j in str1:
    if j in str2:
        lst3.append(j)
print(lst3)

# For all numbers between 1 and 100, return a list of the numbers that are
# divisible by 12: [12, 24, 36, 48, 60, 72, 84, 96].
lst_div12 = []
for num in range(1, 100):
    if num % 12 == 0:
        lst_div12.append(num)
print(lst_div12)

# Given the string "amazing", return a list with all the vowels removed: [
# "m", "z", "n", "g"].
txt = "amazing"
vowel = "aeiouyAEIOUY"
no_vowel_lst = []
for letter in txt:
    if letter not in vowel:
        no_vowel_lst.append(letter)
print(no_vowel_lst)

# Generate a list with the following value: [[0, 1, 2], [0, 1, 2], [0, 1, 2]].
lst_5 = [0, 1, 2]
lst_6 = []
for k in range(3):
    lst_6.append(lst_5)
print(lst_6)

#   Generate a list with the following structure:
lst_10 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
matrix = []
for matrix_row in range(10):
    row = []
    for number in range(10):
        row.append(number)
    matrix.append(row)
print(matrix)
