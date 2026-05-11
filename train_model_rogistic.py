import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# npyデータ読み込み
X = np.load("X.npy")
y = np.load("y.npy")

print("データ形状")
print("X:", X.shape)
print("y:", y.shape)

# 学習用とテスト用に分割
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# モデル作成
model = LogisticRegression(max_iter=1000)

# 学習
model.fit(X_train, y_train)

# 予測
pred = model.predict(X_test)

# 精度表示
acc = accuracy_score(y_test, pred)
print("精度:", acc)