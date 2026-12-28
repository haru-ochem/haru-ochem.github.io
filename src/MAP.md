# 코드 지도

`node tools/lint.mjs map`이 만드는 파일이에요. 직접 고치지 않아요. 파일은 이름 차례로 이어 붙어 app.js가 돼요.

## 01-기본.js
작은 도구

- 있는 것: day, clip, shuffle, later, btn, hold, BLANK, DEV, DEVALL, use, save, stash, unstash, pump, nmRen, mig10, joinRec, quickGo, connect, tidy, NOTE, notice, goalS, savePos, posT, mark, due, missCap, missLeft, missKeep, missPick, missQ, capQ, acc, weak, streak, streakDays, nextEx, dleft, pace, week, weekSum, weekDue
- 가져다 쓰는 곳: 03-문제고르기와수업길(s, i, lesKey, PRE0, STEPS 밖에 5개) / 06-오늘과단원(go, words, wait, nodeOf) / 11b-설정과책(plan, logErr, share) / 16-외우기(play, m, box) / 18-넘기기와시작(render, fit, mo) / 02-기억모형(mix, cap, dn)

## 02-기억모형.js
기억 모형: 망각곡선(FSRS)으로 개념마다 다시 볼 날을 정함

- 있는 것: memUp, memAll, cap, voice, say, addWord, RULE, TALK, drawRule, sampler, ask, smi, mix, outline
- 가져다 쓰는 곳: 01-기본(day, n, nextEx, dleft, G 밖에 7개) / 03-문제고르기와수업길(i, lesKey, s, cache) / 17b-설치와도전(d, L) / 09-이름과구조(c, nmDue) / 14-변형과풀이(a, q) / 16-외우기(m)

## 03-문제고르기와수업길.js
문제 고르기: 은행이 먼저, Claude는 원할 때만

- 있는 것: idOf, tagOf, isUsed, getSupply, wordsOf, isDone, open1, knows, unlock, PRE0, lessons, lesKey, lesName, chName, nowCh, nextNode, pagesFor, rowsH, kqH, tallOf, lesMin, setPg, lesson, ownQ, okN, okQ, tpl, preW, endK, wdMean, wdSay, preQ, preChecks, preSkip, preSkipEnd, toChecks, lesEnd, toNode, openCh, LDone, CK2, koOf, peek, STEPS, getQb, toQ, hits, qAll, NOQ, climb, nextUp, moved, unitTest, newTest, holdKey, packS, unpackS, holdS, KEEPL, trimH, doneTest, holdOf, resume, seeLast, gate, conceptsOf, covered, partReview, newPart, KINDQ, pull, kindDrill, bookQ, choose, getPool, ERR, errText, cache, excerpt, terms, readPdf
- 가져다 쓰는 곳: 01-기본(n, G, $, clip, DEVALL 밖에 10개) / 04-채점과진행(step, fresh, load, leave, exam 밖에 1개) / 11c-개념쪽(steps, lines, hasSum, reader, drawer) / 06-오늘과단원(wait, words, nextCh, missList, go) / 14-변형과풀이(q, a, famsAt, startVar) / 16-외우기(gl, m, play, tell)

## 04-채점과진행.js
공부 흐름

- 있는 것: fresh, weekly, newWeek, exam, newExam, examFill, mmss, Ready, tick, endExam, KIND, kindOf, load, grade, NOU, numEnd, missF, missLoad, missAs, pure, bump, buzz, step, report, flash, leave
- 가져다 쓰는 곳: 03-문제고르기와수업길(i, gate, nowCh, ownQ, open1 밖에 16개) / 01-기본(n, weekDue, week, weekSum, G 밖에 11개) / 14-변형과풀이(a, q, vMark, varPick, likeF 밖에 2개) / 17b-설치와도전(L, exLog, d, chEnd) / 18-넘기기와시작(render, mo, fit, pgOf) / 05-질문과심화(talk, essay, open)

## 05-질문과심화.js
질문, 더 깊이, 심화

- 있는 것: here, DEEPS, getDeep, open, lookup, toClaude, talk, closeAsk, askBar, dockOf, openInk, showInk, DEEP, deeper, essay, essTerms, essAuto, gradeEssay
- 가져다 쓰는 곳: 01-기본($, G, h, n, day 밖에 4개) / 03-문제고르기와수업길(s, i, excerpt, errText, moved 밖에 3개) / 11c-개념쪽(turn, lay, ICO, memo, steps 밖에 2개) / 02-기억모형(ask, TALK, drawRule, smi, say 밖에 2개) / 04-채점과진행(step, exam, report, fresh) / 18-넘기기와시작(render, fit, mo, calm)

