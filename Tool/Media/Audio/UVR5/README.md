# Ultimate Vocal Remover

## 簡介

- 去除人聲、分離音軌的軟體
- 官方網站：[GitHub](https://github.com/Anjok07/ultimatevocalremovergui)
- 官方下載頁：[ultimatevocalremover.com](https://ultimatevocalremover.com/)

2026-12 查核時最新版是 **UVR 6.0.3**（2026-12-18）。UVR6 是 UVR5 的重寫版，支援 Windows、macOS 與 Linux。舊筆記中的 v5.5.0 已過時。

## 安裝方法

1. 到 [Releases](https://github.com/Anjok07/ultimatevocalremovergui/releases/latest) 下載對應系統與顯示卡的安裝檔
2. Windows 請依 NVIDIA / RTX 50 / AMD / DirectML 選擇正確安裝包
3. Linux 請從 [Releases](https://github.com/Anjok07/ultimatevocalremovergui/releases/latest) 下載對應壓縮檔，核對發行頁的檔案後再解壓。不要把遠端腳本直接 pipe 到 shell

只從官方 GitHub 或 ultimatevocalremover.com 下載。

## 可用指令

1. Windows PowerShell 批量改檔名

```powershell
$c = 1
Get-ChildItem *.mp3 | ForEach-Object {
  Rename-Item $_ -NewName ("newName-{0}.mp3" -f $c)
  $c++
}
```

## 參考來源

1. https://github.com/Anjok07/ultimatevocalremovergui
2. https://ultimatevocalremover.com/

[回 Tool](../../../README.md)
