# ============================================================
# PANDAS REVISION CHEAT SHEET
# Beginner to Intermediate
# ============================================================


# %%
# ============================================================
# 1. ENVIRONMENT SETUP & VERSION VERIFICATION
# ============================================================

# Installation via terminal:
# pip install pandas

# Alternative installation:
# python -m pip install pandas

import pandas as pd

# Verify the installed Pandas version
print(pd.__version__)


# %%
# ============================================================
# 2. PANDAS SERIES (1D LABELED ARRAYS)
# ============================================================

# A Series is a one-dimensional labeled array.
# It consists of values and their corresponding index labels.


# ------------------------------
# 2.1. Creating a basic Series
# ------------------------------

data_list = [100, 200, 300]

series_num = pd.Series(data_list)

print(series_num)

# Output:
# 0    100
# 1    200
# 2    300


# ------------------------------
# 2.2. Different data types
# ------------------------------

series_float = pd.Series([100.1, 102.3, 104.0])
series_str = pd.Series(["A", "B", "C"])
series_bool = pd.Series([True, False, True])

print(series_float)
print(series_str)
print(series_bool)

# Check data type
print(series_float.dtype)


# ------------------------------
# 2.3. Custom index labels
# ------------------------------

series_custom = pd.Series([100, 200, 300], index=["A", "B", "C"])

print(series_custom)

# Output:
# A    100
# B    200
# C    300

series_apt = pd.Series([1000, 1500, 2000], index=["Apt 1", "Apt 2", "Apt 3"])

print(series_apt)


# ------------------------------
# 2.4. Accessing Series values
# ------------------------------

series = pd.Series([100, 150, 250, 300, 350], index=["A", "B", "C", "D", "E"])

# .loc accesses values by index label
val_a = series.loc["A"]

print(val_a)  # 100

# .iloc accesses values by integer position
val_first = series.iloc[0]

print(val_first)  # 100

print(series.iloc[-1])  # 350

# Access multiple values
print(series.loc[["A", "C"]])


# ------------------------------
# 2.5. Updating Series values
# ------------------------------

series.loc["C"] = 200

print(series)

# Output:
# A    100
# B    150
# C    200
# D    300
# E    350


# ------------------------------
# 2.6. Filtering Series values
# ------------------------------

greater_than_200 = series[series >= 200]

print(greater_than_200)

# Output:
# C    200
# D    300
# E    350

less_than_200 = series[series < 200]

print(less_than_200)

# Output:
# A    100
# B    150

# Boolean mask
print(series >= 200)

# Output:
# A    False
# B    False
# C     True
# D     True
# E     True


# ------------------------------
# 2.7. Creating Series from dictionaries
# ------------------------------

# Dictionary keys become index labels.
# Dictionary values become Series values.

calories = {"day 1": 1750, "day 2": 2100, "day 3": 1700}

series_cal = pd.Series(calories)

print(series_cal)

# Access by label
print(series_cal.loc["day 1"])  # 1750

# Update a value
series_cal.loc["day 3"] += 500

print(series_cal)

# Output:
# day 1    1750
# day 2    2100
# day 3    2200


# ------------------------------
# 2.8. Filtering dictionary-based Series
# ------------------------------

over_budget = series_cal[series_cal >= 2000]
under_budget = series_cal[series_cal < 2000]

print(over_budget)
print(under_budget)


# %%
# ============================================================
# 3. PANDAS DATAFRAMES (2D LABELED TABLES)
# ============================================================

# A DataFrame is a two-dimensional data structure
# consisting of rows and columns.
#
# Similar to:
# - SQL tables
# - Excel spreadsheets
# - Arrays of JavaScript objects


# ------------------------------
# 3.1. Creating a DataFrame
# ------------------------------

data = {"name": ["Spongebob", "Patrick", "Squidward"], "age": [30, 35, 50]}

df = pd.DataFrame(data)

print(df)

# Output:
#         name  age
# 0  Spongebob   30
# 1    Patrick   35
# 2  Squidward   50


