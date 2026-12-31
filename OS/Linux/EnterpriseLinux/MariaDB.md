# MariaDB（AlmaLinux / Rocky Linux 10）

```bash
sudo dnf -y install mariadb-server
sudo systemctl enable --now mariadb
sudo mysql_secure_installation
```

登入：

```bash
mysql -u root -p
```

預設只應讓本機或受信任網段連線。不要把 3306 直接開到公網。

[回上一層](README.md)
