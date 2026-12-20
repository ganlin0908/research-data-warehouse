import pickle
from top2vec import Top2Vec
import numpy as np
import csv
import openpyxl
import pandas as pd
# 加载模型
with open('Top2vec(chinese)_model.pkl', 'rb') as file:
    model = pickle.load(file)
top2vec = Top2Vec(model)

with open('ChineseFromWb.csv', 'r') as file:
    reader = csv.DictReader(file)
    notice_column = [row['notice'] for row in reader]
print(len(notice_column))
result = []

for item in range(len(notice_column)):
    topic_words, word_scores, topic_scores, topic_ids = top2vec.query_topics(notice_column[item],num_topics=1)
    print(item)
    result.append(topic_ids[0])

# 将列表转换为Pandas DataFrame
df = pd.DataFrame(result)

# 将DataFrame写入新的Excel文件
df.to_excel('test.xlsx', index=False)
