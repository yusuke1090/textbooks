# 8. 表を変える（マイグレーションと dbmate）

使いはじめたあとで、列を足したり、決まりを変えたりしたくなることがあります。その変更を、番号つきの SQL のファイルにして順に流すやり方を **マイグレーション** といいます。`database` のリポジトリでは、**dbmate** という道具を使います。

## なぜファイルにするのか

DBeaver で直接 `alter table` を打つと、手元のデータベースだけが変わり、何を変えたかが残りません。AWS のデータベース（13章）や、ほかの人の PC と食いちがいます。

変更をファイルにしておくと、次のことができます。

- 手元・AWS・ほかの人の PC に、**同じ変更を同じ順に** 流せる
- Git で、いつ・何を・なぜ変えたかを残せる
- まちがえたら、元に戻す SQL（`down`）で戻せる

## ファイルの形

```text
db/migrations/
├── 20261201000001_common.sql
├── 20261201000002_cow.sql
├── 20261201000003_soil.sql
├── 20261201000004_crow.sql
├── 20261207000001_crow_water.sql
├── 20261207000002_cow_abortion.sql
└── 20261212000001_comments.sql
```

名前の頭の数字は日時で、この順に流れます。中は2つに分かれています。

```sql
-- migrate:up
alter table crow_reports add column weather text check (weather in ('sunny', 'cloudy', 'rain', 'snow'));
comment on column crow_reports.weather is '天気。sunny は晴れ、cloudy はくもり、rain は雨、snow は雪';

-- migrate:down
alter table crow_reports drop column weather;
```

| ところ | 書くもの |
| --- | --- |
| `-- migrate:up` の下 | 変更（表を作る、列を足す、など） |
| `-- migrate:down` の下 | 元に戻す SQL。`up` と反対のことを、反対の順に書く |

## 列を足してみる

人の観察（`crow_reports`）に、天気の列を足します。

### 1. ファイルを作る

```bash
docker compose run --rm dbmate new add_crow_reports_weather
```

```text
Creating migration: /db/migrations/20261212120306_add_crow_reports_weather.sql
```

`db/migrations/` に、`-- migrate:up` と `-- migrate:down` だけが書かれたファイルができます。頭の数字は、世界の基準の時刻（日本より9時間おそい）です。`/db/migrations` は Docker の中から見た場所で、手元の `db/migrations` と同じです。

### 2. 中身を書く

上の「ファイルの形」の例のとおりに、`up` と `down` を書きます。

### 3. 流す

```bash
docker compose run --rm dbmate up
```

```text
Applying: 20261212120306_add_crow_reports_weather.sql
Applied: 20261212120306_add_crow_reports_weather.sql in 2.399378ms
```

```bash
docker compose run --rm dbmate status
```

```text
[X] 20261201000001_common.sql
[X] 20261201000002_cow.sql
[X] 20261201000003_soil.sql
[X] 20261201000004_crow.sql
[X] 20261207000001_crow_water.sql
[X] 20261207000002_cow_abortion.sql
[X] 20261212000001_comments.sql
[X] 20261212120306_add_crow_reports_weather.sql

Applied: 8
Pending: 0
```

`\d crow_reports`（psql）や DBeaver のプロパティで、`weather` の列が足されたのを確かめます。

```text
 created_at  | timestamp with time zone |           | not null | now()
 weather     | text                     |           |          |
```

### 4. まちがえたら戻す

```bash
docker compose run --rm dbmate rollback
```

```text
Rolling back: 20261212120306_add_crow_reports_weather.sql
Rolled back: 20261212120306_add_crow_reports_weather.sql in 1.893984ms
```

最後に流した1つが、`down` の SQL で戻ります。

| コマンド | すること |
| --- | --- |
| `dbmate new 名前` | 新しいファイルを作る |
| `dbmate up` | まだ流していないものを、全部流す |
| `dbmate status` | どこまで流したか |
| `dbmate rollback` | 最後に流した1つを戻す |

どれも `docker compose run --rm dbmate` のあとに付けます。

### 5. 練習のファイルを消す

`rollback` で表は戻りましたが、ファイルは `db/migrations/` に残っています。このままだと、次の `dbmate up` で、また `weather` の列が足されます。練習で作ったファイルは消します。

```bash
rm db/migrations/*_add_crow_reports_weather.sql
docker compose run --rm dbmate status
```

```text
[X] 20261201000001_common.sql
[X] 20261201000002_cow.sql
[X] 20261201000003_soil.sql
[X] 20261201000004_crow.sql
[X] 20261207000001_crow_water.sql
[X] 20261207000002_cow_abortion.sql
[X] 20261212000001_comments.sql

Applied: 7
Pending: 0
```

`Pending: 0` で、練習のファイルがなくなっていれば成功です。本当に表を変えるときは、ファイルを消さずに Git に入れます。

## 何を入れているかを書く（説明と一覧）

列の名前と型は `create table` で分かりますが、`pan` が何の角度で、単位が何かまでは分かりません。そこで、表と列に **説明**（コメント）を付けて、データベースに入れておきます。

### 説明を付ける（comment on）

```sql
comment on table crow_shots is '撃退器が水を出したこと。1回で1行';
comment on column crow_shots.pan is '左右の角度（度）';
```

