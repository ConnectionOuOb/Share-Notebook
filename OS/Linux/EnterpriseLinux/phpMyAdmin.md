# phpMyAdmin

English: Install phpMyAdmin from EPEL on EL10, enable php-fpm, and keep the UI off the public internet.

phpMyAdmin 由 EPEL 提供。EL10 的 Apache 通常搭配 PHP-FPM，不要只裝 `php` 就以為模組已齊。

```bash
sudo dnf -y install epel-release
sudo dnf -y install httpd php php-fpm php-mysqlnd php-mbstring php-json php-xml phpmyadmin
sudo systemctl enable --now php-fpm httpd
```

編輯 `/etc/httpd/conf.d/phpMyAdmin.conf`，限制來源：

```apache
Require ip 127.0.0.1
Require ip 192.168.0.0/16
```

不要使用 `Require all granted` 把管理介面開到公網。優先走 HTTPS、VPN 或 SSH 通道。若只從本機或跳板存取，不必在 firewalld 對全世界開放 `http` / `https`。

```bash
sudo systemctl restart php-fpm httpd
```

[回上一層](README.md)
