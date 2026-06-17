
import pandas as pd
import random
from datetime import datetime, timedelta

def simulate_conversation_data(num_samples=1000):
    topics = ["project_A", "meeting_B", "client_C", "personal_D", "idea_E"]
    entities = ["John", "Sarah", "Project X", "Marketing Campaign", "Budget Review", "New Feature"]
    conversation_starters = [
        "Discussed the progress of",
        "Had a chat about",
        "Brainstormed ideas for",
        "Reviewed the status of",
        "Planned the next steps for"
    ]
    conversation_enders = [
        "Agreed to follow up next week.",
        "Decided to implement the changes.",
        "Scheduled another discussion.",
        "Action items assigned.",
        "Further research is needed."
    ]

    data = []
    start_date = datetime(2023, 1, 1)

    for i in range(num_samples):
        topic = random.choice(topics)
        main_entity = random.choice(entities)
        
        # Simulate conversation text
        text = f"{random.choice(conversation_starters)} {main_entity} related to {topic}. " \
               f"Key points included {random.choice(entities)} and {random.choice(entities)}. " \
               f"{random.choice(conversation_enders)}"
        
        # Simulate timestamp
        timestamp = start_date + timedelta(minutes=random.randint(0, 525600)) # 1 year in minutes

        data.append({
            "conversation_id": i + 1,
            "timestamp": timestamp.isoformat(),
            "topic": topic,
            "main_entity": main_entity,
            "conversation_text": text
        })
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = simulate_conversation_data(num_samples=2000)
    df.to_csv("conversations.csv", index=False)
    print("Simulated conversations.csv created with 2000 samples.")
    print(df.head())
