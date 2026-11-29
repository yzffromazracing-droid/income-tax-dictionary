# 計算の仕方

国税庁タックスアンサーをもとに、所得税の計算の仕方を整理したもの。

## 所得税の計算の流れ

所得税は、所得を10種類に分けてそれぞれの金額を計算し、合計した金額から所得控除を差し引いた残りに税率を掛け、税額控除を差し引いて求めます。源泉徴収された税金や予定納税額との過不足は、確定申告で精算します。

| 段階 | 計算 | 内容 | 出典 |
|---|---|---|---|
| 1. 各種所得の金額 | 収入金額 − 必要経費など | 所得を10種類に区分し、所得ごとに金額を計算する（「各種所得の金額の計算」） | [No.1300](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1300.htm) |
| 2. 損益通算 | 損失を他の所得から差し引く | 不動産・事業・譲渡・山林所得の損失は、一定の順序で他の所得の金額から控除できる | [No.2250](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2250.htm) |
| 3. 所得控除 | 所得の合計額 − 所得控除の合計額 | 基礎控除・扶養控除・社会保険料控除など（「所得控除の種類」） | [No.1100](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1100.htm) |
| 4. 税率を掛ける | 課税される所得金額 × 税率 − 控除額 | 課税される所得金額は1,000円未満を切り捨て、速算表で計算する（「税率」） | [No.2260](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2260.htm) |
| 5. 税額控除 | 算出した所得税額 − 税額控除 | 配当控除・住宅借入金等特別控除など | [No.1200](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1200.htm) |
| 6. 復興特別所得税 | 基準所得税額 × 2.1% | 所得税と併せて申告・納付する（令和9年以後も防衛特別所得税と合わせた合計税率は同じ） | [No.2260](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2260.htm) |
| 7. 精算 | 税額 − 源泉徴収税額・予定納税額 | 確定申告で過不足を精算する（不足は納付、多ければ還付） | [No.2020](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2020.htm) |

- 総合課税の所得は、合計した総所得金額から所得控除を差し引き、その残りに税率を掛けます（[No.2220](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2220.htm)）
- 利子所得と退職所得は、計算上損失が生じることはありません（[No.2250](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2250.htm)）
- 配当・給与・一時・雑所得の損失は、他の所得の金額から差し引けません（[No.2250](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2250.htm)）

## 各種所得の金額の計算

所得の金額は、所得の種類ごとに決まった計算式で求めます。給与所得の給与所得控除額や、一時所得・山林所得などの特別控除額（最高50万円）のように、所得ごとに差し引くものが違います。

| 所得 | 計算式 | 補足 | 出典 |
|---|---|---|---|
| 利子所得 | 収入金額 | 源泉徴収される前の収入金額がそのまま所得金額 | [No.1310](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1310.htm) |
| 配当所得 | 収入金額 − 株式などを取得するための借入金の利子 | 収入金額は源泉徴収税額などを差し引く前の金額 | [No.1330](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1330.htm) |
| 不動産所得 | 総収入金額 − 必要経費 |  | [No.1370](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1370.htm) |
| 事業所得 | 総収入金額 − 必要経費 |  | [No.1350](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1350.htm) |
| 給与所得 | 収入金額 − 給与所得控除額 | 給与所得控除額は収入金額に応じて決まる | [No.1400](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1400.htm) |
| 退職所得 | （収入金額 − 退職所得控除額）× 1/2 | ほかの所得と分離して計算する | [No.1420](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1420.htm) |
| 山林所得 | 総収入金額 − 必要経費 − 特別控除額（最高50万円） | 税額は5分5乗方式で計算する | [No.1480](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1480.htm) |
| 譲渡所得（土地・建物・株式等以外） | 譲渡益 − 特別控除額（最高50万円） | 長期譲渡所得は2分の1を合計する | [No.1460](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1460.htm) |
| 譲渡所得（土地・建物） | 収入金額 −（取得費 + 譲渡費用）− 特別控除額 | ほかの所得と分離して計算する | [No.1440](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1440.htm) |
| 一時所得 | 総収入金額 − 収入を得るために支出した金額 − 特別控除額（最高50万円） | 2分の1を合計する | [No.1490](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1490.htm) |
| 雑所得（公的年金等） | 収入金額 − 公的年金等控除額 | 公的年金等控除額は年齢と収入金額に応じて決まる | [No.1500](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1500.htm) |
| 雑所得（その他） | 総収入金額 − 必要経費 |  | [No.1500](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1500.htm) |

- 一時所得は、その2分の1を給与所得など他の所得と合計して総所得金額を求めます（[No.1490](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1490.htm)）
- 総所得金額に合計する譲渡所得は、短期は全額、長期は2分の1です（土地・建物・株式等以外）（[No.1460](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1460.htm)）

## 所得控除の種類

所得控除は、要件に当てはまる場合に所得の合計額から差し引くもので、全部で16種類あります。支出に応じて受ける控除、本人の事情による控除、家族に関する控除、基礎控除に分けると整理しやすくなります。

| 区分 | 控除 | 補足 | 出典 |
|---|---|---|---|
| 支出に応じて受ける控除 | 雑損控除・医療費控除・社会保険料控除・小規模企業共済等掛金控除・生命保険料控除・地震保険料控除・寄附金控除 | 災害・盗難の損失や、支払った医療費・保険料・寄附金など | [No.1100](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1100.htm) |
| 本人の事情による控除 | 障害者控除・寡婦控除・ひとり親控除・勤労学生控除 |  | [No.1100](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1100.htm) |
| 家族に関する控除 | 配偶者控除・配偶者特別控除・扶養控除・特定親族特別控除 | 特定親族特別控除は令和7年分以降 | [No.1100](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1100.htm) |
| 基礎控除 | 基礎控除 |  | [No.1100](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1100.htm) |

- 非居住者が受けられる所得控除は、雑損控除・寄附金控除・基礎控除の3種類です（[No.1100](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1100.htm)）

## 所得税の計算例

課税される所得金額が700万円の場合の、所得税と復興特別所得税の計算例です（国税庁タックスアンサー No.2260 の例）。

| 税 | 計算 | 補足 | 出典 |
|---|---|---|---|
| 所得税 | 7,000,000円 × 23% − 636,000円 = 974,000円 | 速算表の「6,950,000円から8,999,000円まで」の税率と控除額 | [No.2260](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2260.htm) |
| 復興特別所得税 | 974,000円 × 2.1% = 20,454円 | 所得税と併せて申告・納付する | [No.2260](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2260.htm) |