# ------------------------------
# 3.2. Custom row indices
# ------------------------------

df_custom = pd.DataFrame(data, index=["employee 1", "employee 2", "employee 3"])

print(df_custom)


# ------------------------------
# 3.3. Selecting rows
# ------------------------------

# Select row by index label
row_emp1 = df_custom.loc["employee 1"]

print(row_emp1)

# Select row by integer position
row_pos0 = df_custom.iloc[0]

print(row_pos0)

# Both return:
# name    Spongebob
# age            30


# ------------------------------
# 3.4. Adding a new column
# ------------------------------

df = df_custom.copy()

df["job"] = ["cook", "NA", "cashier"]

print(df)

# Output:
#                  name  age      job
# employee 1  Spongebob   30     cook
# employee 2    Patrick   35       NA
# employee 3  Squidward   50  cashier


# ------------------------------
# 3.5. Adding a single row
# ------------------------------

# Modern Pandas uses pd.concat().
# The old DataFrame.append() method has been removed.

new_row = pd.DataFrame(
    [{"name": "Sandy", "age": 28, "job": "engineer"}], index=["employee 4"]
)

df_single = pd.concat([df, new_row])

print(df_single)


# ------------------------------
# 3.6. Adding multiple rows
# ------------------------------

new_rows = pd.DataFrame(
    [
        {"name": "Sandy", "age": 28, "job": "engineer"},
        {"name": "Eugene", "age": 60, "job": "manager"},
    ],
    index=["employee 4", "employee 5"],
)

# Use the original DataFrame to avoid adding Sandy twice
df = pd.concat([df, new_rows])

print(df)


# ------------------------------
# 3.7. Useful DataFrame attributes
# ------------------------------

print(df.shape)  # (5, 3)
print(df.ndim)  # 2
print(df.size)  # 15
print(df.columns)  # Column names
print(df.index)  # Row labels
print(df.dtypes)  # Data type of each column

# Number of rows
print(len(df))  # 5


# %%
# ============================================================
# 4. IMPORTING & EXPORTING EXTERNAL DATA
# ============================================================


# ------------------------------
# 4.1. Create a sample dataset
# ------------------------------

# This is an additional practice dataset.
# It is not the original dataset from the video.
#
# Height is measured in meters.
# Weight is measured in kilograms.
# Legendary: 1 = True, 0 = False

pokemon_data = {
    "NO": [1, 2, 3, 4, 5, 6, 7, 8, 9, 25, 150, 151],
    "name": [
        "Bulbasaur",
        "Ivysaur",
        "Venusaur",
        "Charmander",
        "Charmeleon",
        "Charizard",
        "Squirtle",
        "Wartortle",
        "Blastoise",
        "Pikachu",
        "Mewtwo",
        "Mew",
    ],
    "height": [0.7, 1.0, 2.0, 0.6, 1.1, 1.7, 0.5, 1.0, 1.6, 0.4, 2.0, 0.4],
    "weight": [6.9, 13.0, 100.0, 8.5, 19.0, 90.5, 9.0, 22.5, 85.5, 6.0, 122.0, 4.0],
    "type 1": [
        "grass",
        "grass",
        "grass",
        "fire",
        "fire",
        "fire",
        "water",
        "water",
        "water",
        "electric",
        "psychic",
        "psychic",
    ],
    "type 2": [
        "poison",
        "poison",
        "poison",
        None,
        None,
        "flying",
        None,
        None,
        None,
        None,
        None,
        None,
    ],
    "legendary": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
}

pokemon_df = pd.DataFrame(pokemon_data)

print(pokemon_df.to_string())


# ------------------------------
# 4.2. Exporting CSV and JSON
# ------------------------------

# Create local files for the following exercises.
# Warning: these commands overwrite existing files
# with the same names in the working directory.

pokemon_df.to_csv("pokemon_practice.csv", index=False)

pokemon_df.to_json("pokemon_practice.json", orient="records", indent=4)


