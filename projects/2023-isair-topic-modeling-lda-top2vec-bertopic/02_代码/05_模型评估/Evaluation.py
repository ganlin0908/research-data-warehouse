from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn import metrics
from sklearn.metrics import silhouette_score
from sklearn.metrics import  davies_bouldin_score

import pandas as pd
import matplotlib.pyplot as plt

def get_score(chinese_data):
    """
    得到不同数据的多个指标评分
    """
    #删除文前后的空字符
    documents_chinese=[str(i).strip() for i in chinese_data['文本内容'].tolist()]

    # 将文本转换为数值特征向量
    vectorizer = TfidfVectorizer()# 使用 TfidfVectorizer 将文档转换为数值特征向量
    X = vectorizer.fit_transform(documents_chinese)

    #计算各模型的轮廓系数
    result={}
    for model_name in chinese_data.columns[1:]:
        model_label=chinese_data[model_name].values-chinese_data[model_name].min()#将标签中的负数转化为非负数
        print('\n',model_name,'标签集合：',set(model_label))

        # 三种评估指标
        score = silhouette_score(X, model_label)
        ch_score = metrics.calinski_harabasz_score(X.toarray(), model_label)
        db_score = davies_bouldin_score(X.toarray(), model_label)
        print(f'评估结果：\n轮廓系数={score},\nCalinski-Harabasz指数={ch_score},\nDavies-Bouldin指数={db_score}')
        result[model_name]=[score,ch_score,db_score]
    return pd.DataFrame(result,index=['轮廓系数','Calinski-Harabasz指数','Davies-Bouldin指数'])

#读取数据
chinese_data=pd.read_excel('./Chinese.xlsx',index_col=0)
english_data=pd.read_excel('./English.xlsx',index_col=0)

#计算评分
chinese_score=get_score(chinese_data)
english_score=get_score(english_data)

#保存数据
chinese_score.to_csv('./chinese_score.csv',encoding='utf_8_sig')
english_score.to_csv('./english_score.csv',encoding='utf_8_sig')