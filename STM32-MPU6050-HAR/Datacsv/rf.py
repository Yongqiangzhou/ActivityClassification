import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['SimHei']
matplotlib.rcParams['axes.unicode_minus'] = False

# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report
import matplotlib.pyplot as plt
import seaborn as sns
from joblib import dump

# 1. 读取数据
file_path = '6_activity_imu_data.csv'
df = pd.read_csv(file_path)

# 2. 特征与标签分离（假设label为最后一列）
X = df.drop('label', axis=1).values
y = df['label'].values

# 3. 标准化（可选，随机森林对标准化不敏感，但有助于泛化
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X = scaler.fit_transform(X)

# 4. 划分训练集和测试集（8:2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 5. 随机森林分类
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)
# 保存模型
model_path = 'rf_model.pkl'
dump(clf, model_path)
print(f': {model_path}')

# 6. 预测
y_pred = clf.predict(X_test)

# 7. 混淆矩阵
cm = confusion_matrix(y_test, y_pred)
print('混淆矩阵:')
print(cm)

# 可视化混淆矩�?
plt.figure(figsize=(8,6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.xlabel('预测标签')
plt.ylabel('真实标签')
plt.title('动作分类混淆矩阵')
plt.show()

# 8. 分类报告
print('分类报告:')
print(classification_report(y_test, y_pred))
