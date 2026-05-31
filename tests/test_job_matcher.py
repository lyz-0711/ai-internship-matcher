import unittest

from job_matcher import Job, extract_skills, rank_jobs


class JobMatcherTests(unittest.TestCase):
    def test_extract_skills_handles_aliases(self):
        text = "熟悉 Python，做过 LLM / RAG 项目，了解向量数据库和 Prompt Engineering。"

        self.assertLessEqual({"python", "大模型", "rag", "prompt"}, extract_skills(text))

    def test_rank_jobs_prefers_matching_ai_app_role(self):
        resume = "Python Git RAG Prompt 大模型 数据处理"
        jobs = [
            Job("A", "AI应用开发实习生", "上海", "做RAG知识库", "Python Git RAG Prompt"),
            Job("B", "视觉算法实习生", "上海", "目标检测", "PyTorch OpenCV 深度学习"),
        ]

        results = rank_jobs(resume, jobs)

        self.assertEqual("A", results[0]["company"])


if __name__ == "__main__":
    unittest.main()
