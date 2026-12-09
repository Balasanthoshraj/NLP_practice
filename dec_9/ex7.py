
import nltk

word1 = "leda"
word2 = "deal"

# Using NLTK built-in function
distance = nltk.edit_distance(word1, word2)

print("Edit Distance:", distance)

# Creating edit distance grid
m = len(word1)
n = len(word2)

dp = [[0 for j in range(n+1)] for i in range(m+1)]

# Initialize first row and column
for i in range(m+1):
    dp[i][0] = i

for j in range(n+1):
    dp[0][j] = j

# Calculate edit distance
for i in range(1, m+1):
    for j in range(1, n+1):

        cost = 0 if word1[i-1] == word2[j-1] else 1

        dp[i][j] = min(
            dp[i-1][j] + 1,       # Deletion
            dp[i][j-1] + 1,       # Insertion
            dp[i-1][j-1] + cost   # Substitution
        )

# Display grid
print("\nEdit Distance Grid:")

print("    ", *["-"] + list(word2))

for i in range(m+1):
    label = "-" if i == 0 else word1[i-1]
    print(label, dp[i])

print("\nFinal Edit Distance:", dp[m][n])
