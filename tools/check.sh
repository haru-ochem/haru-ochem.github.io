#!/bin/sh
# 올리기 전 검사 한 번에. 하나라도 어긋나면 멈춤. 쓰기: sh tools/check.sh [full]
cd "$(dirname "$0")/.." || exit 1
fail(){ echo "멈춤: $1"; exit 1; }
# 1. 몇 초면 끝나는 것부터. 여기서 걸리면 화면 검사는 돌리지 않음
node tools/content.mjs || fail "문제 내용"
for f in *.js qb/*.js vb/*.js; do node --check "$f" || fail "$f"; done
cat src/*.js | cmp -s - app.js || fail "src와 app.js가 다름"
grep -rn "uosmk.github.io/ochem" --include=*.js --include=*.html . && fail "옛 주소"
grep -rnE "(sk-ant-|ghp_|AKIA)[A-Za-z0-9]{8}" --include=*.js --include=*.py --include=*.html . && fail "비밀 키"
v=$(tr -dc 0-9 < version.json); grep -q "window.VER=$v;" index.html && grep -q "ochem-v$v'" sw.js || fail "버전이 서로 다름"
node tools/lint.mjs || fail "없는 이름을 쓰는 코드"
# 2. 화면 검사는 서로 상관이 없어 한꺼번에 돌림. 걸린 것은 기록을 보여 줌
export OCHEM_APP="$PWD"; L=$(mktemp -d); trap 'rm -rf "$L"' EXIT
run(){ n="$1"; shift; ( "$@" >"$L/$n" 2>&1 || echo "$n" >>"$L/bad" ) & }
start(){ xvfb-run -a python3 tools/v39/start.py; }
[ -n "$CI" ] || run "시작과 업데이트 알림" start
run "설치 화면" python3 tools/v38/ins.py
run "화면" python3 tools/smoke.py
wait
run "문제 모음" python3 tools/v41.py 360 640
run "고장 난 버전에서 되돌아가기" python3 tools/v38/back.py
run "새 화면" python3 tools/v38/ui.py 360 640
run "그림 돌리기" python3 tools/v36/turn.py 360 640
wait
[ -f "$L/bad" ] && { while read -r n; do echo "--- $n"; tail -5 "$L/$n"; done <"$L/bad"; fail "$(tr '\n' ',' <"$L/bad")"; }
[ "$1" = full ] && { for s in "360 640" "390 844"; do python3 tools/v15/rx.py $s | grep -q "어긋남 \[0" || fail "반응식 $s"; done; python3 tools/v38/new.py 390 844 || fail "새 문제"; python3 tools/v37/share.py || fail "공유"; python3 tools/v38/syn.py || fail "합성"; python3 tools/v28/flow.py || fail "틀린 것 흐름"; python3 tools/v33/up.py || fail "먼저 배우기"; python3 tools/v15/act.py || fail "손 문제"; python3 tools/v15/site.py || fail "사이트"; }
echo "모두 통과 (버전 $v)"
