# GITADORA DrumMania Skill

這是一份 GITADORA GALAXY WAVE DELTA 的個人 DrumMania Skill 網頁。HOT 與 OTHER 曲目表可依曲名搜尋，並顯示封面、譜面級別、達成率與難度。

直接用瀏覽器開啟 `outputs/drummania-skill.html`。封面與程式皆內嵌在 HTML，離線即可使用。

## 資料來源

- [KONAMI 官方遊玩資料](https://p.eagate.573.jp/game/gfdm/gitadora_galaxywave_delta/p/playdata/profile.html)
- [DrumMania HOT 計分曲目](https://p.eagate.573.jp/game/gfdm/gitadora_galaxywave_delta/p/playdata/skill.html?gtype=dm&stype=1)
- [DrumMania OTHER 計分曲目](https://p.eagate.573.jp/game/gfdm/gitadora_galaxywave_delta/p/playdata/skill.html?gtype=dm&stype=0)

專案維護與代理協作規範見根目錄的 `AGENTS.md`。

## 更新離線網頁

登入 KONAMI 後，可對 Codex 說「請依照 AGENTS.md 更新 DrumMania Skill 網頁」。更新流程如下。

1. 在已登入的瀏覽器開啟上述三個官方頁面，將 `scripts/read-konami-page.js` 的函式交給瀏覽器唯讀 DOM evaluator。在個人頁讀取 DrumMania 欄及顯示名稱和稱號。用同一個函式從 HOT／OTHER 頁讀取各組紀錄。
2. 在 `work/capture.json` 保存擷取結果。頂層欄位為 `player`、`title`、`profile`、`HOT`、`OTHER`。其中 `profile`、`HOT`、`OTHER` 各自使用擷取函式的原始回傳值，分數及難度保留兩位小數。
3. 在各自的官方曲目頁用瀏覽器 Page Assets 匯出擷取結果中 `rows[].cover` 對應的封面。保留匯出的 `manifest.json` 與相鄰圖片檔，並將兩份 manifest 的實際路徑代入下方指令。

```powershell
python scripts/update_skill.py work/capture.json <HOT-manifest-path> <OTHER-manifest-path>
```

產生器使用 Python 3.9 以上的標準函式庫。資料檢查通過後會再寫入 `outputs/drummania-skill.html`。若封面無法對應、曲目順序有誤或兩組加總與官方 Skill 不符，現有 HTML 會保留。可加 `--output work/preview.html` 先產生預覽。
