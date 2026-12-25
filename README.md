# 유기화학

하루 20분씩 유기화학을 처음부터 배우는 앱이에요. https://haru-ochem.github.io/ 를 Chrome으로 열고 나 화면의 기록과 앱에서 "앱으로 설치"를 누르면 폰에 설치돼요.

- 공부 기록은 폰 안(localStorage)에만 저장돼요. 주소를 공유해도 사람마다 기록이 따로예요. 로그인, 서버, 비밀번호, API 키가 없어요.
- 설치하면 인터넷 없이도 열려요.
- 원본 폴더에서 다시 만들기: `python3 build.py <원본 폴더> <글꼴.woff2> seed.json 내용 <버전>` 버전 숫자를 올려야 폰이 새 파일을 받아요.

## 파일 구성

| 어디 | 무엇 | 고쳐도 되나 |
| --- | --- | --- |
| 맨 위 폴더 | 폰에서 열리는 앱 | 네. 앱의 기준은 여기 하나예요 |
| `qb/1.js`~`55.js`, `qbn.js`, `ex.js` | 단계별 문제 7,014개(원서 1~31장 문제 2,893개 포함), 써 보는 문제 176개, 개념마다 붙는 예제 365개 | 버전 10에서 `tools/v10`, 13에서 `tools/v13/axial.py`로 다듬음. 고친 뒤 `exopt.py`를 돌려 예제도 맞추기 |
| `vb/1.js`~`55.js`, `vbn.js` | 변형 문제 14,466개와 유형 표 | 직접 고치지 말고 `tools/v10/var`, `tools/v23/vb23.py`로 다시 만들기 |
| `s3/0.js`~`39.js` | 구조 6,900개의 입체 좌표(RDKit ETKDG, MMFF94) | 직접 고치지 않기. 더할 때는 `tools/v10/add3.py` |
| `xy.js` | 구조식 그림 좌표(RDKit). 변형에만 나오는 것은 `vb/` 안에 있음 | 직접 고치지 않기 |
| `les.js`, `ref.js` | 단원별 수업 나눔과 까닭, 표 모음 | 네 |
| `lec/` | 강의 원고. `node lec/mk.mjs`가 `lec.js`로 바꿈 | 네. 설명, 낱말, 이름 퍼즐, 형식 전하 문제는 여기서 고치기 |
| `lec.js`, `db.js` | 만들어진 강의와 구조식 자료(이름은 OPSIN, 좌표는 RDKit) | 직접 고치지 않기 |
| `orgo-v7/` | 문제은행 원본 5,947개와 참고 자료 | 아니요. 원본 그대로 보관 |
| `tools/` | 원본을 검사해 `qb/`로 바꾸는 도구와, 뺀 문제와 이유(`dropped.json`) | 네. 안의 폴더 위치는 작업 컴퓨터 기준 |
| `tools/v9/` | 버전 9에서 문제를 하나씩 읽고 내린 판정(`dec.txt`)과 새로 쓴 문제 527개의 원고(`g/`). `gen.py` 다음에 `build9.py` | 네. 새 문제는 여기서 고치기 |

- 사이트는 `main`에서 바로 열려요. 2026-12-23에 uosmk.github.io/ochem에서 옮겼어요(자산 앱과 주소를 나누려고). 이 조직에는 다른 앱을 올리지 않아요. `orgo-v7/README.md`의 설명과 달라요.
- `orgo-v7/orgo_learning_hub_app.html`은 참고용 시안이에요. 앱에는 쓰지 않아요.
- 검사: `tools/v10/test/dev.py 종류 너비 높이 몫/전체`가 앱의 개발자 모드 길을 따라 화면(scr), 수업(les), 문제(q), 변형(v)을 모두 열어 봐요. `site.py`는 인터넷을 끊고, `mig11.py`는 버전 9 기록을 옮겨 확인해요.
- 버전마다 한 일, 되돌릴 커밋, 자료를 다시 만드는 순서는 `docs/버전기록.md`에 있어요.
- `lec/`, `tools/` 안의 폴더 위치는 작업 컴퓨터 기준이에요.

쓴 것: [SmilesDrawer](https://github.com/reymond-group/smilesDrawer)(MIT), [Pretendard](https://github.com/orioncactus/pretendard)(SIL OFL 1.1, 쓰는 글자만 추림)
- 원서 문제(`-B`가 든 번호)는 `tools/v16/bk`와 `tools/v21`의 원고에서 만들어요. 바탕은 John McMurry, Organic Chemistry 10판(OpenStax, CC BY-NC-SA 4.0)이고 문장은 새로 썼어요.
- 코드 지도는 `src/MAP.md`예요(`node tools/lint.mjs map`). 클로드 화면에 올린 것과 다른 파일은 `python3 tools/art.py <원본>`으로 찾아요.
- 화면 코드는 `src/*.js`에 나뉘어 있고, `build.py`가 이어 붙여 `app.js`를 만들어요. `app.js`를 직접 고치지 않아요.
- 올리기 전에 `sh tools/check.sh`를 돌려요(`full`을 붙이면 전부). `git config core.hooksPath tools/hooks`를 해 두면 통과하지 못한 것은 올라가지 않아요.
- 바탕 교재는 CC BY-NC-SA 4.0이라 비영리로만 써야 해요. 출처 표시를 지우지 않아요.
