from sklearn.feature_extraction.text import CountVectorizer
import numpy as np

documents = ['nft there pm email book use project called live deep',
             'money articles us are today academic listen poem incredible twitter',
             'book industry follow moment excited company crypto explain design add',
             'book digital live love pm excited impact session nft talk',
             'song word tell llms new_bing answers wrong microsoft software call',
             'thinking system education game won students while teach technology call',
             'medical programming us story quick incredible correct seo ability',
             'explain us security computer moment plan papers generative word podcast'
]

'''
from sklearn.metrics.pairwise import manhattan_distances

# 将文本转换为数值特征
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(documents)

# 计算曼哈顿距离
distances = manhattan_distances(X)

# 打印前5个距离
print("曼哈顿距离为：", distances)
'''

'''
# 分词并转换为数字向量
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(documents)

# 将稀疏矩阵转换为密集矩阵
X_dense = X.todense()

# 计算协方差
covariance_matrix = np.cov(X_dense)

print(covariance_matrix)
'''

# 分词并转换为数字向量
vectorizer = CountVectorizer().fit(documents)
X = vectorizer.transform(documents)

# 将稀疏矩阵转换为密集矩阵
X_dense = X.todense()

# 计算皮尔逊相关系数
correlations = np.corrcoef(X_dense)

print(correlations)