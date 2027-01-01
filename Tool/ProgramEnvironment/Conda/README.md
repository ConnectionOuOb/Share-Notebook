# Conda

## 安裝

- [Anaconda / Miniconda 安裝說明](https://www.anaconda.com/docs/getting-started/installation)
- [conda 官方安裝文件](https://docs.conda.io/projects/conda/en/stable/user-guide/install/index.html)
- 社群發行版：[Miniforge](https://github.com/conda-forge/miniforge)

Anaconda 預設頻道受其服務條款約束。個人、學校與小型團隊通常可用，商業環境請先核對條款。

## 常用指令

1. 更新
   - 更新 conda：`conda update conda`
   - 更新全部套件：`conda update --all`
   - 更新單一套件：`conda update {套件名稱}`
2. 安裝
   - `conda install {套件名稱}`
   - `conda install {套件名稱1} {套件名稱2}`
   - `conda install {套件名稱}={套件版本}`
3. 移除
   - `conda uninstall {套件名稱}`
4. 環境
   - 列出環境：`conda env list`
   - 建立空環境：`conda create -n {名稱}`
   - 指定 Python：`conda create -n {名稱} python={版本}`
   - 進入：`conda activate {名稱}`
   - 離開：`conda deactivate`
   - 匯出：`conda env export > {yml}`
   - 用 yml 建立：`conda env create -f {yml}`
   - 重新命名：先 `conda deactivate`，再 `conda rename -n {舊名稱} {新名稱}`

本儲存庫內的 `conda_env.yml` 是 2023 年左右的 Windows 快照，含過期套件。新環境請依各工具目前官方文件安裝。

[回 Tool](../../README.md)
