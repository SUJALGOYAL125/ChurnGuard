import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
import joblib
import os 

def train_churn_model():
    print("Loading data...")
    dataset = pd.read_csv('data/Churn_Modelling.csv')
    
    # Feature selection
    # X: CreditScore to EstimatedSalary (Indices 3 to 12)
    # y: Exited (Index 13)
    X = dataset.iloc[:, 3:-1].values
    y = dataset.iloc[:, -1].values
    
    print("Preprocessing data...")
    # Gender Label Encoding (Index 2 in X)
    le = LabelEncoder()
    X[:, 2] = le.fit_transform(X[:, 2])
    
    # Geography OneHot Encoding (Index 1 in X)
    ct = ColumnTransformer(transformers=[('encoder', OneHotEncoder(), [1])], remainder='passthrough')
    X = np.array(ct.fit_transform(X))
    
    # Splitting the dataset
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
    
    # Feature Scaling
    sc = StandardScaler()
    X_train = sc.fit_transform(X_train)
    X_test = sc.transform(X_test)
    
    print("Building ANN...")
    # Initialize ANN
    ann = Sequential()
    
    # Input layer and first hidden layer
    ann.add(Dense(units=12, activation='relu', input_shape=(X_train.shape[1],)))
    ann.add(Dropout(0.1))
    
    # Second hidden layer
    ann.add(Dense(units=8, activation='relu'))
    ann.add(Dropout(0.1))
    
    # Output layer
    ann.add(Dense(units=1, activation='sigmoid'))
    
    # Compile ANN
    ann.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    
    print("Training ANN...")
    # Train ANN
    ann.fit(X_train, y_train, batch_size=32, epochs=100)
    
    # Evaluate
    loss, accuracy = ann.evaluate(X_test, y_test, verbose=0)
    print(f"Model Accuracy: {accuracy*100:.2f}%")
    
    # Save Model and Scalers
    print("Saving artifacts...")
    if not os.path.exists('models'):
        os.makedirs('models')
        
    ann.save('models/churn_model.h5')
    joblib.dump(sc, 'models/scaler.pkl')
    joblib.dump(ct, 'models/column_transformer.pkl')
    joblib.dump(le, 'models/label_encoder_gender.pkl')
    
    print("Artifacts saved in models/")

if __name__ == "__main__":
    train_churn_model()
