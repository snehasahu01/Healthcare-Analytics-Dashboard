
import pandas as pd

# Load dataset
df = pd.read_csv("healthcare_dataset.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Standardize text columns
text_columns = [
    "Gender",
    "Blood Type",
    "Medical Condition",
    "Doctor",
    "Hospital",
    "Insurance Provider",
    "Admission Type",
    "Medication",
    "Test Results",
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# Convert dates
df["Date of Admission"] = pd.to_datetime(
    df["Date of Admission"], errors="coerce"
)
df["Discharge Date"] = pd.to_datetime(
    df["Discharge Date"], errors="coerce"
)

# Calculate hospital stay in days
df["Length of Stay"] = (
    df["Discharge Date"] - df["Date of Admission"]
).dt.days

# Validate data
print("Dataset shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nNegative ages:", (df["Age"] < 0).sum())
print("Invalid stays:", (df["Length of Stay"] < 0).sum())

# Save cleaned dataset
df.to_csv("healthcare_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Output file: healthcare_cleaned.csv")