## 06-오늘과단원.js
화면

- 있는 것: TABS, icoB, bar, segs, wait, sayB, nodeOf, nextCh, gapL, inGap, nextLes, Today, WeekRow, Unit, skipd, seedMem, skipCh, skipUndo, UnitLes, UnitQ, UnitSum, missList, words, wordNext, Words, Toc
- 가져다 쓰는 곳: 03-문제고르기와수업길(i, lessons, lesKey, pagesFor, lesMin 밖에 23개) / 01-기본(h, n, $, btn, G 밖에 12개) / 16-외우기(play, m, inPlay, box, gl 밖에 4개) / 08-문제탭과복습(FLAME, someDone, daily, meter, cardGet 밖에 3개) / 04-채점과진행(exam, weekly, bump, fresh, leave 밖에 1개) / 17b-설치와도전(d, chRow, askIn, errNew, L)

## 07-첫실행.js
처음 열었을 때: 소개 → 수준 확인 → 시작 위치

- 있는 것: LOGO, Onb, minLeft, startAt, setStart, levelTest, placeGo, placeAim, placeQ, placeNext, placeBar, left, Placed, Week
- 가져다 쓰는 곳: 01-기본($, h, later, btn, dleft 밖에 8개) / 03-문제고르기와수업길(s, i, PRE0, isDone, NOQ 밖에 3개) / 06-오늘과단원(IC, go, skipd, seedMem, wait) / 17b-설치와도전(d, INS, InsBody, L) / 11-나와기록(OWN_IN, INAPP, toChrome, toSafari) / 16-외우기(box, m, play)

## 08-문제탭과복습.js
연습

- 있는 것: GOI, ROW, uName, meter, PARTS, LOCK, exGo, subBar, STRIP, PICKT, pickS, missS, testS, someDone, ROW1, SUBP, Practice, mixUp, daily, pickRev, blitz, bzEnd, FLAME, sparkle, skLine, cardOpen, cardGet, Cards, missRun, PMiss, rowB, BKT, bkKeys, bkAll, bkDone, bkRef, vsOf, vsNo, vsLike, bkNo, bkOn, bookCh, famRow, PKind, HAND, V3F, v3n, solidDrill, PHand, handOf, handN, drill, PNot, PPart, PExam, PMem
- 가져다 쓰는 곳: 01-기본(h, $, n, G, acc 밖에 12개) / 14-변형과풀이(PVar, a, famOpen, vWeak, vMiss 밖에 11개) / 03-문제고르기와수업길(i, getQb, okQ, s, toQ 밖에 10개) / 16-외우기(lock, m, play, puzList, deckOf 밖에 4개) / 09-이름과구조(c, PNm, nmReady, nmWrong, nmAll 밖에 3개) / 04-채점과진행(exam, step, fresh, load, mmss 밖에 2개)

## 08b-전공책목차.js
전공책 문제: 장을 고르고 주제를 고르면 바로 시작

- 있는 것: BKC, bkGet, xOpen, xGot, REST, bkGrp, bkRun, bkTitle, left1, bkNext, FINDI, findB, mergeNo, mergeP, bkFirst, PBook, goNo, findSpots, PFind, srcSheet
- 가져다 쓰는 곳: 08-문제탭과복습(bkKeys, bkNo, drill, bkOn, BKT 밖에 6개) / 01-기본(G, h, n, day, save 밖에 3개) / 14-변형과풀이(a, q, famOpen, vGo, VF0 밖에 2개) / 03-문제고르기와수업길(getQb, okQ, s, toQ, i 밖에 1개) / 06-오늘과단원(icoB, IC, go, I, bar) / 11c-개념쪽(ICO, seqOf, chev, drawer)

## 09-이름과구조.js
이름과 구조: 이름을 보고 그리고, 그림을 보고 이름을 씀

