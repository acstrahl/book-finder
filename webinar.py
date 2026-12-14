import numpy as np
import pandas as pd

embeddings = np.load("chunk_embeddings.npy")
metadata = pd.read_csv("chunk_metadata.csv")

print(embeddings.shape)
print(embeddings[0, :10])

print(metadata.iloc[0])