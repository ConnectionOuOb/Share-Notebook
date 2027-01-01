# Audio Slicer

## 簡介

- 音檔切分 Python 腳本
- 官方網站：[openvpi/audio-slicer](https://github.com/openvpi/audio-slicer)

## 下載方法

1. 下載腳本：[slicer2.py](https://raw.githubusercontent.com/openvpi/audio-slicer/main/slicer2.py)
2. 安裝依賴：`pip install numpy librosa`

從 GitHub raw 下載後，先核對內容再執行。

## 可運行配置

- [conda yml](conda_env.yml)：2023 年 Windows 快照，僅供對照

## 指令

```bash
python slicer2.py audio [--out OUT] [--db_thresh DB_THRESH] [--min_length MIN_LENGTH] [--min_interval MIN_INTERVAL] [--hop_size HOP_SIZE] [--max_sil_kept MAX_SIL_KEPT]
```

- `db_thresh`：RMS 低於此值視為靜音，預設 -40
- `min_length`：最小長度（毫秒），預設 5000
- `min_interval`：靜音最短間隔（毫秒），預設 300
- `hop_size`：RMS frame 長度（毫秒），CLI 預設 10。數值愈大切得愈粗、速度愈快
- `max_sil_kept`：切片周圍保留的最大靜音。目前 `slicer2.py` CLI 預設是 500；舊 README 文字寫 1000，以原始碼為準

目錄批次處理（Windows cmd，路徑加引號）：

```bat
for %i in ("{輸入的目錄}\*") DO @python slicer2.py "%i" --out "{輸出的目錄}"
```

若寫成 `.bat`，把 `%i` 改成 `%%i`。

## 參考來源

1. https://github.com/openvpi/audio-slicer

[回 Tool](../../../README.md)
