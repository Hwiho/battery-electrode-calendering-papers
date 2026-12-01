Rollpress AX 문헌 추출 자료 — 2026-12-01 원문 분석 반영

먼저 보기: 상위 폴더 ANALYSIS_2026-12-01.html — 새 원문34편의 핵심·현장 기록·로드맵 적용·수치 보류
START_HERE.html: 전체 문헌·162항목·원문 근거·본문 검색
Rollpress_AX_Extraction.xlsx: 추출현황·추출항목·원문근거·AX적용·분야점검·직접다운로드 6개 시트

현재 상태
- 문헌 138편 / PDF 74편·1094쪽 / 미확보 64편.
- 사용자가 Downloads에 제공한 PDF34편(409쪽)을 원본 보존·DOI/해시 대조 후 추가.
- 기존 목록33편과 인접 Ag–C 전고체 셀 문헌P138 1편. 원본 Downloads 파일은 그대로 보존.
- 이번 원문 핵심 근거 595건; 전체 원문 근거 1095건 + 과거 검색 색인 후보12건 = 1107건.
- 근거가 있는 문헌 45편. 162항목·전문·모든 표/그림·SI 전수 검증 완료는0편.
- P001/P017/P022/P018도 이제 로컬 원문 확보. P018 과거12개 색인 후보는 역사적 출처로 보존하고 새 D계열 전문 근거를 우선 사용.
- P053은16쪽 OCR; P060은 숨은 중복 텍스트층이 있어 검색 후 PDF 화면 확인 필요.
- 시각 대조된 선택 표/그림과 추가 검수가 필요한 본문·모델·수치의 상태를 구분.

자료 구조
paper_packets/: 논문별 출처·소재·조건·근거·적용 제안·162항목 검토 상태
corpus/: 원문 PDF 페이지별 텍스트와 검색 품질 주의
schemas/: 표준 구조
 data/field_dictionary.json: 162개 항목 사전
 data/observations.json: 전체 원문 근거와 과거 후보; 중복 인용은 독립 실험으로 합산하지 않음
 data/applications.json: 문헌 근거와 분리한 자체 AX 적용 제안
 data/evidence_index.json: 검색·엑셀 표시용 근거
 data/download_batch_summaries.json: 이번34편 논문별 핵심·한계·AX 제안
 data/download_batch_raw_observations.json: 이번 원표현 보존
 data/user_download_manifest.json: 원본 파일명·페이지·해시(로컬 출처 기록)
 data/P064_defect_matrix.json: PDF6쪽 Table1의 결함–후속 공정 DMM(전문가 서열 척도, 확률 아님)
 data/P053_experiment_matrix.json: PDF4쪽 Table1의18조건 설계

미검토·미보고·해당없음·판독불가·모호함을 구분합니다. 원문 사실과 AX 적용 제안은 별도입니다.
선하중/총힘/접촉압/유압/조립압/운전압을 구분하고 임의 단위 보정과 결측값0 대체를 하지 않습니다.
문헌의 최적값·모델 합성자료·실측 전극·실측 셀·자체 예측값을 같은 학습 정답으로 합치지 않습니다.
EXTRACTION_PROTOCOL.txt 및 EXTRACTION_PROMPT.txt는 반복 추출 기준입니다.
validate_extractions.py는 구조·출처·페이지·조건·완료 조건을 검사하며 과학적 검토를 대신하지 않습니다.
HTML과 엑셀은 JSON의 검토용 스냅샷입니다. 엑셀 편집이 원본 JSON에 자동 동기화되지 않습니다.
폴더 이동 시 PDF 링크 보존을 위해 roll_press_library 전체를 함께 이동하세요.