# ------------------------------
# 4.3. Importing CSV data
# ------------------------------

df_csv = pd.read_csv("pokemon_practice.csv")

print(df_csv)

# Display the entire DataFrame without truncation
print(df_csv.to_string())


# ------------------------------
# 4.4. Importing JSON data
# ------------------------------

df_json = pd.read_json("pokemon_practice.json")

print(df_json)


# ------------------------------
# 4.5. Inspecting a DataFrame
# ------------------------------

df = pd.read_csv("pokemon_practice.csv")

# First 5 rows
print(df.head())

# First 3 rows
print(df.head(3))

# Last 5 rows
print(df.tail())

# Last 3 rows
print(df.tail(3))

# DataFrame dimensions
print(df.shape)

# Column names
print(df.columns)

# Data types and non-null counts
df.info()

# Statistical summary of numeric columns
print(df.describe())


# %%
# ============================================================
# 5. SELECTION TECHNIQUES (COLUMNS, ROWS & SUBSETS)
# ============================================================

df = pd.read_csv("pokemon_practice.csv")


# ------------------------------
# 5.1. Selecting a single column
# ------------------------------

# Returns a Series

names = df["name"]
heights = df["height"]

print(names.to_string())
print(heights)

print(type(names))
# <class 'pandas.core.series.Series'>


# ------------------------------
# 5.2. Selecting multiple columns
# ------------------------------

# Returns a DataFrame

subset = df[["name", "height", "weight"]]

print(subset.to_string())

print(type(subset))
# <class 'pandas.core.frame.DataFrame'>

# Important:
# df["name"]   -> Series
# df[["name"]] -> DataFrame


# ------------------------------
# 5.3. Setting a custom index
# ------------------------------

# Use the name column as the row index

df = pd.read_csv("pokemon_practice.csv", index_col="name")

print(df)


# ------------------------------
# 5.4. Selecting rows using .loc
# ------------------------------

# .loc uses labels.

pikachu = df.loc["Pikachu"]

print(pikachu)

# Select specific columns from a specific row

charizard_stats = df.loc["Charizard", ["height", "weight"]]

print(charizard_stats)

# Output:
# height     1.7
# weight    90.5


# ------------------------------
# 5.5. Row slicing using .loc
# ------------------------------

# Unlike regular Python slicing,
# .loc includes both start and end labels.

range_pokemon = df.loc["Charizard":"Blastoise"]

print(range_pokemon)

# Returns:
# Charizard
# Squirtle
# Wartortle
# Blastoise


# ------------------------------
# 5.6. Selecting rows using .iloc
# ------------------------------

# .iloc uses integer positions.
# The ending index is exclusive.

print(df.iloc[0])  # First row
print(df.iloc[-1])  # Last row

# First five rows
print(df.iloc[0:5])

# Every second row from index 0 through 10
first_ten_step2 = df.iloc[0:11:2]

print(first_ten_step2)

# First 10 rows and first 3 columns
sub_grid = df.iloc[0:10, 0:3]

print(sub_grid)

# All rows, first two columns
print(df.iloc[:, 0:2])

# First three rows, all columns
print(df.iloc[0:3, :])


# ------------------------------
# 5.7. Interactive search with error handling
# ------------------------------

# Uncomment this section to practice interactive input.
# It is commented out so the script does not pause.

# pokemon_input = input("Enter a Pokemon name: ")

# try:
#     print(df.loc[pokemon_input])
# except KeyError:
#     print(f"{pokemon_input} not found")


# %%
# ============================================================
# 6. DATA FILTERING (BOOLEAN INDEXING)
# ============================================================

df = pd.read_csv("pokemon_practice.csv")


# ------------------------------
# 6.1. Single-condition filtering
# ------------------------------

# Pokemon with height >= 2 meters

tall_pokemon = df[df["height"] >= 2]

print(tall_pokemon)


# Pokemon weighing more than 100 kilograms

heavy_pokemon = df[df["weight"] > 100]

print(heavy_pokemon)


