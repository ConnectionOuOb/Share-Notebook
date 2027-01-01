# Google Play 上架流程

English: Publish with an Android App Bundle, keep signing files out of Git, and meet the closed-testing rule for new personal accounts.

內容依 2027-01 的 Play Console 說明更新。

## 規範

1. 新應用程式必須以 Android App Bundle（`.aab`）發布
2. 大小限制以 [Play Console 說明](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) 為準
   - 基本模組下載大小上限目前是 500 MB
   - 超過 200 MB 時，行動網路使用者會看到非封鎖性提示
   - 更大內容可用 Play Asset Delivery 或 Play Feature Delivery
3. 個人開發人員帳戶若在 2023-11-13 之後建立，正式發布前必須完成封閉測試
   - 內部測試：非必要，適合少數信任測試者
   - 封閉測試：必要。申請正式發布時，至少 12 名測試人員需連續選擇參加滿 14 天
   - 公開測試：取得正式版權限後才能使用
   - 舊筆記中的「20 名測試人員」已改為 12 名

## 步驟

1. 註冊 [Play Console](https://play.google.com/console)
   - 需支付註冊費
   - 需完成身分驗證
2. 數位簽署
   - 建議啟用 Play App Signing
   - 上傳金鑰與 keystore 是機敏資料，不可提交到 Git
   - 產生金鑰範例：

```bash
keytool -genkeypair -v -keystore upload-keystore.jks -alias upload -keyalg RSA -keysize 2048 -validity 10000
```

`-genkey` 是舊別名，現在請用 `-genkeypair`。

   - Flutter 專案常把路徑與密碼放在 `android/key.properties`
   - `key.properties` 內是明文密碼，必須加入 `.gitignore`

```
storePassword=keystore的密碼
keyPassword=key的密碼
keyAlias=upload
storeFile=/本機路徑/upload-keystore.jks
```

3. 專案打包
   1. 在 `/android/app/build.gradle` 讀取 `key.properties`
   2. 在 `signingConfigs` 與 `release` 使用該設定
   3. `flutter build appbundle`

Gradle Kotlin DSL（`build.gradle.kts`）寫法不同，請依專案實際檔案調整。

## 參考

1. [應用程式大小限制](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en)
2. [新個人帳戶測試規定](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)
3. [檢查應用程式版本](https://support.google.com/googleplay/android-developer/answer/9844279?hl=en)

[回 Workflow](README.md)
