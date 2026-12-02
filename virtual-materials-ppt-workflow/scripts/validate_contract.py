#!/usr/bin/env python3
from pathlib import Path
import sys


ROOT = Path(__file__).parents[1]
REQUIRED_FILES = ["SKILL.md", "agents/openai.yaml", "references/usage-guide.md", "references/end-to-end-workflow.md", "references/project-execution-library.md", "references/portfolio-and-promotion-planning.md", "references/product-ppt-rules.md", "references/content-research-and-audience-calibration.md", "references/companion-materials-workflow.md", "references/note-production-rules.md", "references/account-profiles.md", "references/output-templates.md", "references/p001-case-rules.md", "scripts/create_product_scaffold.py"]
REQUIRED_SKILL_TERMS = ["1→12", "课件全年排期", "笔记推广时间计划", "笔记固定模板库", "内容研究与受众基调确认", "未通过研究门", "PPT 图片与内容定稿", "配套资料拓展", "不得开始配套资料正文", "笔记生产规则", "账号画像", "完成标准"]
REQUIRED_NOTE_TERMS = ["标题规则", "正文规则", "话题标签", "互动引导", "图片序列", "发布与复盘", "3–5", "9项"]


def missing_terms(path, terms):
    content = path.read_text(encoding="utf-8")
    return [term for term in terms if term not in content]


def main():
    errors = [f"missing file: {relative}" for relative in REQUIRED_FILES if not (ROOT / relative).is_file()]
    if not errors:
        errors += [f"SKILL.md missing contract term: {term}" for term in missing_terms(ROOT / "SKILL.md", REQUIRED_SKILL_TERMS)]
        errors += [f"note rules missing contract term: {term}" for term in missing_terms(ROOT / "references/note-production-rules.md", REQUIRED_NOTE_TERMS)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("skill contract valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