# Legendary Pokemon

legendary_pokemon = df[df["legendary"] == 1]

print(legendary_pokemon)


# ------------------------------
# 6.2. Boolean masks
# ------------------------------

# A condition produces a Series of Boolean values.

mask = df["height"] >= 2

print(mask)

# Use the mask to filter the DataFrame
print(df[mask])


# ------------------------------
# 6.3. OR operator (|)
# ------------------------------

# Select Pokemon whose first OR second type is water.

water_pokemon = df[(df["type 1"] == "water") | (df["type 2"] == "water")]

print(water_pokemon)


# ------------------------------
# 6.4. AND operator (&)
# ------------------------------

# Select Pokemon whose first type is fire
# AND whose second type is flying.

fire_flying = df[(df["type 1"] == "fire") & (df["type 2"] == "flying")]

print(fire_flying)

# Returns Charizard


# ------------------------------
# 6.5. NOT operator (~)
# ------------------------------

# Select Pokemon whose first type is not water.

not_water = df[~(df["type 1"] == "water")]

print(not_water)


# ------------------------------
# 6.6. Filtering rows and selecting columns
# ------------------------------

result = df.loc[df["height"] >= 2, ["name", "height", "weight"]]

print(result)

# Important:
# Use & instead of and
# Use | instead of or
# Use ~ instead of not
#
# Wrap each individual comparison in parentheses.


# %%
# ============================================================
# 7. AGGREGATE FUNCTIONS & DATA GROUPING
# ============================================================

# Aggregate functions summarize multiple values
# into statistical results.

df = pd.read_csv("pokemon_practice.csv")


# ------------------------------
# 7.1. Whole DataFrame aggregations
# ------------------------------

# Average of each numeric column
print(df.mean(numeric_only=True))

# Sum of each numeric column
print(df.sum(numeric_only=True))

# Minimum of each numeric column
print(df.min(numeric_only=True))

# Maximum of each numeric column
print(df.max(numeric_only=True))

# Count non-null values in each column
print(df.count())

# Standard deviation
print(df.std(numeric_only=True))

# Variance
print(df.var(numeric_only=True))

# Median
print(df.median(numeric_only=True))


# ------------------------------
# 7.2. Single-column aggregations
# ------------------------------

avg_height = df["height"].mean()
total_height = df["height"].sum()
min_height = df["height"].min()
max_height = df["height"].max()
count_height = df["height"].count()

print("Average:", avg_height)
print("Total:", total_height)
print("Minimum:", min_height)
print("Maximum:", max_height)
print("Count:", count_height)

# Additional statistical functions

print(df["height"].median())
print(df["height"].std())
print(df["height"].var())

# Pandas uses sample standard deviation and variance
# by default (ddof=1).
#
# NumPy uses population standard deviation and variance
# by default (ddof=0).

print(df["height"].std(ddof=0))
print(df["height"].var(ddof=0))


# ------------------------------
# 7.3. Grouping data with groupby()
# ------------------------------

# groupby() groups rows based on shared column values.
# Similar to GROUP BY in SQL.

group_type = df.groupby("type 1")

# Average height per Pokemon type
mean_height_by_type = group_type["height"].mean()

print(mean_height_by_type)

# Total height per type
sum_height_by_type = group_type["height"].sum()

print(sum_height_by_type)

# Minimum height per type
min_height_by_type = group_type["height"].min()

print(min_height_by_type)

# Maximum height per type
max_height_by_type = group_type["height"].max()

print(max_height_by_type)

# Count non-null height values per type
count_by_type = group_type["height"].count()

print(count_by_type)


# ------------------------------
# 7.4. Multiple aggregations with .agg()
# ------------------------------

# Additional practice:
# Apply multiple aggregate functions at once.

summary = df.groupby("type 1")["height"].agg(["mean", "sum", "min", "max", "count"])

print(summary)


# ------------------------------
# 7.5. Grouping multiple columns
# ------------------------------

