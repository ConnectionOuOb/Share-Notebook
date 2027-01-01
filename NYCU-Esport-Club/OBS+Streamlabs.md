# Streamlabs 手機投影到 OBS Studio

官方說明：[Mobile LAN Streaming Source Guide](https://streamlabs.com/content-hub/post/mobile-lan-streaming-source-guide)

## 先備條件

1. 手機與電腦在同一個區域網路
2. 手機使用 Wi-Fi，不要用行動網路
3. 路由器若開啟 AP / client isolation，裝置之間可能無法互通
4. 目前官方 LAN Streaming 流程以 Android 版 Streamlabs 為準

## 步驟

### 手機端

1. 開啟 Streamlabs
2. 選單進入 **LAN Streaming**
3. 選擇解析度與位元率，編碼維持 H.264
4. 開始後點 **Get Stream URL**
5. 複製頁面上的 FLV 串流網址

### 電腦端

1. 開啟 OBS Studio
2. 開啟或新建場景
3. 新增 **媒體來源**
4. 取消 **本機檔案**
5. 在輸入欄貼上剛才的 URL
6. 調整大小
7. 確認畫面後再開始直播

LAN URL 可能每次重開都改變。畫面空白時重新向手機取得網址。

[回 NYCU Esport Club](README.md)
