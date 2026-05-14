import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# 1. Load Data
columns = pd.read_csv('Field Names.csv', header=None)[0].tolist()
train_data = pd.read_csv('KDDTrain+.csv', names=columns)
test_data = pd.read_csv('KDDTest+.csv', names=columns)

# 2. FIX: Combine datasets to learn all possible labels (including 'saint')
combined_data = pd.concat([train_data, test_data])

# 3. Preprocessing
le = LabelEncoder()
for col in combined_data.select_dtypes(include=['object']).columns:
    combined_data[col] = le.fit_transform(combined_data[col])

# 4. Split back into train and test
train_data = combined_data.iloc[:len(train_data)]
test_data = combined_data.iloc[len(train_data):]

# 5. Separate Features and Target
X_train = train_data.iloc[:, :-2]
y_train = train_data.iloc[:, -2]
X_test = test_data.iloc[:, :-2]
y_test = test_data.iloc[:, -2]

# 6. Train and Evaluate
print("[*] Training Random Forest model...")
model = RandomForestClassifier(n_estimators=50)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print(f"[*] IDS Model Accuracy: {accuracy * 100:.2f}%")