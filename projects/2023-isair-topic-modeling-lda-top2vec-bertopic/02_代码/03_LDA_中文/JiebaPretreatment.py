# -*- coding:utf-8 -*-
import jieba
import re
import csv
import gensim


# 创建停用词列表
def stopwordslist():
    stopwords = [line.strip() for line in open('stopwords.txt', encoding='UTF-8').readlines()]
    return stopwords


def processing(text):
    """
    数据清洗
    """
    """
    text = re.sub("http://.*/", "", text) #去除网址
    """
    text = re.sub("【.+?】", "", text)  # 去除 【xx】 (里面的内容通常都不是用户自己写的)
    text = re.sub(".*?:", "", text)  # 去除微博用户的名字
    text = re.sub("@.+?( |$)", "", text)  # 去除 @xxx (用户名)
    text = re.sub("#.*#", "", text)  # 去除话题引用
    text = re.sub("\n", "", text)
    return text


# 对句子进行中文分词
def seg_depart(sentence):
    jieba.load_userdict('reservedwords.txt')
    sentence_depart = jieba.cut(sentence.strip())
    print(sentence_depart)
    stopwords = stopwordslist()  # 创建一个停用词列表
    outstr = ''  # 输出结果为outstr
    for word in sentence_depart:  # 去停用词
        if word not in stopwords:
            if word != '\t':
                outstr += word
                outstr += " "
    # Build the bigram and trigram models
    bigram = gensim.models.Phrases(outstr, min_count=5, threshold=100)  # higher threshold fewer phrases.
    trigram = gensim.models.Phrases(bigram[outstr], threshold=100)

    # Faster way to get a sentence clubbed as a trigram/bigram
    bigram_mod = gensim.models.phrases.Phraser(bigram)
    trigram_mod = gensim.models.phrases.Phraser(trigram)

    def make_bigrams(texts):
        return [bigram_mod[doc] for doc in texts]

    def make_trigrams(texts):
        return [trigram_mod[bigram_mod[doc]] for doc in texts]

    data_words_bigrams = make_bigrams(outstr)
    print(data_words_bigrams[:1])

    return outstr


# 给出文档路径
filename = "wb.csv"  # 原文档路径
outputs = open("output.csv", 'w', encoding='UTF-8-sig')  # 输出文档路径
with open(filename, 'r', encoding='utf-8-sig', errors='ignore') as csvfile:
    reader = csv.reader(csvfile, delimiter=',', quotechar='"', doublequote=False)
    for line in reader:
        try:
            print(line[0])  # 微博在文档的第三列
            line = processing(line[0])
            line_seg = seg_depart(line)
            print(len(line_seg))
            if len(line_seg)>=30:
                print("result:" + line_seg)
                outputs.write(line_seg + '\n')
        except:
            print('第{0}条数据处理失败'.format(line))
outputs.close()
print("分词成功！！！")