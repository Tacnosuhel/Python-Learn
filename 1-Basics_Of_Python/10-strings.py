"""
string_comparison: 
Python strings ko left to right, character by character compare karta hai.

Example - print("A" < "a")  # True

Example - 
print("Zol" < "Kol")   # False
print("Zol" > "Kol")   # True
Rule: Python first character se comparison start karta hai. Yahan first character hi different hai, toh baaki characters compare nahi honge.
"""

# common function 
text = "hello python programming"

# 1. title() - First letter of each word capital
print(text.title())
# Hello Python Programming


# 2. count() - Count occurrences
print(text.count("o"))
# 2


# 3. find() - Returns index of substring (-1 if not found)
print(text.find("python"))
# 6


# 4. endswith() - Checks ending
print(text.endswith("programming"))
# True


# 5. format() - Insert values into string
name = "Suhel"
age = 21
print("My name is {} and age is {}".format(name, age))


# 6. isdigit() - Checks if all characters are digits
print("12345".isdigit())
# True


# 7. split() - String into list
words = "Python Java C++"
print(words.split())


# 8. join() - Join list into string
languages = ["Python", "Java", "C++"]
print(", ".join(languages))


# 9. replace() - Replace substring
print(text.replace("python", "Java"))


# 10. strip() - Remove leading and trailing whitespace
msg = "  Hello Python  "
print(msg.strip())