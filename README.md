# ChurnGuard - AI Churn Prediction System

This is a deep learning project that predicts bank customer churn using an Artificial Neural Network (ANN).

## 🚀 How to Run

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the Model** (Already Done, but if needed):
   ```bash
   python scripts/train_model.py
   ```

3. **Start the Flask Server**:
   ```bash
   python app.py
   ```

4. **Open in Browser**:
   Visit [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 📁 Folder Guide
- `app.py`: The main Flask server.
- `scripts/`: Contains EDA and Training scripts.
- `models/`: Contains the saved ANN model and preprocessors.
- `static/`: Contains CSS, JS, and EDA plots.
- `templates/`: Contains the HTML interface.

## 📊 Model Performance
- **Accuracy**: ~86.6%
- **Algorithm**: Artificial Neural Network (TensorFlow/Keras)
