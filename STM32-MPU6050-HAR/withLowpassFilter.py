# This is a sample Python script.
import pandas as pd
from matplotlib import pyplot as plt
from scipy.signal import butter, lfilter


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

def butter_lowpass(lowcut, fs, order=5):
        nyquist = 0.5 * fs
        low = lowcut / nyquist
        b, a = butter(order, low, btype='low')
        return b, a

def butter_lowpass_filter(data, lowcut, fs, order=5):
        b, a = butter_lowpass(lowcut, fs, order=order)
        y = lfilter(b, a, data)
        return y


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    df = readCSVdata('Datacsv/周永强-弯腰-站立最终站立11组波形数据(2024.07.02_15.39.53).1bsn.csv')

    time = df['Time']
    # 分别定义变量pitch，roll，存储pitch，roll角度数据
    pitch = df['Pitch']
    roll = df['Roll']
    # 绘制pitch，roll角度随time分布图
    plt.figure(figsize=(12, 4))  # 设置图表的大小
    # 第一个子图
    plt.subplot(1, 2, 1)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, pitch)
    plt.title('pitch角度变化', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('pitch(°)')  # 设置y轴标签
    # 第二个子图
    plt.subplot(1, 2, 2)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, roll)
    plt.title('roll角度变化', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('roll(°)')  # 设置y轴标签
    plt.tight_layout()  # 调整子图之间的间距
    plt.grid(True)  # 显示网格
    plt.show()  # 显示图表

    # 分别定义变量Acc,Acc_X,Acc_Y,Acc_Z，存储Acc,Acc_X,Acc_Y,Acc_Z数据
    acc = df['Acc']
    acc_X = df['Acc_X']
    acc_Y = df['Acc_Y']
    acc_Z = df['Acc_Y']

    # 对加速度数据Acc,Acc_X,Acc_Y,Acc_Z进行低通滤波处理
    # 低通滤波器的截止频率
    lowcut = 0.1
    # 低通滤波器的阶数
    order = 2
    # 采样频率
    fs = 100
    # 低通滤波处理
    # 对Acc_X数据进行低通滤波处理
    acc_X_1 = butter_lowpass_filter(acc_X, 0.1, 100, 2)
    # 对Acc_Y数据进行低通滤波处理
    acc_Y_1 = butter_lowpass_filter(acc_Y, 0.1, 100, 2)
    # 对Acc_Z数据进行低通滤波处理
    acc_Z_1 = butter_lowpass_filter(acc_Z, 0.1, 100, 2)

    # 绘制Acc,Acc_X,Acc_Y,Acc_Z随time分布图
    plt.figure(figsize=(12, 4))  # 设置图表的大小
    # 第一个子图
    plt.subplot(1, 4, 1)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, acc)
    plt.title('Acc变化', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Acc(m/s^2)')  # 设置y轴标签
    # 第二个子图
    plt.subplot(1, 4, 2)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, acc_X)
    plt.plot(time, acc_X_1)
    plt.title('Acc_X变化', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Acc_X(m/s^2)')  # 设置y轴标签
    # 第三个子图
    plt.subplot(1, 4, 3)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, acc_Y)
    plt.plot(time, acc_Y_1)
    plt.title('Acc_Y变化', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Acc_Y(m/s^2)')  # 设置y轴标签
    # 第四个子图
    plt.subplot(1, 4, 4)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, acc_Z)
    plt.plot(time, acc_Z_1)
    plt.title('Acc_Z变化', )  # 设置图表标题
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
    plt.title('Gyr_X变化', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Gyr_X(°/s)')  # 设置y轴标签
    # 第二个子图
    plt.subplot(1, 3, 2)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, gyr_Y)
    plt.title('Gyr_Y变化', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Gyr_Y(°/s)')  # 设置y轴标签
    # 第三个子图
    plt.subplot(1, 3, 3)  # (行数, 列数, 当前子图的位置)
    plt.plot(time, gyr_Z)
    plt.title('Gyr_Z变化', )  # 设置图表标题
    plt.xlabel('time(s)')  # 设置x轴标签
    plt.ylabel('Gyr_Z(°/s)')  # 设置y轴标签
    plt.tight_layout()  # 调整子图之间的间距
    plt.grid(True)  # 显示网格
    plt.show()  # 显示图表






