# DrumMania Skill 網頁更新與發佈

適用於更新 GITADORA GALAXY WAVE DELTA 的 DrumMania 成績。專案規範見 [AGENTS.md](AGENTS.md)，官方擷取網址見 [README.md](README.md)。

## 1. 從 KONAMI 擷取成績

1. 使用已登入的瀏覽器開啟官方個人資料、DrumMania HOT（`gtype=dm&stype=1`）與 OTHER（`gtype=dm&stype=0`）頁面。若需要驗證，交由使用者在官方頁面完成登入。
2. 在三頁分別用瀏覽器的唯讀 DOM evaluator 執行 [read-konami-page.js](scripts/read-konami-page.js)。另外從個人頁取得玩家顯示名稱和稱號。
3. 將結果存成 `work/capture.json`，頂層欄位使用 `player`、`title`、`profile`、`HOT`、`OTHER`。後三項填入擷取函式對應頁面的原始回傳值。
4. 在 HOT 與 OTHER 頁分別用 Page Assets 匯出 `rows[].cover` 對應的封面。各組的 `manifest.json` 與相鄰圖片檔須一起保留。封面依官方紀錄的 URL 核對。

## 2. 產生並驗證離線 HTML

在專案根目錄執行下列指令，將兩個 manifest 變數替換為實際匯出路徑。

```powershell
$hotManifest = 'C:\path\to\hot\manifest.json'
$otherManifest = 'C:\path\to\other\manifest.json'
python scripts/update_skill.py work/capture.json $hotManifest $otherManifest
```

- 產生器以整數百分位加總各曲 Skill。兩組加總與官方 DrumMania Skill 一致且資料驗證通過後，才會替換 `outputs/drummania-skill.html`。失敗時修正擷取資料，再重新執行。
- 在瀏覽器本機開啟 HTML，核對 HOT／OTHER 的曲目數、排序、譜面標籤與封面。驗證無網路時仍可顯示封面，並檢查曲名搜尋、無結果提示及清除搜尋後的結果。
- 如需調整版面，編輯 [skill.template.html](scripts/skill.template.html) 後重新產生。

## 3. 推送並確認 GitHub Pages

使用者要求發佈時，先確認目前分支是 `main`，`origin` 指向 [kilfucjp/gitadora-drummania-skill](https://github.com/kilfucjp/gitadora-drummania-skill)，並以 `git status --short` 和 `git diff --stat` 核對要提交的變更。公開 repo 僅提交交付網頁及專案程式與文件。擷取暫存檔留在 `work/`，登入憑證、Cookie、卡號與帳號識別碼都不得提交。

```powershell
git add -- outputs/drummania-skill.html
git diff --cached --stat
git commit -m "Update DrumMania Skill results"
git push origin main
```

[GitHub Pages 設定](https://github.com/kilfucjp/gitadora-drummania-skill/settings/pages)使用 `main` 的根目錄作為發佈來源。推送後，在 [Actions](https://github.com/kilfucjp/gitadora-drummania-skill/actions) 等待這次提交的 Pages 部署完成，再直接開啟 [公開 Skill 網頁](https://kilfucjp.github.io/gitadora-drummania-skill/outputs/drummania-skill.html)。將線上總分及曲目數與本機核對，確認封面載入及搜尋可用，再將網址交給使用者。
