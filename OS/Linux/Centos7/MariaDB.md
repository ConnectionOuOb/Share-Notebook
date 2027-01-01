# MariaDB 設定方式（CentOS 7）

> 新系統請改看 [Enterprise Linux MariaDB](../EnterpriseLinux/MariaDB.md)。CentOS 7 套件庫已停止更新。

## 安裝

CentOS 7 結束支援後，預設鏡像可能失效，需改指向 vault。

```bash
sudo yum install mariadb-server
sudo systemctl enable --now mariadb
```

## 服務控制

```bash
sudo systemctl start mariadb
sudo systemctl restart mariadb
sudo systemctl stop mariadb
sudo systemctl status mariadb
sudo systemctl enable mariadb
```

## 安全性設定

```bash
sudo mysql_secure_installation
```

## 修改資料庫儲存位置

1. `sudo systemctl stop mariadb.service`
2. 準備新目錄並設權限
   - `sudo mkdir -p "{要存的目錄}"`
   - `sudo chown mysql:mysql "{要存的目錄}"`
   - `sudo chmod 750 "{要存的目錄}"`
3. `sudo cp -rp /var/lib/mysql/. "{要存的目錄}/"`
4. 在 `/etc/my.cnf` 的 `[mysqld]` 設定 `datadir` 與 `socket`
5. 若啟用 SELinux：
   - `sudo semanage fcontext -a -t mysqld_db_t "{要存的目錄}(/.*)?"`
   - `sudo restorecon -Rv "{要存的目錄}"`
6. `sudo systemctl start mariadb`

`chmod 777` 不可用在資料庫目錄。路徑請加引號，避免空白或萬用字元被 shell 展開。

## 常用指令

```bash
mysql -u root -p
exit
```

不要把 3306 開到公網。

[回上一層](README.md)

## 參考來源

1. https://blog.gtwang.org/linux/centos-7-install-mariadb-mysql-server-tutorial/
