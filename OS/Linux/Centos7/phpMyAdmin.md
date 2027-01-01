# phpMyAdmin 設定方式（CentOS 7）

> 新系統請改看 [Enterprise Linux phpMyAdmin](../EnterpriseLinux/phpMyAdmin.md)。

## 安裝

1. 確認 httpd
   - `sudo systemctl status httpd`
   - 若未安裝：`sudo yum install httpd -y`
   - `sudo firewall-cmd --add-service=http --permanent`
   - `sudo firewall-cmd --reload`
2. `sudo yum install php -y`
3. `sudo systemctl restart httpd`
4. `sudo yum install epel-release -y`
5. `sudo yum install phpmyadmin -y`

CentOS 7 結束支援後，EPEL 與 base 套件庫可能需改指向封存來源。

## 修改連入設定

編輯 `/etc/httpd/conf.d/phpMyAdmin.conf`：

- 預設常見限制是 `Require ip 127.0.0.1`
- 可改成特定 IP 或網段，例如 `Require ip 192.168.0.0/16`
- `Require all granted` 會對所有來源開放，不要用在公網主機

```bash
sudo systemctl restart httpd
```

優先使用 HTTPS 與 VPN。`Require ip 192.168` 不是合法 Apache 網段寫法，請用 `192.168.0.0/16` 這類 CIDR。

[回上一層](README.md)
