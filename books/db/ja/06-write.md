# 6. 書く・変える・取り消す

データを足す `insert`、変える `update`、消す `delete` と、まちがえたときに取り消せるしくみ（トランザクション）を学びます。

**この章の SQL を試すときは、必ず `begin;` から始めて、最後に `rollback;` で取り消してください。** 理由は、この章の最後の「実際にあった例」です。

## 足す（insert）

```sql
insert into crow_reports (farm_id, observed_on, crows, note)
values ('00000000-0000-0000-0000-000000000001', '2026-12-01', 0, '雨')
returning observed_on, crows, note;
```

```text
 observed_on | crows | note
-------------+-------+------
 2026-12-01  |     0 | 雨
```

- 列の名前を並べ、同じ順に値を書きます。書かなかった列（`id`・`created_at` など）は、決めておいた値（`default`）が入ります
- `returning` を付けると、入れた行がそのまま返ってきます。番号（`id`）を知りたいときに便利です
- `'00000000-…-0001'` は、試しのデータの牧場の番号です（7章）

## 変える（update）・消す（delete）

```sql
update crow_reports set crows = 99 where observed_on = '2026-11-28';
delete from crow_reports where observed_on = '2026-11-28';
```

**`where` を忘れると、表の全部の行が変わる・消えます。** 打つ前に、同じ `where` で `select` して、何行が当たるかを確かめます。

## 決まりに合わない値は断られる

表には、列ごとに決まり（制約）があります（7章）。決まりに合わない値は、入れようとしても断られます。

```sql
insert into crow_reports (farm_id, observed_on, crows)
values ('00000000-0000-0000-0000-000000000001', '2026-12-01', -3);
```

```text
ERROR:  new row for relation "crow_reports" violates check constraint "crow_reports_crows_check"
```

カラスの数は0以上（`check (crows >= 0)`）と決めてあるので、`-3` は断られます。見つけたものの種類（`target`）に `'cat'` を入れようとしても、`crow_detections_target_check` で断られます。

| エラーの言葉 | 意味 |
| --- | --- |
| `violates check constraint` | 決めた範囲の外（`-3` 羽、`'cat'`） |
| `violates not-null constraint` | 空ではいけない列が空 |
| `duplicate key value violates unique constraint` | 同じ値がもう入っている（主キーや `unique`） |
| `violates foreign key constraint` | 指している相手（牧場・機器など）がいない |

## 同じものを送り直しても増やさない（upsert）

牛舎の受信機は、1時間ごとの合計（`cow_hourly`）を送ります。インターネットが切れて、同じ時間をもう一度送ることがあります。そのまま `insert` すると断られます。

```text
ERROR:  duplicate key value violates unique constraint "cow_hourly_pkey"
DETAIL:  Key (farm_id, cow_no, hour_start)=(00000000-0000-0000-0000-000000000001, 1, 2026-11-30 23:00:00+09) already exists.
```

`on conflict` を付けると、「なければ足す、あれば上書きする」になります。これを **upsert** といいます。

```sql
insert into cow_hourly (farm_id, cow_no, hour_start, rest, eat, walk, ruminate)
values ('00000000-0000-0000-0000-000000000001', 1, '2026-11-30 23:00+09', 1000, 600, 300, 1700)
on conflict (farm_id, cow_no, hour_start)
do update set rest = excluded.rest, eat = excluded.eat, walk = excluded.walk,
              ruminate = excluded.ruminate, updated_at = now();
```

```text
INSERT 0 1
```

`excluded` は「入れようとした行」のことです。何回送っても、1時間に1行のままになります。

## まとめて確定・取り消し（トランザクション）

**トランザクション** は、いくつかの SQL をひとまとまりにするしくみです。`begin;` で始め、`commit;` で確定、`rollback;` で全部取り消します。

```sql
begin;
update crow_reports set crows = 99 where observed_on = '2026-11-28';
select observed_on, crows from crow_reports where observed_on = '2026-11-28';
rollback;
select observed_on, crows from crow_reports where observed_on = '2026-11-28';
```

```text
BEGIN
UPDATE 1
 observed_on | crows
-------------+-------
 2026-11-28  |    99
ROLLBACK
 observed_on | crows
-------------+-------
 2026-11-28  |     1
```

`begin` と `rollback` のあいだでは 99 に見えますが、`rollback` すると元の 1 に戻ります。

- トランザクションの途中でエラーが出ると、そのあとの SQL は `current transaction is aborted` と断られます。`rollback` でやり直します
- 確定するまでは、ほかの人（ほかの接続）には変える前の値が見えます
- 途中で PC が止まっても、確定していない変更は残りません

データベースが守る4つの性質を、頭文字で **ACID** といいます。

| 性質 | 意味 |
| --- | --- |
| Atomicity（原子性） | 全部するか、何もしないか |
| Consistency（一貫性） | 決まり（制約）は、いつも守られる |
| Isolation（独立性） | 同時に動くトランザクションが、まざらない |
| Durability（持続性） | 確定したら、止まっても消えない |

## 実際にあった例：`begin` を忘れて消えた

この教科書を作るとき、「`delete` しても `rollback` で戻せる」例を試しました。ところが、`begin;` を書かずに次を打ってしまいました（**まねして打たないでください**）。

```sql
delete from devices where name = 'ベランダの撃退器' returning name;
rollback;
```

```text
       name
------------------
 ベランダの撃退器
DELETE 1
WARNING:  there is no transaction in progress
ROLLBACK
```

`WARNING: there is no transaction in progress`（トランザクションの途中ではない）と出ています。`begin` がないので、`delete` はその場で確定していて、`rollback` では戻りませんでした。

しかも、撃退器（`devices`）を消すと、その撃退器が見つけたもの・水を出したこと・ねらいの記録も、いっしょに全部消えました。表を作るときに `on delete cascade`（指している相手が消えたら、いっしょに消す）と決めてあるためです（7章）。

試しのデータだったので、3章の `sample.sql` を流し直して戻せました。本物のデータなら、バックアップ（14章）から戻すしかありません。`begin` を付けて同じことをすると、次のように戻せます。

```sql
begin;
delete from devices where name = 'ベランダの撃退器';
select count(*) from crow_detections;     -- 0（いっしょに消えている）
rollback;
select count(*) from crow_detections;     -- 125（戻った）
```

DBeaver では、自動コミットのまま `delete` を Ctrl + Enter すると、同じことが起きます（4章）。

## まとめ

- `insert … values … returning`、`update … set … where`、`delete from … where`
- `where` のない `update`・`delete` は全部の行に効く。先に `select` で確かめる
- 決まりに合わない値は、エラーで断られる
- 送り直しても増やさないときは `on conflict … do update`（upsert）
- 書きかえるときは `begin;` → 確かめる → `commit;` か `rollback;`

## 練習問題

```quiz
Q: トランザクションを始める SQL は何ですか。
A: begin | begin; | start transaction
E: 確定は commit、取り消しは rollback です。

Q: トランザクションの変更を全部取り消す SQL は何ですか。
A: rollback | rollback;
E: begin を書いていないときは、取り消すものがなく、警告が出ます。

Q: 「なければ足す、あれば上書きする」書き込みを何といいますか。
A: upsert | アップサート
E: PostgreSQL では insert … on conflict … do update と書きます。

Q: insert で入れた行をそのまま返してもらう言葉は何ですか。
A: returning | RETURNING
E: 自動で決まる番号（id）を知りたいときに使います。

Q: 「全部するか、何もしないか」を、ACID の何といいますか。
A: 原子性 | Atomicity | atomicity | A
E: ほかに一貫性・独立性・持続性があります。
```
