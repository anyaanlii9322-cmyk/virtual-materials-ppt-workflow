import subprocess
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "create_product_scaffold.py"


class ScaffoldTest(unittest.TestCase):
    def test_creates_complete_reusable_product_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                ["python3", str(SCRIPT), "P099", "测试主题", "--root", tmp],
                check=True,
                capture_output=True,
                text=True,
            )
            product = Path(tmp) / "P099_测试主题"
            expected = {
                "00_项目简报.md",
                "00A_全年排期定位.md",
                "01_执行计划.md",
                "02_内容研究与基调确认.md",
                "03_商品资料包.md",
                "04_PPT页纲版本.md",
                "05_PPT主视觉.md",
                "06_PPT逐页画面提示词.md",
                "07_PPT图片与内容定稿.md",
                "08_配套资料拓展.md",
                "09_商品包装.md",
                "10_商品上架检查.md",
                "11_内容发布计划.md",
                "11A_笔记推广时间计划.md",
                "11B_笔记模板引用.md",
                "12_笔记制作与发布.md",
            }
            self.assertEqual(expected, {p.name for p in product.glob("*.md")})
            self.assertIn("P099_测试主题", result.stdout)
            self.assertIn("排期编号", (product / "00A_全年排期定位.md").read_text())
            research = (product / "02_内容研究与基调确认.md").read_text()
            self.assertIn("权威依据", research)
            self.assertIn("基调确认", research)
            visual = (product / "05_PPT主视觉.md").read_text()
            self.assertIn("核心隐喻", visual)
            self.assertIn("主视觉画面提示词", visual)
            lock = (product / "07_PPT图片与内容定稿.md").read_text()
            self.assertIn("内容锁定", lock)
            self.assertIn("无字背景版图片", lock)
            self.assertIn("可编辑文字叠加", lock)
            companion = (product / "08_配套资料拓展.md").read_text()
            self.assertIn("页码映射", companion)
            self.assertIn("一致性验收", companion)
            self.assertIn("标题备选", (product / "09_商品包装.md").read_text())
            self.assertIn("正文定稿", (product / "12_笔记制作与发布.md").read_text())
            self.assertIn("话题标签", (product / "12_笔记制作与发布.md").read_text())
            self.assertIn("推广批次", (product / "11A_笔记推广时间计划.md").read_text())
            self.assertIn("画面模板", (product / "11B_笔记模板引用.md").read_text())

    def test_refuses_to_overwrite_existing_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            product = Path(tmp) / "P099_测试主题"
            product.mkdir()
            result = subprocess.run(
                ["python3", str(SCRIPT), "P099", "测试主题", "--root", tmp],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("already exists", result.stderr)


if __name__ == "__main__":
    unittest.main()
