1. 업로드 키스토어 생성(최초 1회, 저장소 커밋 금지): `keytool -genkeypair -v -keystore upload.keystore -alias upload -keyalg RSA -keysize 2048 -validity 10000` 후 `base64 -w 0 upload.keystore`로 문자열 복사.
2. GitHub 저장소 `Settings → Secrets and variables → Actions`에 `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASS`, `ANDROID_KEY_ALIAS`(`upload`), `ANDROID_KEY_PASS` 4개 등록.
3. GitHub `Actions → Build Android TWA (.aab) → Run workflow` 수동 실행 후 Artifact `haru-ochem-twa-aab`(`app-release-bundle.aab`) 다운로드.
4. Play Console에 `.aab` 업로드 후 `설정 → 앱 무결성(App Integrity) → 앱 서명 키 인증서`에서 SHA-256 지문 복사.
5. 복사한 SHA-256 지문을 `.well-known/assetlinks.json`의 `sha256_cert_fingerprints`에 넣고 `main`에 반영해 배포(주소창 숨김 완료).
