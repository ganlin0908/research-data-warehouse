> 数据仓说明：本目录按原项目的方法与完整工程结构入库。`05_参考文献` 未上传。两个 BERTopic 模型文件超过 GitHub 普通文件上限，使用 Git LFS 保存。`04_结果与图表\02_评估指标\轮廓系数` 目录在源文件夹中为空。
# ISAIR 2023 论文：LDA / Top2Vec / BERTopic 主题建模方法对比 —— 资料总目录

> 整理日期：2026-12-20
> 整理方式：从本机 5 处零散的原始位置**复制**汇总到此目录，原文件全部保留（未移动、未删除、未改名）。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 标题 | Experimental Comparison of Three Topic Modeling Methods with LDA, Top2Vec and BERTopic |
| 中文题 | 基于 LDA、Top2Vec 与 BERTopic 的三种主题建模方法实验对比 |
| 作者 | Lin Gan, Tao Yang, **Yifan Huang**, Boxiong Yang, Yami Yanwen Luo, Lui Wing Cheung Richard, Dabo Guo |
| 会议 | ISAIR 2023（Artificial Intelligence and Robotics），CCIS vol. 1998 |
| 页码 | 376–391，2024-01-04 在线 |
| DOI | https://doi.org/10.1007/978-981-99-9109-9_37 |
| 链接 | https://link.springer.com/chapter/10.1007/978-981-99-9109-9_37 |

详细引用格式、摘要要点见 `01_论文信息\论文信息与引用.md`。

## 目录结构

```
ISAIR2023-主题模型对比论文\
├─ README.md                       ← 本文件
├─ 01_论文信息\                    论文正文 PDF、元信息与引用、信息熵分析手稿
├─ 02_代码\                        全部分析代码，按模型分类
│   ├─ 01_BERTopic\                两个 Jupyter Notebook（中/英）
│   ├─ 02_Top2Vec\                 两个 Jupyter Notebook（中/英）
│   ├─ 03_LDA_中文\                 分词、LDA 训练、可视化、停用词表
│   ├─ 04_LDA_英文\                 同上（英文版）
│   └─ 05_模型评估\                 距离/协方差/皮尔逊/轮廓系数/信息熵等评估脚本
├─ 03_数据\                        从原始文本到模型的全链路数据
│   ├─ 01_原始文本\                 微博 #ChatGPT、Twitter #ChatGPT
│   ├─ 02_聚类标签\                 各模型给每条文本打的主题标签
│   ├─ 03_主题词表\                 各模型输出的主题-关键词
│   ├─ 04_评估用数据\               拼接后的标签表、协方差矩阵
│   └─ 05_模型文件\                 训练好的 BERTopic / Top2Vec / LDA 模型
├─ 04_结果与图表\                   出图与指标
│   ├─ 01_模型可视化\               各模型的图与交互式 HTML
│   ├─ 02_评估指标\                 主题间距离、协方差、皮尔逊、轮廓系数
│   └─ 03_论文配图\                 论文正文用图（代码片段截图、示意图、散点图）
├─ 06_文献分析_CiteSpace\            CiteSpace 文献计量工程数据
└─ 07_归档备份\                     当时的工程压缩包 LDAtest.zip
```

## 研究流程与文件对应关系

