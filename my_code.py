
import pandas as pd
import os

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Emma'],
    'Age': [25, 30, 35, 28, 24],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Pune', 'Mumbai']
}

df = pd.DataFrame(data)

# # Adding new row to df for V2
# # new_row_loc = {'Name': 'V2', 'Age': 20, 'City': 'Nagpur'}
# # df.loc[len(df.index)] = new_row_loc

# # Adding new row to df for V3
# new_row_loc2 = {'Name': 'V3', 'Age': 30, 'City': 'Pune'}
# df.loc[len(df.index)] = new_row_loc2

# # Adding new row to df for V4
# new_row_loc3 = {'Name': 'V4', 'Age': 26, 'City': 'Delhi'}
# df.loc[len(df.index)] = new_row_loc3

# Create data directory
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

# Define file path
file_path = os.path.join(data_dir, 'sample_data.csv')

# Save DataFrame
df.to_csv(file_path, index=False)

print(f"CSV file saved to {file_path}")
print(df)
