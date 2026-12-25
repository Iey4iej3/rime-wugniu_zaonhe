# 上海吳語拼音輸入方案


配方：℞ **NGLI/rime-wugniu_zaonhe**

基於 [Rime](https://rime.im/) 的上海吳語拼音輸入方案。

含上海（中派）、上海（老派）和松江三種口音的輸入方案。

拼音方案爲 [吳語學堂式拼音](https://github.com/NGLI/rime-wugniu_zaonhe/wiki/音系及拼音方案)，同時兼容 [吳語協會式拼音](http://wu-chinese.com/romanization/)。

參考了以下項目：

- [Rime 吳語輸入方案](https://github.com/rime/rime-wugniu)
- [Shanghainese Word Frequency](https://doi.org/10.6084/m9.figshare.34001649)

## [音系及拼音方案](https://github.com/NGLI/rime-wugniu_zaonhe/wiki/音系及拼音方案)

- [上海（中派）](https://github.com/NGLI/rime-wugniu_zaonhe/wiki/音系及拼音方案#上海（中派）)
- [上海（老派）](https://github.com/NGLI/rime-wugniu_zaonhe/wiki/音系及拼音方案#上海（老派）)
- [松江](https://github.com/NGLI/rime-wugniu_zaonhe/wiki/音系及拼音方案#松江)

## [安裝方法](https://ngli.github.io/安装方法/安装方法.html)

- [Windows](https://ngli.github.io/安装方法/Windows.html)（[視頻](https://www.bilibili.com/video/BV1db411S7gf)）
- [macOS](https://ngli.github.io/安装方法/macOS.html)
- [Linux](https://ngli.github.io/安装方法/Linux.html)
- [Android](https://ngli.github.io/安装方法/Android.html)
- [iOS](https://ngli.github.io/安装方法/iOS.html)

### 安裝上海分韻版（個人方案）

從本倉庫的 `fen` 分支下載下列三個檔案，放到同一個 Rime 用戶目錄。只安裝頁首的上游配方不會取得分韻版。分韻版可與上海中派並用，無需覆蓋中派或松江的檔案。

| 檔案 | 用途 |
|---|---|
| [wugniu_zaonhe_fen.schema.yaml](wugniu_zaonhe_fen.schema.yaml) | 「吳語（上海·分韻）」方案、拼寫規則及反查設定 |
| [wugniu_zaonhe_fen.dict.yaml](wugniu_zaonhe_fen.dict.yaml) | 單字主表，預設載入下列詞組表 |
| [wugniu_zaonhe_fen_words.dict.yaml](wugniu_zaonhe_fen_words.dict.yaml) | 含明確注音及按單字自動注音的詞組 |

反查需安裝朙月拼音（`luna_pinyin`）和五筆畫（`stroke`）。在用戶目錄的 `default.custom.yaml` 中追加方案。已有 `patch` 時合併到原節點，已有方案清單時只追加最後一行。

```yaml
patch:
  "schema_list/+":
    - schema: wugniu_zaonhe_fen
```

重新部署後選擇「吳語（上海·分韻）」，用 `paeq` 試打「八」、`paq` 試打「百」。中派方案的個人設定不會自動套用，分韻版另用 `wugniu_zaonhe_fen.custom.yaml`。

**選用詞組表**　如需停用隨附詞組，在用戶目錄的 `wugniu_zaonhe_fen.dict.yaml` 中將以下兩行一併註釋，再重新部署。恢復時取消註釋並放回詞組表。

```yaml
# import_tables:
#   - wugniu_zaonhe_fen_words
```

停用詞組表後，Rime 仍可按單字載入預設詞彙。如需一併停用，將同一檔案中的 `use_preset_vocabulary` 改爲 `false`。更新前請備份這些改動。

安裝無需執行腳本。[FEN.md](FEN.md) 詳述分韻取捨及維護方法。[readings.tsv](tools/readings.tsv) 記錄逐字改碼，[build_zaonhe.py](tools/build_zaonhe.py) 生成方案和詞庫，[check_zaonhe.py](tools/check_zaonhe.py) 核對編譯結果。

## [使用](https://ngli.github.io/使用/使用.html)

- [模糊音](https://ngli.github.io/使用/模糊音.html)
- [輸入提示](https://ngli.github.io/使用/输入提示.html)
- [反查](https://ngli.github.io/使用/反查.html)
- [自定義短語](https://ngli.github.io/使用/自定义短语.html)

## 參考資料

### 上海（中派）

许宝华、汤珍珠：《上海市区方言志》，上海教育出版社，1988

### 上海（老派）

陶寰、高昕：《上海老派方言同音字汇》，上海教育出版社《吴语研究——第九届国际吴方言学术研讨会论文集》，2018

### 松江

许宝华、陶寰：《松江方言研究》，复旦大学出版社，2015

## 字詞查詢

https://www.wugniu.com/

## 其他

- [上海話輸入方案（錢拼、滬二、法吳、NRSS）](https://github.com/shinzoqchiuq/rime-shanghainese)

  將本倉庫的上海（中派）輸入方案轉寫爲另外四種拼音方案（錢拼、滬二、法吳、NRSS）。
- [Rime 吳語輸入方案](https://github.com/rime/rime-wugniu)

  使用吳語拉丁式注音法（法吳）的上海話輸入方案，音系爲人造上海話音系，與歷史上存在過的任一上海話口音均不相同。
- [吳語協會式上海話輸入法](https://github.com/wugniu/rime-yahwe_zaonhe)

  將 [Rime 吳語輸入方案](https://github.com/rime/rime-wugniu) 改爲吳語協會式拼音，並合入了松江話輸入方案中的詞彙。


## 鳴謝

- [Rime](https://rime.im/)
- [Trime](https://github.com/osfans/trime)
- [iRime](https://github.com/jimmy54/iRime)
- [「仓」输入法](https://github.com/imfuxiao/Hamster)
- [fcitx5-rime](https://github.com/fcitx/fcitx5-rime)
- [fcitx5-android](https://github.com/fcitx5-android)

## 聯繫

[吳語學堂](https://www.wugniu.com/)：

- QQ羣：955201855
- 微信公衆號 / 抖音號 / 小紅書號：wugniu_com
- 微博：[吴语学堂微博](https://weibo.com/u/6541762299)
