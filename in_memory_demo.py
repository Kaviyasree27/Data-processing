import pandas as pd
import numpy as np
import time

# Generate a large sample dataset with 1 million rows
data = {
    'id': np.arange(1_000_000),
    'value1': np.random.rand(1_000_000) * 100,
    'value2': np.random.rand(1_000_000) * 50,
    'category': np.random.choice(['A', 'B', 'C', 'D'], 1_000_000)
}

# Load data into a Pandas DataFrame (in-memory)
df = pd.DataFrame(data)

# Define a function to perform a heavy operation (filter + aggregation)
def heavy_operation(dataframe):
    filtered = dataframe[(dataframe['value1'] > 50) & (dataframe['category'] == 'A')]
    result = filtered.groupby('category').agg({'value2': 'mean'})
    return result

# Run operation first time (cold)
start_time = time.time()
result1 = heavy_operation(df)
cold_time = time.time() - start_time
print(f"First run (cold) time: {cold_time:.4f} seconds")
print(result1)

# Run operation second time (warm, data is cached in memory)
start_time = time.time()
result2 = heavy_operation(df)
warm_time = time.time() - start_time
print(f"Second run (warm) time: {warm_time:.4f} seconds")
print(result2)

print(f"Performance improvement: {cold_time / warm_time:.2f}x faster")
