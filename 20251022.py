str1 = "Python"
print(str1[::-1])
#  Without using slicing or inbuilt functions:
# python
# Copy code
str1 = "Python"
rev = ""
for ch in str1:
    rev = ch + rev
print(rev)
# 3 Count number of consonants
# python
# Copy code
text = "Hello World"
count = 0
vowels = "aeiouAEIOU"

for ch in text:
    if ch.isalpha() and ch not in vowels:
        count += 1

print("Number of consonants:", count)
# 4️ Remove all spaces from a string
#  Using replace():
# python
# Copy code
text = "Python is awesome"
no_space = text.replace(" ", "")
print(no_space)
# Without using replace():
# python
# Copy code
text = "Python is awesome"
result = ""
for ch in text:
    if ch != " ":
        result += ch
print(result)
# 5️ Check if a password is strong
# python
# Copy code
password = input("Enter password: ")

special_chars = "!@#$%^&*"

if len(password) >= 8 and any(ch in special_chars for ch in password):
    print("Password is strong")
else:
    print("Password is not strong")