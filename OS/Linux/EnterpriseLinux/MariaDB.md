# MariaDB（AlmaLinux / Rocky Linux 10）

English: Install MariaDB on EL10, then log in with the local Unix socket. Do not expose port 3306.

AlmaLinux / Rocky Linux 10 預設 MariaDB 10.11。`root@localhost` 使用 `unix_socket`，一般使用者執行 `mariadb -u root` 會得到 Access denied。

```bash
sudo dnf -y install mariadb-server
sudo systemctl enable --now mariadb
sudo mariadb-secure-installation
```

`mysql_secure_installation` 仍是相容名稱。登入：

```bash
sudo mariadb
```

預設只應讓本機或受信任網段連線。不要把 3306 直接開到公網。應用程式請另建專用帳號，不要把資料庫 root 開給遠端。

[回上一層](README.md)
