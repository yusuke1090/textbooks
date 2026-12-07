# 14. 運用（ふだんの点検・バックアップ・書き出し）

データベースは、作ったあとの毎日の扱いで、データを守れるかが決まります。手元の Docker でも AWS でも、同じ考え方です。

## ふだんの点検

| いつ | すること | 見るもの |
| --- | --- | --- |
| 毎日（機器を動かしている間） | 機器のデータが届いているか | 最後の時刻（`select max(detected_at) from crow_detections;`） |
| 毎週 | 大きさ | 下の「大きさを見る」 |
| 毎月 | バックアップを取り、戻せるか一度試す | 下の「バックアップ」 |
| 表を変えたとき | 8章の決まりを守ったか | `dbmate status`、README の表の一覧 |
| AWS を使っているとき | お金 | AWS Budgets のメール、請求の画面 |

## 大きさを見る

```sql
select pg_size_pretty(pg_database_size('farm')) as farm_size;
```

```text
 farm_size
-----------
 9078 kB
```

```sql
select relname as table, pg_size_pretty(pg_total_relation_size(relid)) as size, n_live_tup as rows
from pg_stat_user_tables order by pg_total_relation_size(relid) desc limit 4;
```

```text
      table      |  size  | rows
-----------------+--------+------
 cow_hourly      | 264 kB |  504
 crow_detections | 144 kB |  125
 crow_shots      | 96 kB  |   96
 cow_alerts      | 64 kB  |    1
```

`pg_total_relation_size` は、索引も含めた大きさです。大きさの数は例で、入れ直した回数などで変わります。README の「容量」の見積もり（牛50頭で1年約60MB など）とくらべて、ふえ方がおかしくないかを見ます。

## バックアップ

`pg_dump` で、データベースの中身を1つのファイルに書き出します。

```bash
cd ~/apps/database
docker compose exec -T db pg_dump -U postgres -d farm -Fc > ~/farm-20261201.dump
```

`-Fc` は、PostgreSQL の専用の形（小さく、戻すときに表を選べる）です。試しのデータでは 36KB ほどのファイルになります。

- **バックアップのファイルは、リポジトリに入れません**（`*.dump` は `.gitignore` 済み）。お客さんのデータが入っているからです
- PC がこわれたら一緒になくなるので、USB メモリなど、別の場所にも写します
- AWS の RDS は、自動バックアップ（13章）に加えて、大きな変更の前に手でスナップショットを取ります

### 戻せるか試す

バックアップは、戻せてはじめて意味があります。別の名前のデータベースに戻して、行の数をくらべます。

```bash
docker compose exec -T db createdb -U postgres farm_check
docker compose exec -T db pg_restore -U postgres -d farm_check < ~/farm-20261201.dump
docker compose exec -T db psql -U postgres -d farm_check -c "select count(*) from crow_detections;"
docker compose exec -T db dropdb -U postgres farm_check
```

```text
 count
-------
   125
```

元の `farm` と同じ 125 行なら、戻せています。試し終わったら `dropdb` で消します。

## 機械学習などに書き出す

```bash
docker compose exec -T db psql -U postgres -d farm \
  -c "copy (select detected_at, x, y from crow_detections order by detected_at) to stdout with csv header" > crow.csv
```

```text
detected_at,x,y
2026-11-17 06:00:00+09,46,36
2026-11-17 06:09:00+09,99,67
```

`copy (…) to stdout` で、SQL の結果を CSV にして、PC のファイルに書きます。1行めが列の名前で、そのあとに125行が続きます。DBeaver の「データのエクスポート」（4章）でも同じことができます。

- 書き出したファイル（`*.csv`・`*.parquet`）は、リポジトリに入れません
- ほかの人に渡すときや学習に使うときは、牧場の名前やメールアドレスを出さず、牧場は番号に置きかえます

## PostgreSQL の版を上げる

| 上げ方 | 例 | やり方 |
| --- | --- | --- |
| 小さい更新 | 17.12 → 17.13 | `docker compose pull db` → `docker compose up -d db`。データはそのまま使える |
| 大きい更新 | 17 → 18 | `compose.yaml` の版を変えるだけでは動かない。バックアップを取り、新しい版で作り直したデータベースに戻す |

AWS の RDS では、小さい更新は決めた時間帯に自動ででき、大きい更新は画面から行います。どちらの場合も、先に手元で新しい版を試します。

## 決まりごと

- 一度流した `db/migrations` のファイルは書き換えない（8章）
- 書きかえる SQL は `begin;` から。DBeaver は手動コミットにしてから（6章・4章）
- 本物のデータ・書き出したファイル・バックアップ・`.env`（パスワード）は Git に入れない
- 機器やアプリには `postgres` を渡さず、権限をしぼったロールを使う（12章）
- メールアドレスは `users` にだけ置き、ほかの表にコピーしない
- 表を足したり変えたりしたら、README の「表」と「容量」を直す

## まとめ

- 毎日は届いているか、毎週は大きさ、毎月はバックアップと戻す練習
- `pg_dump -Fc` で取り、別の名前のデータベースに `pg_restore` して確かめる
- 書き出しは `copy (…) to stdout with csv header`。お客さんがわからない形にしてから渡す
- 小さい更新は `pull` でよいが、大きい更新はバックアップから作り直す

## 練習問題

```quiz
Q: データベースの中身を1つのファイルに書き出すコマンドは何ですか。
A: pg_dump
E: -Fc を付けると、小さく、戻すときに表を選べる形になります。

Q: pg_dump -Fc で取ったファイルを戻すコマンドは何ですか。
A: pg_restore
E: 別の名前のデータベースに戻して、行の数をくらべて確かめます。

Q: SQL の結果を CSV にして書き出すとき、copy (…) to のあとに何と書きますか（手元の PC のファイルにするとき）。
A: stdout | STDOUT
E: docker compose exec の出力を、> でファイルに書きます。

Q: PostgreSQL を 17 から 18 にするとき、compose.yaml の版を変えるだけで動きますか（はい・いいえ）。
A: いいえ | no | 動かない
E: 大きい更新は、バックアップを取り、新しい版のデータベースに戻します。
```
