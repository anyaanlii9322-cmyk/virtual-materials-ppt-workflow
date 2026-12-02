import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]


class ResearchGateTest(unittest.TestCase):
    def test_skill_requires_research_gate_before_outline(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references" / "end-to-end-workflow.md").read_text(encoding="utf-8")
        research = ROOT / "references" / "content-research-and-audience-calibration.md"

        self.assertTrue(research.is_file())
        self.assertIn("内容研究与受众基调确认", skill)
        self.assertIn("未通过研究门", skill)
        self.assertIn("用户确认", skill)
        self.assertIn("研究门", workflow)

    def test_research_reference_contains_evidence_and_age_contracts(self):
        content = (ROOT / "references" / "content-research-and-audience-calibration.md").read_text(encoding="utf-8")
        required = [
            "证据等级",
            "同类 PPT",
            "来源台账",
            "幼儿",
            "小学低年级",
            "小学高年级",
            "初中",
            "高中",
            "基调锁定",
            "事实核查",
        ]
        for term in required:
            self.assertIn(term, content)


if __name__ == "__main__":
    unittest.main()
