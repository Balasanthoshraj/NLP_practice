
import tiktoken

# Original sentence in English
sentence1 = "Artificial Intelligence is transforming the world."

# Translated sentence in French
sentence2 = "L'intelligence artificielle transforme le monde."

# Load GPT-4 tokenizer
encoding = tiktoken.encoding_for_model("gpt-4")

# Tokenize both sentences
tokens1 = encoding.encode(sentence1)
tokens2 = encoding.encode(sentence2)

# Display original sentence
print("Original Sentence (English):")
print(sentence1)

# Display translated sentence
print("\nTranslated Sentence (French):")
print(sentence2)

# Display tokens and counts
print("\nEnglish Tokens:")
print(tokens1)
print("English Token Count:", len(tokens1))

print("\nFrench Tokens:")
print(tokens2)
print("French Token Count:", len(tokens2))

# Compare token counts
print("\nComparison:")
if len(tokens1) > len(tokens2):
    print("English sentence has more tokens.")
elif len(tokens1) < len(tokens2):
    print("French sentence has more tokens.")
else:
    print("Both sentences have equal token counts.")
