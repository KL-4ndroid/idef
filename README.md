# IDEF Lite

給一般 ChatGPT 對話使用的輕量程式開發流程。把要保留的行為、受影響的檔案、檢查結果和恢復位置寫清楚，讓下一個對話能接手。

**Rev.012 試用版**　[單檔啟動](START.md) · [九項方法](skills/INDEX.md) · [本機工具](tools/README.md) · [版本紀錄](CHANGELOG.md)

## 開始使用

開啟 [START.md](START.md)，把文件附在新對話或直接貼上全文，再加上任務。一般對話不需要另外安裝套件。

> 啟動 IDEF。請檢查附上的訂單程式，找出折扣後金額不一致的原因。先重現，再做最小修正，最後列出已執行與尚未執行的檢查。

若對話可以讀取 GitHub，也能用以下方式指定版本。將 FULL_COMMIT 換成自己確認過的完整提交識別碼。同一次任務都用同一版。

```text
啟動 IDEF。讀取 KL-4ndroid/idef 在 FULL_COMMIT 的 START.md，按需要讀取同一提交的 skills/ 文件。若無法讀取，告訴我缺少什麼，不要宣稱已啟動。
本次任務：在此寫下需求。
```

若想在固定專案只輸入「啟動 IDEF」，可先把 START.md 放進該專案的可讀文件，再把以下文字加進專案指令。

> 只有我要求啟動 IDEF 時，才讀取專案中的 START.md，套用於後續開發任務。讀不到就告知，不自行換版。我說「關閉 IDEF」時停用。

## 換對話時

1. 在舊對話輸入「IDEF 交接」，保留實際版本、變更、驗收證據、阻塞與下一步。
2. 新對話提供同一份啟動文件、交接與最新程式，或提供可讀取的固定版本。
3. 輸入「啟動 IDEF，核對版本和待辦後繼續」。先確認哪些已做完，避免重複寫入。

## 選擇版本

| 用途 | 入口 |
|---|---|
| 一般開發、快速除錯 | [Rev.012 繁中精簡版](START.md) |
| 查看個別流程 | [方法索引](skills/INDEX.md) |
| 需要舊版完整文字 | [Rev.011 單檔版](versions/IDEF-Lite-Native-R011.md) |
| 靜態相依性與版本比對 | [工具說明](tools/README.md) |

這是文字工作流程。它不能改變模型的推理設定、替你取得存取權或保證背景續跑。驗收和正式操作仍取決於實際工具、當前授權與專案規範。沒有獨立的模型比較結果可用來宣稱效能提升。

## 版本檢查

```sh
python3 tools/verify.py
python3 -B -m unittest discover -s tools -v
```

固定提交後再核對清單。公開內容限共用說明與工具，不要把真實任務的交接、個資、測試逐字稿或金鑰放入公開倉庫。

設計參考 [Superpowers](https://github.com/obra/superpowers)、[ECC](https://github.com/affaan-m/ECC)、[GSD](https://github.com/open-gsd/gsd-core) 與 [OpenSpec](https://github.com/Fission-AI/OpenSpec) 的工程實務。這些專案不需要隨本文件安裝。
