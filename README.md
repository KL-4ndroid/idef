# IDEF Lite

給一般 ChatGPT 對話使用的輕量程式開發流程。把要保留的行為、受影響的檔案、檢查結果和恢復位置寫清楚，讓下一個對話能接手。

**Rev.013 候選版**　[單檔啟動](START.md) · [九項方法](skills/INDEX.md) · [本機工具](tools/README.md) · [版本紀錄](CHANGELOG.md)

## 開始使用

開啟 [START.md](START.md)，把文件附在新對話或直接貼上全文，再加上任務。一般對話不需要另外安裝套件。

> 啟動 IDEF。請檢查附上的訂單程式，找出折扣後金額不一致的原因。先重現，再做最小修正，最後列出已執行與尚未執行的檢查。

## 只輸入「啟動 IDEF」

以下兩份已經填妥固定提交。只選一份，複製全文附加到現有的自訂指令，保留其他偏好。專案內請加入該專案指令。貼上後不用再附 START.md。

| 版本 | 適合情境 |
|---|---|
| [內嵌版 INLINE.txt](INLINE.txt) | 一般對話優先。含完整入口，基本流程可離線使用。全域常駐文字較多 |
| [短版 QUICK.txt](QUICK.txt) | 已驗證能讀 GitHub 時使用。啟動時按固定提交讀取入口，失敗時明示備援 |

兩版均固定在[這份 Rev.013 入口](https://github.com/KL-4ndroid/idef/blob/98367ee3fe5fee0f2cc0e0182a68cb6d9dff539a/START.md)。若要自行換版，可用 [CUSTOM.txt](CUSTOM.txt) 模板及[選用工具](tools/README.md) 產生新的短版。

首次使用先以「啟動 IDEF。請回報讀到的入口版本、來源，以及本次實際讀取的模組。」核對結果。內嵌版只需回報內嵌來源。短版只讀到摘要、其他版本或索引，均不能當作讀取成功。固定版讀取失敗時，使用自己確認過的同版附件或明示「精簡備援」。不要默默讀取 main 或其他提交。安裝這段指令不會改變工具權限或推理程度。

| 狀況 | 預期處理 |
|---|---|
| 未啟動或已關閉 | 不讀取 IDEF，照一般需求處理 |
| 指定提交可讀 | 讀 START.md，依任務增讀同一提交的文件 |
| 只有同版附件 | 報告附件來源，依內嵌規則處理 |
| 缺少所需的模組 | 標示缺件，僅執行可以核實的部分 |
| 沒有完整入口 | 若有自訂指令，明示精簡備援。否則請使用者提供入口 |

另見 OpenAI 說明：[自訂指令](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) · [專案指令](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [GitHub 連線](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt)。

## 換對話時

1. 在舊對話輸入「IDEF 交接」，保留實際版本、變更、驗收證據、阻塞與下一步。
2. 新對話提供同一份啟動文件、交接與最新程式，或提供可讀取的固定版本。
3. 輸入「啟動 IDEF，核對版本和待辦後繼續」。先確認哪些已做完，避免重複寫入。

[STATE](skills/STATE.md) 提供文字交接格式。把交接留在目標專案的私人位置，不要寫到本公開儲存庫。無權讀取專案現況時，僅能依提供的快照分析。

## 選擇版本

| 用途 | 入口 |
|---|---|
| 一般開發、快速除錯 | [Rev.013 繁中精簡版](START.md) |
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
