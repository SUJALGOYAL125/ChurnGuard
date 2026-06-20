from flask import Flask, render_template, request, jsonify
import numpy as np
import tensorflow as tf
import joblib

app = Flask(__name__)

# Load once at startup — not lazily on first request
print("Loading artifacts...")
model = tf.keras.models.load_model('models/churn_model.h5')
scaler = joblib.load('models/scaler.pkl')
ct = joblib.load('models/column_transformer.pkl')
le_gender = joblib.load('models/label_encoder_gender.pkl')
print("All artifacts loaded.")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        features = [
            float(data['credit_score']),
            data['geography'],
            data['gender'],
            float(data['age']),
            float(data['tenure']),
            float(data['balance']),
            float(data['num_of_products']),
            float(data['has_cr_card']),
            float(data['is_active_member']),
            float(data['estimated_salary'])
        ]
        features_arr = np.array([features], dtype=object)
        features_arr[:, 2] = le_gender.transform(features_arr[:, 2])
        features_arr = np.array(ct.transform(features_arr))
        features_arr = scaler.transform(features_arr)

        prediction_prob = float(model.predict(features_arr)[0][0])
        prediction = int(prediction_prob > 0.5)

        return jsonify({
            'success': True,
            'prediction': prediction,
            'probability': prediction_prob,
            'message': 'High risk of churn' if prediction == 1 else 'Low risk of churn'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)