# 信息熵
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

import math
from collections import Counter


def entropy(word, corpus):
    count = corpus[word]
    total = len(corpus)
    p = count / total
    return -p * math.log2(p)


def avg_entropy(words, corpus):
    entropies = [entropy(word, corpus) for word in words]
    return sum(entropies) / len(entropies)


def similarity(set1, set2, corpus):
    return abs(avg_entropy(set1, corpus) - avg_entropy(set2, corpus))


corpus = Counter()
for words in word_lists:
    for word in words:
        corpus[word] += 1

similarities = []
for i in range(len(word_lists)):
    for j in range(i + 1, len(word_lists)):
        sim = similarity(word_lists[i], word_lists[j], corpus)
        similarities.append((i, j, sim))

similarities.sort(key=lambda x: x[2])
print(similarities)