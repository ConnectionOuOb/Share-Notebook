# Linux 基礎篇

## 常見發行版家族

- Red Hat 系：RHEL、AlmaLinux、Rocky Linux、CentOS Stream
- Debian 系：Debian、Ubuntu
- Arch

CentOS Linux 已停止。新的 RHEL 相容系統請看 [AlmaLinux / Rocky Linux](../../OS/Linux/EnterpriseLinux/README.md)。

## 查看連線

- `ss -antup` 是目前較常見的指令
- 舊指令 `netstat -antup`
  - `a`：所有連線與監聽埠
  - `t`：TCP
  - `u`：UDP
  - `n`：以數字顯示
  - `p`：顯示 PID

## SELinux

- 強制存取控制機制，用來限制行程可存取的檔案與資源

## 主機與 IP 對應

- `/etc/hosts`

[回筆記目錄](README.md)
