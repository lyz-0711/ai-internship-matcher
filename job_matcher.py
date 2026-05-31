from __future__ import annotations

import argparse
import csv
import math
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


SKILL_ALIASES = {
    "python": ["python", "py"],
    "pytorch": ["pytorch", "torch"],
    "机器学习": ["机器学习", "machine learning", "ml"],
    "深度学习": ["深度学习", "deep learning", "dl"],
    "大模型": ["大模型", "llm", "gpt", "qwen", "deepseek", "transformer"],
    "rag": ["rag", "检索增强", "向量数据库", "embedding"],
    "nlp": ["nlp", "自然语言", "文本处理", "信息抽取"],
    "数据处理": ["数据处理", "数据清洗", "数据分析", "pandas"],
    "算法": ["算法", "数据结构", "leetcode"],
    "prompt": ["prompt", "提示词", "prompt engineering"],
    "ai工作流": ["coze", "dify", "工作流", "智能体", "agent"],
    "git": ["git", "github"],
    "streamlit": ["streamlit"],
    "微信小程序": ["微信小程序", "小程序"],
    "物联网": ["物联网", "单片机", "嵌入式", "传感器"],
}


@dataclass
class Job:
    company: str
    title: str
    location: str
    description: str
    requirements: str

    @property
    def text(self) -> str:
        return " ".join([self.title, self.description, self.requirements])


def tokenize(text: str) -> list[str]:
    text = text.lower()
    latin = re.findall(r"[a-z0-9+#.]{2,}", text)
    chinese = re.findall(r"[\u4e00-\u9fff]{2,}", text)
    chinese_grams: list[str] = []
    for chunk in chinese:
        chinese_grams.extend(chunk[i : i + 2] for i in range(len(chunk) - 1))
        chinese_grams.extend(chunk[i : i + 3] for i in range(len(chunk) - 2))
    return latin + chinese_grams


def tfidf_vectors(texts: list[str]) -> list[dict[str, float]]:
    tokenized = [tokenize(text) for text in texts]
    doc_count = len(tokenized)
    df = Counter(token for tokens in tokenized for token in set(tokens))

    vectors: list[dict[str, float]] = []
    for tokens in tokenized:
        tf = Counter(tokens)
        total = max(len(tokens), 1)
        vector = {
            token: (count / total) * (math.log((doc_count + 1) / (df[token] + 1)) + 1)
            for token, count in tf.items()
        }
        vectors.append(vector)
    return vectors


def cosine(left: dict[str, float], right: dict[str, float]) -> float:
    common = set(left) & set(right)
    dot = sum(left[token] * right[token] for token in common)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if not left_norm or not right_norm:
        return 0.0
    return dot / (left_norm * right_norm)


def extract_skills(text: str) -> set[str]:
    lowered = text.lower()
    skills = set()
    for skill, aliases in SKILL_ALIASES.items():
        if any(alias in lowered for alias in aliases):
            skills.add(skill)
    return skills


def load_jobs(path: Path) -> list[Job]:
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return [
            Job(
                company=row["company"],
                title=row["title"],
                location=row["location"],
                description=row["description"],
                requirements=row["requirements"],
            )
            for row in reader
        ]


def rank_jobs(resume_text: str, jobs: list[Job]) -> list[dict[str, object]]:
    corpus = [resume_text] + [job.text for job in jobs]
    vectors = tfidf_vectors(corpus)
    resume_vector = vectors[0]
    resume_skills = extract_skills(resume_text)

    results = []
    for job, vector in zip(jobs, vectors[1:]):
        job_skills = extract_skills(job.text)
        matched = sorted(resume_skills & job_skills)
        missing = sorted(job_skills - resume_skills)
        semantic_score = cosine(resume_vector, vector)
        skill_score = len(matched) / max(len(job_skills), 1)
        final_score = round((semantic_score * 0.65 + skill_score * 0.35) * 100, 1)
        results.append(
            {
                "company": job.company,
                "title": job.title,
                "location": job.location,
                "score": final_score,
                "matched_skills": matched,
                "missing_skills": missing,
            }
        )

    return sorted(results, key=lambda item: item["score"], reverse=True)


def format_results(results: list[dict[str, object]], limit: int) -> str:
    lines = ["# AI Internship Match Report", ""]
    for index, item in enumerate(results[:limit], start=1):
        matched = ", ".join(item["matched_skills"]) or "暂无明显匹配技能"
        missing = ", ".join(item["missing_skills"]) or "暂无明显缺口"
        lines.extend(
            [
                f"## {index}. {item['company']} - {item['title']}",
                f"- 地点：{item['location']}",
                f"- 匹配分：{item['score']}",
                f"- 已匹配：{matched}",
                f"- 建议补强：{missing}",
                "",
            ]
        )
    return "\n".join(lines)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Rank Shanghai AI internships against a resume.")
    parser.add_argument("--resume", type=Path, default=Path("sample_resume.txt"))
    parser.add_argument("--jobs", type=Path, default=Path("sample_jobs.csv"))
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()

    resume_text = args.resume.read_text(encoding="utf-8")
    jobs = load_jobs(args.jobs)
    print(format_results(rank_jobs(resume_text, jobs), args.limit))


if __name__ == "__main__":
    main()
