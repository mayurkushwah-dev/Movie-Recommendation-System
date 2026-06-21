import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
data = pd.read_csv("movies.csv")

print("Movie Dataset:")
print(data)

# Convert genres into numerical vectors
cv = CountVectorizer()
genre_matrix = cv.fit_transform(data["Genre"])

# Calculate similarity
similarity = cosine_similarity(genre_matrix)

print("\nMovie Recommendation System")

movie_name = input("Enter Movie Name: ")

if movie_name in data["Movie"].values:

    movie_index = data[data["Movie"] == movie_name].index[0]

    similarity_scores = list(enumerate(similarity[movie_index]))

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    print("\nRecommended Movies:")

    count = 0

    for i in similarity_scores[1:]:
        if data.iloc[i[0]]["Genre"] == data.iloc[movie_index]["Genre"]:

            print(data.iloc[i[0]]["Movie"])

            count += 1

        if count == 4:
            break

else:
    print("Movie not found in dataset.")

# Genre Distribution Graph
genre_counts = data["Genre"].value_counts()

plt.figure(figsize=(6,4))
plt.bar(genre_counts.index, genre_counts.values)

plt.title("Movie Genre Distribution")
plt.xlabel("Genre")
plt.ylabel("Number of Movies")

plt.savefig("graphs/genre_distribution.png")

plt.show()