| 步骤 | 做什么 | 对应文件 |
| --- | --- | --- |
| 1 | 采集微博 / Twitter 的 #ChatGPT 话题文本 | `03_数据\01_原始文本\ChineseFromWb.csv`、`EnglishFromTwitter.csv` |
| 2 | 中文清洗与分词（去 @用户、#话题#、【】、停用词，加自定义词典） | `02_代码\03_LDA_中文\JiebaPretreatment.py` + `stopwords.txt`、`reservedwords.txt` |
| 3 | LDA 建模：困惑度 / coherence 扫描主题数，最终取 8 主题 | `02_代码\03_LDA_中文\LDA.py`、`04_LDA_英文\LDA.py` |
| 4 | BERTopic 建模（含 c-TF-IDF、层次聚类、相似度矩阵） | `02_代码\01_BERTopic\BerTopic(chinese/english).ipynb` |
| 5 | Top2Vec 建模 | `02_代码\02_Top2Vec\Top2vec(chinese/english).ipynb` |
| 6 | 每条文本归属哪个主题（打标签） | `02_代码\05_模型评估\Label.py`、`writeLable.py` → `03_数据\02_聚类标签\Lable*.xlsx` |
| 7 | 主题关键词导出与可视化 | `04_结果与图表\01_模型可视化\`（pyLDAvis / BERTopic / Top2Vec 图） |
| 8 | 主题分离度评估（论文的核心论证） | 见下表 |

### 第 8 步：四类评估指标的产出位置

| 指标 | 脚本 | 结果文件 |
| --- | --- | --- |
| 主题间余弦距离 | `02_代码\05_模型评估\ModelsAssess.py` | `04_结果与图表\02_评估指标\ModelsEvaluation\*.txt` |
| 主题相关矩阵（协方差） | `valuation.py`（注释掉的协方差分支） | `02_评估指标\协方差\*.txt`、`03_数据\04_评估用数据\covariance_matrix.xlsx` |
| 皮尔逊相关系数 | `Person.py` | `02_评估指标\皮尔逊\*.txt` |
| 轮廓系数 / CH / DB 指数 | `Evaluation.py` | `02_评估指标\轮廓系数\chinese_score.csv`、`english_score.csv` |
| 信息熵差异 | `information_entropy.py`、`information_entropy_2.py` | 终端输出（论文正文引用） |
| 主题相似度矩阵行列式 / 均值 | `Matrix.py` | 终端输出 |
| 相关系数区间分布 | `statistics.py` | 终端输出 |

## 数据规模

- `ChineseFromWb.csv`：微博 #ChatGPT，**7219 条**，已分词（空格分隔），GB18030 编码，字段名 `notice`
- `EnglishFromTwitter.csv`：Twitter #ChatGPT，已分词（空格分隔），UTF-8，字段名 `notice`
- 三个模型、中英各一套，均按 **8 个主题**输出

## 关键参数（从代码/配图中还原，写论文或复现时可直接引用）

| 模型 | 语言 | 主要参数 |
| --- | --- | --- |
| LDA（gensim） | 中文 / 英文 | `passes=30`，主题数在 1–14 之间扫困惑度与 c_v coherence，最终 8 主题；`random_state=1` |
| Top2Vec | 中文 | `min_count=45`、`speed="deep-learn"`、`workers=16`、`topic_merge_delta=0.7` |
| Top2Vec | 英文 | `min_count=47`、`speed="deep-learn"`、`topic_merge_delta=0.389739` |
| BERTopic | 中文 | `language="chinese (simplified)"`，`embedding_model` 用**搜狗新闻中文词向量**（需另行下载），`calculate_probabilities=True` |
| BERTopic | 英文 | `language="english"`（默认 embedding） |

## 复现提示

1. 运行环境：Python 3.9（原工程用 venv，未纳入本目录，按 `requirements` 自行建环境）。
2. 依赖：`gensim`、`scikit-learn`、`jieba`、`top2vec`、`bertopic`、`pyLDAvis`、`pandas`、`openpyxl`、`wordcloud`。
3. **脚本里的路径是硬编码的**，直接跑会报错，需要改：
   - `ModelsAssess.py` 指向 `E:\hyf37\LDA\Assess\tencent-ailab-embedding-zh-d100-...`（腾讯中文词向量，本机未找到该文件，需另行下载）；
   - `LDA.py`、`Label.py` 等直接读同目录下的数据文件，且不同副本里文件名不一致（`ChineseFromWb.csv`、`wb1.3.csv`、`EnglishFromTwitter.csv`），运行时先把 `03_数据\01_原始文本\` 里的数据拷到脚本同目录并改成对应名字；
   - `Evaluation.py` 读同目录的 `Chinese.xlsx` / `English.xlsx`，对应 `03_数据\04_评估用数据\`。
4. 建议顺序：预处理 → 三模型建模 → 打标签 → 评估脚本。
5. 已训练模型可直接用：`03_数据\05_模型文件\`（BERTopic 两个模型目录、Top2Vec 两个 pkl、gensim LDA 五个文件）。

## 来源清单（原始位置，均已保留）

| 原始路径 | 提供的内容 |
| --- | --- |
| `D:\Desktop\ISAIR2023-chatgpt话题分析\` | 主工程：整理后的代码、数据、结果图、参考文献、CiteSpace、协方差/皮尔逊 |
| `E:\2023Program\LDAtest\` | 后期完整工作副本：训练好的三个模型、全部标签 xlsx、信息熵/矩阵/统计脚本 |
| `E:\2023Program\ClusteringEvaluation\` | 轮廓系数等聚类指标评估（`Evaluation.py` 与两套评分 csv） |
| `C:\Users\38929\Documents\WPS Cloud Files\` | `信息熵.doc` 手稿 |
| `D:\Desktop\研究生复试材料-黄依凡\` | 论文正文 PDF（Springer 排版版） |

## 说明与未纳入项

- **论文正文**放在 `01_论文信息\论文正文PDF\`，是从桌面「研究生复试材料-黄依凡」里翻出来的 Springer 排版版（2024）。本机没有找到投稿用的 Word/LaTeX 源稿。
- 未复制：`venv`、`.idea`、`__pycache__` 等环境与 IDE 缓存。
- 顺带发现但**不属于本论文**、因此没有纳入的项目（如需一并整理请告知）：
  - `E:\2023Program\cmput697` —— CMPUT 697 课程项目，Amazon 评论聚类，方法相近但主题不同；
  - `E:\2024program\PaperLDA` —— 用 LDA 分析知网论文列表，是另一篇论文；
  - `D:\Desktop\论文Depress`、`E:\2023Program\DepressionMultimodalText` —— 社交媒体抑郁症检测，本科毕业论文相关。
