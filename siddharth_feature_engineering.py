import pandas as pd

print("Loading parsed data...")
df = pd.read_excel("parsed_step2_output.xlsx")

print("Adding Grand Total column...")
df["Grand_Total_INR"] = df["TOTAL VALUE_INR"] + df["DUTY PAID_INR"]

# ---------- CATEGORY LOGIC ----------
def categorize(hsn, desc):
    desc = str(desc).lower()

    if str(hsn).startswith("70"):
        return "Glass"
    if str(hsn).startswith("85"):
        return "Electronics"
    if str(hsn).startswith("39"):
        return "Plastic"
    if str(hsn).startswith("73"):
        return "Steel"
    if "wood" in desc:
        return "Wooden"
    if "machine" in desc:
        return "Machinery"
    
    return "Others"

# ---------- SUB-CATEGORY LOGIC ----------
def sub_category(category, desc):
    desc = str(desc).lower()

    if category == "Glass":
        if "borosilicate" in desc:
            return "Borosilicate"
        if "opal" in desc:
            return "Opalware"
        return "General Glass"

    if category == "Electronics":
        if "charger" in desc:
            return "Charger"
        if "battery" in desc:
            return "Battery"
        return "General Electronics"

    if category == "Plastic":
        if "bottle" in desc:
            return "Bottle"
        if "container" in desc:
            return "Container"
        return "General Plastic"

    if category == "Wooden":
        if "spoon" in desc:
            return "Spoon"
        return "Wooden Item"

    return "Others"

print("Applying category rules...")
df["Category"] = df.apply(lambda x: categorize(x["HS CODE"], x["GOODS DESCRIPTION"]), axis=1)

print("Applying sub-category rules...")
df["Sub_Category"] = df.apply(lambda x: sub_category(x["Category"], x["GOODS DESCRIPTION"]), axis=1)

print("Saving final processed file...")
df.to_excel("final_processed_data.xlsx", index=False)

print("\n✅ Feature Engineering Completed!")
print("File saved as 'final_processed_data.xlsx'")
