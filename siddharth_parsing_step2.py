import pandas as pd
import re

df = pd.read_excel("cleaned_data.xlsx")

print("Parsing started...")

# ---------- REGEX FUNCTIONS ----------
def extract_model(text):
    match = re.search(r"(Model[: ]?)([A-Za-z0-9\-]+)", str(text), re.IGNORECASE)
    return match.group(2) if match else "Unknown"

def extract_model_number(text):
    match = re.search(r"(No[: ]?)([A-Za-z0-9\-]+)", str(text), re.IGNORECASE)
    return match.group(2) if match else "Unknown"

def extract_capacity(text):
    match = re.search(r"(\d+\s?(ml|litre|ltr|kg|mm|cm))", str(text), re.IGNORECASE)
    return match.group(1) if match else "Unknown"

def extract_usd_price(text):
    match = re.search(r"(\d+(\.\d+)?)(\s?USD)", str(text), re.IGNORECASE)
    return match.group(1) if match else "Unknown"

def extract_embedded_qty(text):
    match = re.search(r"(\d+)\s?(pcs|pieces|nos)", str(text), re.IGNORECASE)
    return match.group(1) if match else "Unknown"

# ---------- APPLY EXTRACTIONS ----------
df["Extracted_Model"] = df["GOODS DESCRIPTION"].apply(extract_model)
df["Extracted_Model_Number"] = df["GOODS DESCRIPTION"].apply(extract_model_number)
df["Extracted_Capacity"] = df["GOODS DESCRIPTION"].apply(extract_capacity)
df["Extracted_USD_Price"] = df["GOODS DESCRIPTION"].apply(extract_usd_price)
df["Extracted_Embedded_Qty"] = df["GOODS DESCRIPTION"].apply(extract_embedded_qty)

# ---------- STANDARDIZE UNIT COLUMN ----------
def normalize_unit(unit):
    unit = str(unit).lower()
    if unit in ["pcs", "nos", "pieces"]:
        return "pcs"
    if unit in ["kgs", "kg"]:
        return "kg"
    if unit in ["mt", "tons"]:
        return "ton"
    return unit

df["Standard_Unit"] = df["UNIT"].apply(normalize_unit)

# ---------- SAVE OUTPUT ----------
df.to_excel("parsed_step2_output.xlsx", index=False)

print("\n✅ Parsing completed!")
print("File saved as 'parsed_step2_output.xlsx'")
