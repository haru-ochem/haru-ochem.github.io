# 유기화학1 작업 규칙

- 앱 주소는 https://haru-ochem.github.io/ 이고, 이 저장소의 `main`에 올리면 바로 열려요. `gh-pages`는 쓰지 않아요.
- 2026-12-23에 `uosmk/ochem`에서 옮겨 왔어요. 옛 저장소에는 공부 기록을 새 주소로 보내는 이사 페이지만 있으니 거기에 앱을 올리지 않아요. 자산 앱과 같은 주소를 쓰지 않으려고 나눈 거예요.
- 이 조직(haru-ochem)에는 유기화학 앱 하나만 둬요.
- 올리기 전에 `git fetch` 하고, 다른 대화가 먼저 올린 것이 있으면 그 위에 얹어요. 강제로 덮어쓰지 않아요(force push 금지).
- 올리기 전 확인: `grep -rn "uosmk.github.io/ochem" --include=*.js --include=*.html .` 결과가 없어야 해요. `build.py`가 옛 주소를 새 주소로 바꿔 줘요.
- 폰의 공부 기록 이름(`ochem:state`)은 바꾸지 않아요. 바꾸면 기록이 사라진 것처럼 보여요.
