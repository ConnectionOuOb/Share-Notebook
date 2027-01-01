# 建立 Windows 11 虛擬機

依 [Proxmox Windows 11 guest best practices](https://pve.proxmox.com/wiki/Windows_11_guest_best_practices) 與既有截圖整理。截圖來自較早的 PVE 介面，欄位名稱可能略有差異。

## 事前準備

1. 上傳 Windows 11 ISO
2. 上傳 [VirtIO 驅動 ISO](https://pve.proxmox.com/wiki/Windows_VirtIO_Drivers)
   - 穩定版：https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/stable-virtio/virtio-win.iso
   - 2026-12 查核時建議版本為 0.1.302

## Proxmox 設定

1. 點選 **建立 VM**
2. 設定 ID 與名稱
3. 作業系統
   - 使用 Windows 11 ISO
   - 客體作業系統選 **Microsoft Windows 11/2022/2025**
4. 系統
   - 啟用 QEMU Agent
   - 設定 EFI 與 TPM 儲存
   - Windows 11 需要 TPM 與 UEFI

![系統設定](images/win11-system.png)

截圖來自較早介面，圖中的 QEMU Agent 可能尚未勾選；實際建立時請勾選。

5. 磁碟：SCSI，控制器選 VirtIO SCSI single

![磁碟](images/win11-disk.png)

6. CPU：需要巢狀虛擬化時選 `host`

![CPU](images/win11-cpu.png)

截圖中的類別是預設 `kvm64`。一般 Windows 11 客體可維持預設；只有需要巢狀虛擬化或完整 CPU 旗標時才改 `host`。

7. 記憶體

![記憶體](images/win11-memory.png)

8. 網路：VirtIO (paravirtualized)

![網路](images/win11-network.png)

9. 另外新增一顆 CD/DVD，掛載 VirtIO ISO
10. 完成

## Windows 11 設定

1. 啟動虛擬機並開啟主控台
2. **立即安裝**

![立即安裝](../../Windows/images/win-install-now.png)

3. 選擇版本。遠端桌面需要專業版以上

![版本](../../Windows/images/win-edition.png)

4. 接受授權

![授權](../../Windows/images/win-license.png)

5. 選自訂安裝

![自訂](../../Windows/images/win-custom.png)

6. 若看不到磁碟，按 **載入驅動程式**，從 VirtIO ISO 載入：
   - `vioscsi\w11\amd64`
   - `NetKVM\w11\amd64`
   - `Balloon\w11\amd64`

![VirtIO 驅動](images/virtio-driver.png)

7. 選系統碟並繼續安裝
8. 完成地區、輸入法、帳戶與密碼設定
9. 進入系統後執行 VirtIO ISO 內的 `virtio-win-gt-x64.msi`
10. 若已啟用 QEMU Agent，再安裝 `guest-agent\qemu-ga-x86_64.msi`

![網路驅動](images/ethernet-driver.png)

11. 安裝系統更新
12. 視需要開啟遠端桌面，並限制來源
13. 關機後可再新增資料碟或第二張網卡

![額外網卡](images/extra-nic.png)

14. 退出安裝 ISO
15. 開機後到磁碟管理初始化新磁碟

[回 Proxmox VE](README.md)
