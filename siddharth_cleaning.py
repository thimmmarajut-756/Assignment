import pandas as pd

df = pd.read_excel("Siddharth_Associates_sample data 2.xlsx")

print("Columns in the file:")
print(df.columns)

print("\nChecking for null values...")
print(df.isnull().sum())

# Drop completely empty rows
df_clean = df.dropna(how='all')

# Fill missing values in numeric columns with 0
numeric_cols = df_clean.select_dtypes(include=['int64', 'float64']).columns
df_clean[numeric_cols] = df_clean[numeric_cols].fillna(0)

# Fill missing values in text columns with "Unknown"
text_cols = df_clean.select_dtypes(include=['object']).columns
df_clean[text_cols] = df_clean[text_cols].fillna("Unknown")

# Save cleaned file
df_clean.to_excel("cleaned_data.xlsx", index=False)

print("\n✅ Data cleaned and saved as 'cleaned_data.xlsx'")
