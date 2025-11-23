import pandas as pd
import os

FILE_NAME = "Siddharth_Associates_sample data 2.xlsx"

print("Reading Excel file...")

# Check if file exists in current folder
files = os.listdir()
print("\nFiles in current folder:", files)

if not os.path.exists(FILE_NAME):
    print(f"\n❌ Error: File '{FILE_NAME}' not found in this folder!")
    print("👉 Place the file inside siddharth_project folder.")
    exit()

# Read the Excel file
try:
    df = pd.read_excel(FILE_NAME)
    print("\n✅ File loaded successfully!\n")
except Exception as e:
    print("\n❌ Failed to read the Excel file!")
    print("Error:", e)
    exit()

# Print the first 5 rows
print("Here are the first 5 rows:\n")
print(df.head())
