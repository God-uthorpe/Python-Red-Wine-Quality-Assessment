import pandas as pd  
  
# 读取CSV文件  
df = pd.read_csv('winequality-red.csv')  # 替换'your_file.csv'为你的CSV文件名
  
# 打印前几行数据（默认为前5行）  
print(df.head())  
  
# 打印基本信息  
print(df.info())