import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Sample movie data (replace with a larger dataset for real-world application)
data = {
    'title': ['The Shawshank Redemption', 'The Dark Knight', 'Pulp Fiction', 'Forrest Gump', 'Inception'],
    'genre': ['Drama', 'Action', 'Crime', 'Drama', 'Sci-Fi'],
    'emotion': ['Hopeful', 'Intense', 'Dark', 'Nostalgic', 'Mind-bending'],
    'rating': [9.3, 9.0, 8.9, 8.8, 8.8]
}
df = pd.DataFrame(data)

# Function to recommend movies based on desired emotion
def recommend_movies(emotion):
    # Simple approach: find movies with matching emotion
    recommendations = df[df['emotion'] == emotion]
    if recommendations.empty:
        return "No movies found matching that emotion. Please try again."
    return recommendations[['title', 'rating']]

# Example usage:
desired_emotion = "Hopeful"
recommendations = recommend_movies(desired_emotion)
print(f"Movie recommendations for '{desired_emotion}' mood:")
print(recommendations)


#More advanced approach (using cosine similarity - requires feature engineering)
#This section is commented out as it requires more extensive data preparation and is beyond the scope of a simple example.

# def recommend_movies_advanced(emotion):
#     # Feature engineering (example: one-hot encoding for genre and emotion)
#     df_encoded = pd.get_dummies(df, columns=['genre', 'emotion'])
#     
#     # Select features for similarity calculation
#     features = ['rating'] + list(df_encoded.columns[df_encoded.columns.str.startswith(('genre_', 'emotion_'))])
#     
#     # Calculate cosine similarity
#     similarity_matrix = cosine_similarity(df_encoded[features])
#     
#     # Find index of movie with matching emotion (or closest match)
#     emotion_index = df_encoded[df_encoded['emotion_' + emotion] == 1].index
#     if emotion_index.empty:
#         return "No movies found matching that emotion. Please try again."
#     
#     # Get similarity scores for the selected movie
#     similarities = similarity_matrix[emotion_index[0]]
#     
#     # Sort movies by similarity and return top recommendations
#     top_indices = np.argsort(similarities)[-5:][::-1] #Get top 5
#     recommendations = df.iloc[top_indices][['title', 'rating']]
#     return recommendations

# desired_emotion = "Hopeful"
# recommendations = recommend_movies_advanced(desired_emotion)
# print(f"\nAdvanced movie recommendations for '{desired_emotion}' mood:")
# print(recommendations)