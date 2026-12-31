# SSH（AlmaLinux / Rocky Linux 10）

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
sudo firewall-cmd --reload
```

[回上一層](README.md)
