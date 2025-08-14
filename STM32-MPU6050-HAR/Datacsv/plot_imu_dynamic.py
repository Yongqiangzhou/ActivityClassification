import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from joblib import load
from sklearn.preprocessing import StandardScaler
from collections import Counter

# 读取数据
csv_path = 'STM32-MPU6050-HAR/Datacsv/6_activity_imu_data.csv'
df = pd.read_csv(csv_path)

# 提取三轴加速度和三轴角速度
ax = df['Acc_X'].values
ay = df['Acc_Y'].values
az = df['Acc_Z'].values
gx = df['Gyr_X'].values
gy = df['Gyr_Y'].values
gz = df['Gyr_Z'].values
labels = df['label'].values

# 载入模型和标准化器（假设标准化器需重新fit，特征与训练一致）
model_path = 'STM32-MPU6050-HAR/Datacsv/rf_model.pkl'
rf = load(model_path)
scaler = StandardScaler()
X_all = df.drop(['label'], axis=1).values
scaler.fit(X_all[:10000])  # 用前10000行fit，保证一致

# 滑动窗口参数
window_size = 100  # 1秒
step = 100         # 每秒滑动
max_frame = 10000  # 约100秒

# 画布
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

# 预测类别缓存
display_labels = []

# 动画更新函数
def update(frame):
    start = frame * step
    end = start + window_size
    if end > max_frame:
        return []
    x = np.arange(start, end)
    ax1.clear()
    ax2.clear()
    # 绘制加速度
    ax1.plot(x, ax[start:end], 'r-', label='ax')
    ax1.plot(x, ay[start:end], 'g-', label='ay')
    ax1.plot(x, az[start:end], 'b-', label='az')
    ax1.set_title('三轴加速度')
    ax1.set_ylabel('加速度 (g)')
    ax1.legend()
    ax1.set_xlim(start, end)
    ax1.set_ylim(min(ax), max(ax))
    # 绘制角速度
    ax2.plot(x, gx[start:end], 'r-', label='gx')
    ax2.plot(x, gy[start:end], 'g-', label='gy')
    ax2.plot(x, gz[start:end], 'b-', label='gz')
    ax2.set_title('三轴角速度')
    ax2.set_ylabel('角速度 (deg/s)')
    ax2.set_xlabel('样本点')
    ax2.legend()
    ax2.set_xlim(start, end)
    ax2.set_ylim(min(gx), max(gx))
    # 判别动作类别
    if end <= 10000:
        # 取窗口内label众数
        label = Counter(labels[start:end]).most_common(1)[0][0]
    else:
        # 用模型预测
        X_window = df.iloc[start:end].drop(['label'], axis=1).values
        X_window_std = scaler.transform(X_window)
        label = rf.predict([X_window_std.mean(axis=0)])[0]
    display_labels.append(label)
    # 在窗口中间横坐标上方显示类别
    mid = (start + end) // 2
    ax1.text(mid, max(ax), f'类别: {label}', fontsize=14, color='black', ha='center', va='bottom', bbox=dict(facecolor='yellow', alpha=0.5))
    return []

frames = (max_frame - window_size) // step
ani = animation.FuncAnimation(fig, update, frames=frames, interval=100, blit=False, repeat=False)

# 保存为MP4
ani.save('imu_activity_dynamic.mp4', writer='ffmpeg', fps=10)

plt.close(fig)
