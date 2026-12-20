import numpy as np
import gensim
from gensim.models.word2vec import Word2Vec
from gensim.test.utils import common_texts
# 假设有八个词语列表，每组包含十个词语
word_lists = [
    ['nft', 'there', 'pm', 'email', 'book', 'use', 'project', 'called', 'live', 'deep'],
    ['money', 'articles', 'us', 'are', 'today', 'academic', 'listen', 'poem', 'incredible', 'twitter'],
    ['book', 'industry', 'follow', 'moment', 'excited', 'company', 'crypto', 'explain', 'design', 'add'],
    ['book', 'digital', 'live', 'love', 'pm', 'excited', 'impact', 'session', 'nft', 'talk'],
    ['song', 'word', 'tell', 'llms', 'new_bing', 'answers', 'wrong', 'microsoft', 'software', 'call'],
    ['thinking', 'system', 'education', 'game', 'won', 'students', 'while', 'teach', 'technology', 'call'],
    ['medical', 'programming', 'us', 'story', 'quick', 'more', 'incredible', 'correct', 'seo', 'ability'],
    ['explain', 'us', 'security', 'computer', 'moment', 'plan', 'papers', 'generative', 'word', 'podcast']

]

# 加载预训练的Word2Vec模型
#word2vec_model = Word2Vec(sentences=common_texts, size=100, window=5, min_count=1, workers=16)
# tencent 预训练的词向量文件路径
vec_path = "E:\\hyf37\\LDA\\Assess\\tencent-ailab-embedding-zh-d100-v0.2.0-s\\tencent-ailab-embedding-zh-d100-v0.2.0-s.txt"
# 加载词向量文件
word2vec_model = gensim.models.KeyedVectors.load_word2vec_format(vec_path, binary=False)


# 定义一个函数来获取词语的词向量
def get_word_vector(word):
    if word in word2vec_model.wv.vocab:
        return word2vec_model.wv[word]
    else:
        return np.zeros(word2vec_model.vector_size)  # 未登录词的向量设为0向量

# 定义一个函数来计算主题向量
def calculate_topic_vector(word_list):
    topic_vector = np.zeros(word2vec_model.vector_size)  # 初始化主题向量为0向量
    total_weight = 0

    for word in word_list:
        word_vector = get_word_vector(word)
        weight = 1.0  # 可以根据需要自定义权重
        topic_vector += weight * word_vector
        total_weight += weight

    # 如果有权重，则进行归一化处理
    if total_weight > 0:
        topic_vector /= total_weight

    return topic_vector

# 计算每组词语列表的十个主题向量
topic_vectors = []
for word_list in word_lists:
    topic_vector = calculate_topic_vector(word_list)
    topic_vectors.append(topic_vector)

# 计算每个主题两两之间的主题间距离
num_topics = len(topic_vectors)
topic_distances = np.zeros((num_topics, num_topics))

for i in range(num_topics):
    for j in range(i+1, num_topics):
        # 使用余弦相似度的补来计算主题间距离
        similarity = np.dot(topic_vectors[i], topic_vectors[j]) / (np.linalg.norm(topic_vectors[i]) * np.linalg.norm(topic_vectors[j]))
        distance = 1 - similarity
        topic_distances[i, j] = distance
        topic_distances[j, i] = distance

# 输出结果
min=topic_distances[1, 1]
max=topic_distances[0, 0]
sum=0
count=0
for i in range(num_topics):
    for j in range(i+1, num_topics):
        print(f"主题 {i+1} 和主题 {j+1} 之间的距离：{topic_distances[i, j]}")
        if topic_distances[i, j] <= min :
            min = topic_distances[i, j]
        if topic_distances[i, j] >= max :
            max = topic_distances[i, j]
        sum+=topic_distances[i, j]
        count+=1

print(f"Minimun distance between topics is {min} Maximun distance between topics is {max} Average distance between topics is {sum/count}")
