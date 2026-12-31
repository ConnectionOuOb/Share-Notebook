# Proxmox 連接埠轉發

## 用途

把虛擬機的特定連接埠對應到主機連接埠，例如：

- VM SSH 22 → 主機 2222
- VM RDP 3389 → 主機 3389 以外的高位埠

Proxmox VE 9 的網頁介面仍沒有這項功能，需要在主機上設定 NAT。把 SSH、RDP 直接轉到公網風險很高，優先使用 VPN。

PVE 9 預設仍是 iptables 版 `pve-firewall`。nftables 版 `proxmox-firewall` 可在節點防火牆選項啟用。轉發規則與防火牆後端要一起規劃，改完後先在實驗環境驗證。

## nftables 範例

編輯 `/etc/nftables.conf` 前先備份。以下假設：

- 外網介面：`vmbr0`
- 內網網段：`10.10.10.0/24`
- 把主機 TCP 2222 轉到 `10.10.10.10:22`

```nft
table ip nat {
  chain prerouting {
    type nat hook prerouting priority dstnat; policy accept;
    iifname "vmbr0" tcp dport 2222 dnat to 10.10.10.10:22
  }

  chain postrouting {
    type nat hook postrouting priority srcnat; policy accept;
    oifname "vmbr0" ip saddr 10.10.10.0/24 masquerade
  }
}
```

並開啟轉發：

```bash
echo 'net.ipv4.ip_forward=1' | sudo tee /etc/sysctl.d/99-ip-forward.conf
sudo sysctl --system
sudo nft -f /etc/nftables.conf
sudo systemctl enable --now nftables
```

若只是公開 HTTP/HTTPS，優先用反向代理，不要把管理埠直接 DNAT 出去。

## 舊版 iptables 作法

舊筆記使用 `/etc/network/interfaces` 的 `post-up` 規則。PVE 9 仍可能可用，但新部署優先用 nftables，並把規則做成可開機載入的設定檔，不要只靠一次性指令。

[回 Proxmox VE](README.md)
