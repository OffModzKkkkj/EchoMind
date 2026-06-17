
import pandas as pd
import numpy as np
import spacy
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load spaCy model for entity recognition
# You might need to download it first: python -m spacy download en_core_web_sm
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading spaCy model (en_core_web_sm)... This may take a moment.")
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# Load SentenceTransformer model for semantic embeddings
model_sbert = SentenceTransformer("all-MiniLM-L6-v2")

def extract_entities(text):
    doc = nlp(text)
    entities = [ent.text for ent in doc.ents]
    return ", ".join(list(set(entities))) # Return unique entities

def generate_embedding(text):
    return model_sbert.encode(text)

def load_and_process_data(filepath="conversations.csv"):
    df = pd.read_csv(filepath)
    
    # Extract entities
    df["extracted_entities"] = df["conversation_text"].apply(extract_entities)
    
    # Generate semantic embeddings for conversation text
    df["embedding"] = df["conversation_text"].apply(generate_embedding)
    
    return df

def search_memory(query, dataframe, top_n=3):
    query_embedding = generate_embedding(query)
    
    # Calculate cosine similarity between query and all conversation embeddings
    similarities = cosine_similarity([query_embedding], list(dataframe["embedding"]))
    
    # Get top_n most similar conversations
    top_indices = similarities[0].argsort()[-top_n:][::-1]
    
    results = []
    for i in top_indices:
        results.append({
            "conversation_id": dataframe.loc[i, "conversation_id"],
            "timestamp": dataframe.loc[i, "timestamp"],
            "topic": dataframe.loc[i, "topic"],
            "main_entity": dataframe.loc[i, "main_entity"],
            "extracted_entities": dataframe.loc[i, "extracted_entities"],
            "conversation_text": dataframe.loc[i, "conversation_text"],
            "similarity_score": similarities[0][i]
        })
    return results

if __name__ == "__main__":
    print("EchoMind: Personal Memory Engine with AI")
    print("----------------------------------------")
    print("1. Simulating data...")
    try:
        from data_simulator import simulate_conversation_data
        simulate_conversation_data(num_samples=100).to_csv("conversations.csv", index=False)
        print("Simulated data generated: conversations.csv")
    except Exception as e:
        print(f"Could not simulate data: {e}. Attempting to load existing data.")

    print("2. Loading and processing data (extracting entities and generating embeddings)...")
    conversations_df = load_and_process_data()
    print(f"Processed {len(conversations_df)} conversations.")
    print(conversations_df.head())

    print("3. Testing memory search...")
    sample_query = "What did we discuss about Project X and John?"
    print(f"Searching for: \"{sample_query}\"")
    search_results = search_memory(sample_query, conversations_df, top_n=2)
    
    if search_results:
        for i, result in enumerate(search_results):
            print(f"\n--- Result {i+1} (Similarity: {result["similarity_score"]:.4f}) ---")
            print(f"Timestamp: {result["timestamp"]}")
            print(f"Topic: {result["topic"]}")
            print(f"Main Entity: {result["main_entity"]}")
            print(f"Extracted Entities: {result["extracted_entities"]}")
            print(f"Conversation: {result["conversation_text"]}")
    else:
        print("No relevant conversations found.")

    print("EchoMind project setup complete. Further development is required for real-time integration and advanced NLP features.")
