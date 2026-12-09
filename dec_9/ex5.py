
import re

# 1. Find two consecutive repeated words
pattern1 = r'\b([a-zA-Z]+)\b[\s.,!?;:]+\b\1\b'

text1 = """
This is is a repeated word.
The bug bug is repeated.
This is not not correct.
Hello world.
"""

print("1. Consecutive Repeated Words:")
matches1 = re.findall(pattern1, text1, re.IGNORECASE)
for word in matches1:
    print(word, word)


# 2. Lines starting with an integer and ending with a word
pattern2 = r'^\s*\d+\b.*\b([a-zA-Z]+)[.!?]?\s*$'

text2 = """
123 This is a sample line
Hello this is line 45
456 Python programming language
789 Regular expressions are useful.
"""

print("\n2. Lines Starting with Integer and Ending with Word:")
matches2 = re.findall(pattern2, text2, re.MULTILINE)
for word in matches2:
    print(word)


# 3. Find strings containing both grotto and raven
pattern3 = r'^(?=.*\bgrotto\b)(?=.*\braven\b).*$'

text3 = """
The raven lives near the grotto.
The grotto contains a hidden treasure.
A raven flies over the mountain.
The beautiful grotto has a raven inside.
"""

print("\n3. Strings Containing Both Grotto and Raven:")
matches3 = re.findall(pattern3, text3, re.MULTILINE | re.IGNORECASE)
for line in matches3:
    print(line)


# 4. Find the first word of every English sentence
pattern4 = r'(?:^|[.!?]\s+)[\s"\'(\[“‘]*([A-Za-z]+)\b'

text4 = """
Hello! How are you?
Python is interesting. Regular expressions are useful.
"Welcome to NLP." This is a sample sentence.
"""

print("\n4. First Word of Every Sentence:")
matches4 = re.findall(pattern4, text4)
for word in matches4:
    print(word)
