# CentOS 7 USB 安裝流程

> CentOS 7 已於 2024-06-30 停止支援。新安裝請改用 [AlmaLinux / Rocky Linux 10](../EnterpriseLinux/README.md)。

## 事前準備

1. 材料
   1. CentOS 7 ISO 只能從封存來源取得
      - [CentOS 官網](https://www.centos.org/)
      - [vault.centos.org](https://vault.centos.org/)
      - 舊交大鏡像 `centos.cs.nctu.edu.tw` 已無法連線
   2. USB 最小容量
      - Minimal：至少 4 GB
      - DVD：至少 8 GB
      - Everything：至少 16 GB
   3. 要安裝的伺服器
   4. [Rufus](https://rufus.ie/)

## 開機 USB 建立

1. 開啟 Rufus
2. 選擇 USB 與 ISO
3. 點選 **執行**

## BIOS 設定

1. 關機後插入 USB
2. 進入韌體設定
3. 將 USB 設為第一開機裝置
4. 儲存後重開

## 基本安裝

1. 選擇 **Install CentOS 7**

![安裝畫面](images/install-boot.png)

2. 選擇語言
3. 設定時區
4. 設定語言支援
5. 設定軟體選擇
6. 安裝目的地與分割
7. 先完成網路與主機名稱
8. 開始安裝
9. 設定 root 密碼
10. 建立第一位使用者
11. 安裝完成後重新啟動
12. 移除 USB，或把 USB 開機順序調後
13. 安裝後立刻規劃遷移，因為系統已無安全更新

[回上一層](README.md)
