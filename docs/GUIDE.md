# 📖 Career Escape Velocity - Complete User Guide

## Table of Contents
1. [Introduction](#introduction)
2. [Installation Guide](#installation-guide)
3. [Running the Application](#running-the-application)
4. [Understanding the Dashboard](#understanding-the-dashboard)
5. [Feature Deep Dive](#feature-deep-dive)
6. [Interpreting Predictions](#interpreting-predictions)
7. [Technical Architecture](#technical-architecture)
8. [Customization](#customization)
9. [Troubleshooting](#troubleshooting)

---

## 1. Introduction

### What is Career Escape Velocity?

Career Escape Velocity is a machine learning application that predicts job departure likelihood based on behavioral signals. It's designed as both:
- **A satirical tool** for self-reflection on workplace engagement
- **An educational project** demonstrating XGBoost regression, Streamlit UI, and synthetic data generation

### The Philosophy

We often know when someone is about to leave before they do. The subtle signs are everywhere:
- The sudden LinkedIn activity surge
- The mysterious calendar blocks
- The delayed Slack responses
- The complete stop of weekend commits

This project quantifies these "digital breadcrumbs" into a prediction model.

---

## 2. Installation Guide

### System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| Python | 3.8+ | 3.10+ |
| RAM | 2GB | 4GB+ |
| Disk Space | 500MB | 1GB |
| Browser | Any modern browser | Chrome/Firefox |

### Step-by-Step Installation

#### Step 1: Get the Code

```bash
# Option A: Clone from Git
git clone https://github.com/yourusername/career-escape-velocity.git

# Option B: Download ZIP and extract
```

#### Step 2: Navigate to Project

```bash
cd "career escape velocity"
```

#### Step 3: Create Virtual Environment

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

#### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `xgboost` - The ML model
- `streamlit` - Web UI framework
- `pandas` - Data manipulation
- `numpy` - Numerical computing
- `matplotlib` - Visualization
- `scikit-learn` - ML utilities

#### Step 5: Verify Installation

```bash
python -c "import streamlit; import xgboost; print('✅ Installation successful!')"
```

---

## 3. Running the Application

### Quick Start

```bash
streamlit run src/app/main.py
```

### What Happens

1. Streamlit starts a local web server
2. Your browser opens to `http://localhost:8501`
3. The model trains on startup (takes ~2-3 seconds)
4. Interactive dashboard is ready to use

### Command Line Options

```bash
# Run on specific port
streamlit run src/app/main.py --server.port 8080

# Run with specific browser
streamlit run src/app/main.py --browser.serverAddress "0.0.0.0"

# Disable auto-reload during development
streamlit run src/app/main.py --server.runOnSave false
```

---

## 4. Understanding the Dashboard

### Dashboard Layout

```
┌─────────────────────────────────────────────────────────────────┐
│                   Career Escape Velocity 🧶                       │
│              "We know you're leaving before you do."             │
├───────────────────────────────┬─────────────────────────────────┤
│                               │                                   │
│   BEHAVIORAL ARTIFACTS        │        THE VERDICT                │
│   ━━━━━━━━━━━━━━━━━━━        │        ━━━━━━━━━━                 │
│                               │                                   │
│   LinkedIn Activity: [━━━●━]  │   💔 It's Over                    │
│                               │                                   │
│   Days Since Resume: [__30_]  │   Flight Risk: 85%                │
│                               │   Days Remaining: 28              │
│   Calendar Blocks:   [━━━●━]  │                                   │
│                               │   "Your body is in the chair,     │
│   Slack Latency:     [━━●━━]  │    but your soul is already       │
│                               │    onboarding somewhere else."    │
│   GitHub Commits:    [●━━━━]  │                                   │
│                               │                                   │
│   Salary Research:   [━━━●━]  │   THE EVIDENCE LOCKER             │
│                               │   [Feature Importance Chart]      │
│                               │                                   │
└───────────────────────────────┴─────────────────────────────────┘
```

### Left Panel: Input Controls

Each slider/input represents a behavioral signal:

| Control | Type | Range | Default |
|---------|------|-------|---------|
| LinkedIn Activity | Slider | 0-100 | 15 |
| Days Since Resume | Number Input | 0-3000 | 365 |
| Calendar Blocks | Slider | 0-20 | 2 |
| Slack Latency | Slider | 1-240 min | 5 |
| GitHub Commits | Slider | 0-10 | 1 |
| Salary Research | Number Input | 0-100 | 0 |

### Right Panel: Predictions

- **Status Badge**: Color-coded relationship status
- **Metrics**: Numerical predictions
- **Commentary**: Sarcastic interpretation
- **Evidence Locker**: Feature importance chart

---

## 5. Feature Deep Dive

### LinkedIn Activity Score (0-100)

**What it measures**: Combined score of profile views, connection activity, and post engagement.

**High Score (70+)**:
- Active job searching
- Networking with recruiters
- Profile optimization ongoing

**Low Score (0-30)**:
- Content with current role
- Not actively networking
- Stable career mindset

---

### Days Since Resume Update

**What it measures**: Time since last resume modification.

**Recent Update (< 30 days)**:
- Actively preparing for interviews
- High flight risk

**Old Update (> 365 days)**:
- Not job searching
- Comfortable in current role

---

### Private Calendar Blocks (per week)

**What it measures**: Number of non-transparent calendar events.

**Many Blocks (5+)**:
- Likely interview scheduling
- Personal appointments during work hours
- Consulting side hustle

**Few Blocks (0-2)**:
- Transparent schedule
- Committed to team visibility

---

### Slack Response Latency (minutes)

**What it measures**: Average time to respond to Slack messages.

**High Latency (60+ min)**:
- Mentally elsewhere
- Avoiding work communication
- Possible job interview calls

**Low Latency (< 10 min)**:
- Engaged and responsive
- Invested in team communication

---

### Weekend GitHub Commits

**What it measures**: Side project activity outside work hours.

**Zero Commits**:
- Potential burnout
- Lost passion for coding
- Work-life boundary issues

**Some Commits (1-5)**:
- Healthy side projects
- Engaged with craft
- Learning new technologies

---

### Salary Research Hits (monthly)

**What it measures**: Searches on Glassdoor, Levels.fyi, LinkedIn Salary, etc.

**High Research (10+)**:
- Evaluating market worth
- Preparing salary negotiations
- Comparison shopping for new job

**Low Research (0-3)**:
- Satisfied with compensation
- Not actively benchmarking

---

## 6. Interpreting Predictions

### Risk Categories

#### 💚 Still Honeymooning (0-50%)

**Characteristics**:
- Low LinkedIn activity
- Old resume
- Responsive communication
- Active side projects

**Commentary**: "You're safe. You actually believe in the Q3 roadmap. Cute."

#### ⚠️ It's Complicated (51-80%)

**Characteristics**:
- Moderate warning signs
- Some suspicious behaviors
- Not yet committed to leaving

**Commentary**: "You're browsing Zillow for a new life. You haven't signed an offer, but you're definitely taking calls."

#### 💔 It's Over (81-100%)

**Characteristics**:
- Multiple high-risk signals
- Recent resume updates
- Interview-level calendar blocks

**Commentary**: "Your body is in the chair, but your soul is already onboarding somewhere else."

### Days Until Departure

| Days | Interpretation |
|------|----------------|
| 1-30 | Imminent departure; likely has offer |
| 31-90 | Active search; interviews ongoing |
| 91-180 | Considering options; early exploration |
| 181-365 | Low risk; general market awareness |
| 365+ | Not leaving anytime soon |

---

## 7. Technical Architecture

### System Overview

```
┌─────────────────────────────────────────────────────────┐
│                    Streamlit UI                          │
│                   (main.py)                              │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌───────────────────┐    ┌─────────────────────────┐  │
│  │  Feature Generator │    │  Flight Risk Predictor  │  │
│  │  (generator.py)    │───▶│  (predictor.py)         │  │
│  │                    │    │                         │  │
│  │  - Synthetic data  │    │  - XGBoost model        │  │
│  │  - Correlations    │    │  - Risk calculation     │  │
│  │  - Beta dist base  │    │  - Feature importance   │  │
│  └───────────────────┘    └─────────────────────────┘  │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### Data Flow

1. **Startup**: Model trains on 2000 synthetic samples
2. **User Input**: Sliders updated in real-time
3. **Prediction**: XGBoost regression on input features
4. **Display**: Risk score and days calculated, UI updated

### Model Pipeline

```python
# Training Pipeline
synthetic_data = generate_synthetic_data(2000)
              ↓
features = df.drop(['targets'])
              ↓
model.fit(features, days_target)
              ↓
trained_model (cached)

# Prediction Pipeline
user_input_dict
      ↓
pandas DataFrame
      ↓
model.predict()
      ↓
days_prediction
      ↓
risk_score = transform(days)
```

---

## 8. Customization

### Modifying Features

Edit `src/features/generator.py` to add new features:

```python
# Example: Add "1-on-1 skip count" feature
skip_1on1_count = int(np.random.poisson(disengagement * 5))
```

### Changing Model Parameters

Edit `src/model/predictor.py`:

```python
self.model = xgb.XGBRegressor(
    objective='reg:squarederror',
    n_estimators=200,      # Increase trees
    learning_rate=0.05,    # Lower learning rate
    max_depth=7            # Deeper trees
)
```

### UI Customization

Edit the CSS in `src/app/main.py`:

```python
st.markdown("""
<style>
    .stApp {
        background-color: #1a1a2e;  # Custom background
        color: #eee;
    }
    .big-metric {
        font-size: 5rem;  # Bigger numbers
        color: #e94560;   # Custom color
    }
</style>
""", unsafe_allow_html=True)
```

---

## 9. Troubleshooting

### Common Issues

#### "ModuleNotFoundError: No module named 'xgboost'"

**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

#### "Streamlit command not found"

**Solution**: Ensure virtual environment is activated
```bash
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

#### Model takes too long to load

**Solution**: Reduce training samples
```python
@st.cache_resource
def load_model():
    df = generate_synthetic_data(500)  # Reduced from 2000
```

#### Port already in use

**Solution**: Use different port
```bash
streamlit run src/app/main.py --server.port 8502
```

#### Charts not displaying

**Solution**: Check matplotlib backend
```bash
pip install --upgrade matplotlib
```

---

## Need Help?

- **GitHub Issues**: Report bugs and feature requests
- **Discussions**: Ask questions and share ideas

---

*Guide last updated: January 2026*
