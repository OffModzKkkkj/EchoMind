# EchoMind: Personal AI Memory Engine for Contextual Conversations

## Overview

EchoMind is an Artificial Intelligence project designed to act as a personal memory engine, helping users recall details and context from past conversations. In an age of information overload and constant communication, it's easy to lose track of important points, decisions, or nuances from discussions. EchoMind leverages Natural Language Processing (NLP) and semantic search to provide a powerful tool for contextual retrieval, ensuring that no valuable information is ever truly forgotten.

## Problem Statement

Individuals, especially in professional and complex social environments, frequently struggle to remember specific details, commitments, or the broader context of past conversations. This can lead to inefficiencies, misunderstandings, and the need to repeatedly ask for information that has already been discussed. Existing note-taking methods are often manual and lack the ability to intelligently link and retrieve information based on semantic meaning. EchoMind aims to solve this by creating an intelligent, searchable memory of interactions.

## Solution

EchoMind employs advanced NLP techniques to process and contextualize conversational data (which could be from text logs or transcribed audio). The system is designed to:

1.  **Capture and Process Conversations**: Ingest conversational data, extracting key entities and themes.
2.  **Contextualize Information**: Build a rich, semantic understanding of each conversation.
3.  **Enable Intelligent Retrieval**: Allow users to query their personal memory using natural language, retrieving relevant conversations and contexts.
4.  **Prevent Information Loss**: Act as a reliable external memory, augmenting human recall.

## Technical Approach & AI Model

### Data Collection (Simulated)

For this proof-of-concept, conversational data is simulated using `data_simulator.py`. This script generates synthetic conversation logs, including topics, main entities, and free-form text. Key simulated attributes include:

*   **Conversation ID**: Unique identifier for each conversation.
*   **Timestamp**: When the conversation occurred.
*   **Topic**: The primary subject of the conversation.
*   **Main Entity**: A key person or project discussed.
*   **Conversation Text**: A simulated transcript or summary of the discussion.

### Feature Engineering & NLP

EchoMind utilizes a multi-stage NLP pipeline:

1.  **Entity Extraction**: The `spaCy` library is used to identify and extract named entities (e.g., persons, organizations, products) from the conversation text. This helps in indexing and contextualizing the content.
2.  **Semantic Embeddings**: The `sentence-transformers` library, specifically a pre-trained model like `all-MiniLM-L6-v2`, is used to convert conversation texts into high-dimensional numerical vectors (embeddings). These embeddings capture the semantic meaning of the text, allowing for similarity comparisons.

### Machine Learning Model (Semantic Search)

The core of EchoMind's retrieval mechanism is based on **semantic similarity search** using cosine similarity. While not a traditional 
machine learning model in the sense of training on labeled data for classification or regression, it leverages pre-trained language models to perform intelligent information retrieval.

*   **Input**: A natural language query from the user.
*   **Process**: The query is converted into a semantic embedding. This embedding is then compared against the embeddings of all stored conversations using cosine similarity.
*   **Output**: A ranked list of conversations most semantically similar to the query, along with their extracted entities and full text.

## Installation and Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/OffModzKkkkj/EchoMind.git
    cd EchoMind
    ```
2.  **Create a virtual environment** (recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Download spaCy model**:
    ```bash
    python -m spacy download en_core_web_sm
    ```

## Usage

### 1. Generate Simulated Data

Run the `data_simulator.py` script to create a synthetic dataset of conversations:

```bash
python data_simulator.py
```

This will generate a `conversations.csv` file in the project directory.

### 2. Process Data and Test Memory Search

Run the `main.py` script to load the simulated data, extract entities, generate embeddings, and perform a sample memory search:

```bash
python main.py
```

The script will output the results of a sample query, demonstrating how EchoMind retrieves relevant conversations.

## Future Enhancements

*   **Real-time Integration**: Develop integrations with communication platforms (e.g., Slack, Zoom, email) to automatically ingest conversation data.
*   **Audio Transcription**: Incorporate Speech-to-Text (STT) capabilities to process spoken conversations.
*   **Summarization**: Implement advanced summarization techniques to provide concise overviews of retrieved conversations.
*   **Question Answering**: Enhance the system to directly answer questions based on the stored memory.
*   **User Interface**: Create a web or desktop application for intuitive interaction, search, and visualization of memory graphs.
*   **Personalization**: Allow users to fine-tune the entity extraction and semantic models for their specific needs and vocabulary.

## Contributing

Contributions are welcome! Please feel free to open issues or submit pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## References

[1] Simulated Conversation Data: Generated via `data_simulator.py`
[2] spaCy: Industrial-strength Natural Language Processing (https://spacy.io/)
[3] Sentence-Transformers: Embeddings for Sentence, Text and Image Similarity (https://www.sbert.net/)
[4] Cosine Similarity: Measures the cosine of the angle between two non-zero vectors (https://en.wikipedia.org/wiki/Cosine_similarity)
