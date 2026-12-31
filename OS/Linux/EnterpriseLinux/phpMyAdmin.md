# phpMyAdmin

phpMyAdmin 由 EPEL 提供。先確認系統已啟用 EPEL，再安裝網頁伺服器與 phpMyAdmin。

```bash
sudo dnf -y install epel-release
sudo dnf -y install httpd php phpmyadmin
sudo systemctl enable --now httpd
sudo firewall-cmd --permanent --add-service=http
sudo firewall-cmd --reload
```

編輯 `/etc/httpd/conf.d/phpMyAdmin.conf`，限制來源：

```apache
Require ip 127.0.0.1
Require ip 192.168.0.0/16
```

不要使用 `Require all granted` 把管理介面開到公網。優先走 HTTPS 與 VPN。

```bash
sudo systemctl restart httpd
```

[回上一層](README.md)
