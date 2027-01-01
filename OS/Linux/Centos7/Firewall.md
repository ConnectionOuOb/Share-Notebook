# 防火牆設定（CentOS 7）

> 新系統請改看 [Enterprise Linux 防火牆](../EnterpriseLinux/Firewall.md)。

## 安裝

1. 確認 iptables 服務沒有同時搶管防火牆
   - `sudo systemctl status iptables`
   - 若正在執行：`sudo systemctl stop iptables`
   - `sudo systemctl mask iptables`
2. `sudo yum -y install firewalld`
3. `sudo systemctl enable --now firewalld`

## 常用設定

```bash
sudo firewall-cmd --list-all
sudo firewall-cmd --reload
sudo firewall-cmd --permanent --zone=public --add-port=1234/tcp
sudo firewall-cmd --permanent --zone=public --add-service=ftp
```

`--add-service` 使用服務名稱，不要寫成 `--add-service=ftp/tcp`。

## 服務控制

```bash
sudo systemctl start firewalld
sudo systemctl restart firewalld
sudo systemctl stop firewalld
sudo systemctl status firewalld
sudo systemctl enable firewalld
```

## 參考來源

1. https://blog.gtwang.org/linux/centos-7-firewalld-command-setup-tutorial/

[回上一層](README.md)
