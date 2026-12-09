
import re

# 1. All alphabetic strings
pattern1 = r'^[A-Za-z]*$'

# 2. All lowercase alphabetic strings ending in b
pattern2 = r'^[a-z]*b$'

# 3. Strings over {a, b} where every 'a'
#    is immediately preceded and followed by 'b'
pattern3 = r'^(?:b|bab)*b?$'

# Test strings
test_strings = [
    "Hello",
    "Python",
    "abc",
    "helloob",
    "bab",
    "bbab",
    "babb",
    "aba",
    "ab",
    "ba",
    "aab",
    "bbb"
]

print("1. All Alphabetic Strings")
for s in test_strings:
    if re.fullmatch(pattern1, s):
        print(s, "-> Accepted")

print("\n2. Lowercase Strings Ending in b")
for s in test_strings:
    if re.fullmatch(pattern2, s):
        print(s, "-> Accepted")

print("\n3. Strings where every 'a' is surrounded by 'b'")
for s in test_strings:
    if re.fullmatch(pattern3, s):
        print(s, "-> Accepted")
