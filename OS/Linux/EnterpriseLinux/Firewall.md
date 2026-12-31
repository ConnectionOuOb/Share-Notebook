# 防火牆（firewalld）

EL10 預設使用 firewalld。

```bash
sudo dnf -y install firewalld
sudo systemctl enable --now firewalld
sudo firewall-cmd --list-all
```

開啟服務或連接埠：

```bash
sudo firewall-cmd --permanent --add-service=https
sudo firewall-cmd --permanent --add-port=1234/tcp
sudo firewall-cmd --reload
```

`--add-service` 使用服務名稱，例如 `ssh`、`http`、`https`，後面不加 `/tcp`。

[回上一層](README.md)
