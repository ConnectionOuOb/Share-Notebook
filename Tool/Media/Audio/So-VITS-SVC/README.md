# SoftVC VITS Singing Voice Conversion

## 簡介

- 使用 SoftVC 內容編碼器取得音訊特徵，再交給 VITS 生成歌聲
- 官方倉庫：[svc-develop-team/so-vits-svc](https://github.com/svc-develop-team/so-vits-svc)

該倉庫已在 2023-11-11 封存，預設分支是 `4.1-Stable`。舊筆記寫的 4.0 仍可對照，但不會再有官方更新。

官方 README 提到的後續方向包括：

- MoeVoiceStudio（後來移到 [DragonianVoice](https://github.com/PriesiaMioShirakana/DragonianVoice)）
- [34j/so-vits-svc-fork](https://github.com/34j/so-vits-svc-fork)
- 即時轉換：[w-okada/voice-changer](https://github.com/w-okada/voice-changer)
- 另一常見方案：[RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI)

只轉換自己擁有或已獲授權的聲音。

## 安裝方法

1. [安裝 Git](../../../ProgramEnvironment/Git/README.md)
2. [安裝 Conda](../../../ProgramEnvironment/Conda/README.md)
3. `git clone -b 4.1-Stable https://github.com/svc-develop-team/so-vits-svc`
4. `cd so-vits-svc`
5. `conda create -n so-vits-svc python=3.8 -y`
6. `conda activate so-vits-svc`
7. 安裝套件
   - Windows：依倉庫內 `requirements_win.txt` 與當時可用的 PyTorch / CUDA 組合安裝
   - Linux：`pip install -r requirements.txt`

舊指令 `pytorch==1.13.1` + CUDA 11.7 只適用當時環境。新顯示卡請先查 PyTorch 目前支援的 CUDA 版本。

## 可運行配置

- [conda yml](conda_env.yml)：2023 年 Windows 快照，含過期套件

## 前置動作

1. 擇一下載 encoder
   1. ContentVec（建議）
      - [Hugging Face](https://huggingface.co/innnky/contentvec/blob/main/checkpoint_best_legacy_500.pt)
      - `wget -P pretrain/ https://huggingface.co/innnky/contentvec/resolve/main/checkpoint_best_legacy_500.pt`
      - 官方也提供較小的替代檔：下載 `hubert_base.pt` 後改名為 `checkpoint_best_legacy_500.pt`
      - `wget -O pretrain/checkpoint_best_legacy_500.pt https://huggingface.co/lj1995/VoiceConversionWebUI/resolve/main/hubert_base.pt`
   2. hubertsoft
      - [hubert-soft-0d54a1f4.pt](https://github.com/bshall/hubert/releases/download/v0.1/hubert-soft-0d54a1f4.pt)
2. （可選）下載預訓練底模到 `logs/44k`
3. （可選）NSF-HIFIGAN
   - [nsf_hifigan_20221211.zip](https://github.com/openvpi/vocoders/releases/download/nsf-hifigan-v1/nsf_hifigan_20221211.zip)

舊的 `http://obs.cstcloud.cn/...` 載點已無法連線。`.pt` 權重是 pickle 格式，只載入可信來源。

## 資料前處理

- 目標：每個訓練音檔約 5 到 15 秒，盡量乾淨
- 可用工具
  1. [UVR](../UVR5/README.md)
  2. [Audio Slicer](../AudioSlicer/README.md)
- 資料集放在 `dataset_raw`

```
dataset_raw
├───speaker0
│   ├───xxx1-xxx1.wav
│   └───...
└───speaker1
    ├───xx2-0xxx2.wav
    └───...
```

## 使用指令

實際參數以 `4.1-Stable` README 為準。常見流程：

1. `python resample.py`
2. `python preprocess_flist_config.py --speech_encoder vec768l12`
3. `python preprocess_hubert_f0.py --f0_predictor dio`
4. `python train.py -c configs/config.json -m 44k`
5. `python inference_main.py -m "logs/44k/G_xxxx.pth" -c "configs/config.json" -n "input.wav" -t 0 -s "speaker"`

## 參考來源

1. https://github.com/svc-develop-team/so-vits-svc

[回 Tool](../../../README.md)