- 있는 것: NMI, nmBit, nmDone, nmAll, NMS, nmReady, nmOk, nmNext, nmWrong, NMP, nmMark, nmKey, nmQ, nmCards, nmWhole, nmChunk, nmNew, nmTeach, cardRow, boldS, ruleOl, NmLearn, nmGo, nmStart, nmRun, nmPaper, nmOne, nmGrp, capN, nmDue, NMB, nmMore, SRI, nmView, nmDot, nmParts, nmFull1, nmSheet, nmFind0, RNG, PNm, NmMissP, ppGo, PaperSet, NFC, NmStage, nmN, nmD, nmS, NMX, nmChk, nameUI
- 가져다 쓰는 곳: 01-기본(G, n, N, due, missKeep 밖에 11개) / 08-문제탭과복습(sm, drill, GOI, subBar, ROW1 밖에 2개) / 06-오늘과단원(go, bar, I, icoB, IC) / 03-문제고르기와수업길(s, nowCh, i, terms) / 02-기억모형(mix, dn, say) / 18-넘기기와시작(render, fit, kbSync)

## 10-자료.js
자료

- 있는 것: refGo, SRCH, srch, Ref, Model, stage3, TGN, tabKnow, tabRow, Tabl, TSPLIT, tbParts, nums, scaleOf, tableOf, FACT, tokT, sameish, TNO, TOL, splitEl, factsOf, tabOpts, tabOn, tabQuiz, tabNext, tabPick, TabQ, PTab, refSheet
- 가져다 쓰는 곳: 01-기본(n, $, N, h, G 밖에 6개) / 03-문제고르기와수업길(s, koOf, peek, openCh, i 밖에 4개) / 08-문제탭과복습(Cards, ROW, subBar, STRIP, meter 밖에 2개) / 16-외우기(m, box, play, setBox) / 11-나와기록(Road, Pairs, NoteList, Stars) / 11c-개념쪽(ICO, chev, table, drawer)

## 10b-눌러보기.js
눌러 보는 주기율표와 pKa 사다리

- 있는 것: ELS, ELX, ELM, elV, elMet, ELK, elJ, elWhy, elSay, elTab, LADL, SUPN, pkN, pkaLad, tapFig
- 가져다 쓰는 곳: 01-기본(N, $, h, n, shuffle) / 16-외우기(m, box, play) / 06-오늘과단원(I, go) / 03-문제고르기와수업길(s, i) / 14-변형과풀이(a, q) / 17b-설치와도전(d, L)

## 11-나와기록.js
공부 기록

- 있는 것: weakCh, MeRec, memMap, toolBar, Pairs, Road, noteS, Stars, NoteList, exportNote, saveNote, saver, BOOKTO, LINKTO, linkV, INAPP, toChrome, toSafari, OWN_IN, recordOf, goodRec, squeeze
- 가져다 쓰는 곳: 01-기본(G, n, nextEx, h, $ 밖에 7개) / 03-문제고르기와수업길(s, isDone, wk, nowCh, nextNode 밖에 3개) / 08-문제탭과복습(GOI, meter, missRun, subBar, uName 밖에 1개) / 14-변형과풀이(a, vWeak, vGo, VF0, q) / 06-오늘과단원(bar, nodeOf, go, words, sayB) / 11c-개념쪽(chev, table, ICO, lay)

## 11b-설정과책.js
설정: 네 묶음. 묶음마다 한 화면

- 있는 것: LOOKS, setLook, SETS, Setup, OFFT, errs, logErr, whereAm, tellErr, share, PUSHOK, pushSet, checkUp, Dates, CANF, Book, plan
- 가져다 쓰는 곳: 01-기본(G, h, nextEx, save, n 밖에 7개) / 11-나와기록(OWN_IN, saver, saveNote, linkV, INAPP 밖에 5개) / 03-문제고르기와수업길(i, cache, nowCh, PRE0, isDone 밖에 2개) / 04-채점과진행(fresh, buzz, flash, exam, load) / 17b-설치와도전(d, L, INS, InsBody) / 16-외우기(m, play, can, tell)

## 11c-개념쪽.js
수업 화면

