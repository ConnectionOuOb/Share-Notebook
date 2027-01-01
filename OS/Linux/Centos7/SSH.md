# SSH 設定方式（CentOS 7）

> 新系統請改看 [Enterprise Linux SSH](../EnterpriseLinux/SSH.md)。

## 安裝

```bash
sudo yum -y install openssh openssh-server
```

## 設定

1. `sudo vim /etc/ssh/sshd_config`
2. 設定 `Port`
   - 連接埠範圍是 1 到 65535
   - 範例：`Port 2222`
   - 舊筆記中的 `66666` 無效
3. 建議 `PermitRootLogin no`
4. 若改了連接埠，SELinux 需同步：`sudo semanage port -a -t ssh_port_t -p tcp 2222`
5. 儲存後先 `sudo sshd -t`，再重啟 `sshd`

## 服務控制

```bash
sudo systemctl start sshd
sudo systemctl restart sshd
sudo systemctl stop sshd
sudo systemctl status sshd
sudo systemctl enable sshd
```

## 防火牆

```bash
sudo firewall-cmd --permanent --zone=public --add-service=ssh
# 若改過連接埠：
# sudo firewall-cmd --permanent --zone=public --add-port=2222/tcp
sudo firewall-cmd --reload
```

[回上一層](README.md)
