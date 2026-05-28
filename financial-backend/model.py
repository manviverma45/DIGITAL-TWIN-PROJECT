import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.svm import OneClassSVM
from sklearn.preprocessing import StandardScaler

# =========================
# 🔹 TRAINING DATA
# =========================

def generate_data(n=500):
    data = []
    for _ in range(n):
        amount = np.random.randint(100, 20000)
        location = np.random.randint(1, 5)
        hour = np.random.randint(0, 24)
        data.append([amount, location, hour])
    return np.array(data)

X = generate_data()

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# =========================
# 🔥 MODEL 1: Isolation Forest
# =========================
iso_model = IsolationForest(contamination=0.08, random_state=42)
iso_model.fit(X_scaled)

# =========================
# 🔥 MODEL 2: One-Class SVM
# =========================
svm_model = OneClassSVM(nu=0.05, kernel="rbf", gamma="scale")
svm_model.fit(X_scaled)

# =========================
# 🔥 MODEL 3: Autoencoder (SIMULATED)
# =========================
def autoencoder_score(x):
    # Normalize to avoid huge values
    return np.linalg.norm(x) / 3


# =========================
# 🔥 PREDICTION FUNCTION
# =========================
def predict(transaction):
    x = np.array([[transaction["amount"], transaction["location_id"], transaction["hour"]]])
    x_scaled = scaler.transform(x)

    # ---- Model outputs ----
    iso_pred = iso_model.predict(x_scaled)[0]   # -1 or 1
    svm_pred = svm_model.predict(x_scaled)[0]   # -1 or 1
    ae_score = autoencoder_score(x_scaled[0])

    # ---- Convert to flags ----
    iso_flag = 1 if iso_pred == -1 else 0
    svm_flag = 1 if svm_pred == -1 else 0
    ae_flag = 1 if ae_score > 1.2 else 0

    # =========================
    # 🔥 BALANCED RISK CALCULATION
    # =========================
    risk = (iso_flag * 40) + (svm_flag * 30) + (ae_flag * 30)

    # Small randomness for realism
    risk += np.random.randint(-5, 5)

    # Clamp 0–100
    risk = max(0, min(100, risk))

    # Final decision
    status = "Fraud" if risk >= 60 else "Normal"

    # =========================
    # 🔥 RETURN OUTPUT
    # =========================
    return {
        "status": status,
        "risk": round(risk, 2),
        "models": {
            "isolation_forest": "Fraud" if iso_flag else "Normal",
            "svm": "Fraud" if svm_flag else "Normal",
            "autoencoder": "Fraud" if ae_flag else "Normal"
        }
    }