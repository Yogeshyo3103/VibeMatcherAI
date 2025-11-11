
# VibeMatcher.py


import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import time
import os

# New OpenAI API
from openai import OpenAI


# Set OpenAI API Key

client = OpenAI(api_key="OPENAI_API_KEY")


# Sample Products

data = [
    {"name": "Boho Dress", "desc": "Flowy, earthy tones for festival vibes", "tags": ["boho","cozy"]},
    {"name": "Leather Jacket", "desc": "Sleek, black leather for street vibes", "tags": ["urban","chic"]},
    {"name": "Knit Sweater", "desc": "Soft, warm, perfect for winter", "tags": ["cozy","casual"]},
    {"name": "Summer Shorts", "desc": "Bright colors, lightweight fabric for summer fun", "tags": ["casual","energetic"]},
    {"name": "Sneakers", "desc": "Comfortable, sporty shoes for everyday wear", "tags": ["sporty","urban"]}
]

df = pd.DataFrame(data)
print("Sample Products:")
print(df)


# Function to Get Embeddings

def get_embedding(text):
    """
    Generates embeddings using new OpenAI API
    """
    response = client.embeddings.create(
        model="text-embedding-ada-002",
        input=text
    )
    return response.data[0].embedding


# Generate Embeddings for Products

print("\nGenerating embeddings for products...")
df['embedding'] = df['desc'].apply(get_embedding)
print("Embeddings generated!")


# Function to Find Top Matches

def get_top_matches(query, df, top_n=3, threshold=0.5):
    """
    Returns top N matching products for a given query based on cosine similarity
    """
    query_embedding = get_embedding(query)
    similarities = cosine_similarity([query_embedding], df['embedding'].tolist())
    top_indices = np.argsort(similarities[0])[::-1][:top_n]

    print(f"\nTop {top_n} matches for query: '{query}'")
    found = False
    results = []
    for i in top_indices:
        score = similarities[0][i]
        if score >= threshold:
            product_name = df.iloc[i]['name']
            print(product_name, "| similarity:", round(score, 2))
            results.append({"query": query, "product": product_name, "score": round(score, 2)})
            found = True
    if not found:
        print("No good match found.")
    return results


# Test Queries

queries = ["energetic urban chic", "cozy winter vibe", "boho festival look"]

all_results = []
for q in queries:
    start_time = time.time()
    results = get_top_matches(q, df)
    all_results.extend(results)
    end_time = time.time()
    print("Query time:", round(end_time - start_time, 2), "seconds")


# Save Results to CSV

if all_results:
    os.makedirs("outputs", exist_ok=True)
    output_file = "outputs/results.csv"
    pd.DataFrame(all_results).to_csv(output_file, index=False)
    print(f"\nTop matches saved to {output_file}")
