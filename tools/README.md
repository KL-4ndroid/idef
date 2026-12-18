# 選用的本機工具

一般對話使用 [START.md](../START.md) 就可開始，這些工具只在有合適執行環境時使用。從儲存庫根目錄執行。

## 版本比對

```sh
python3 tools/verify.py
```

使用 Python 3.10 以上。從你信任的固定提交取檔，確認檔案符合該版本清單。先核對來源再執行。清單無法認證發布者，不能代替審查或授權。開發者可用 `python3 tools/verify.py --build` 重建清單，驗收時不要重建。

## Python

```sh
python3 tools/impact.py tools impact.py
python3 -B -m unittest discover -s tools -v
```

第一行以工具目錄自身為例。輸出 affected 包含目標本身和反向相依的檔案。unknown 表示無法判讀的部分。只看靜態匯入，無法完整解析動態行為、執行期註冊或不同套件根目錄。

## TypeScript 與 JavaScript

僅限已有可信任 Node.js 與可供工具載入的 TypeScript 編譯器環境。以下第二行請替換成本機專案根目錄和相對路徑。

```sh
node --test tools/test-ts.cjs
node tools/impact-ts.cjs /path/to/project src/session.ts
```

輸出 affected 不含目標本身，map 預設最多 30 筆。請接續查看 omitted、warnings 與原始檔。模組關係不保證符號級別精確，也不能涵蓋全部 monorepo、執行時行為與資料庫相依性。

這些原型僅對已核對且可信的本機副本使用。TypeScript 解析設定與連結時可能讀取根目錄外的檔案。不要在不明專案或含憑證的環境使用。這些工具不提供沙箱或正式放行機制。

## Rev.013 選用的重現工具

日常對話只需要 START.md。以下輔助工具不呼叫模型、GitHub 或被分析專案。

### 產生固定版指令

先在 GitHub 核對目標提交，將 FULL_COMMIT 替換為入口所在的完整 40 位提交識別碼。

```sh
python3 tools/native.py custom FULL_COMMIT
```

工具只檢查字串格式。從本機重新打包時產生的提交識別碼可能跟 GitHub 不同。

### 核對載入量

```sh
python3 tools/native.py plan 小改動
python3 tools/native.py plan 跨檔案 除錯 行為改動
python3 tools/native.py plan 接續或交接 權限、資料或正式操作 正式驗收
```

依呼叫者選擇的情境從 START.md 取出模組，合併重複項目。輸出只計算檔案內容位元組，不計系統指令、工具包裝、模型推理、重試或對話歷史。自然語言分類仍由對話中的模型處理。

### 比對交接與現況

平常可直接使用 [STATE 的文字格式](../skills/STATE.md)。有本機工具時，可另準備兩份不含權限與機密的觀察紀錄，放在倉庫外。舊資料來自交接，現況必須另外取得。合成格式如下。

```json
{
  "project": "example/sample",
  "task": "T1",
  "ref": "dev",
  "head": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "policy": "v1",
  "workspace": "clean",
  "environment": "test",
  "receipts": ["demo-01"]
}
```

```sh
python3 tools/native.py resume ../old.json ../live.json
```

固定八個欄位。文字值不明請寫 unknown，無法確認收據時不要填成空陣列冒充已確認無寫入。此時先唯讀查證。工具拒絕額外欄位及重複鍵。

| 結果 | 下一步 |
|---|---|
| CHECK_SOURCE | 有識別資訊不符或缺漏，先查來源 |
| COMPARE_READ_ONLY | 核對版本、規範、環境、收據或工作區差異 |
| CHECK_EVIDENCE | 仍需核實測試、授權與操作現狀 |

結果只說明下一項檢查。工具不會主動取得真實狀態、繼承授權、重試寫入或自動放行。
