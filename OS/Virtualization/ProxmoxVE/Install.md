# Proxmox VE USB 安裝流程

English: Install Proxmox VE 9.3 from the official ISO and verify the published SHA256.

## 事前準備

1. 下載 Proxmox VE ISO
   - [產品頁](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
   - [ISO 下載](https://www.proxmox.com/en/downloads/proxmox-virtual-environment/iso/)
   - 2026-12 查核時最新版為 9.3-1，檔案約 1.80 GB
   - x86-64 ISO 的 SHA256：`cc4fc97b9ac3a5712ad5b665195753571923a18e11f5c2ebb113fdc29a50bd36`
   - 下載後核對頁面上的 SHA256，並可用官方 `.asc` 簽章驗證
2. 至少 8 GB 的 USB。ISO 本身已超過 1 GB，建議 8 GB 以上
3. 伺服器需求
   - 64 位元 CPU，並開啟虛擬化指令集
   - 主機至少預留足夠記憶體給 PVE 與後續虛擬機。官方最低需求請以目前文件為準，實務上 1 GB 只夠安裝，不夠跑多台 VM
   - 至少一張網卡
   - 建議使用 SSD / NVMe
4. [Rufus](https://rufus.ie/) 或其他可寫入 ISO 的工具

安裝完成後執行更新：`apt update && apt dist-upgrade`

## 開機 USB 建立

1. 開啟 Rufus
2. 選擇 USB 與 ISO
3. 點選 **執行**

## BIOS / UEFI 設定

1. 關機後插入 USB
2. 進入韌體設定
3. 調整
   1. USB 開機第一
   2. CPU 虛擬化
      - Intel：VT-x、VT-d
      - AMD：SVM。IOMMU 在部分主機板標示為 AMD-Vi 或 IOMMU，不是「AMD-d」
   3. 若要使用 PCIe 穿透，需開啟 IOMMU
4. 儲存後重開

## 基本安裝

1. 選 **Install Proxmox VE**
2. 同意授權
3. 選擇目標硬碟與檔案系統
4. 設定位置與時區
5. 設定 root 密碼與管理者信箱
6. 設定網路
7. 開始安裝
8. 完成後移除 USB
9. 以 `https://{主機IP}:8006` 開啟管理介面

管理介面不要直接暴露到公網。

[回上一層](README.md)

## 參考來源

1. https://www.proxmox.com/en/downloads/proxmox-virtual-environment/iso/
2. https://pve.proxmox.com/wiki/Downloads
