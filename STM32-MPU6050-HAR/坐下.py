# This is a sample Python script.
import pandas as pd
from matplotlib import pyplot as plt
from scipy.signal import butter, lfilter
from scipy.signal import find_peaks

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# 设置matplotlib的全局字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False  # 正确显示负号


def map_activity(activity_string):
    if activity_string == 'Sit':
        return 0
    elif activity_string == 'Sitting-stand':
        return 1
    elif activity_string == 'Standing-walk':
        return 2
    elif activity_string == 'Walking-turn':
        return 3
    elif activity_string == 'Turning-walk':
        return 4
    elif activity_string == 'Walking-sit':
        return 5
    elif activity_string == 'Sitting':
        return 6


def readCSVdata(filepath, **kwargs):
    # Define reader object with fields stored in the c3d.py file
    reader = pd.read_csv(filepath, sep=',', header=0, encoding='utf-8')
    # inertialLabels = (reader.iloc[:, 1:10]).columns

    return reader


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    df = readCSVdata('Datacsv/周永强-站立-坐下最终坐下10组波形数据(2024.07.02_15.27.47).1bsn.csv')

    time = df['Time']
    # 分别定义变量pitch，roll，存储pitch，roll角度数据
    pitch = df['Pitch']
    roll = df['Roll']
    # 分别定义变量Acc,Acc_X,Acc_Y,Acc_Z，存储Acc,Acc_X,Acc_Y,Acc_Z数据
    acc = df['Acc']
    acc_X = df['Acc_X']
    acc_Y = df['Acc_Y']
    acc_Z = df['Acc_Z']
    # 计算roll每个相邻波峰与波谷
    # peak, _ = find_peaks(roll,)
    # 使用sciPy计算roll信号的波峰和波谷
    peak, _ = find_peaks(roll, prominence=1,distance=250 )
    peak_1 = find_peaks(-roll, prominence=1, distance=250)
    # 合并两个数组并递增排序
    peak = sorted(list(peak) + list(peak_1[0]))

    # 将roll的波峰和波谷的时间点打印出来
    print(peak)
    # 计算roll每个相邻波峰之间的时间间隔并求均值
    roll_diff = []
    for i in range(len(peak) - 1):
        roll_diff.append(peak[i + 1] - peak[i])
    print('roll每个相邻波峰与波谷的时间间隔的均值:', sum(roll_diff) / len(roll_diff))
    print('roll每个相邻波峰与波谷的时间间隔:', roll_diff)

    # 计算roll每个相邻波峰与波谷的时间间隔的均值

    # 绘制pitch，roll角度随time分布图，以及roll的波峰和波谷
    plt.figure(figsize=(12, 4))  # 设置图表的大小
    # 第一个子图
    plt.subplot(1, 2, 1)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, pitch)
    plt.title('pitch角度坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('pitch(°)')  # 设置y轴标签
    # 第二个子图
    plt.subplot(1, 2, 2)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, roll, "b")
    plt.plot(time, acc_X*400, "r")
    plt.title('roll角度坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('roll(°)')  # 设置y轴标签
    # plt.plot(roll_diff)
    plt.plot(peak, roll[peak], "x")  # peak为横坐标，value[peak]为对应
    # plt.plot(peak, roll[peak], "*")  # peak为横坐标，value[peak]为对应
    plt.tight_layout()  # 调整子图之间的间距
    plt.grid(True)  # 显示网格
    plt.show()  # 显示图表



    # 绘制Acc,Acc_X,Acc_Y,Acc_Z随time分布图
    plt.figure(figsize=(12, 4))  # 设置图表的大小
    # 第一个子图
    plt.subplot(1, 4, 1)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, acc)
    plt.title('Acc坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Acc(m/s^2)')  # 设置y轴标签
    # 第二个子图
    plt.subplot(1, 4, 2)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, acc_X)
    plt.title('Acc_X坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Acc_X(m/s^2)')  # 设置y轴标签
    # 第三个子图
    plt.subplot(1, 4, 3)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, acc_Y)
    plt.title('Acc_Y坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Acc_Y(m/s^2)')  # 设置y轴标签
    # 第四个子图
    plt.subplot(1, 4, 4)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, acc_Z)
    plt.title('Acc_Z坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Acc_Z(m/s^2)')  # 设置y轴标签
    plt.tight_layout()  # 调整子图之间的间距
    plt.grid(True)  # 显示网格
    plt.show()  # 显示图表

    # 分别定义变量Gyr_X，Gyr_Y，Gyr_Z，存储Gyr_X，Gyr_Y，Gyr_Z数据
    gyr_X = df['Gyr_X']
    gyr_Y = df['Gyr_Y']
    gyr_Z = df['Gyr_Z']
    # 绘制Gyr_X，Gyr_Y，Gyr_Z随time分布图
    plt.figure(figsize=(12, 4))  # 设置图表的大小
    # 第一个子图
    plt.subplot(1, 3, 1)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, gyr_X)
    plt.title('Gyr_X坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Gyr_X(°/s)')  # 设置y轴标签
    # 第二个子图
    plt.subplot(1, 3, 2)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, gyr_Y)
    plt.title('Gyr_Y坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Gyr_Y(°/s)')  # 设置y轴标签
    # 第三个子图
    plt.subplot(1, 3, 3)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, gyr_Z)
    plt.title('Gyr_Z坐下', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Gyr_Z(°/s)')  # 设置y轴标签
    plt.tight_layout()  # 调整子图之间的间距
    plt.grid(True)  # 显示网格
    plt.show()  # 显示图表






