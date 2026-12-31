# Security / 安全

## English

- Do not commit secrets: keystores, `key.properties`, `.env`, API tokens, SSH private keys, or cloud credentials.
- Android signing files stay on the local machine. Add them to `.gitignore` in the app repo.
- Prefer SFTP or HTTPS over FTP. FTP sends credentials in plaintext.
- Do not expose phpMyAdmin, SSH, RDP, or database ports to the public internet without authentication and a firewall allow-list.
- Historical Conda environment files in this repo pin old packages, including outdated OpenSSL. Treat them as snapshots, not production lockfiles.
- Penetration-testing notes are interview study material. Use them only on systems you own or are authorized to test.

## 繁體中文

- 請勿提交機密：keystore、`key.properties`、`.env`、API 權杖、SSH 私鑰或雲端憑證。
- Android 簽署檔只留在本機。請在應用程式儲存庫把它們加入 `.gitignore`。
- 優先使用 SFTP 或 HTTPS。FTP 會以明文傳送帳密。
- 未做驗證與防火牆白名單前，不要把 phpMyAdmin、SSH、RDP 或資料庫連接埠暴露到公網。
- 本儲存庫的 Conda 環境檔是舊快照，內含過期套件（含舊版 OpenSSL）。請勿當成正式環境鎖定檔。
- 滲透測試筆記是面試讀書資料。只能用在自己擁有或已獲授權的系統。
