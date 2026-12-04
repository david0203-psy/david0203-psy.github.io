#!/usr/bin/env python3
"""al-folio 템플릿으로 만든 david0203-psy.github.io 저장소에 한 번 실행합니다.

1. _config.yml의 사이트 정보·논문 저자 강조·파비콘을 바꿉니다(그 외 설정은 그대로).
2. 템플릿 예시 콘텐츠(아인슈타인 소개, 예시 블로그·프로젝트·뉴스·책·강의, 예시 사진)를 지웁니다.
사용법: python tools/apply_setup.py   (저장소 루트에서)
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CONFIG = {
    "title": "Chul-Hyun Cho",
    "first_name": "Chul-Hyun",
    "middle_name": "",
    "last_name": "Cho",
    "keywords": "digital psychiatry, digital phenotyping, sleep, circadian rhythm, digital therapeutics, Korea University",
    "lang": "en",
    "icon": "dcsp-icon.png",
    "apple_touch_icon": "dcsp-icon.png",
    "url": "https://david0203-psy.github.io",
    "baseurl": "",
    "last_updated": "true",
    "max_author_limit": "6",
}
BLOCKS = {
    "description": "> \n  Chul-Hyun Cho, M.D., Ph.D. Psychiatrist and professor at Korea University College of Medicine. Digital psychiatry, digital phenotyping, sleep and circadian rhythms, and digital therapeutics.",
    "contact_note": "> \n  E-mail is the best way to reach me. For lab matters, please write to dcs.psychiatry.lab@gmail.com.",
    "footer_text": "> \n  Powered by <a href=\"https://jekyllrb.com/\" target=\"_blank\">Jekyll</a> with <a href=\"https://github.com/alshedivat/al-folio\">al-folio</a> theme. Hosted by <a href=\"https://pages.github.com/\" target=\"_blank\">GitHub Pages</a>.",
}
SCHOLAR = "  last_name: [Cho]\n  first_name: [Chul-Hyun, C.-H., C. H.]\n"

REMOVE = [
    "_pages/about_einstein.md", "_pages/blog.md", "_pages/books.md", "_pages/projects.md", "_pages/teaching.md",
    "_pages/repositories.md", "_pages/dropdown.md", "_pages/plugins.md", "_pages/profiles.md", "_pages/news.md",
    "_posts", "_projects", "_books", "_teachings", "_news/announcement_1.md", "_news/announcement_2.md",
    "_news/announcement_3.md", "assets/img/prof_pic.jpg", "assets/img/prof_pic_color.png", "assets/pdf/example_pdf.pdf", "assets/jupyter", "assets/plotly",
]


def set_key(text, key, value):
    pat = re.compile(rf"^{re.escape(key)}:.*$", re.M)
    if not pat.search(text):
        raise SystemExit(f"_config.yml에서 '{key}' 키를 찾지 못했습니다. 템플릿 구조를 확인하세요.")
    return pat.sub(lambda m: f"{key}: {value}", text, count=1)


def set_block(text, key, value):
    pat = re.compile(rf"^{key}:\s*>.*?(?=^\S)", re.M | re.S)
    if not pat.search(text):
        raise SystemExit(f"_config.yml에서 '{key}' 블록을 찾지 못했습니다.")
    return pat.sub(lambda m: f"{key}: {value}\n", text, count=1)


def main():
    cfg = ROOT / "_config.yml"
    t = cfg.read_text()
    for k, v in CONFIG.items():
        t = set_key(t, k, v)
    for k, v in BLOCKS.items():
        t = set_block(t, k, v)
    t = re.sub(r"^  last_name: \[.*?\]\n  first_name: \[.*?\]\n", SCHOLAR, t, count=1, flags=re.M)
    cfg.write_text(t)
    for p in REMOVE:
        q = ROOT / p
        if q.is_dir():
            shutil.rmtree(q)
        elif q.exists():
            q.unlink()
    print("done. 남은 작업: python ../research-hub/tools/export_site.py . 로 CV·논문 목록을 넣고, bundle exec jekyll serve로 확인")


if __name__ == "__main__":
    main()
