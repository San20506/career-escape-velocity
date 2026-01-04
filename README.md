# 🧶 Career Escape Velocity

> *We know you're leaving before you do.*

A tongue-in-cheek machine learning application that predicts when someone is about to quit their job based on behavioral signals. Think of it as "relationship archaeology" for your career – analyzing the digital breadcrumbs that signal professional disengagement.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![ML](https://img.shields.io/badge/ML-XGBoost-green.svg)
![UI](https://img.shields.io/badge/UI-Streamlit-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🎯 What It Does

**Career Escape Velocity** uses XGBoost regression to predict:
- **Flight Risk Score (0-100%)** – How likely someone is to leave their job
- **Days Until Departure** – Estimated time before the inevitable exit

The model analyzes behavioral signals that correlate with professional disengagement, turning the awkward signs of "quiet quitting" into quantifiable metrics.

---

## 📊 Behavioral Features Analyzed

| Feature | Description | Correlation |
|---------|-------------|-------------|
| **LinkedIn Activity Score** | Profile views, connection requests, post engagement | High activity = active networking |
| **Days Since Resume Update** | Recent updates = job searching | Lower = higher risk |
| **Private Calendar Blocks** | Mystery meetings during work hours | More blocks = potential interviews |
| **Slack Response Latency** | How long before responding to messages | Longer = mentally checked out |
| **Weekend GitHub Commits** | Side project activity | Zero = disengaged from craft |
| **Salary Research Hits** | Glassdoor/Levels.fyi browsing | More research = shopping around |

---

## 🏗️ Project Structure

```
career-escape-velocity/
├── src/
│   ├── app/
│   │   └── main.py           # Streamlit web application
│   ├── features/
│   │   └── generator.py      # Synthetic data generation
│   └── model/
│       └── predictor.py      # XGBoost flight risk predictor
├── tests/                    # Test directory (empty for now)
├── train_data.csv            # Pre-generated training data (1000 samples)
├── requirements.txt          # Python dependencies
└── README.md                 # You are here
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/career-escape-velocity.git
   cd career-escape-velocity
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
cd "career escape velocity"  # Navigate to project root
streamlit run src/app/main.py
```

The application will open in your browser at `http://localhost:8501`

---

## 🎮 Usage Guide

### Interactive Dashboard

1. **Launch the app** using the command above
2. **Adjust the sliders** on the left to input behavioral signals:
   - Move sliders to reflect your (or someone's) current workplace behaviors
   
3. **View predictions** on the right:
   - **Relationship Status**: Categorical assessment (💚 Honeymooning, ⚠️ Complicated, 💔 It's Over)
   - **Flight Risk Score**: Percentage likelihood of departure
   - **Days Remaining**: Estimated time until departure

4. **Examine Feature Importance**: The "Evidence Locker" chart shows which behaviors have the most impact on the prediction

### Interpreting Results

| Risk Score | Status | What It Means |
|------------|--------|---------------|
| 0-50% | 💚 Still Honeymooning | You believe in the roadmap. Cute. |
| 51-80% | ⚠️ It's Complicated | Taking calls, browsing Zillow for a new life |
| 81-100% | 💔 It's Over | Already onboarding somewhere else mentally |

---

## 🧠 Technical Details

### Model Architecture

- **Algorithm**: XGBoost Regressor
- **Objective**: `reg:squarederror`
- **Hyperparameters**:
  - `n_estimators`: 100
  - `learning_rate`: 0.1
  - `max_depth`: 5

### Training Data Generation

The model uses synthetic data generated with realistic correlations:
- A hidden "disengagement factor" (beta distribution) drives all behavioral signals
- Each feature is generated with appropriate statistical distributions
- Correlations mirror real-world workplace behavior patterns

### Flight Risk Calculation

```python
# Days < 30 = 100% risk
# Days > 365 = 0% risk
risk_score = 100 - clip((days - 30) / (365 - 30) * 100, 0, 100)
```

---

## 🛠️ Development

### Generate New Training Data

```python
from src.features.generator import generate_synthetic_data

# Generate 2000 samples
df = generate_synthetic_data(2000)
df.to_csv("train_data.csv", index=False)
```

### Train a New Model

```python
from src.model.predictor import FlightRiskPredictor
from src.features.generator import generate_synthetic_data

# Initialize and train
predictor = FlightRiskPredictor()
df = generate_synthetic_data(2000)
predictor.train(df)

# Make predictions
result = predictor.predict({
    "linkedin_activity": 75,
    "days_since_resume_update": 14,
    "private_calendar_blocks": 5,
    "slack_response_latency": 45,
    "github_commits_weekend": 0,
    "salary_research_hits": 10
})

print(f"Flight Risk: {result['flight_risk_score']}%")
print(f"Days Until Departure: {result['days_until_departure']}")
```

### Get Feature Importance

```python
importance = predictor.get_feature_importance()
print(importance)
```

---

## 📚 API Reference

### `FlightRiskPredictor`

#### Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `train(df)` | Train model on DataFrame | Trained model |
| `predict(input_data)` | Predict risk from dict/DataFrame | `{flight_risk_score, days_until_departure}` |
| `get_feature_importance()` | Get feature importance dict | `{feature: importance}` |
| `plot_importance()` | Generate importance matplotlib figure | `Figure` |

### `generate_synthetic_data(num_samples)`

Generates synthetic training data with correlated features.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `num_samples` | int | 1000 | Number of samples to generate |

**Returns**: pandas DataFrame with features and target columns

---

## ⚠️ Disclaimer

This project is for **entertainment and educational purposes only**. It is:
- 🎭 A dark comedy take on workplace analytics
- 📚 An educational ML project demonstrating XGBoost
- 🤔 A satirical commentary on surveillance capitalism

**DO NOT** use this to:
- Make actual hiring/firing decisions
- Surveil employees
- Replace actual HR conversations

If you're actually worried about employee retention, try: paying people fairly, respecting work-life balance, and having honest conversations.

---

## 🤝 Contributing

Contributions welcome! Please feel free to submit pull requests. Areas for improvement:
- [ ] Add real-world data integration (anonymized, ethical)
- [ ] Improve model with more features
- [ ] Add unit tests
- [ ] Create API endpoints for integration

---

## 📄 License

MIT License - See LICENSE file for details.

---

## 🙏 Acknowledgments

- Inspired by the universal experience of "quiet quitting"
- Built with love (and slight existential dread) using XGBoost and Streamlit
- Dedicated to everyone who has ever updated their LinkedIn on company time

---

*Remember: You can't spell "career" without "care" – but you can spell "escape" without "work".*
