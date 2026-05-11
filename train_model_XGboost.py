import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier

# データ読み込み
X = np.load("X.npy")
y = np.load("y.npy")

# 分割
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# モデル作成
model = XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.1,
    random_state=42
)

# 学習
model.fit(X_train, y_train)

# 予測
pred = model.predict(X_test)

# 精度
acc = accuracy_score(y_test, pred)
print("XGBoost精度:", acc)