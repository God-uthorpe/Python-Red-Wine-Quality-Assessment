import pandas as pd

# 步骤 1: 读取CSV文件
df = pd.read_csv('winequality-red.csv')

# 步骤 2: 去除重复记录
# 使用drop_duplicates()方法，默认会基于所有列去除重复行
df_no_duplicates = df.drop_duplicates()

# 如果你想查看清洗后的数据
print(df_no_duplicates)

# 如果你想把清洗后的数据保存到新的CSV文件中
df_no_duplicates.to_csv('cleaned_winequality-red.csv', index=False)

print("数据清洗完成，已保存到cleaned_winequality-red.csv文件中。")