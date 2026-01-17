import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from sklearn.preprocessing import MinMaxScaler
import joblib
import os
from .config import MODELS_DIR

class DemandPredictor:
    def __init__(self, sequence_length=24):
        self.sequence_length = sequence_length
        self.model = None
        self.scaler = MinMaxScaler()
        self.model_path = os.path.join(MODELS_DIR, 'lstm_demand_model.h5')
        self.scaler_path = os.path.join(MODELS_DIR, 'scaler.pkl')

    def build_model(self, input_shape):
        """Defines the LSTM architecture."""
        self.model = Sequential([
            LSTM(50, return_sequences=True, input_shape=input_shape),
            Dropout(0.2),
            LSTM(50, return_sequences=False),
            Dropout(0.2),
            Dense(25),
            Dense(1) # Predict single count value
        ])
        
        self.model.compile(optimizer='adam', loss='mean_squared_error')
        print("LSTM Model built successfully.")

    def preprocess_data(self, df):
        """
        Preprocesses dataframe for LSTM.
        Assumes df has 'passenger_count' and is sorted by time.
        """
        data = df.filter(['passenger_count']).values
        scaled_data = self.scaler.fit_transform(data)
        
        x_train, y_train = [], []
        
        for i in range(self.sequence_length, len(scaled_data)):
            x_train.append(scaled_data[i-self.sequence_length:i, 0])
            y_train.append(scaled_data[i, 0])
            
        x_train, y_train = np.array(x_train), np.array(y_train)
        x_train = np.reshape(x_train, (x_train.shape[0], x_train.shape[1], 1))
        
        return x_train, y_train

    def train(self, df, epochs=10, batch_size=32):
        """Trains the model on the provided dataframe."""
        x_train, y_train = self.preprocess_data(df)
        
        if self.model is None:
            self.build_model((x_train.shape[1], 1))
            
        print("Starting training...")
        self.model.fit(x_train, y_train, batch_size=batch_size, epochs=epochs)
        self.save_model()

    def predict(self, recent_data):
        """
        Predicts demand for next time step.
        recent_data: list or array of recent counts (length should be sequence_length)
        """
        if self.model is None:
            self.load_model()
            
        input_data = self.scaler.transform(np.array(recent_data).reshape(-1, 1))
        input_data = np.reshape(input_data, (1, self.sequence_length, 1))
        
        prediction = self.model.predict(input_data)
        return self.scaler.inverse_transform(prediction)[0][0]

    def save_model(self):
        if self.model:
            self.model.save(self.model_path)
            joblib.dump(self.scaler, self.scaler_path)
            print(f"Model saved to {self.model_path}")

    def load_model(self):
        if os.path.exists(self.model_path):
            self.model = tf.keras.models.load_model(self.model_path)
            self.scaler = joblib.load(self.scaler_path)
            print("Model loaded.")
        else:
            print("Model file not found.")
