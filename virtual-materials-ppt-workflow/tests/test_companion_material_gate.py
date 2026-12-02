import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]


class CompanionMaterialGateTest(unittest.TestCase):
    def test_editable_ppt_stages_precede_companion_materials(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references" / "end-to-end-workflow.md").read_text(encoding="utf-8")
        reference = ROOT / "references" / "companion-materials-workflow.md"

        self.assertTrue(reference.is_file())
        self.assertIn("PPT 图片与内容定稿", skill)
        self.assertIn("无字背景版图片", skill)
        self.assertIn("可编辑文字", skill)
        self.assertIn("禁止按批次另存独立PPTX", skill)
        self.assertIn("配套资料拓展", skill)
        self.assertIn("不得开始配套资料正文", skill)
        stages = workflow[workflow.index("### 8. PPT 页面图片与内容定稿"):workflow.index("### 11. 配套资料制作", workflow.index("### 8. PPT 页面图片与内容定稿"))]
        self.assertLess(stages.index("### 8. PPT 页面图片与内容定稿"), stages.index("### 9. 无字背景版图片"))
        self.assertLess(stages.index("无字背景版图片"), stages.index("背景版 PPTX"))
        self.assertLess(stages.index("背景版 PPTX"), stages.index("可编辑文字叠加"))
        self.assertLess(stages.index("可编辑文字叠加"), workflow.index("### 11. 配套资料制作"))
        self.assertLess(workflow.index("### 11. 配套资料制作"), workflow.index("### 12. 商品包装"))

    def test_companion_reference_defines_traceability_and_change_control(self):
        content = (ROOT / "references" / "companion-materials-workflow.md").read_text(encoding="utf-8")
        for term in [
            "前置门槛",
            "内容锁定",
            "页码映射",
            "教案",
            "逐字稿",
            "流程表",
            "通知模板",
            "Q&A",
            "反馈表",
            "变更控制",
            "一致性验收",
        ]:
            self.assertIn(term, content)


if __name__ == "__main__":
    unittest.main()
