# SSH（AlmaLinux / Rocky Linux 10）

English: Install OpenSSH, disable root login, and update firewalld plus SELinux if the port changes.

## 安裝

```bash
sudo dnf -y install openssh-server
sudo systemctl enable --now sshd
```

## 設定

編輯 `/etc/ssh/sshd_config`：

- `Port` 必須介於 1 到 65535。範例：`Port 2222`
- 建議 `PermitRootLogin no`
- 建議改用金鑰登入，並視情況設 `PasswordAuthentication no`

若改了連接埠，SELinux 也要放行：

```bash
sudo dnf -y install policycoreutils-python-utils
sudo semanage port -a -t ssh_port_t -p tcp 2222
```

套用：

```bash
sudo sshd -t
sudo systemctl restart sshd
```

## 防火牆

```bash
sudo firewall-cmd --permanent --add-service=ssh
# 若改過連接埠：
# sudo firewall-cmd --permanent --add-port=2222/tcp
# sudo firewall-cmd --permanent --remove-service=ssh
sudo firewall-cmd --reload
```

改埠後先保留目前工作階段，確認新埠可登入再關閉舊埠。

[回上一層](README.md)
