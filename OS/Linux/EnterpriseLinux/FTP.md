# 檔案傳輸

English: Prefer SFTP. If vsftpd is required, enable the service, restrict anonymous login, and configure TLS certificates.

優先使用 SFTP。OpenSSH 安裝完成後即可用，不必再開 FTP。

```bash
sftp user@host
```

若必須使用 vsftpd：

```bash
sudo dnf -y install vsftpd
sudo systemctl enable --now vsftpd
```

`/etc/vsftpd/vsftpd.conf` 建議：

- `anonymous_enable=NO`
- `local_enable=YES`
- `ssl_enable=YES`（FTPS）
- 限制 `max_clients` 與 `max_per_ip`
- 被動模式需設定 `pasv_min_port` / `pasv_max_port`，並在防火牆放行該範圍

`ssl_enable=YES` 還需要憑證與私鑰，例如：

```bash
sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout /etc/pki/tls/private/vsftpd.key \
  -out /etc/pki/tls/certs/vsftpd.pem
```

並在設定檔寫入：

- `rsa_cert_file=/etc/pki/tls/certs/vsftpd.pem`
- `rsa_private_key_file=/etc/pki/tls/private/vsftpd.key`

FTP 預設以明文傳送帳密。能改 SFTP 就改 SFTP。不要把 21 埠直接暴露到公網。

[回上一層](README.md)
