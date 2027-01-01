# FTP 設定方式（CentOS 7）

> 優先改用 SFTP。新系統說明見 [Enterprise Linux 檔案傳輸](../EnterpriseLinux/FTP.md)。

FTP 會以明文傳送帳密。

## 安裝

```bash
sudo yum -y install vsftpd
```

## 設定

編輯 `/etc/vsftpd/vsftpd.conf`：

1. `listen_port=21`
2. `anonymous_enable=NO`
3. `max_clients=30`
4. `max_per_ip=3`
5. `local_enable=YES`
6. 若必須使用 FTP，啟用 TLS：`ssl_enable=YES`，並設定 `rsa_cert_file` 與 `rsa_private_key_file`
7. 被動模式需設定 PASV 埠範圍，防火牆也要放行

## 服務控制

```bash
sudo systemctl start vsftpd
sudo systemctl restart vsftpd
sudo systemctl stop vsftpd
sudo systemctl status vsftpd
sudo systemctl enable vsftpd
```

## 防火牆

```bash
sudo firewall-cmd --permanent --zone=public --add-service=ftp
sudo firewall-cmd --reload
```

若改過連接埠，需同時放行控制埠與被動模式埠範圍。不要把 FTP 直接開到公網。

[回上一層](README.md)
