# CodeFormer

## 簡介

- 圖片／影片修復與超解析
- 官方網站：[sczhou/CodeFormer](https://github.com/sczhou/CodeFormer)

官方 README 仍以 Python 3.8、PyTorch >= 1.7.1 為準。專案依賴偏舊，新環境可能遇到套件衝突。

## 安裝方法

1. [安裝 Git](../../../ProgramEnvironment/Git/README.md)
2. [安裝 Conda](../../../ProgramEnvironment/Conda/README.md)
3. `git clone https://github.com/sczhou/CodeFormer`
4. `cd CodeFormer`
5. `conda create -n codeformer python=3.8 -y`
6. `conda activate codeformer`
7. `pip3 install -r requirements.txt`
8. `python basicsr/setup.py develop`
9. 若要用 dlib 做人臉偵測：`conda install -c conda-forge dlib`
10. 若要處理影片：`conda install -c conda-forge ffmpeg`

若系統已安裝另一份 `basicsr`，可能與專案內建版本衝突。

## 可運行配置

- [conda yml](conda_env.yml)：2023 年 Windows 快照，含過期套件，不要直接當正式環境

## 前置動作

1. 下載 facelib 預訓練模型到 `weights/facelib`
   - `python scripts/download_pretrained_models.py facelib`
   - `python scripts/download_pretrained_models.py dlib`（使用 dlib 時）
2. 下載 CodeFormer 預訓練模型到 `weights/CodeFormer`
   - `python scripts/download_pretrained_models.py CodeFormer`

下載腳本會連到 GitHub Releases 或雲端硬碟。執行前先看腳本內容。

## 使用指令

- `-i` / `--input_path`：輸入路徑
- `-o` / `--output_path`：輸出路徑
- `-w`：0 到 1。較小偏向品質，較大偏向保真

臉部修復：

```bash
python inference_codeformer.py -w 0.5 --has_aligned --input_path {Input資料夾或圖片的位置}
```

圖像全局加強：

```bash
python inference_codeformer.py -w 0.7 --input_path {Input資料夾或圖片的位置}
```

影片修復：

```bash
python inference_codeformer.py --bg_upsampler realesrgan --face_upsample -w 1.0 --input_path {Input影片的路徑}
```

## 參考來源

1. https://github.com/sczhou/CodeFormer

[回 Tool](../../../README.md)