- 있는 것: chev, Lesson, bodyOf, ICO, drawer, memo, hasSum, steps, seqOf, shift, turned, turn, stair, figs, lines, lay, reader, rowsOf, prevB, keyQ, KeyPage, forgot, sayAll, PSay, sayGo, Say, asEx, exLeft, moreEx, nextEx1, LesPage, WhyPage, FILL, cardBody, Concept, exam1, backToQ, table, rxn, rxFit, flowOf
- 가져다 쓰는 곳: 03-문제고르기와수업길(s, i, UT, STEPS, peek 밖에 11개) / 01-기본(h, $, n, G, btn 밖에 7개) / 04-채점과진행(leave, step, mmss, Ready, fresh 밖에 2개) / 06-오늘과단원(bar, words, Words, go, wait) / 12-수업과문제화면(Quiz, Basic, askUI, tiles, flipQ) / 16-외우기(Game, Puzzle, m, play, box)

## 12-수업과문제화면.js
준비 과정: 구조식, 이름, 기호와 영어

- 있는 것: preDone, tiles, askUI, toGame, c_ok, Basic, spoil, tapText, flipQ, Quiz, qMols, oMols, pics0
- 가져다 쓰는 곳: 01-기본(G, h, shuffle, $, n 밖에 6개) / 13-손으로푸는문제(schemeOf, specOf, drawUI, arrowUI, tapUI 밖에 6개) / 11c-개념쪽(ICO, reader, figs, rxn, flowOf 밖에 5개) / 03-문제고르기와수업길(s, i, open1, unlock, preW 밖에 4개) / 04-채점과진행(buzz, exam, grade, NOU, numEnd 밖에 2개) / 16-외우기(play, deckOf, known, box, m 밖에 2개)

## 13-손으로푸는문제.js
손으로 푸는 문제

- 있는 것: tools, rgtOf, paperOk, onPaper, turnMol, CALM, PPQ, PPW, ppMiss, paperUI, selfUI, essayQ, drawUI, tapUI, chargeUI, orderUI, schemeOf, SPL, specOf, face, rankUI, matchUI, arrowUI, setLook2, lookAt, Look
- 가져다 쓰는 곳: 01-기본(h, $, G, n, later 밖에 4개) / 04-채점과진행(exam, grade, step, buzz) / 16-외우기(m, box, tell, play) / 11c-개념쪽(turn, ICO, rxn, stair) / 18-넘기기와시작(mo, calm, render, fit) / 03-문제고르기와수업길(s, i, terms)

## 13b-모아서세기.js
종이 없이 풀기: 구조 모아서 세기, 표시하며 세기, 계산기

- 있는 것: selfDup, isoOf, picOf, CALCR, aidOf, AID, aidBtn, isoNb, isoFree, isoSp, isoLay, isoG, isoFin, isoDraw, isoNew, ITOOL, isoArom, isoAt, isoPut, isoTh, isoSm, aidPad, aidEnd, isoPad, isoAll, tallyPad, calcV, calcN, calcPad, isoTry
- 가져다 쓰는 곳: 01-기본(G, h, N, n, $ 밖에 3개) / 16-외우기(m, box, play) / 14-변형과풀이(q, a) / 03-문제고르기와수업길(i, s) / 17b-설치와도전(L, d) / 04-채점과진행(leave, grade)

## 14-변형과풀이.js
변형 문제: 문제 하나를 같은 원리의 다른 문제로 이어 풀기

- 있는 것: VBQ, getVb, famHas, famsAt, famOpen, FNEG, STOPW, tok, likeF, vSeen, vRun, vNum, vMiss, vWeak, vMark, toV, famsOf, varPick, startVar, varNow, VF0, vfNow, vUnits, vIn, vPool, vGo, nextV, varMix, vDone, vSet, vPickU, vPickF, VPick, PVar, optFace, HOWS, solve
- 가져다 쓰는 곳: 01-기본($, n, G, shuffle, notice 밖에 5개) / 03-문제고르기와수업길(s, tpl, i, toQ, NOQ 밖에 1개) / 08-문제탭과복습(vsLike, uName, drill, GOI, subBar 밖에 1개) / 11c-개념쪽(ICO, drawer, chev, reader) / 16-외우기(can, m, box) / 04-채점과진행(step, fresh, load)

## 14b-풀이자료.js
풀이에 붙는 자료: 시약이 하는 일, 봉우리 읽기, 맞는 표의 줄, 수업의 그림

- 있는 것: RGD, rgText, RGC, RGN, rgRows, PKR, pkRows, irRows, mtok, TBW, tabRows, pageOf, matOf
- 가져다 쓰는 곳: 11c-개념쪽(shift, table, figs, rxn, flowOf) / 01-기본(h, N, n, $) / 03-문제고르기와수업길(i, s) / 14-변형과풀이(a, q) / 17b-설치와도전(d, L) / 13b-모아서세기(isoOf, isoSm)