表や列を足すファイルの `up` に、いっしょに書きます（上の「ファイルの形」の例）。列を消すと説明もいっしょに消えるので、`down` には書きません。`database` のリポジトリでは、前からある表と列の説明を、`20261212000001_comments.sql` でまとめて付けています。

説明は、次の所に出ます。

| 見る所 | 出し方 |
| --- | --- |
| psql | `\d+ crow_shots`（`+` を付けると、右の端に Description が出る） |
| DBeaver | 表のプロパティ →「列」の「コメント」 |
| 一覧（次の節） | `docs/データ一覧.md` の「何を入れているか」 |

```text
    Column    |           Type           | … |  Description
--------------+--------------------------+---+---------------------------------------------------
 id           | bigint                   | … | 水を出した回の番号（自動で増える）
 farm_id      | uuid                     | … | 牧場（farms.id）。device_id と組で devices を指す
 device_id    | uuid                     | … | 水を出した撃退器（devices.id）
 shot_at      | timestamp with time zone | … | 水を出した時刻
 pan          | smallint                 | … | 左右の角度（度）
```

途中の列は「…」で省いています。

### 一覧を作る（データ一覧.md）

一覧を手で書くと、表を変えたときに直し忘れて、中身と食いちがいます。そこで、データベースから自動で作ります。`database` のリポジトリで打ちます。

```bash
python3 tools/data_list.py
```

```text
docs/データ一覧.md を作りました（表 13・列 104）
```

この1行が出れば成功で、`docs/データ一覧.md` が書きかわります。中身は次のとおりです。

| 節 | 中身 |
| --- | --- |
| つながり | 表と表のつながり（外部キー）の図。GitHub で開くと図になる |
| 表 | 表の名前と、何を入れているか |
| 表ごとの節 | 列の名前・型・空でもよいか・何を入れているか、主キー、指す先、決まり（`check`） |

`tools/data_list.py` は、中で **tbls**（ティービーエルエス）という道具を Docker で動かして、データベースから表と列を読みます。初めてのときは、tbls を取ってくるので少し待ちます。

### 説明のもれを見つける

説明のない表や列があると、同じコマンドの最後に、こう出ます。

```text
docs/データ一覧.md を作りました（表 13・列 105）
説明（comment on）がありません:
  crow_shots.test_col
```

新しいファイルを足して `comment on` を書き、流してから、もう一度作ります。

GitHub に上げると、Actions の「データ一覧を確かめる」が、空のデータベースに `db/migrations` を流して、説明のもれと、`docs/データ一覧.md` の作り直し忘れを調べます。赤くなったら、手元で `python3 tools/data_list.py` をしてコミットし直します。

## 決まりごと

- **一度流したファイルは書き換えない。** 手元で流したあとに直すと、AWS では直したほう、手元では前のほうが流れていて、食いちがいます。直すときは、新しいファイルを足します
- まだどこにも流していない（`dbmate up` する前の）ファイルなら、直してよい
- `down` も必ず書き、`up` → `rollback` → `up` が通るかを、手元で確かめてから Git に入れる
- 表や列を足したら、同じファイルに `comment on` で説明を書き、流したあとに `python3 tools/data_list.py` で一覧を作り直す。容量が大きく変わるなら、README の「容量」も直す
- AWS に流すのは、手元で確かめてから（13章）

## 気をつける変更

| 変更 | 気をつけること |
| --- | --- |
| 列を消す（`drop column`） | 中のデータも消える。`down` で列は戻っても、データは戻らない。先にバックアップ（14章） |
| 型を変える | 大きな表では、変えるあいだ表が使えなくなることがある。行が多いときは、新しい列を足して写す |
| `not null` を足す | すでに空の行があると失敗する。先に空の行を埋める |
| 表の名前を変える | その名前を使っている機器やアプリも、同時に直す |

## まとめ

- 表の変更は、`db/migrations` のファイル（`up` と `down`）にして、dbmate で流す
- `new` → 中身を書く → `up` → `status` で確かめる。まちがえたら `rollback`
- 一度流したファイルは書き換えない。直すときは新しいファイル
- 表と列には `comment on` で説明を付け、一覧は `python3 tools/data_list.py` でデータベースから作る

## 練習問題

```quiz
Q: 表の変更を、番号つきのファイルにして順に流すやり方を何といいますか。
A: マイグレーション | migration
E: 手元と AWS に、同じ変更を同じ順に流せます。

Q: dbmate で、最後に流した1つを戻すコマンドは何ですか。
A: rollback | dbmate rollback
E: ファイルの -- migrate:down の SQL が動きます。

Q: 一度流したファイルを直したくなったら、どうしますか。
A: 新しいファイルを足す | 新しいファイル | 新しいファイルで直す
E: 流したファイルを書き換えると、手元と AWS で食いちがいます。

Q: dbmate の新しいファイルの名前の頭に付く数字は何を表しますか。
A: 日時 | 作った日時 | 時刻
E: 世界の基準の時刻（UTC）で付きます。この順に流れます。

Q: 表や列に、何を入れるかの説明を付ける SQL は何ですか。
A: comment on | comment
E: 説明はデータベースに入り、psql の \d+ や DBeaver のコメントに出ます。
```
