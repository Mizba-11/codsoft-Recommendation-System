import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
data = pd.read_csv("dataset.csv")

# Fill missing values
data["description"] = data["description"].fillna("")

# Convert descriptions into TF-IDF vectors
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(data["description"])

# Calculate similarity
similarity = cosine_similarity(tfidf_matrix, tfidf_matrix)


def recommend(item_name):
    """
    Returns top 5 recommended items based on description similarity.
    """

    # Check if item exists
    if item_name not in data["title"].values:
        return []

    # Get index of selected item
    index = data[data["title"] == item_name].index[0]

    # Similarity scores
    scores = list(enumerate(similarity[index]))

    # Sort by similarity
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    # Ignore the first result (itself)
    scores = scores[1:6]

    recommendations = []

    for i, score in scores:
        recommendations.append({
            "title": data.iloc[i]["title"],
            "description": data.iloc[i]["description"]
        })

    return recommendations


# Test
if __name__ == "__main__":
    item = "Machine Learning"
    results = recommend(item)

    print(f"\nRecommendations for '{item}':\n")

    if results:
        for r in results:
            print(f"- {r['title']} : {r['description']}")
    else:
        print("Item not found.")