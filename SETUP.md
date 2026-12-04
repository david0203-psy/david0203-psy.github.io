# david0203-psy.github.io 설정 순서

1. https://github.com/alshedivat/al-folio 에서 **Use this template → Create a new repository**
   - 이름: `david0203-psy.github.io`, Public
2. 이 폴더의 파일을 새 저장소 루트에 그대로 덮어씁니다.
3. 저장소 루트에서 `python tools/apply_setup.py` 실행 (사이트 정보 설정, 템플릿 예시 콘텐츠 삭제)
4. research-hub에서 `python tools/export_site.py <이 저장소 경로>` 실행 (공개용 CV·PDF·논문 목록)
5. Settings → Pages → Source: **GitHub Actions** (al-folio의 deploy 워크플로가 배포)
6. 사진이 준비되면 `assets/img/`에 넣고 `_pages/about.md`의 `image:`를 바꿉니다.

구성원 명단은 `_data/lab.yml`에서 `show: true`인 사람만 보입니다.
