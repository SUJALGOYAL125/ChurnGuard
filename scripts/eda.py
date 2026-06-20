import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create plots directory
if not os.path.exists('static/plots'):
    os.makedirs('static/plots')

def perform_eda():
    print("Starting Exploratory Data Analysis...")
    
    # Load dataset
    df = pd.read_csv('data/Churn_Modelling.csv')
    
    # Basic Info
    print("\n--- Dataset Info ---")
    print(df.info())
    
    print("\n--- Missing Values ---")
    print(df.isnull().sum())
    
    # Target Variable Distribution
    plt.figure(figsize=(8, 6))
    sns.countplot(x='Exited', data=df, palette='viridis')
    plt.title('Churn Distribution (0: Stayed, 1: Exited)')
    plt.savefig('static/plots/churn_dist.png')
    plt.close()
    
    # Geography vs Churn
    plt.figure(figsize=(10, 6))
    sns.countplot(x='Geography', hue='Exited', data=df, palette='magma')
    plt.title('Geography vs Churn')
    plt.savefig('static/plots/geo_churn.png')
    plt.close()
    
    # Gender vs Churn
    plt.figure(figsize=(10, 6))
    sns.countplot(x='Gender', hue='Exited', data=df, palette='rocket')
    plt.title('Gender vs Churn')
    plt.savefig('static/plots/gender_churn.png')
    plt.close()
    
    # Age Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Age'], kde=True, color='blue')
    plt.title('Age Distribution')
    plt.savefig('static/plots/age_dist.png')
    plt.close()
    
    # Correlation Heatmap
    # Dropping non-numeric for correlation
    numeric_df = df.drop(['RowNumber', 'CustomerId', 'Surname', 'Geography', 'Gender'], axis=1)
    plt.figure(figsize=(12, 10))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
    plt.title('Feature Correlation Heatmap')
    plt.savefig('static/plots/correlation_heatmap.png')
    plt.close()
    
    print("\nEDA completed. Plots saved in static/plots/")

if __name__ == "__main__":
    perform_eda()
