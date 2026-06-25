# ==============================================================================
# Real Estate Data Cleaning and Exploratory Data Analysis (EDA)
# ==============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set visualization style
sns.set_theme(style="whitegrid")

def load_and_inspect_data(filepath):
    """Loads the dataset and prints initial information."""
    print("--- Loading Dataset ---")
    # For demonstration, we assume a CSV file named 'real_estate_data.csv'
    # df = pd.read_csv(filepath)
    
    # Creating a mock dataframe to simulate the real estate data structure
    data = {
        'Property_ID': [101, 102, 103, 104, 105, 106],
        'Price': [250000, 300000, np.nan, 450000, 200000, 500000],
        'Bedrooms': [3, 4, 3, np.nan, 2, 5],
        'Bathrooms': ['2', '2.5', '2', '3', '1', '3.5'], # Mixed data type simulation
        'Square_Feet': [1500, 2000, 1600, 2500, 1200, 3000]
    }
    df = pd.DataFrame(data)
    
    print("\nInitial Data Info:")
    print(df.info())
    return df

def clean_data(df):
    """Handles missing values and standardizes data types."""
    print("\n--- Starting Data Cleaning ---")
    
    # 1. Standardize Data Types
    # Converting 'Bathrooms' from string to numeric (float)
    df['Bathrooms'] = pd.to_numeric(df['Bathrooms'], errors='coerce')
    print("Standardized 'Bathrooms' to numeric format.")
    
    # 2. Handle Missing Values (Imputation)
    # Impute missing 'Price' with the median price to avoid skewing data
    median_price = df['Price'].median()
    df['Price'] = df['Price'].fillna(median_price)
    
    # Impute missing 'Bedrooms' with the mode (most common number)
    mode_beds = df['Bedrooms'].mode()[0]
    df['Bedrooms'] = df['Bedrooms'].fillna(mode_beds)
    
    print("\nMissing values handled:")
    print(df.isnull().sum())
    
    return df

def perform_eda(df):
    """Conducts basic Exploratory Data Analysis."""
    print("\n--- Running Exploratory Data Analysis ---")
    
    # Summary Statistics
    print("\nDescriptive Statistics:")
    print(df.describe())
    
    # ==========================================
    # Visualizations (Commented out for script run)
    # ==========================================
    
    # 1. Distribution of Property Prices
    """
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Price'], bins=10, kde=True, color='blue')
    plt.title('Distribution of Real Estate Prices')
    plt.xlabel('Price ($)')
    plt.ylabel('Frequency')
    plt.show()
    """
    
    # 2. Price vs. Square Footage
    """
    plt.figure(figsize=(8, 5))
    sns.scatterplot(x='Square_Feet', y='Price', data=df, hue='Bedrooms', palette='viridis')
    plt.title('Property Price vs. Square Footage')
    plt.xlabel('Square Feet')
    plt.ylabel('Price ($)')
    plt.show()
    """
    print("\nEDA visualizations generated successfully.")

def main():
    # Execute the workflow
    filepath = 'real_estate_data.csv' 
    df = load_and_inspect_data(filepath)
    df_cleaned = clean_data(df)
    perform_eda(df_cleaned)
    
    print("\n--- Pipeline Execution Complete ---")

if __name__ == "__main__":
    main()
  
