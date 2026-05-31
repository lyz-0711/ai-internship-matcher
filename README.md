# AI Internship Matcher

一个面向上海 AI 实习投递的轻量中文岗位匹配项目。它读取简历文本和岗位 CSV，用 TF-IDF、余弦相似度和技能词典计算匹配分，并解释已匹配技能与技能缺口。

## 为什么做这个项目

大一学生投 AI 实习时，最缺的是可讲清楚的项目经历。这个项目贴近真实求职场景，能展示：

- Python 文件处理与命令行工具开发
- 中文文本特征抽取和相似度计算
- 岗位要求分析、技能缺口解释
- 面向真实问题做小型 AI/NLP 应用的能力

## 运行方式

```bash
python job_matcher.py --resume sample_resume.txt --jobs sample_jobs.csv --limit 5
```

## 示例输出

程序会生成类似下面的排名：

```text
1. 创业公司 - AI应用开发实习生
匹配分：...
已匹配：python, git, rag, prompt
建议补强：streamlit
```

## 可以继续升级的方向

- 增加 Streamlit 页面，做成可交互网页
- 接入 Embedding 模型，提升语义匹配效果
- 自动读取 Boss 直聘/牛客/公司官网岗位信息
- 增加一键生成针对岗位的简历项目描述
