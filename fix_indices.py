import pickle
import pandas as pd

# Load df from existing pickle
with open("df.pkl", "rb") as f:
    df = pickle.load(f)

print("DF Loaded. Columns are:", df.columns)

# Create indices mapping
indices = pd.Series(df.index, index=df['title']).drop_duplicates()

# Save new indices.pkl
with open("indices.pkl", "wb") as f:
    pickle.dump(indices, f)

print("✅ indices.pkl recreated successfully!")
