
# IRIS FLOWER DATASET ANALYSIS

# Import pandas library
import pandas as pd

# Load the dataset
data = pd.read_csv("iris.csv")

# Display the first five records
print("FIRST FIVE RECORDS")
print(data.head())

# Display dataset information
print("\nDATASET INFORMATION")
print(data.info())

# Display statistical summary
print("\nSTATISTICAL SUMMARY")
print(data.describe())

# Count the different flower species
print("\nFLOWER SPECIES COUNTS")
print(data["species"].value_counts())

# Calculate average measurements by species
print("\nAVERAGE MEASUREMENTS BY SPECIES")
print(data.groupby("species").mean())

# Check for missing values
print("\nMISSING VALUES")
print(data.isnull().sum())
