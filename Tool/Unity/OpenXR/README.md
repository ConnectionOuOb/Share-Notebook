# OpenXR

## 簡介

- [OpenXR 1.1 規範](https://registry.khronos.org/OpenXR/specs/1.1-khr/html/xrspec.html)
- OpenXR 是 XR 應用與 runtime 之間的 API，涵蓋 VR / AR / MR 的硬體管理與追蹤

2026-12 查核時規範版本為 1.1.67。

## 安裝

舊筆記使用 VIVE Wave / OpenXR Android 的 scoped registry：

- Name: VIVE
- URL: https://npm-registry.vive.com
- Scope: com.htc.upm

HTC 已標示該 legacy plugin 不再更新，行動內容請改用目前的 [VIVE OpenXR](https://developer.vive.com/resources/openxr/) 與 Unity OpenXR 套件流程。安裝前以 VIVE 開發者文件為準。

Unity 內建 OpenXR 路徑通常是：

1. **Edit** → **Project Settings** → **XR Plug-in Management**
2. 啟用 **OpenXR**
3. 再依目標裝置安裝對應 runtime / vendor plugin

## 參考來源

1. https://registry.khronos.org/OpenXR/
2. https://developer.vive.com/resources/openxr/openxr-mobile/tutorials/unity/how-install-vive-wave-openxr-plugin/
