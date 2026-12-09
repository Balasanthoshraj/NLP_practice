
import tiktoken

# Load GPT-4 tokenizer
encoding = tiktoken.encoding_for_model("gpt-4")

# Input data
long_number = "123456789012345678901234567890"
url = "https://www.example.com/artificial-intelligence/nlp"
chemical_formula = "H2SO4"

# Function to tokenize and display results
def tokenize_text(text, label):
    tokens = encoding.encode(text)

    print("\n", label)
    print("Original Text:", text)
    print("Token IDs:", tokens)
    print("Tokens:", [encoding.decode([token]) for token in tokens])
    print("Total Token Count:", len(tokens))


# Tokenize all three inputs
tokenize_text(long_number, "LONG NUMBER")
tokenize_text(url, "URL")
tokenize_text(chemical_formula, "CHEMICAL FORMULA")

# Explanation
print("\nWhy are LLMs bad at arithmetic?")
print("LLMs process numbers as tokens rather than mathematical values.")
print("A number may be divided into multiple tokens.")
print("Therefore, understanding digit positions and performing")
print("accurate arithmetic can be difficult for LLMs.")
