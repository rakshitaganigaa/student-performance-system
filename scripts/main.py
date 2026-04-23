import pandas as pd

# STEP 1: Load dataset
df = pd.read_csv("../data/student_data.csv")

print("✅ Data Loaded Successfully\n")

# STEP 2: View first few rows
print("🔹 First 5 Rows:")
print(df.head())

# STEP 3: Understand structure
print("\n🔹 Shape of Data (rows, columns):")
print(df.shape)

print("\n🔹 Column Names:")
print(df.columns)

print("\n🔹 Data Info:")
print(df.info())

# STEP 4: Clean column names (remove spaces)
df.columns = df.columns.str.replace(" ", "_")

print("\n🔹 Cleaned Column Names:")
print(df.columns)

# STEP 5: Check missing values
print("\n🔹 Missing Values:")
print(df.isnull().sum())

# STEP 6: Create new column (average score)
df["average_score"] = (
    df["math_score"] +
    df["reading_score"] +
    df["writing_score"]
) / 3

# STEP 7: Create result column (Pass/Fail)
df["result"] = df["average_score"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

print("\n🔹 Data After Adding New Columns:")
print(df.head())

# STEP 8: Save cleaned data
df.to_csv("../data/cleaned_student_data.csv", index=False)

print("\n✅ Cleaned data saved as 'cleaned_student_data.csv'")