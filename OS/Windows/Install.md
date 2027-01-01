# Windows 11 USB 安裝流程

English: Install Windows 11 26H2 from official media. Setup screenshots are from an older build.

內容依 2027-01 公開資訊更新。畫面截圖來自先前安裝紀錄，選單文字可能因版本略有差異。

## 事前準備

1. 材料
   1. 從 [Microsoft 官方頁](https://www.microsoft.com/zh-tw/software-download/windows11) 下載 Windows 11 ISO
      - 目前一般 x64 裝置的正式通道是 Windows 11 26H2
      - 26H1 主要給特定 Qualcomm 裝置，一般 x64 電腦不要優先選它
   2. 至少 16 GB 的 USB
   3. 要安裝的電腦或伺服器
      - Windows 11 需要 TPM 2.0、UEFI、Secure Boot
   4. [Rufus](https://rufus.ie/)：把 ISO 寫成開機 USB

下載後核對 Microsoft 公布的雜湊值。

## 開機 USB 建立

1. 開啟 Rufus
2. 選擇 USB 與 ISO
3. 分割配置選 GPT，目標系統選 UEFI
4. 點選 **執行**

## BIOS / UEFI 設定

1. 關機後插入 USB
2. 開機進入韌體設定（常見按鍵：Del、F2、F10、F12）
3. 建議調整
   1. 開機順序：USB 第一
   2. 開啟 TPM / PTT / fTPM
   3. 開啟 Secure Boot
   4. 關閉 CSM，使用 UEFI
4. 儲存後重新啟動

## Windows 11 安裝

1. 選擇語言後按 **立即安裝**

![立即安裝](images/win-install-now.png)

2. 選擇版本。遠端桌面主機需要專業版以上

![版本](images/win-edition.png)

3. 接受授權

![授權](images/win-license.png)

4. 選 **自訂：只安裝 Windows**

![自訂](images/win-custom.png)

5. 選擇系統碟並繼續
6. 等待安裝並重新啟動

## 系統內設定

1. 設定地區與輸入法
2. Windows 11 26H2 消費版 OOBE 通常要求 Microsoft 帳戶。舊筆記中的「沒有網際網路 → 有限設定」已不可靠，不要依賴來路不明的繞過腳本。實驗室或大量部署請改用 Autounattend.xml，或先完成組織註冊
3. 設定名稱與密碼
4. 依需求調整隱私選項
5. **設定** → **系統** → **關於** → **進階系統設定** → **效能**，可改為最佳效能
6. 重新命名電腦
7. 若需要遠端桌面：專業版以上開啟 **遠端桌面**，並限制來源 IP
8. 伺服器或長時間運算主機可把睡眠設為永不
9. 安裝所有系統更新
10. 重新啟動

[回 OS](../README.md)
