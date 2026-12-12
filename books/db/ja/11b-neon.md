# 13. 試験の間は Neon で2人で見る

撃退器を自分の牧場で試す間も、仲間と同じデータを見たいことがあります。でも、手元の Docker の PostgreSQL（3章）は、その PC の中からしかつなげません。そこで、お客さんのデータを集めはじめるまでは、無料で使える **Neon** に置きます。お客さんのデータを集めるときからは、AWS（14章）にします。

Neon の画面や無料の範囲は、よく変わります。ここに書いたのは 2026年12月に調べたものです。作るときは、Neon の公式のページ（付録A）も見てください。

## Neon とは

Neon は、インターネットの上で PostgreSQL を動かしてくれるサービスです。中身はふつうの PostgreSQL なので、dbmate・psql・DBeaver も、`db/migrations` と `db/load` のファイルも、そのまま使えます。

![試験の間の形（Neon）](images/db-neon.svg)

| | 手元の Docker | Neon | AWS の RDS（14章） |
| --- | --- | --- | --- |
| つなげる人 | その PC からだけ | 招いた人なら、どこからでも | 決めた道（踏み台）からだけ |
| 置く場所 | 自分の PC | シンガポール（東京はない） | 東京 |
| お金 | かからない | 無料のプランなら、かからない（超えると止まる） | 動かした時間と大きさでかかる |
| 使うとき | 練習・表の変更を先に試す | 試験の間の本物のデータ | お客さんのデータ |

### 無料の範囲

| もの | 無料の範囲（1つのプロジェクトごと） |
| --- | --- |
| 大きさ | 1 GB |
| 動かす時間 | 月に 100 CU 時間（いちばん小さい 0.25 CU なら、月 400 時間） |
| 止まる | 5分 使わないと止まる。次につなぐと、1秒もかからずに動き出す |
| 前に戻せる | 6時間前まで |
| 外に出す量 | 月に 5 GB |
| 招ける人 | 何人でも |

撃退器1台の記録は、1年で数 MB です（`database` の README の「容量」）。1 GB には十分おさまります。止まっている間は時間を使わないので、1日に何回か見るくらいなら、月 100 時間には届きません。

超えたときは、次のようになります。データは消えません。

| 超えたもの | どうなるか |
| --- | --- |
| 動かす時間・外に出す量 | 次の月まで止まって、つなげない |
| 大きさ | 書けなくなる（読むこと・書き出しはできる） |

超えても、お金は請求されません。無料のプランにはカードを登録しないからです。お金がかかるのは、次のどちらかをしたときだけです。

- 「**Upgrade**」で有料のプラン（Launch・Scale）を選び、カードを登録する
- 「**AI gateway credits**」に、カードで前払いする

今のプランは、組織の「**Billing**」に「Free Plan」「$0 / month」と出ます。今月どれだけ使ったかは「**Projects**」の上に出て、毎月1日に 0 に戻ります。

## 試験の間だけにするわけ

- **日本に置けない。** いちばん近いのはシンガポールです。お客さんのデータは、AWS の東京に置きます
- **戻せるのは6時間前まで。** まちがって消すと、戻せないことがあります。大事な変更の前は、15章の `pg_dump` で自分でも書き出します
- **だれでも全部が見える。** 12章の行レベルセキュリティを、まだ作っていません。招いた人は全部の牧場の行を見られるので、自分の牧場のデータだけを入れます
- **超えると止まる。** 無料の範囲には、だれも保証をしてくれません

## 1. 登録して、プロジェクトを作る

