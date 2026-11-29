# SFC 겨울대회 전국 현황 — 관리 지침

권역별 겨울대학생대회·중고생대회 일정·장소·강사·입회비를 보여 주는 정적 사이트.
- 주소: https://hanrimrnf-star.github.io/sfc-winter/ (GitHub Pages, `main` 브랜치 루트)
- 관리 요청자: 대학청년사역부 최 간사님. 호칭은 "간사님".
- 대학청년사역부 홈페이지(sfc-movement.github.io/cyam)의 '각 U별 대학생대회' 메뉴가 이 사이트로 연결된다.
- 디자인: 캠퍼스 찾기(campus.sfc.or.kr)와 같은 문법 — 남색·청록, 한쪽은 둥글고 반대쪽은 사선, 같은 지도.

## 파일 구조 — 루트 .html 은 직접 고치지 않는다

| 파일 | 역할 |
|---|---|
| `src/univ.json` | **대학생대회 데이터** (→ index.html) |
| `src/youth.json` | **중고생대회 데이터** (→ youth.html) |
| `src/template.html` | 두 현황 페이지 공통 화면·동작 |
| `src/request.html`, `src/request.css` | 수정요청 페이지. 대회명 목록은 두 json에서 자동으로 채움 |
| `src/site.css` | 전체 스타일 |
| `src/assets/` | 지도(map.jpg, 캠퍼스 찾기와 같은 것), 로고 SVG |
| `edit-request.js` | 수정요청 ↔ 구글폼 연결 설정, 수정요청 버튼 동작 |
| `build.py` | 위 파일을 합쳐 루트 `index.html`·`youth.html`·`request.html` 생성 + 데이터 검사 |

작업 순서: `src/` 수정 → `python3 build.py` → 경고 확인 → 브라우저(390px·1440px) 확인 → 커밋·푸시(1~2분 뒤 반영).

## 대회 데이터 형식

```json
{ "id": "chung", "short": "충청U", "region": "충청U 겨울대학생대회",
  "date": "2026.12.28–31", "place": "천안 고려신학대학원", "speaker": "…",
  "special": "—", "fee": "선입회 13만원 / 당일입회 14만원", "staff": "조유강 간사",
  "instagram": [{"label": "충청U", "handle": "chu_sfc"}],
  "x": 44.0, "y": 45.0, "dir": "l" }
```
- 모르는 값은 `"미정"`. 입회비가 정확히 `"미정"`이면 '입회비 미정'으로 분류된다.
- `special`(특강)은 대학생대회에만. 없으면 `"—"` (카드에서 줄이 빠짐).
- `x`·`y`는 지도 위 위치(%), `dir`은 이름표 방향(u·d·l·r). 중고생대회 지도는 점만 찍고 고르면 이름이 뜬다.
- 인스타 `handle`은 아이디만 (@, URL 없이). 계정이 없음을 적어 두려면 `"ig_note"`.

## 합의된 원칙

- ✎·◎·↑ 같은 유니코드 기호, 제목 위 작은 머리글, 제작 메모 같은 'AI 티' 나는 요소는 쓰지 않는다.
