# 滲透測試 Web 篇

僅限授權測試。本頁只整理面試常見名詞與防禦方向，不提供攻擊步驟。

## SQL Injection

- 未妥善處理的輸入改變了原本的 SQL 語意
- 防禦：參數化查詢、最小權限、輸入驗證

## XSS

- 未正確編碼的內容被瀏覽器當成腳本執行
- 防禦：輸出編碼、CSP、HttpOnly Cookie

## CSRF

- 使用者已登入的情況下，瀏覽器被誘導對目標站送出非預期請求
- 防禦：CSRF Token、SameSite Cookie、驗證 Origin / Referer

## Clickjacking

- 用透明或偽裝圖層誘導使用者點擊
- 防禦：`X-Frame-Options` 或 CSP `frame-ancestors`

## SSRF

- 伺服器被誘導向攻擊者指定的位址發出請求
- 防禦：允許清單、封鎖內網與雲端中繼資料位址

## 服務盤點時常見檢查方向

面試常問「看到某服務會想到什麼風險」，重點是設定與版本，而不是未授權測試。

- SSH：是否禁用 root 密碼登入、是否使用金鑰、版本是否仍受支援
- FTP：是否仍用明文、是否關閉匿名登入
- DNS：是否限制 zone transfer
- LDAP：是否關閉匿名查詢
- SMTP：是否避免成為開放轉信
- SMB：是否關閉匿名列舉、版本是否仍受支援

Nmap 是連接埠掃描工具。只能掃自己的系統或已授權目標。

[回筆記目錄](README.md)
