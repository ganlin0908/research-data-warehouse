from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import numpy as np

# 从gensim中导入LDA模型
from gensim.models import LdaModel

# 从gensim.corpora中导入Dictionary
from gensim.corpora import Dictionary

# 定义文本数据
docs = [
    ['nft', 'there', 'pm', 'email', 'book', 'use', 'project', 'called', 'live', 'deep'],
    ['money', 'articles', 'us', 'are', 'today', 'academic', 'listen', 'poem', 'incredible', 'twitter'],
    ['book', 'industry', 'follow', 'moment', 'excited', 'company', 'crypto', 'explain', 'design', 'add'],
    ['book', 'digital', 'live', 'love', 'pm', 'excited', 'impact', 'session', 'nft', 'talk'],
    ['song', 'word', 'tell', 'llms', 'new_bing', 'answers', 'wrong', 'microsoft', 'software', 'call'],
    ['thinking', 'system', 'education', 'game', 'won', 'students', 'while', 'teach', 'technology', 'call'],
    ['medical', 'programming', 'us', 'story', 'quick', 'more', 'incredible', 'correct', 'seo', 'ability'],
    ['explain', 'us', 'security', 'computer', 'moment', 'plan', 'papers', 'generative', 'word', 'podcast']
]

# 创建词典
dictionary = Dictionary(docs)

# 创建语料库
corpus = [dictionary.doc2bow(doc) for doc in docs]

# 训练LDA模型
lda_model = LdaModel(corpus, num_topics=8, id2word=dictionary)

lda_model[corpus]
# 使用t-SNE进行降维
from sklearn.manifold import TSNE
X = corpus.values
tsne = TSNE(n_components=8, random_state=0)
X_tsne = tsne.fit_transform(X)

# 使用KMeans进行聚类
kmeans = KMeans(n_clusters=8).fit(X_tsne)

# 计算轮廓系数
from sklearn.metrics import silhouette_score
silhouette = silhouette_score(X_tsne, kmeans.labels_)
print("Silhouette score: ", silhouette)