1. [neon.com](https://neon.com) で「Sign up」を押し、Google か GitHub のアカウントで入る（GitHub の組織のアカウントでは入れない）
2. はじめての案内に答える。組織の名前は、会社の名前（`Makini` など）にする。何に使うかは ①「**Work**」

![何に使うか（Work）](images/neon-use.png)

3. 仲間を招くかは ①「**Not now**」。表と本物を入れてから招く（7）

![仲間を招くか（Not now）](images/neon-invite.png)

4. 使っている AI の道具を聞かれたら、どれを選んでもよい。プロジェクトの名前は ① の欄に `farm` と入れる。ただし、ここで作ると **Postgres の版を聞かれずに 18 になります**（8 で作り直す）。欄の下の「I don't need a project yet」で飛ばしてもよい

![プロジェクトの名前](images/neon-name.png)

5. 場所は ①「**AWS Asia Pacific 1 (Singapore)**」を選ぶ。ほかの機能は使わないので ②「**Just Postgres for now**」

![場所と、ほかの機能](images/neon-extras.png)

6. AI に渡す文（prompt）の画面は使わない。① の「**My app is connected**」で Neon の画面に進む

![AI に渡す文の画面（番号は灰色で隠している）](images/neon-ready.png)

7. 版が 18 のプロジェクトができていたら、左の「Settings」→「Delete project」で消す
8. プロジェクトの一覧の「**New project**」を押して、次のように決める

| 項目 | 選ぶもの | わけ |
| --- | --- | --- |
| 名前 | `farm` | 手元と同じ名前 |
| Postgres の版 | **17** | 手元の Docker（`postgres:17`）・AWS とそろえる |
| 場所 | **AWS Asia Pacific (Singapore)** | 日本からいちばん近い。**あとから変えられない** |

## 2. つなぐ文字を .env に書く

プロジェクトの画面の「**Connect**」を押すと、つなぐための文字が出ます。

1. 「**Connection pooling**」を**切る**（オフにする）。最初はオンになっていることがある
2. 「Connection string」の枠の、`postgresql://` で始まる**1行を全部**コピーする。パスワードだけをコピーしない
3. `~/apps/database/.env` の一番下に、`NEON_URL=` に続けて貼る

![Connect の画面（つなぐ文字は灰色で隠している）](images/neon-connect.png)

① が「Connection pooling」のスイッチ（灰色ならオフ）、② がつなぐ文字です。

Connection pooling を切り忘れて、ホストに `-pooler` が付いたまま貼ったときは、`.env` の `-pooler` だけを消せば、まとめない口になります。

この画面にはパスワードがそのまま出ます。画面の写真をチャットなどに送ってしまったら、「**Reset password**」で新しいパスワードにして、コピーし直します。

```text
NEON_URL=postgresql://neondb_owner:パスワード@ep-○○○.c-5.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
```

| ところ | 意味 |
| --- | --- |
| `neondb_owner` | 最初からあるユーザー（ロール） |
| `パスワード` | Neon が作ったパスワード。**チャットや Git に出さない**。`.env` は Git に入らない |
| `ep-○○○.c-5.ap-southeast-1.aws.neon.tech` | Neon の口の名前（ホスト）。`ap-southeast-1` がシンガポール。Connection pooling がオンだと `ep-○○○-pooler.…` になる |
| `neondb` | 最初からあるデータベース。あとで `farm` に変える |
| `sslmode=require` | SSL（暗号）を使う。Neon は SSL でないつなぎ方を断る |

Connection pooling は、たくさんのアプリが同時につなぐときに、つなぎ方をまとめる口です（名前に `-pooler` が付く）。dbmate や psql は1本しかつながないので、まとめない口を使います。

## 3. つながるか確かめる

リポジトリを前から取ってある PC では、先に最新にします（Neon の道具は、あとから足したため）。

```bash
cd ~/apps/database
git pull
```

`compose.yaml` には、Neon 用の道具が2つあります。`.env` の `NEON_URL` につなぎます。

| 道具 | すること |
| --- | --- |
| `neon` | Neon の psql を開く。`~/farm-data` が中の `/tmp` に見えている |
| `dbmate-neon` | Neon に表の変更を流す |

```bash
cd ~/apps/database
docker compose run --rm neon -c 'select current_user, current_database()'
```

```text
 current_user | current_database
--------------+------------------
 neondb_owner | neondb
(1 row)
```

ユーザーとデータベースの名前が出れば、つながっています。版が 17 かも見ます。

```bash
docker compose run --rm neon -c 'show server_version'
```

```text
 server_version
-----------------
 17.12 (8929cf4)
(1 row)
```

`18` で始まっていたら、1 の 7・8 に戻って、17 で作り直します。手元の `farm` と同じ名前にするため、`farm` を作ります。

```bash
docker compose run --rm neon -c 'create database farm'
```

```text
CREATE DATABASE
```

`.env` の `NEON_URL` の `/neondb?` を `/farm?` に書きかえて、もう一度確かめます。

```bash
docker compose run --rm neon -c 'select current_user, current_database()'
```

```text
 current_user | current_database
--------------+------------------
 neondb_owner | farm
(1 row)
```

| 出たもの | 原因と直し方 |
| --- | --- |
| `.env に NEON_URL を書いてください` | `.env` に `NEON_URL=` の行がないか、`=` のあとが空 |
| `password authentication failed for user 'neondb_owner'` | パスワードがちがう。Connect の画面から、もう一度コピーする |
| `connection to server on socket "/var/run/postgresql/.s.PGSQL.5432" failed` | `NEON_URL=` のあとが `postgresql://` で始まる1行になっていない（パスワードだけを貼った、など） |

## 4. 表を作る

手元で確かめた `db/migrations`（8章）を、同じ dbmate で Neon に流します。

```bash
docker compose run --rm dbmate-neon up
```

```text
Applying: 20261201000001_common.sql
Applied: 20261201000001_common.sql in 832.102507ms
…
Applying: 20261212000001_comments.sql
Applied: 20261212000001_comments.sql in 1.394128695s
```

ファイルごとに `Applying:`（流しはじめた）と `Applied:`（流し終えた）が出ます。シンガポールとの行き来があるので、1つに1秒ほどかかります（数は毎回ちがう）。流したかを確かめます。

```bash
docker compose run --rm dbmate-neon status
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

`Pending: 0` と出れば、手元と同じ表がそろっています。表を変えるときは、いつも **手元で `up` → `rollback` → `up` を確かめてから**、Neon に流します。

| 出たもの | 原因と直し方 |
| --- | --- |
| `Error: invalid url, have you set your --url flag or DATABASE_URL environment variable?` | `.env` の `NEON_URL=` のあとが空 |

## 5. 自分の牧場と撃退器を入れる

11章で手元に登録した牧場と撃退器を、**同じ番号で** Neon にも入れます。番号が同じなら、手元と Neon で、同じ `-v dev=撃退器の番号` が使えます。番号は、手元で `select id, name from farms;`・`select id, name from devices;` で見られます。

```bash
docker compose run --rm neon
```

psql が開いたら、次を打ちます（`'牧場の番号'`・`'撃退器の番号'` は、手元の番号にします）。

```sql
insert into farms (id, name) values ('牧場の番号', '自分の牧場');
insert into devices (id, farm_id, kind, name) values ('撃退器の番号', '牧場の番号', 'crow_repeller', '撃退器1号');
```

```text
INSERT 0 1
INSERT 0 1
```

`\q` で psql を閉じます。

## 6. 記録を入れる

11章の4・5と同じ SQL で入れます。`neon` の中からは `~/farm-data` が `/tmp` に見えているので、`docker compose cp` はいりません。

```bash
docker compose run --rm -T neon -v ON_ERROR_STOP=1 -v dev=撃退器の番号 < db/load/crow.sql
docker compose run --rm -T neon -v ON_ERROR_STOP=1 -v farm=牧場の番号 < db/load/cow_events.sql
docker compose run --rm -T neon -v ON_ERROR_STOP=1 -v farm=牧場の番号 < db/load/crow_reports.sql
```

出方は11章と同じです。最後に `COMMIT` と出れば成功で、何回流しても、もう入っている行は増えません。

| 出たもの | 原因と直し方 |
| --- | --- |
| `cannot open '/tmp/crow/*.csv'` | `~/farm-data/crow` に CSV がない。エラーなので、何も入らない |

## 7. 仲間を招く

1. Neon の画面の左上の組織の名前 →「**People**」→「**Invite member**」
2. 仲間のメールアドレスを入れ、役割（Role）を **Admin** にして送る。2人とも管理者なら、1人がいなくても困らない
3. 仲間は、届いたメールから Neon のアカウントを作って入る。プロジェクト `farm` が見えれば成功

招いた人は、自分で Connect の画面を開いて、パスワードを見られます。パスワードをメールやチャットで送らずにすみます。

仲間がすることは、次の2つだけです。1 と 3〜6 は、もう済んでいるのでいりません。

- DBeaver で見る: 8 をする
- 自分の PC から `neon`・`dbmate-neon` を使う: `database` のリポジトリを取って（3章）、2 と同じように自分の `.env` に `NEON_URL=` を書く。Connect の画面の「Database」は `farm` を選ぶ

## 8. DBeaver でつなぐ

4章と同じように、左上の「新しい接続」（コンセントの絵）→ **PostgreSQL** →「次へ」で、接続の設定の画面を開きます。番号の所に、次を入れます。

![DBeaver の接続の設定（番号は下の表と同じ）](images/dbeaver-neon.png)

| 番号 | 欄 | 入れるもの |
| --- | --- | --- |
| ① | ホスト | Connect の画面の文字の、`@` のあとから `/` の前まで（`ep-○○○.c-5.ap-southeast-1.aws.neon.tech`。`-pooler` は付けない） |
| ② | ポート | `5432`（そのまま） |
| ③ | データベース | `farm` |
| ④ | ユーザー名 | `neondb_owner` |
| ⑤ | パスワード | Connect の画面の文字の、`neondb_owner:` と `@` の間（`.env` の `NEON_URL` でも同じ）。「パスワードを保存する」にチェックを入れておく |
| ⑥ | ＋ SSH, SSL, … | 押して「SSL」を選び、出てきたタブで「SSL モード」を `require` にする |
| ⑦ | 接続名 | `farm-neon` など、手元の `farm` と見分けられる名前 |
| ⑧ | テスト接続 | 「接続しました」と出れば成功。「終了」を押す |

⑥ で SSL を選ぶと、① の「SSL」のタブが増えます。② の「SSL モード」を `require` にします。証明書の欄は空のままでかまいません。

![SSL のタブ](images/dbeaver-neon-ssl.png)

つながると、左に ①「farm-neon」ができ、「データベース」→「farm」→「スキーマ」→「public」→「テーブル」に、手元と同じ名前の表が並びます。

![つながったところ（ホスト名は灰色で隠している）](images/dbeaver-neon-tree.png)

② の `32K`・`24K` などは、行の数ではなく表の大きさです。空の表でも、索引などの分で 8K〜64K になります。表が並んでいても、手元のデータが写ったわけではありません。4 で作ったのは空の表で、行があるのは 5 で入れた `farms`・`devices` の1行ずつだけです。表を開いて「データ」のタブで確かめられます。

- DBeaver は、ユーザー名とパスワードの入った文字（`postgresql://…`）を、そのままは読めません。1つずつ欄に入れます
- 接続の設定の「**キープアライブ間隔（秒）**」は **0（使わない）** のままにします。入れると、DBeaver が決まった間隔で SQL を送るので、Neon が止まらず、無料の時間を使い切ります
- 5分 使わないと Neon が止まり、接続が切れます。**DBeaver をつないだままでも止まります**。止まったあと、DBeaver は触らなければ自分からはつなぎ直さないので、時間を使いません（2026年12月に、Neon が動き出した時刻（`select pg_postmaster_start_time();`）で確かめた）
- 次に表を開いたり SQL を打ったりすると、DBeaver がつなぎ直し、Neon も動き出します。つながらないときは、左の `farm-neon` を右クリック →「無効化/再接続」

### 手元と見分ける（接続タイプ）

左に `farm`（手元）と `farm-neon` が並ぶので、まちがえて本物を書きかえないよう、`farm-neon` の **接続タイプ** を **Production**（本番データベース）にします。

1. 左の `farm-neon` を右クリック →「**編集 接続**」（F4）
2. 左の「接続設定」の下の「**一般**」→「**接続タイプ**」を「**Production**」にして「OK」

`farm-neon` の画面が赤くなり、自動ではコミットしなくなります。

![接続タイプを Production にしたところ](images/dbeaver-neon-prod.png)

| 番号 | 意味 |
| --- | --- |
| ① コミット | 変更を決める。行を直したら、確かめてから押す |
| ② ロールバック | 変更をやめる |
| ③ 緑の数 | まだ決まっていない処理の数。表を見ただけ（`select`）なら、ロールバックしてよい |

## 9. 2人で使うときの決まり

| こと | 決まり |
| --- | --- |
| 表を変える | DBeaver で `alter table` をしない。1人が `db/migrations` を書き、手元で確かめてから `dbmate-neon` で流す（8章） |
| 行を直す・消す | 先に相手に言う。`begin` を付けて、確かめてから `commit`（6章） |
| 大きな変更の前 | `pg_dump` で書き出しておく（15章）。Neon で戻せるのは6時間前まで |
| プラン | 「Upgrade」は押さない。2人とも Admin なので、どちらでも有料にできてしまう。変えるときは先に2人で決める |

## AWS に移すとき

- お客さんのデータを集めはじめる前に、14章のとおり RDS を作り、同じ `db/migrations` を流します
- 試験のデータも持っていくなら、Neon から `pg_dump --data-only` で書き出して、RDS に入れます（15章）
- 移したら、Neon のプロジェクトは「Settings」→「Delete project」で消します

## まとめ

- Neon は、インターネットの上の PostgreSQL。中身は同じなので、dbmate・psql・DBeaver と、リポジトリのファイルがそのまま使える
- 置く場所はシンガポール（東京はない）。お客さんのデータは入れず、試験の間の自分の牧場のデータだけにする
- つなぐ文字は `.env` の `NEON_URL`。Connection pooling は切り、SSL を使う
- 仲間は Neon の組織に招く。パスワードは送らない
- 5分 使わないと止まる（DBeaver をつないだままでも）。DBeaver のキープアライブ間隔は 0 のまま
- DBeaver の `farm-neon` は、接続タイプを Production にして、手元と見分ける

## 練習問題

```quiz
Q: Neon で、使わないと止まるのは何分たったときですか。
A: 5 | 5分 | 五分
E: 止まっている間は、無料の時間を使いません。次につなぐと、すぐ動き出します。

Q: 日本からいちばん近い Neon の場所（地域）はどこですか。
A: シンガポール | Singapore | ap-southeast-1
E: 東京はありません。場所はあとから変えられないので、作るときに選びます。

Q: Neon のつなぐ文字は、database のリポジトリのどのファイルに書きますか。
A: .env
E: .env は Git に入りません。NEON_URL= に続けて書きます。

Q: Neon の無料の範囲で、まちがえたときに前に戻せるのは、何時間前までですか。
A: 6 | 6時間
E: 大きな変更の前は、15章の pg_dump で自分でも書き出しておきます。

Q: DBeaver のキープアライブ間隔を入れると、Neon はどうなりますか（止まる・止まらない）。
A: 止まらない | 止まらなくなる
E: 決まった間隔で SQL が届くので、無料の時間を使い切ってしまいます。0（使わない）のままにします。
```
