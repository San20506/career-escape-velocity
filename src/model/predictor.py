import xgboost as xgb
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

class FlightRiskPredictor:
    def __init__(self):
        self.model = xgb.XGBRegressor(
            objective='reg:squarederror',
            n_estimators=100,
            learning_rate=0.1,
            max_depth=5
        )
        self.feature_names = None

    def train(self, df):
        """
        Trains the XGBoost model on the provided dataframe.
        """
        X = df.drop(columns=['days_until_departure_target', 'flight_risk_true'])
        y = df['days_until_departure_target']
        self.feature_names = X.columns.tolist()
        
        self.model.fit(X, y)
        return self.model

    def predict(self, input_data):
        """
        Predicts days until departure for a single input dict or dataframe.
        """
        if isinstance(input_data, dict):
            input_data = pd.DataFrame([input_data])
        
        # Ensure column order matches training
        if self.feature_names:
            input_data = input_data[self.feature_names]
            
        prediction = self.model.predict(input_data)
        
        # Calculate a "Flight Risk Score" (0-100) based on days remaining
        # < 30 days = 100% risk, > 365 days = 0% risk
        days = prediction[0]
        risk_score = 100 - np.clip((days - 30) / (365 - 30) * 100, 0, 100)
        
        return {
            "days_until_departure": max(0, round(days, 1)),
            "flight_risk_score": round(risk_score, 1)
        }

    def get_feature_importance(self):
        """
        Returns feature importance dict.
        """
        importance = self.model.feature_importances_
        return dict(zip(self.feature_names, importance))

    def plot_importance(self):
        """
        Returns a matplotlib figure of feature importance.
        """
        if not self.feature_names:
            return None
            
        importance = self.model.feature_importances_
        # Sort indices
        sorted_idx = np.argsort(importance)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(np.array(self.feature_names)[sorted_idx], importance[sorted_idx], color='#ff4b4b')
        ax.set_xlabel("Impact on Departure Date")
        ax.set_title("The Evidence Locker (Feature Importance)")
        return fig
