import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from math import exp

# 读取csv文件
wine = pd.read_csv('cleaned_winequality-red.csv')

# 输出数据前5行
wine.head()
print(wine.head())

# 输出数据概述和描述统计信息
wine.info()
summary = wine.describe()
print(summary)

# 获取数据行数和列数
nrows = len(wine.index)
tasteCol = len(summary.columns)
meanTaste = summary.iloc[1, tasteCol - 1]
sdTaste = summary.iloc[2, tasteCol - 1]
nDataCol = len(wine.columns) - 1

# 要分析的特征
acidityfeat = ['fixed acidity', 'volatile acidity', 'citric acid', 'chlorides', 'free sulfur dioxide', 'total sulfur dioxide']

# 绘制特征的分布直方图
fig = plt.figure(figsize=(10, 6))
for i in range(6):
    plt.subplot(2, 3, i + 1)
    v = np.log10(np.clip(wine[acidityfeat[i]].values, a_min=0.001, a_max=None))
    plt.hist(v, bins=50, color='blue')
    plt.xlabel('log(' + acidityfeat[i] + ')', fontsize=12)
    plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# 绘制每行数据作为时间序列数据
for i in range(nrows):
    dataRow = wine.iloc[i, 1:nDataCol]
    normTarget = (wine.iloc[i, nDataCol] - meanTaste) / sdTaste
    labelColor = 1.0 / (1.0 + exp(-normTarget))
    dataRow.plot(color=plt.cm.RdYlBu(labelColor), alpha=0.5)

plt.xlabel("Attribute Index")
plt.ylabel("Attribute Values")
plt.show()

# 数据归一化
wineNormalized = wine.copy()
ncols = len(wineNormalized.columns)
for i in range(ncols):
    mean = summary.iloc[1, i]
    sd = summary.iloc[2, i]
    wineNormalized.iloc[:, i] = (wineNormalized.iloc[:, i] - mean) / sd

# 绘制归一化后的数据
for i in range(nrows):
    dataRow = wineNormalized.iloc[i, 1:nDataCol]
    normTarget = wineNormalized.iloc[i, nDataCol]
    labelColor = 1.0 / (1.0 + exp(-normTarget))
    dataRow.plot(color=plt.cm.RdYlBu(labelColor), alpha=0.5)

plt.xlabel("Attribute Index")
plt.ylabel("Attribute Values")
plt.show()