## 15-입체와개발자모드.js
입체로 보기: 문제와 설명에 나온 분자를 어디서든 돌려 봄

- 있는 것: NO3, s3Able, solids, pageSolids, open3, v3on, two, say0, cubes, devOn, devOff, OLDK, keepOld, oldRec, devRec, devBack, SETK, blankRec, devShift, devStart, devPick, devScr, devL, DEVK, devList, devGo, devUnit, devTo, devFind, Dev, devBar
- 가져다 쓰는 곳: 03-문제고르기와수업길(s, i, lessons, lesKey, lesName 밖에 8개) / 01-기본($, n, h, DEV, G 밖에 6개) / 04-채점과진행(fresh, exam, step, load, grade) / 14-변형과풀이(q, a, toV) / 11c-개념쪽(lay, ICO, drawer) / 06-오늘과단원(wait, go, bar)

## 16-외우기.js
외우기 게임: 짝 맞추기 → 고르기를 그만둘 때까지 되풀이

- 있는 것: RUN, deckLock, deckOf, mkey, box, known, setBox, inPlay, play, cleared, nextRound, scored, tell, knownSheet, Game, deckRow, lock, can, buildRound, pzOpen, puzList, puzzle, pzNext, Puzzle, pzWhy, chemLite
- 가져다 쓰는 곳: 01-기본(n, $, G, day, savePos 밖에 4개) / 03-문제고르기와수업길(PRE0, i, wk, wordsOf, open1 밖에 3개) / 06-오늘과단원(words, go, sayB) / 04-채점과진행(fresh, buzz, leave) / 18-넘기기와시작(render, mo, calm) / 11c-개념쪽(shift, drawer, ICO)

## 17-주간복습과서술형.js
주간 복습: 한 주 돌아보기 → 문제

- 있는 것: Recap, toCard, Talk, minus, ansOf, mineOf, ansRow, redo, again, Result, Essay
- 가져다 쓰는 곳: 03-문제고르기와수업길(s, i, peek, wk, climb 밖에 13개) / 08-문제탭과복습(drill, someDone, solidDrill, blitz, bookCh 밖에 3개) / 01-기본(n, G, week, h, $ 밖에 2개) / 04-채점과진행(load, step, leave, fresh, pure 밖에 1개) / 14-변형과풀이(q, a, startVar, vGo, VF0) / 17b-설치와도전(d, L, chOf, chSend)

## 17b-설치와도전.js
앱으로 설치: 링크로 들어온 사람에게 먼저 권하고, 설치한 앱을 열면 그다음 화면부터 이어짐

- 있는 것: INS, insOn, insSet, install, openApp, SHR, insHow, InsBody, askIn, errNew, bits, grown, Grow, exLog, exUp, chOf, chSend, chGet, chRow, someIn, chGo, chEnd, turnable, thumbs, turnSheet
- 가져다 쓰는 곳: 01-기본(h, btn, G, n, $ 밖에 2개) / 11-나와기록(INAPP, toChrome, toSafari, OWN_IN, linkV) / 03-문제고르기와수업길(i, s, getQb, toQ, NOQ) / 04-채점과진행(flash, step, fresh, load) / 11c-개념쪽(ICO, shift, drawer) / 06-오늘과단원(wait, go)

## 18-넘기기와시작.js
좌우로 밀어 넘기기: 손가락을 1:1로 따라오고, 놓은 속도로 넘어가거나 돌아옴

- 있는 것: still, PAGED, ghost, commit, pager, calm, lastTab, seat, oops, snapT, render, TRAIL, vKey, trail, render0, stack, splitPg, pgOf, fit, tight1, kbSync, goBack, xyLoad
- 가져다 쓰는 곳: 01-기본(later, $, G, n, h 밖에 8개) / 11c-개념쪽(cT, Concept, steps, bodyOf, shift 밖에 5개) / 06-오늘과단원(go, bar, wait, Today, Unit 밖에 2개) / 05-질문과심화(showInk, open, talk, essay, askBar 밖에 1개) / 03-문제고르기와수업길(s, peek, idOf, i, setPg) / 11b-설정과책(LOOKS, logErr, whereAm, setLook)
