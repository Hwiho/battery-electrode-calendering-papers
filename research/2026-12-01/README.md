# Rollpress AX / DX 연구 기록 — 2026-12-01

현재 기준은 **서로 다른 롤 세트 3개를 순서대로 통과하는 구조**입니다. 같은 장비 3회 통과·롤 원통 총 3개라는 이전 해석은 폐기했습니다. 시트/연속 이송, 분말 투입, 세트별 독립 제어와 센서 설치는 현장 확인 사항입니다.

## 최신 결과부터 보기

- [카드뉴스 PDF · 12장](rollpress-dx-3sets-v2/Rollpress_DX_3sets_v2.pdf)
- [카드뉴스 전체 묶음 ZIP](rollpress-dx-3sets-v2/Rollpress_DX_3sets_v2_package.zip)
- [개별 카드 PNG](rollpress-dx-3sets-v2/cards)
- [기록 설계 124개 항목](rollpress-dx-3sets-v2/RECORD_PLAN_v2.txt) · [연결용 JSON](rollpress-dx-3sets-v2/RECORD_PLAN_v2.json)
- [논문 74편의 근거·확인 위치·적용 한계](rollpress-dx-3sets-v2/review/ALL_PAPERS_REVIEW.txt)
- [독립 비판 14건의 최종 수정 판정](rollpress-dx-3sets-v2/review/devils_advocate_final.txt)
- [진행 기록](rollpress-dx-3sets-v2/PROGRESS_LOG.txt) · [디자인 참고와 라이선스](rollpress-dx-3sets-v2/DESIGN_REFERENCES.txt)

![최신 카드뉴스 미리보기](rollpress-dx-3sets-v2/preview.png)

GitHub에서는 PDF·PNG·TXT·JSON으로 열람할 수 있습니다. HTML은 저장소나 ZIP을 내려받아 `rollpress-dx-3sets-v2/index.html`을 브라우저에서 여세요. 웹사이트 공개 배포는 하지 않았습니다.

## 확인한 범위와 남은 일

- 문헌 목록 138편 중 확보 PDF 74편을 **기록 변수 중심으로 표적 검토**했습니다. 전체 추출 텍스트를 탐색하고 초록·방법·관련 결과를 확인했으며 모든 문장·도표·수치의 전수 검증은 아닙니다.
- 1,094쪽은 확보 PDF의 총 쪽수입니다. 원문 미보유 64편은 본문 근거로 쓰지 않았습니다.
- 소재·공정·가압 방식이 다른 연구의 최적 수치를 이 설비의 운전 기준으로 전용하지 않았습니다. P053은 OCR 문맥 확인 수준입니다.
- 124개는 **기록 설계 항목**이며 124개 센서나 매 샘플 124칸 수기 입력을 뜻하지 않습니다. 최초 등록·자동 저장·대표 샘플 측정을 구분했습니다.
- 독립 비판 14건은 문서 설계 범위에서 수정 반영을 확인했습니다. 실제 설비 연결, 계측 정확도, 공정 효과, 모델 성능의 검증 완료를 뜻하지 않습니다.
- 다음 단계는 세트별 제어·신호 목록·센서 위치·시간/위치 정합을 확인하고 항목별 수집 방법·빈도·담당을 지정하는 일입니다.

## 이전 분석 및 버전

- [자료 접근·무결성 검토와 로드맵 연결 계획](access-audit)
- [기존 분석 추출 자료](../../extraction_kit) · [당시 인계 안내](../../CLOUD_HANDOFF.txt)
- [이전 기록 설계 v1](archive/record-design-v1) · [이전 카드뉴스 v1](archive/cardnews-v1)

이전 버전과 인계 안내는 **당시 상태를 보존한 기록**입니다. 현재 3세트 구성과 변수 설계는 위 v2를 기준으로 보세요. 기존 추출 항목 사전 162개와 v2 기록 설계 124개는 목적·단위가 다른 목록이므로 단순 개수 비교로 대체 여부를 판단하지 않습니다. 과거 검증 문서의 137편·40 PDF 등의 수치도 현재 현황과 구분해야 합니다.

## 경로·재개·무결성

검토 자료에 남아 있는 `D:/Codex/...`·`C:/...` 경로는 **검토 당시 로컬 출처 이력**이며 클라우드에서 실행할 경로가 아닙니다. 원자료를 보려면 저장소의 `pdfs/`, `extraction_kit/corpus/Pxxx_pages.json`, 이 폴더의 대응 결과 파일을 사용하세요. `work/card_copy_draft.json`의 최종 내용은 `rollpress-dx-3sets-v2/CARD_COPY.json`에 포함되어 있습니다. 저장소와 경로의 해석을 바꾸더라도 과거 검토 내용·해시 기록은 임의로 덮어쓰지 않습니다.

이번 업로드는 로컬 결과를 비공개 GitHub 저장소에 저장한 것입니다. 실제 Cloud 실행 환경에서 저장소·PDF를 열 수 있는지는 별도로 확인해야 합니다. 원본 논문 PDF 74편은 기존 `pdfs/`를 사용하며 중복 복사하지 않았습니다. 브라우저 프로필·인증 정보·큰 임시 렌더링 파일은 포함하지 않았습니다.

`UPLOAD_CONTENTS.json`은 이번에 복사한 결과물의 SHA-256 목록입니다. 최신 v2의 `MANIFEST.json`과 ZIP 내부 결과도 원본과 대조했습니다. 파일 해시를 보존하기 위해 이 날짜의 연구 결과와 기존 분석 인계 자료는 Git 줄바꿈 변환 대상에서 제외했습니다.
