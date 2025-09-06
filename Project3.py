import pandas as pd

# 读取CSV文件
df = pd.read_csv('cleaned_winequality-red.csv')

# 计算fixed acidity的汇总值（即总数）
total_fixed_acidity = df['fixed acidity'].sum()
print(f"Total count (fixed acidity): {total_fixed_acidity}")

# 计算所有数值列的平均值
mean_values = df.select_dtypes(include='number').mean()
print(f"Mean values:\n{mean_values}")

# 计算所有数值列的中位数
median_values = df.select_dtypes(include='number').median()
print(f"Median values:\n{median_values}")

# 计算所有数值列的标准差
std_values = df.select_dtypes(include='number').std()
print(f"Standard deviation values:\n{std_values}")

# 如果你只对特定的列（例如'fixed_acidity'）感兴趣，可以直接对这些列进行计算
mean_fixed_acidity = df['fixed acidity'].mean()
median_fixed_acidity = df['fixed acidity'].median()
std_fixed_acidity = df['fixed acidity'].std()

print(f"Mean of fixed acidity: {mean_fixed_acidity}")
print(f"Median of fixed acidity: {median_fixed_acidity}")
print(f"Standard deviation of fixed acidity: {std_fixed_acidity}")