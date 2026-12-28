#!/bin/sh
# 올리기 전 검사 한 번에. 하나라도 어긋나면 멈춤. 쓰기: sh tools/check.sh [full]
cd "$(dirname "$0")/.." || exit 1
fail(){ echo "멈춤: $1"; exit 1; }
for f in *.js qb/*.js vb/*.js; do node --check "$f" || fail "$f"; done
cat src/*.js | cmp -s - app.js || fail "src와 app.js가 다름"
grep -rn "uosmk.github.io/ochem" --include=*.js --include=*.html . && fail "옛 주소"
grep -rnE "(sk-ant-|ghp_|AKIA)[A-Za-z0-9]{8}" --include=*.js --include=*.py --include=*.html . && fail "비밀 키"
v=$(tr -dc 0-9 < version.json); grep -q "window.VER=$v;" index.html && grep -q "ochem-v$v'" sw.js && grep -q "(n>$v)" sw.js && grep -q "s.v!==$v)" index.html || fail "버전이 서로 다름"
node tools/lint.mjs || fail "없는 이름을 쓰는 코드"
export OCHEM_APP="$PWD"
python3 tools/smoke.py || fail "화면"
python3 tools/v36/turn.py 360 640 || fail "그림 돌리기"
python3 tools/v38/ui.py 360 640 || fail "새 화면"
python3 tools/v42.py 360 640 || fail "전공책 문제"
python3 tools/v43.py 360 640 || fail "주기율표와 pKa 사다리"
python3 tools/v45.py 360 640 || fail "단원 건너뛰기"
python3 tools/v46.py 360 640 || fail "시험 건너뛰기"
WIDE=.1px python3 tools/v47.py 360 640 || fail "수업의 모든 쪽"
python3 tools/v49.py || fail "용어와 이름"
python3 tools/v50.py || fail "IUPAC 이름"
WIDE=.3px python3 tools/v51.py 360 640 || fail "종이 없이 세기"
WIDE=.3px python3 tools/v53.py 360 640 || fail "풀이의 자료와 세는 도구"
python3 tools/v38/ins.py || fail "설치 화면"
[ -n "$CI" ] || xvfb-run -a python3 tools/v39/start.py || fail "시작과 업데이트 알림"
python3 tools/v54.py || fail "바뀐 파일만 받는 업데이트"
python3 tools/v38/back.py || fail "고장 난 버전에서 되돌아가기"
[ "$1" = full ] && { python3 tools/v47.py 390 844 || fail "수업의 모든 쪽"; python3 tools/v47x.py 360 640 || fail "예시 하나 더"; for s in "360 640" "390 844"; do python3 tools/v15/rx.py $s | grep -q "어긋남 \[0" || fail "반응식 $s"; done; python3 tools/v38/new.py 390 844 || fail "새 문제"; python3 tools/v37/share.py || fail "공유"; python3 tools/v38/syn.py || fail "합성"; python3 tools/v28/flow.py || fail "틀린 것 흐름"; python3 tools/v33/up.py || fail "먼저 배우기"; python3 tools/v15/act.py || fail "손 문제"; python3 tools/v15/site.py || fail "사이트"; }
echo "모두 통과 (버전 $v)"
