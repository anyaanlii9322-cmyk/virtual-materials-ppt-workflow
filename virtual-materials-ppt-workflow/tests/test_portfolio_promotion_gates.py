import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]


class PortfolioPromotionGateTest(unittest.TestCase):
    def test_annual_schedule_precedes_execution_and_notes_require_promotion(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references" / "end-to-end-workflow.md").read_text(encoding="utf-8")
        planning = (ROOT / "references" / "portfolio-and-promotion-planning.md").read_text(encoding="utf-8")

        self.assertLess(skill.index("2-课件全年排期"), skill.index("1-执行计划"))
        self.assertIn("年度选题门", workflow)
        self.assertIn("推广计划门", workflow)
        self.assertIn("计划篇数是该批次总量", planning)
        self.assertIn("15-笔记固定模板库", planning)

    def test_table_mapping_matches_current_fifteen_table_base(self):
        mapping = (ROOT / "references" / "project-execution-library.md").read_text(encoding="utf-8")
        for table in [
            "2-课件全年排期",
            "13-笔记制作与发布",
            "14-笔记推广时间计划",
            "15-笔记固定模板库",
        ]:
            self.assertIn(table, mapping)


if __name__ == "__main__":
    unittest.main()
