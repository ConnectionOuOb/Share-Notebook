# Git / GitHub 筆記

English: Create a repository, commit on a feature branch, and keep private keys off GitHub.

## 大綱

1. [簡介](#簡介)
2. [建立儲存庫](#建立儲存庫-以-github-為範例)
3. [專案建置設定](#專案建置設定)
4. [後續工作流程](#後續工作流程)
5. [合併分支](#合併分支)
6. [回復版本](#回復版本)
7. [附錄](#附錄)
8. [參考](#參考)

## 簡介

- Git 的功能
  - 版本控制：為專案每個時間的修改留下可追蹤紀錄
  - 團隊協作：透過分支建立與合併，讓多人在同一專案上有序協作
- Git 的架構

![Git 架構](images/architecture.png)

圖中的 `$git add` 只是提示字元裝飾。實際流程是工作區 → `git add` → 暫存區 → `git commit` → 本地儲存庫。

## 建立儲存庫（以 GitHub 為範例）

### 本地

1. 開啟 Terminal
2. `cd {專案位置}`
3. `git init`
4. 建立成功

### 遠端

1. 登入 [GitHub](https://github.com/login)
2. 到 [Dashboard](https://github.com/)
3. 點選 **New**

![New](images/new-repo.png)

4. 設定 Repository

![Repository 設定](images/repo-settings.png)

- Owner：個人或組織
- Repository name：同一 Owner 下不可重名
- Description：可留空
- Public / Private
  - Public：任何人都能看到
  - Private：預設只有擁有者可見，可再授權他人或 Team

5. 初始化設定
6. 點選 **Create repository**

## 專案建置設定

### 從遠端拉到本地

- HTTPS：`git clone https://github.com/{Owner}/{Repo}.git`
- SSH：`git clone git@github.com:{Owner}/{Repo}.git`

例如：

```bash
git clone https://github.com/ConnectionOuOb/Share-Notebook.git
git clone git@github.com:ConnectionOuOb/Share-Notebook.git
```

### 從本地上傳遠端

1. 確認已執行 `git init`
2. 先 `git add`，再 `git commit -m "First commit"`
3. GitHub 預設分支是 `main`：`git branch -M main`
4. 設定遠端
   - HTTPS：`git remote add origin https://github.com/{Owner}/{Repo}.git`
   - SSH：先把本機公鑰加到 GitHub，再執行 `git remote add origin git@github.com:{Owner}/{Repo}.git`
5. `git push -u origin main`

後續若已設定過 `origin`，不要重複 `git remote add`。先用 `git remote -v` 確認。

## 後續工作流程

![Git 工作流程](images/workflow.jpg)

圖中的預覽分支寫成 `develop`。本儲存庫實際使用 `dev`。

### 命令列

1. 建立分支：`git switch -c {branch 名稱}`
   - 建議用用途命名，例如 `docs/refresh-notes`、`fix/broken-link`
2. 確認目前分支：`git branch --show-current`
3. 修改檔案後用 `git status` 檢查
4. 需要時先 `git pull --rebase`
5. `git add {檔案}` 或 `git add .`
6. `git commit -m "docs: 更新說明"`
7. `git push -u origin HEAD`

本儲存庫分支約定：

- `main`：正式筆記
- `dev`：預覽
- 修補分支合併到 `dev` 後刪除

### GitHub Desktop

- 官方支援 Windows 與 macOS，沒有官方 Linux 版
- 下載：[GitHub Desktop](https://desktop.github.com/)
- Linux 請用命令列，或自行評估社群版本

## 合併分支

- GitHub
  1. 開啟 **Pull requests**
  2. **New pull request**
  3. `base` 是要合併進去的目標分支
  4. `compare` 是來源分支
  5. 建立後再合併
- 本地
  1. `git switch {目標分支}`
  2. `git merge {來源分支}`

## 回復版本

- `git revert {commit}`：新增一筆反向提交，適合已推送的紀錄
- `git reset --hard {commit}`：直接移動分支指標，會丟掉之後的本地修改。已推送到共用分支時不要用

## 附錄

### 把 SSH 公鑰加到 GitHub

1. `ssh-keygen -t ed25519 -C "{你的Email}"`
2. 複製 `~/.ssh/id_ed25519.pub`，格式為 `ssh-ed25519 ... {Email}`。若畫面提示金鑰已存在，不要覆寫，除非確定要換新金鑰
3. GitHub → 頭像 → **Settings** → **SSH and GPG keys** → **New SSH key**
4. 貼上公鑰後儲存

![金鑰路徑](images/ssh-key-path.png)
![頭像](images/github-avatar.png)
![Settings](images/github-settings.png)
![SSH keys](images/ssh-keys-page.png)
![貼上公鑰](images/ssh-key-paste.png)

私鑰不可上傳、不可提交到儲存庫。

### 其餘指令

```bash
git config --global user.name "{你的名字}"
git config --global user.email "{你的Email}"
git config --list
git log --oneline
```

## 參考

- [Git 官方文件](https://git-scm.com/doc)
- [GitHub Docs](https://docs.github.com/)
- [命名規則](Rule.md)

[回 Tool](../README.md)
