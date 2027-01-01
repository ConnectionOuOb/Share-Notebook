# Hugging Face Transformers

English: Transformers v5 needs Python 3.11+ and PyTorch 2.6+. TensorFlow installs are obsolete.

## 簡介

- Transformer 模型框架，目前以 PyTorch 為後端
- [官網](https://huggingface.co/)
- [GitHub](https://github.com/huggingface/transformers)
- [安裝文件](https://huggingface.co/docs/transformers/installation)

Transformers v5 起已移除 TensorFlow 與 JAX 支援。舊筆記中的 `tensorflow-gpu=2.5.0` 不再適用。

目前官方測試條件（2026-12 查核）：Python 3.11+、PyTorch 2.6+。套件版本以 PyPI 當下為準。

## 安裝方法

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install "transformers[torch]"
```

或：

```bash
conda create -n hf python=3.11 -y
conda activate hf
conda install conda-forge::transformers
pip install torch
```

資料集：

```bash
pip install datasets
```

## 使用方法

1. Transformers
   - 文字分類
     1. `transformers.AutoModelForSequenceClassification.from_pretrained`
     2. `transformers.TrainingArguments`
     3. `transformers.Trainer`
2. Tokenizers
   - [GitHub](https://github.com/huggingface/tokenizers)
   - `Tkz = transformers.AutoTokenizer.from_pretrained(預訓練模型名稱)`
   - `Tkz = transformers.DistilBertTokenizer.from_pretrained(預訓練模型名稱)`
   - `encoded = Tkz(input_str, padding=True, truncation=True)`
   - `Revert_words = Tkz.convert_ids_to_tokens(encoded["input_ids"])`
   - `revert_str = Tkz.decode(encoded["input_ids"], skip_special_tokens=True)`
3. Datasets
   - [GitHub](https://github.com/huggingface/datasets)
   - [Hub](https://huggingface.co/datasets)
   - `Info = datasets.load_dataset_builder("資料集名稱")`
   - `DB = datasets.load_dataset("資料集名稱")`
   - 本地：`datasets.load_dataset("檔案類型", data_files="資料集名稱.檔案類型")`
   - 遠端：`datasets.load_dataset("檔案類型", data_files="遠端資料集網址")`
   - 串流：`datasets.load_dataset("json", data_files=data_files, split="train", streaming=True)`
   - `next(iter(DB))`
   - `DB.shuffle(buffer_size=20_000, seed=9487)`

載入 Hub 模型時，優先指定 `revision` 為 commit hash，避免遠端權重被悄悄替換。

## 參考來源

1. https://github.com/huggingface/transformers
2. https://huggingface.co/docs/transformers/installation

[回 Tool](../../README.md)
