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
