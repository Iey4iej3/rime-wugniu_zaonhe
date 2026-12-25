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

### 安裝上海老派及《上海方言詞典》補表

從本倉庫的 `zytie` 分支取得下列檔案。已安裝老派方案的用戶請先備份自行修改的檔案，更新主詞庫並加入補表。只複製補表，舊主詞庫不會載入它們。

| 檔案 | 用途 |
|---|---|
| [wugniu_zaonhe_laupha.schema.yaml](wugniu_zaonhe_laupha.schema.yaml) | 原有「吳語（上海老派）」方案 |
| [wugniu_zaonhe_laupha.dict.yaml](wugniu_zaonhe_laupha.dict.yaml) | 原有單字表及補表載入清單 `import_tables` |
| `wugniu_zaonhe_laupha_words_*.dict.yaml` | 三份多字詞表 |
| `wugniu_zaonhe_laupha_chars_*.dict.yaml` | 三份單字補表 |

預設安裝共八個 YAML 檔案，均放在同一個 Rime 用戶目錄。下方[上海（老派）參考資料](#上海老派)列出六表的下載連結和分類依據。方框詞檔案無需安裝。

反查需安裝朙月拼音（`luna_pinyin`）和五筆畫（`stroke`）。尚未啓用老派方案時，在用戶目錄的 `default.custom.yaml` 中追加方案。已有 `patch` 時合併到原節點，已有方案清單時只追加最後一行。

```yaml
patch:
  "schema_list/+":
    - schema: wugniu_zaonhe_laupha
```

#### 選用補表

在用戶目錄的 `wugniu_zaonhe_laupha.dict.yaml` 中編輯原有的 `import_tables`。每行對應一份補表，名稱省略 `.dict.yaml`。只需複製啓用的補表。

- 全部收錄時保留原來六行。
- 只加多字詞時保留三行 `_words_`，在三行 `_chars_` 前加 `#`。
- 只收「原注可信」的詞和字時，將清單改成下例。若只要可信的多字詞，再刪去最後一行。

```yaml
import_tables:
  - wugniu_zaonhe_laupha_words_supported
  - wugniu_zaonhe_laupha_chars_supported
```

`_suspect` 爲「原注疑誤」，`_unresolved` 爲「尚難判定」，均可逐表加回。停用所有補表時，將 `import_tables:` 及其下六個表名一併註釋，保留原有單字及預設詞彙。更新主詞庫後請重新核對清單。

安裝或更改清單後重新部署，選擇「吳語（上海老派）」。啓用可信多字詞表後可用 `saeq khoeq` 試打「殺渴」。停用補表不會清除已學習的詞，預設詞彙也可能產生同形候選。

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

許寶華、陶寰《上海方言詞典》的多字詞和單字分表收錄，各分三類。[老派主詞庫](wugniu_zaonhe_laupha.dict.yaml)預設載入以下六表，可按需要選用。

| 分類 | 多字詞 | 單字補表 | 收錄原則 |
|---|---|---|---|
| 原注可信 | [詞](wugniu_zaonhe_laupha_words_supported.dict.yaml) | [字](wugniu_zaonhe_laupha_chars_supported.dict.yaml) | 有旁證或詞例可確認，依原音收錄，如「殺渴」。 |
| 原注疑誤 | [詞](wugniu_zaonhe_laupha_words_suspect.dict.yaml) | [字](wugniu_zaonhe_laupha_chars_suspect.dict.yaml) | 註明校訂或照錄，如「牛喫蟹」補送氣，「阿戇」照錄。另收備查項。 |
| 尚難判定 | [詞](wugniu_zaonhe_laupha_words_unresolved.dict.yaml) | [字](wugniu_zaonhe_laupha_chars_unresolved.dict.yaml) | 存在不同解釋，暫留原音，如「蟹爪菊」「菊花」。 |

[《上海方言詞典》方框詞檔案](docs/zaonhe-laupha-boxes.tsv)僅供查考，無需安裝。凡詞形含「□」均不收進詞庫。同一寫法可能代表不同詞義或讀音，故按出處逐條保存。主表記詞頭，附表記另讀、引詞等，釋文補記只列未另注全音的說法。方框字位從 1 起算，多框按字序排列。調值中的 `>` 表示由本調變爲連讀調。原印方框與轉錄時暫代未定字形或疑脫字的方框分列。

原有單字表不變，「勿」原有的 ueq 仍可用。停用「筷」的補字後，預設詞表不再自動生成「碗筷」等詞，明列的「筷子」等詞仍可輸入。

尚難判定的詞只啓用原書注音。有擬改碼時，緊接下一行用 `#` 註釋，如「西面」啓用 `si mi`，註釋 `si mie`。此表不另啓用按單字自動生成的舊碼。

可信多字詞表中 `BEGIN AUTO` 與 `END AUTO` 之間爲批量收錄的普通詞。各字讀音均見於老派庫，同詞同碼合併。三份多字詞表中 `BEGIN NOTES` 與 `END NOTES` 之間爲核對釋文和讀音說明後收錄的詞。「疑誤」後的數字爲校勘筆記編號。手工增訂請放在自動生成區段以外，以免重新生成時被覆蓋。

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
