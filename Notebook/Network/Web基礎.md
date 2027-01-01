# Web 基礎

## HTTP 與 HTTPS

- HTTP 以明文傳輸
- HTTPS 是 HTTP 加上 TLS。現在應稱 TLS，SSL 是舊名稱

## HTTP 是 Stateless 還是 Stateful

HTTP 本身是無狀態。每個請求彼此獨立。登入狀態通常靠 Cookie 或 Token 維持。

## HTML / CSS / JavaScript

- HTML：文件結構
- CSS：外觀
- JavaScript：瀏覽器端行為

## 前端與後端

- 前端在使用者端呈現與互動
- 後端在伺服器處理邏輯與資料

## Cookie 的 HttpOnly 與 Secure

- `HttpOnly`：JavaScript 不能讀取該 Cookie，降低 XSS 竊取 Cookie 的風險
- `Secure`：只在 HTTPS 傳送
- 建議同時設定 `SameSite`

## 同源政策（SOP）

- 協定、主機、連接埠三者相同才算同源

## HTTP 方法

- GET / POST / HEAD / OPTIONS / TRACE / DELETE / PUT / CONNECT / PATCH

## HTTP 狀態碼

- 200：成功
- 301 / 302：轉址
- 401：未驗證
- 403：已理解請求但拒絕授權
- 404：找不到資源
- 500：伺服器錯誤

## Security Header

常見例子：`Content-Security-Policy`、`Strict-Transport-Security`、`X-Content-Type-Options`、`X-Frame-Options` / `frame-ancestors`

## CORS

- 跨來源資源共用
- 瀏覽器會依回應標頭決定是否把跨來源結果交給前端腳本
- 非簡單請求會先送 OPTIONS 預檢

## TLS handshake

![TLS handshake](Image/SSL.png)

[回筆記目錄](README.md)
