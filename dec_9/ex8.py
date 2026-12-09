
import nltk

word1 = "drive"
word2 = "brief"
word3 = "divers"

# Calculate edit distances
distance1 = nltk.edit_distance(word1, word2)
distance2 = nltk.edit_distance(word1, word3)

print("Distance between drive and brief:", distance1)
print("Distance between drive and divers:", distance2)

# Compare distances
if distance1 < distance2:
    print("drive is closer to brief")
elif distance2 < distance1:
    print("drive is closer to divers")
else:
    print("drive is equally close to both words")
