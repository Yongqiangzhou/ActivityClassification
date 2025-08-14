import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from joblib import load
from sklearn.preprocessing import StandardScaler
from collections import Counter

import matplotlib
#导入time模块
import time
matplotlib.rcParams['font.sans-serif'] = ['SimHei']
matplotlib.rcParams['axes.unicode_minus'] = False

# 读取数据
csv_path = '../6_activity_imu_data.csv'
df = pd.read_csv(csv_path)

# 使用计算程序开始结束时间并输出到控制台
print(f"数据点总数: {len(df)}")
#1-获取开始时间
startTime=time.time()

# 提取三轴加速度和三轴角速度
ax = df['Acc_X'].values
ay = df['Acc_Y'].values
az = df['Acc_Z'].values
gx = df['Gyr_X'].values
gy = df['Gyr_Y'].values
gz = df['Gyr_Z'].values
pitch = df['Pitch'].values
roll = df['Roll'].values
# yaw = df['Yaw'].values
labels = df['label'].values

# 载入模型和标准化器（假设标准化器需重新fit，特征与训练一致）
model_path = '../rf_model.pkl'
rf = load(model_path)
scaler = StandardScaler()
X_all = df.drop(['label'], axis=1).values
scaler.fit(X_all[:12960])  # 用前10000行fit，保证一致

# 滑动窗口参数
window_size = 100  # 1秒
step = 10         # 每秒滑动
max_frame = 12960  # 约100秒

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
    # 历史曲线（淡色）
    if end > 0:
        ax1.plot(np.arange(0, end), ax[0:end], color='r', alpha=0.2, label='ax历史')
        ax1.plot(np.arange(0, end), ay[0:end], color='g', alpha=0.2, label='ay历史')
        ax1.plot(np.arange(0, end), az[0:end], color='b', alpha=0.2, label='az历史')
        ax2.plot(np.arange(0, end), gx[0:end], color='r', alpha=0.2, label='gx历史')
        ax2.plot(np.arange(0, end), gy[0:end], color='g', alpha=0.2, label='gy历史')
        ax2.plot(np.arange(0, end), gz[0:end], color='b', alpha=0.2, label='gz历史')
    # 当前窗口曲线（高亮）
    ax1.plot(x, ax[start:end], 'r-', label='ax')
    ax1.plot(x, ay[start:end], 'g-', label='ay')
    ax1.plot(x, az[start:end], 'b-', label='az')
    ax1.set_title('三轴加速度')
    ax1.set_ylabel('加速度 (g)')
    ax1.legend()
    ax1.set_xlim(0, max_frame)
    ax1.set_ylim(min(ax), max(ax))
    ax2.plot(x, gx[start:end], 'r-', label='gx')
    ax2.plot(x, gy[start:end], 'g-', label='gy')
    ax2.plot(x, gz[start:end], 'b-', label='gz')
    ax2.set_title('三轴角速度')
    ax2.set_ylabel('角速度 (deg/s)')
    ax2.set_xlabel('样本点')
    ax2.legend()
    ax2.set_xlim(0, max_frame)
    ax2.set_ylim(min(gx), max(gx))
    # 判别动作类别
    if end <= 5000:
        label = Counter(labels[start:end]).most_common(1)[0][0]
    else:
        X_window = df.iloc[start:end].drop(['label'], axis=1).values
        X_window_std = scaler.transform(X_window)
        label = rf.predict([X_window_std.mean(axis=0)])[0]
    display_labels.append(label)
    mid = (start + end) // 2
    ax1.text(mid, max(ax), f'类别: {label}', fontsize=14, color='black', ha='center', va='bottom', bbox=dict(facecolor='yellow', alpha=0.5))
    return []

frames = (max_frame - window_size) // step
ani = animation.FuncAnimation(fig, update, frames=12960, interval=10, blit=False, repeat=False)

# 保存为MP4
# ani.save('imu_activity_dynamic.mp4', writer='ffmpeg', fps=10)
plt.show()
plt.close(fig)


#2-获取结束时间
endtime=time.time()
#3-获取时间间隔
diffrentTime=endtime-startTime
print(f"动态绘图耗时: {diffrentTime:.2f} 秒")