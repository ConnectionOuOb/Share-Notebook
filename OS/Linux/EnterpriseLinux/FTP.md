# 檔案傳輸

優先使用 SFTP。OpenSSH 安裝完成後即可用，不必再開 FTP。

```bash
sftp user@host
```

若必須使用 vsftpd：

```bash
sudo dnf -y install vsftpd
```

`/etc/vsftpd/vsftpd.conf` 建議：

- `anonymous_enable=NO`
- `local_enable=YES`
- `ssl_enable=YES`（FTPS）
- 限制 `max_clients` 與 `max_per_ip`

FTP 預設以明文傳送帳密。能改 SFTP 就改 SFTP。

[回上一層](README.md)
