# DrumMania Skill 專案指南

## 專案結構

- `outputs/drummania-skill.html` 是可離線開啟的單檔網頁，包含個人 Skill 摘要、HOT／OTHER 曲目表、搜尋、譜面標籤及內嵌 JPEG 封面。
- `work/` 存放開發與核對用的暫存檔。

## 更新資料

- 從 README 中的 KONAMI 官方頁面讀取 DrumMania 資料。需要登入時，請使用者在官方登入頁完成驗證。
- 保留官方曲名、排序、分數、達成率及難度的顯示精度。譜面標籤以官方曲目列的標記為準。
- 依 README 的更新流程使用 `scripts/read-konami-page.js` 擷取資料，再執行 `scripts/update_skill.py`。曲目、封面、譜面標籤與摘要由同一份資料產生。需要改版時，編輯 `scripts/skill.template.html`。
- 使用者可離線開啟本頁，因此將封面嵌入 HTML。交付檔案只保留展示所需的遊玩資料，不包含登入憑證、Cookie、卡號或帳號識別碼。

## 驗證

- 比對 HOT 與 OTHER 各組曲目數、排序、譜面標籤與封面。
- 用整數百分點加總曲目 Skill，核對組別小計與官方總分。
- 開啟 HTML，確認封面離線顯示，並檢查曲名搜尋、清除搜尋與無結果狀態。
- 保持原生 HTML、CSS 與 JavaScript。網頁可直接開啟，無需安裝套件或執行建置。
