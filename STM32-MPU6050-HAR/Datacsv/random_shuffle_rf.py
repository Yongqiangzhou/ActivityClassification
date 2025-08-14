import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['SimHei']
matplotlib.rcParams['axes.unicode_minus'] = False 

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from joblib import load
import matplotlib.pyplot as plt
import seaborn as sns

# 1. 读取数据
file_path = '6_activity_imu_data.csv'
df = pd.read_csv(file_path)

# 2. 特征与标签分离
X = df.drop('label', axis=1).values
y = df['label'].values

# 3. 按y标签分层随机打乱
_, X_shuffled, _, y_shuffled = train_test_split(X, y, test_size=0.2, random_state=None, stratify=y)

# 4. 标准化（与训练时一致）
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_shuffled = scaler.fit_transform(X_shuffled)

# 5. 加载模型
model_path = 'rf_model.pkl'
clf = load(model_path)

# 6. 预测
y_pred = clf.predict(X_shuffled)

# 7. 输出准确率和混淆矩阵
print('准确率:', accuracy_score(y_shuffled, y_pred))
cm = confusion_matrix(y_shuffled, y_pred)
print('混淆矩阵:')
print(cm)

plt.figure(figsize=(8,6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.xlabel('预测标签')
plt.ylabel('真实标签')
plt.title('打乱后动作分类混淆矩阵')
plt.show()

print('分类报告:')
print(classification_report(y_shuffled, y_pred))
