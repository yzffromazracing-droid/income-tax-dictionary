# 所得税区分辞書（income-tax-dictionary）

## 検索

公開ページ: **[https://yzffromazracing-droid.github.io/income-tax-dictionary/](https://yzffromazracing-droid.github.io/income-tax-dictionary/)**

全カテゴリの用語をまとめて検索できます（GitHub Pages で公開。中身は [docs/index.html](docs/index.html) の1ファイルで、手元でブラウザで開いても使えます）。

- 用語名・通称・要旨・本文・根拠法令（例: `所法9`）・タックスアンサー番号（例: `1199`）を対象に検索
- ひらがなの読みでも検索できます（例: `ふよう` → 扶養控除、`じゅうたく` → 本文中の「住宅」「住宅借入金」も対象）
- スペース区切りで AND 検索、全角/半角・カタカナ/ひらがなの違いは無視
- 上のタブは「辞書｜税制改正｜法令｜通達｜国税庁の記事」の5つ。辞書タブでは全カテゴリをまとめて検索でき、下のタブ（全体｜計算の仕方｜税率｜非課税｜所得区分｜青色申告｜所得控除｜年末調整｜税額控除）でカテゴリに絞り込みます（通達・国税庁の記事は上のタブで絞り込み、「全体」には含まれます）（検索中は件数を表示し、検索結果にはカテゴリ名を表示）
- 税制改正タブでは、財務省が公表した「令和9年度税制改正の大綱」（令和8年12月25日閣議決定）の個人所得課税の部分を、金融・証券税制・住宅・土地税制・租税特別措置等・その他に分けてまとめています（`python3 scripts/zeisei.py` が PDF を取得して data/zeisei_kaisei.json を作る。pdftotext が必要）
- 法令タブでは、所得税法・所得税法施行令・所得税法施行規則の本則と、租税特別措置法・同施行令・同施行規則の第一章 総則と第二章 所得税法の特例を条ごとに収録しています（e-Gov法令API v2 から取得。`scripts/horei.py`、[dictionary/horei-shotokuzeiho.md](dictionary/horei-shotokuzeiho.md) など）。下のタブで法令を、その下のタブで編（租税特別措置法などは章）を選べます。「所法28」「所法28条」「所得税法第28条」「所令第20条」「所得税法第二十八条」「措法41」「措置法第41条」のように、略称や法令名と条番号（算用数字・漢数字）で検索できます。本文中の条文番号（「第二十八条」「法第九条」「令第六十一条」など）は、該当する条へのリンクになり、法・施行令・施行規則の間や、租税特別措置法から所得税法へ移動できます（他の法令の条、収録していない章の条、附則はリンクにしません）。附則・別表は含めていません
- 辞書タブの「計算の仕方」では、所得税の計算の流れ（各種所得の金額 → 損益通算 → 所得控除 → 税率 → 税額控除 → 復興特別所得税 → 精算）、各種所得の金額の計算式、所得控除の種類、計算例を表にまとめています（[dictionary/keisan.md](dictionary/keisan.md)、[data/keisan.json](data/keisan.json)。各行はタックスアンサーの文言とビルド時に照合）
- 辞書タブの「税率」では、所得税の速算表、復興特別所得税・防衛特別所得税、分離課税の税率、源泉徴収の税率を表にまとめています（[dictionary/zeiritsu.md](dictionary/zeiritsu.md)、[data/zeiritsu.json](data/zeiritsu.json)。各行の税率はタックスアンサーの文言とビルド時に照合）
- 通達タブの下には基本通達・個別通達・措置法通達のタブがあり、`36-30`・`所基通9-3`・`措通31・32共-1` のように通達番号でも検索できる（基本通達の下には利子所得〜雑所得の所得区分のタブ（その所得の条のほか、非課税・収入すべき時期・経済的利益・必要経費・減価償却・取得費・交換や贈与の特例・源泉徴収や年末調整など、通達全体から関係するものを集める。分け方は `scripts/tsutatsu.py` の `KIHON_KUBUN`）、措置法通達の下には所得税関係・源泉所得税関係・株式等に係る譲渡所得等関係・山林所得・譲渡所得関係のタブ）
- 辞書タブでカテゴリを選ぶと、さらにその下のタブで絞り込めます。非課税の下には No.2011 の表の区分（利子・配当所得関係、給与所得・公的年金関係、譲渡（山林）所得関係、その他）と NISA のタブ（NISA には No.1535 NISA制度と表の NISA の2行。No.1535 には具体例と関連する措置法通達（37条の14・37条の14の2関係）を付ける。具体例は [data/nisa_examples.json](data/nisa_examples.json)）、所得区分の下には利子所得から雑所得までの10種類の所得のタブ（利子所得・配当所得・譲渡所得・一時所得・雑所得の下にはさらに総合課税・分離課税のタブ、退職所得・山林所得の下には分離課税のタブ、不動産所得・事業所得・給与所得の下には総合課税のタブ）、所得控除の下には雑損控除から基礎控除までの各控除のタブ、年末調整の下には対象となる人・対象となる給与・控除の申告・精算・やり直し・確定申告が必要な場合・源泉徴収税額表のタブ、税額控除の下には配当控除から公益社団法人等寄附金特別控除までの各控除のタブがある
- `#no1199` のようなリンクで用語を、`#shotoku-kojo` や `#kyuyo`（給与所得）のようなリンクでタブを直接開ける

## カテゴリ

| カテゴリ | ファイル | 出典（概要ページ） | 項目数 |
|---|---|---|---|
| 非課税 | [dictionary/hikazei.md](dictionary/hikazei.md) | [No.2011 課税される所得と非課税所得](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2011.htm) | 24 |
| 所得区分 | [dictionary/shotoku-kubun.md](dictionary/shotoku-kubun.md) | [No.1300 所得の区分のあらまし](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1300.htm) | 21 |
| 青色申告 | [dictionary/aoiro.md](dictionary/aoiro.md) | [No.2070 青色申告制度](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2070.htm) | 4 |
| 所得控除 | [dictionary/shotoku-kojo.md](dictionary/shotoku-kojo.md) | [No.1100 所得控除のあらまし](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1100.htm) | 18 |
| 年末調整 | [dictionary/nenmatsu.md](dictionary/nenmatsu.md) | [No.2662 年末調整のしかた](https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2662.htm) | 14 |
| 源泉徴収税額表（辞書タブの年末調整） | [dictionary/gensen-zeigakuhyo.md](dictionary/gensen-zeigakuhyo.md) | [令和8年分](https://www.nta.go.jp/publication/pamph/gensen/zeigakuhyo2026/01.htm)・[令和9年分](https://www.nta.go.jp/publication/pamph/gensen/zeigakuhyo2027/01.htm)の源泉徴収税額表 | 6 表 |
| 税額控除 | [dictionary/zeigaku-kojo.md](dictionary/zeigaku-kojo.md) | [No.1200 税額控除](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1200.htm) | 11 |
| 国税庁の記事（タックスアンサー） | [dictionary/kiji-taxanswer.md](dictionary/kiji-taxanswer.md) | [タックスアンサー コード一覧](https://www.nta.go.jp/taxes/shiraberu/taxanswer/code/index.htm)の所得税・源泉所得税・譲渡所得 | 346 |
| 国税庁の記事（質疑応答事例） | [dictionary/kiji-shitsugi.md](dictionary/kiji-shitsugi.md) | [質疑応答事例](https://www.nta.go.jp/law/shitsugi/01.htm)の所得税・源泉所得税・譲渡所得 | 669 |
| 通達（基本通達） | [dictionary/tsutatsu-kihon.md](dictionary/tsutatsu-kihon.md) | [所得税基本通達](https://www.nta.go.jp/law/tsutatsu/kihon/shotoku/01.htm) | 1,183 |
| 通達（個別通達） | [dictionary/tsutatsu-kobetsu.md](dictionary/tsutatsu-kobetsu.md) | [法令解釈通達（所得税関係の個別通達）](https://www.nta.go.jp/law/tsutatsu/menu.htm) | 157 |
| 通達（措置法通達） | [dictionary/tsutatsu-sochiho.md](dictionary/tsutatsu-sochiho.md) | [法令解釈通達（租税特別措置法関係）](https://www.nta.go.jp/law/tsutatsu/kobetsu/shotoku/sochiho/sotihou.htm)の主な4通達 | 1,053 |

- 非課税は No.2011 の「主な非課税所得」の表の各項目を1語として収録し、区分・通称・根拠条文・関連するタックスアンサーを付けています。
- 所得区分・所得控除・年末調整・税額控除は、各タックスアンサーのページを1語として収録し、要旨・根拠法令等・本文（表を含む）を載せています。
- 検索ページは `scripts/search_template.html` をもとに生成されます。
- 読みは [data/yomi.tsv](data/yomi.tsv)（表記と読みの対応表）から作ります。用語名はこの表で区切って読みを組み立て、読めない漢字が残るとビルドがエラーで止まるので、その語を表に追加してください。本文を読みで検索できるのも、この表にある語に限られます。
- 非課税の各項目、所得区分の各所得、青色申告の各ページ、所得控除・税額控除の各控除、年末調整の各ページには具体例（当たらない例、課税方法が異なる例を含む）を載せています。例は [data/hikazei_examples.json](data/hikazei_examples.json)・[data/shotoku_examples.json](data/shotoku_examples.json)・[data/aoiro_examples.json](data/aoiro_examples.json)・[data/kojo_examples.json](data/kojo_examples.json)・[data/zeigaku_examples.json](data/zeigaku_examples.json)・[data/nenmatsu_examples.json](data/nenmatsu_examples.json) に、出典（タックスアンサーまたは所得税基本通達）とその本文の文言を添えて書いてあり、ビルド時に文言が出典の本文に実在するかを照合します（見つからなければエラーで止まります）。
- 青色申告には、対象者・申請期限・帳簿・特典などの要点（[data/aoiro_points.json](data/aoiro_points.json)、出典の文言を照合）と、関連する所得税基本通達（法第52条・57条・143条〜151条関係）の一覧を付けています。
- 年末調整には、対象者・時期・計算の順序・精算などの要点（[data/nenmatsu_points.json](data/nenmatsu_points.json)、出典の文言を照合）と、関連する所得税基本通達（法第183条〜198条関係のうち年末調整と給与所得者の申告書に関するもの）の一覧を付けています。年末調整のページの多くはタックスアンサーの「源泉所得税」に載っています。
- 源泉徴収税額表（月額表・日額表・賞与に対する源泉徴収税額の算出率の表、令和8年分・令和9年分）は、国税庁が公開している Excel を `scripts/zeigakuhyo.py` で読み取って [data/zeigakuhyo.json](data/zeigakuhyo.json) にしたものです。検索ページでは表の全行と、金額・扶養親族等の数を入れると甲欄・乙欄（日額表は丙欄も）の税額を求める計算フォームを表示します。賞与は前月の給与がない場合や10倍を超える場合の月額表による計算（No.2523）にも対応しています。ビルド時に No.2523 の計算例（令和8年分）と同じ税額になるかを照合します。
- 国税庁の記事は `scripts/kiji.py` で取得します。タックスアンサーはコード一覧の「所得税」「源泉所得税」「譲渡所得」に載っているページ、質疑応答事例は同じ3分野の目次に載っている事例です。検索ページでは「国税庁の記事」タブの下にタックスアンサー・質疑応答事例のタブ、さらにその下に分野のタブがあります（ほかのタブと重なるタックスアンサーもあります）。
- 通達は `scripts/tsutatsu.py` で取得します。基本通達は「2-1」などの通達番号ごとに1語、個別通達は通達ごとに1語です（申告所得税・源泉所得税・譲渡・山林所得・租税特別措置法の各関係。5ページを超える通達はページごとに分けています。一部改正通達は含みません）。措置法通達は、租税特別措置法関係のうち「租税特別措置法に係る所得税の取扱いについて」「同《源泉所得税関係》」「租税特別措置法（株式等に係る譲渡所得等関係）の取扱いについて」「租税特別措置法（山林所得・譲渡所得関係）の取扱いについて」の4通達を「31・32共-1」などの通達番号ごとに1語にしたもので、これらは個別通達には含めません（各通達の目次からリンクされているページだけを使い、改正前の旧版のページは除きます）。
- 機械処理用のデータは [data/income_tax_dictionary.json](data/income_tax_dictionary.json) にあります。

収録内容は各ページに記載の「令和8年4月1日現在法令等」に基づきます。最新の内容・個別の判断は必ず出典ページをご確認ください。

## 再生成

```sh
pip install beautifulsoup4 lxml
python3 scripts/build_dictionary.py            # 取得したHTMLは .cache/ に保存され再利用されます
python3 scripts/build_dictionary.py --refresh  # 国税庁サイトから取り直す
```

源泉徴収税額表（data/zeigakuhyo.json）を作り直すときは、openpyxl と LibreOffice（.xls の変換に使います）を用意して次を実行します。

```sh
pip install openpyxl
python3 scripts/zeigakuhyo.py --refresh
```

収録するページは `scripts/build_dictionary.py` の `CATEGORIES` で変更できます。

## Facebook への毎日投稿（所得税豆知識）

辞書の項目を1日1件、図（1080×1080）付きで Facebook ページに「所得税豆知識」として投稿します。消費税区分辞書の「消費税豆知識」（毎日 8:47）と同じページ・同じトークンを使います。投稿案は前日に自動で作って main にマージし（事前確認なし）、当日に投稿します。

1. 毎日 17:47（日本時間）に `.github/workflows/fb-prepare.yml` が翌日分の投稿案（`posts/日付.json`・`.png`・`.md`）を作り、「所得税豆知識（日付）の投稿案」という PR にして、そのまま main にマージします（記録として PR を残す）。
2. 直したいときは main の `posts/日付.json` の `message` を直し、やめたいときは `posts/日付.done.json` を置きます（投稿の前まで）。
3. 毎日 10:57 に `.github/workflows/fb-post.yml` が、main にある当日の投稿案を投稿します。
   - GitHub の時刻実行は遅れたり飛ばされたりするので、投稿は 11:37・12:17、投稿案づくりは 20:17 にも予備で動きます。
   - 投稿すると `posts/日付.done.json` を main に残し、同じ日に2回は投稿しません。時刻実行が遅れても、その日の10:57から日付が変わるまでなら投稿します（前日の実行が遅れて朝に動いたときは投稿しません）。
   - ある日の投稿を見送るときは、`posts/日付.done.json` を置きます（例：`{"skipped": "理由"}`）。

投稿する項目は `scripts/fb_post.py` が日付から決めます。[data/fb_topics.json](data/fb_topics.json) の `calendar` にある月（年末調整・確定申告・予定納税・青色申告承認申請・納期の特例などの行事の1か月前）は奇数日に時期のテーマを、それ以外の日は辞書の項目（具体例・要点・税率のあるもの）を順番に出します。時期のテーマの文言は、出典（タックスアンサーまたは国税庁の手続のページ）にあるかを照合してから使います。

準備（最初に1回）：

- Settings → Secrets and variables → Actions の Secrets に `FB_PAGE_ID` と `FB_PAGE_ACCESS_TOKEN`（消費税豆知識と同じもの）を登録する。
- Settings → Actions → General の「Workflow permissions」で「Allow GitHub Actions to create and approve pull requests」を有効にする（投稿案の PR を作ってマージするため）。
- Actions タブの「所得税豆知識 翌日の投稿案」→「Run workflow」で投稿案の PR を作り、「所得税豆知識 Facebook 投稿」を `dry_run` 付きで実行して本文を確かめる。

手元での確認：`python3 scripts/fb_post.py check --online`（1年分を作れるか・出典の照合）、`python3 scripts/fb_post.py show --date=2026-12-01`（本文）、`python3 scripts/fb_post.py prepare --date=2026-12-01`（図も作る。`rsvg-convert` がなければ Playwright の Chromium を使う。GitHub Actions では apt を使わず、PyPI の resvg-py と npm の Noto Sans JP で描く）。