summary = df.groupby("type 1")[["height", "weight"]].mean()

print(summary)


# ------------------------------
# 7.6. Counting unique values
# ------------------------------

print(df["type 1"].unique())

# Number of unique Pokemon types
print(df["type 1"].nunique())

# Frequency of each Pokemon type
print(df["type 1"].value_counts())

# Number of rows in each group
print(df.groupby("type 1").size())


# %%
# ============================================================
# 8. DATA CLEANING & TRANSFORMATION
# ============================================================

# Data cleaning is especially important for AI and ML.
#
# Common operations:
# - Removing unnecessary columns
# - Handling missing values
# - Fixing inconsistent values
# - Converting data types
# - Removing duplicate records

df = pd.read_csv("pokemon_practice.csv")


# ------------------------------
# 8.1. Dropping irrelevant columns
# ------------------------------

# Create a separate DataFrame so we can still use
# the original columns in later examples.

df_dropped = df.drop(columns=["legendary", "NO"])

print(df_dropped)

# Drop a single column
print(df.drop(columns=["NO"]))

# By default, drop() returns a new DataFrame.
# It does not modify the original DataFrame.


# ------------------------------
# 8.2. Detecting missing values
# ------------------------------

# Returns Boolean values
print(df.isna())

# Count missing values per column
print(df.isna().sum())

# Count non-missing values per column
print(df.notna().sum())


# ------------------------------
# 8.3. Dropping rows with missing values
# ------------------------------

# Remove rows where "type 2" contains NaN.

df_clean_rows = df.dropna(subset=["type 2"])

print(df_clean_rows)

# Remove rows containing missing values
# in any column.

df_no_missing = df.dropna()

print(df_no_missing)


# ------------------------------
# 8.4. Filling missing values
# ------------------------------

# Replace missing secondary types with "none".

df = df.fillna({"type 2": "none"})

print(df)

# Verify missing values
print(df.isna().sum())


# ------------------------------
# 8.5. Replacing inconsistent values
# ------------------------------

df["type 1"] = df["type 1"].replace(
    {"grass": "GRASS", "fire": "FIRE", "water": "WATER"}
)

print(df["type 1"])


# ------------------------------
# 8.6. Standardizing string formatting
# ------------------------------

# Convert names to lowercase
df["name"] = df["name"].str.lower()

print(df["name"])

# Convert names to uppercase
print(df["name"].str.upper())

# Capitalize names
print(df["name"].str.capitalize())

# Remove whitespace from both ends
df["name"] = df["name"].str.strip()

# Standardize all Pokemon types
df["type 1"] = df["type 1"].str.lower()

print(df["type 1"])


# ------------------------------
# 8.7. Converting data types
# ------------------------------

# Convert numeric 0/1 values into Boolean values.

df["legendary"] = df["legendary"].astype(bool)

print(df["legendary"])

# 0 -> False
# 1 -> True

# Check data types
print(df.dtypes)

# Convert height to floating-point values
df["height"] = df["height"].astype(float)

# Convert Pokemon number to integers
df["NO"] = df["NO"].astype(int)


# ------------------------------
# 8.8. Removing duplicate rows
# ------------------------------

# Intentionally create a duplicate for practice.

df_with_duplicates = pd.concat([df, df.iloc[[0]]], ignore_index=True)

print(df_with_duplicates)

# Detect duplicate rows
print(df_with_duplicates.duplicated())

# Count duplicate rows
print(df_with_duplicates.duplicated().sum())

# Remove duplicate rows
df_clean = df_with_duplicates.drop_duplicates()

print(df_clean)

# Reset the row index
df_clean = df_clean.reset_index(drop=True)

print(df_clean)


# ------------------------------
# 8.9. Exporting cleaned data
# ------------------------------

df_clean.to_csv("cleaned_pokemon_practice.csv", index=False)

df_clean.to_json("cleaned_pokemon_practice.json", orient="records", indent=4)


# ============================================================
# END OF PANDAS TUTORIAL REVISION
# ============================================================
