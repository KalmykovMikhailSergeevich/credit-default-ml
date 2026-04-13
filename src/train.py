import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

# Загрузка данных
df = pd.read_csv("data/UCI_Credit_Card.csv")

# Переименование target
df.rename(columns={"default.payment.next.month": "target"}, inplace=True)

X = df.drop(columns=["target", "ID"])
y = df["target"]

# Разделение
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Обучение
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Оценка
preds = model.predict(X_test)
print(classification_report(y_test, preds))

# Сохранение
joblib.dump(model, "models/model.joblib")
