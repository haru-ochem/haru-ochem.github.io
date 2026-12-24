# 유기화학

하루 20분씩 유기화학을 처음부터 배우는 앱이에요. https://haru-ochem.github.io/ 를 Chrome으로 열고 설정의 "앱으로 설치"를 누르면 폰에 설치돼요.

- 공부 기록은 폰 안(localStorage)에만 저장돼요. 주소를 공유해도 사람마다 기록이 따로예요. 로그인, 서버, 비밀번호, API 키가 없어요.
- 설치하면 인터넷 없이도 열려요.
- 원본 폴더에서 다시 만들기: `python3 build.py <원본 폴더> <글꼴.woff2> seed.json 내용 <버전>` 버전 숫자를 올려야 폰이 새 파일을 받아요.

## 파일 구성

| 어디 | 무엇 | 고쳐도 되나 |
| --- | --- | --- |
| 맨 위 폴더 | 폰에서 열리는 앱 | 네. 앱의 기준은 여기 하나예요 |
| `qb/1.js`~`55.js`, `qbn.js`, `ex.js` | 단계별 문제 6,760개(원서 1~31장 문제 2,900개 포함), 써 보는 문제 176개, 개념마다 붙는 예제 365개 | 버전 10에서 `tools/v10`, 13에서 `tools/v13/axial.py`로 다듬음. 고친 뒤 `exopt.py`를 돌려 예제도 맞추기 |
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
- 되돌릴 곳: 버전 22는 커밋 `a8dc2da`, 버전 21은 커밋 `409cd43`, 버전 20은 커밋 `cbda2da`, 버전 19는 `91f1a73`, 버전 16은 `3cc90d9`, 버전 15는 `7ace187`, 버전 14는 `f645278`, 버전 13은 커밋 `2cf4142`, 버전 12는 커밋 `2486ff6`, 버전 9는 이 저장소의 커밋 `5205416`, 버전 8은 옛 저장소(uosmk/ochem)의 커밋 `4297864`, 버전 7은 커밋 `9a81751`, 문제은행을 넣기 전 버전 6은 커밋 `0ffe115`예요.
- 버전 10 자료를 다시 만드는 순서: `var/out.py go` → `mkvb.py` → `vfix.py` → `krfix.py`. 문제은행은 `remap` → `hint` → `qmisc` → `head2 go` → `figback go` → `onestep` → `tone` → `broken` → `krfix` → `exopt` → `remap2 go`. `head2`는 한 번만 돌려요.
- 검사: `tools/v10/test/dev.py 종류 너비 높이 몫/전체`가 앱의 개발자 모드 길을 따라 화면(scr), 수업(les), 문제(q), 변형(v)을 모두 열어 봐요. `site.py`는 인터넷을 끊고, `mig11.py`는 버전 9 기록을 옮겨 확인해요.
- 찾은 결점과 고친 방법: 버전 10은 `docs/v10-결점과-고친-것.md`, 버전 13은 `docs/v13-결점과-고친-것.md`, 버전 14는 `docs/v14-결점과-고친-것.md`
- 버전 13의 화면은 탭 넷(오늘, 단원, 연습, 자료)이에요. 스타일 원본은 `tools/v13/style.css`, 전하와 결합 표기는 `draw.js`의 `chg()`, 문제은행의 axial, equatorial 표기는 `tools/v13/axial.py`가 맞춰요. 검사는 `tools/v13/test/`에 있고, `site13.py`는 처음 쓰는 사람처럼 눌러 보고 `mig13.py <커밋> <버전>`은 옛 기록이 이어지는지 봐요. `tools/v13/build.sh`는 버전 12에서 13을 만든 기록이라 다시 돌리지 않아요.
- `lec/`, `tools/` 안의 폴더 위치는 작업 컴퓨터 기준이에요.

쓴 것: [SmilesDrawer](https://github.com/reymond-group/smilesDrawer)(MIT), [Pretendard](https://github.com/orioncactus/pretendard)(SIL OFL 1.1, 쓰는 글자만 추림)
- 버전 14의 문제 고침은 `tools/v14/`에 있어요. `all.sh`가 문제은행(`fix/`, `last.txt`, `last.py`)과 변형(`vfix.py`)을 고쳐 `qb/`, `vb/`를 다시 만들고, `ex14.py`가 예제를 맞춰요. `vbi.py`는 변형 목록에 난이도와 종류를 붙여요. `test/right.py q|v 0/1`은 모든 문제에 정답을 넣고 눌러 맞음이 되는지 보고, `test/fam.py`는 유형마다 하나씩 찍어 물음만 보고 풀 수 있는지 눈으로 확인하게 해요.
- 원서 문제(`-B`가 든 번호)는 `tools/v16/bk`와 `tools/v21`의 원고에서 만들어요. 바탕은 John McMurry, Organic Chemistry 10판(OpenStax, CC BY-NC-SA 4.0)이고 문장은 새로 썼어요.
- 버전 21에서 유기화학1과 2의 구분을 없애고 이름을 "유기화학"으로 합쳤어요. 폰의 기록 이름(`ochem:state`)은 그대로예요.
- 버전 21 검사: `tools/v15/draw21.py`는 그리기 문제의 정답을 모두 판에 놓아 채점하고, `solve21.py`는 나머지 문제를 화면에서 눌러 풀어요.
- 버전 22에서 47~55단원(당, 아미노산과 단백질, 지질, 핵산, 몸속의 반응, 고리형 반응, 고분자)을 더하고 수업마다 핵심 질문을 붙였어요. 새 단원의 원고와 도구는 `tools/v22/`에 있어요. `tools/v15/site.py`는 만들어진 사이트에서 인터넷 끊기, 두 창, 기록 되살리기, 새 버전 바꿔 끼우기를 확인해요.
- 버전 23에서 첫 실력 점검(`dx.js`), 빈틈 채우기, 반응 지도와 표(`ref23.js`), 로고(`tools/v23/logo.svg`)를 새로 만들고 변형 유형 27개를 더했어요. 구성과 고친 것은 `docs/v23-구성과-고친-것.md`에 있어요. `tools/v15/act.py`는 손으로 푸는 문제를 모두 여는 검사, `monkey.py`는 아무 데나 눌러 보는 검사, `look.py`는 여러 화면을 한 장으로 찍는 도구예요.
