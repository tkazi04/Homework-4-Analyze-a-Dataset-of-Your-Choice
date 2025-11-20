import pandas as pd

def main():
    # 1. Read CSV
    print("STEP 1: Loading dataset from students.csv")
    df = pd.read_csv("students.csv")

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nData Frame info:")
    df.info()

    print("\nSummary statistics:")
    df.describe()

    # 2. Indexing examples
    print("\nSTEP 2: Indexing Examples")

    first_label = df.index[0]

    print("\nSingle row by label (loc):")
    print(df.loc[first_label])

    print("\nSingle row by position (iloc):")
    print(df.iloc[0])

    print("\nSlice of rows by label (loc):")
    print(df.loc[df.index[1]:df.index[3]])

    print("\nSlice of rows by position (iloc):")
    print(df.iloc[1:4])

    print("\nSingle column (Age):")
    print(df["Age"])

    print("\nSingle cell (Age of first row):")
    print(df.loc[first_label, "Age"])

    # 3. Boolean filtering
    print("\nSTEP 3: Boolean Filtering")

    print("\nFilter: Age > 20")
    print(df[df["Age"] > 20].head())

    print("\nFilter: Age > 20 AND Grade == 'Senior'")
    print(df[(df["Age"] > 20) & (df["Grade"] == "Senior")].head())

    # 4. Add & drop columns
    print("\nSTEP 4: Adding and Dropping Columns")

    print("\nAdding new column Age_Plus_One = Age + 1")
    df["Age_Plus_One"] = df["Age"] + 1
    print(df[["Name", "Age", "Age_Plus_One"]].head())

    print("\nDropping Age_Plus_One")
    df = df.drop("Age_Plus_One", axis=1)
    print("Columns now:")
    print(df.columns)

    # 5. Groupby
    print("\nSTEP 5: Groupby - Average age by grade")
    print(df.groupby("Grade")["Age"].mean())

    print("\nAnalysis complete.")

if __name__ == "__main__":
    main()
