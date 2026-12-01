# 8. 速くする（索引と EXPLAIN）

データが増えると、SQL がおそくなることがあります。速くする道具が **索引**（インデックス）で、どう探しているかを見る道具が **EXPLAIN** です。

## 索引とは

![索引（インデックス）のしくみ](images/db-index.svg)

本の後ろの索引と同じです。索引がないと、データベースは表の行を最初から最後まで全部見て、条件に合う行を探します。索引は、列の値を小さい順に並べた見出しで、ほしい値の行だけに飛べます。

## 試してみる

100万行の一時的な表を作って、索引がない・あるでくらべます。`create temp table` で作った表は、psql や DBeaver の接続を閉じると消えます。

```sql
create temp table big as
select g as id, timestamptz '2026-01-01 00:00+09' + g * interval '1 minute' as at,
       (g::bigint * 7919) % 1000 as cow_no
from generate_series(1, 1000000) as g;
analyze big;
```

`generate_series(1, 1000000)` は 1 から 100万までの数を作ります。`cow_no` には 0〜999 がちらばって入ります。`analyze` は、データベースに表の中身の様子（どの値が何行くらいか）を調べさせる命令です。

### 索引なし

```sql
explain analyze select count(*) from big where cow_no = 123;
```

```text
 Aggregate  (cost=18902.48..18902.49 rows=1 width=8) (actual time=32.425..32.426 rows=1 loops=1)
   ->  Seq Scan on big  (cost=0.00..18900.00 rows=993 width=0) (actual time=0.042..32.365 rows=1000 loops=1)
         Filter: (cow_no = 123)
         Rows Removed by Filter: 999000
 Planning Time: 0.066 ms
 Execution Time: 32.446 ms
```

### 索引あり

```sql
create index big_cow on big (cow_no);
analyze big;
explain analyze select count(*) from big where cow_no = 123;
```

```text
 Aggregate  (cost=2672.10..2672.11 rows=1 width=8) (actual time=1.675..1.675 rows=1 loops=1)
   ->  Bitmap Heap Scan on big  (cost=12.14..2669.61 rows=996 width=0) (actual time=0.137..1.630 rows=1000 loops=1)
         Recheck Cond: (cow_no = 123)
         Heap Blocks: exact=1000
         ->  Bitmap Index Scan on big_cow  (cost=0.00..11.89 rows=996 width=0) (actual time=0.064..0.064 rows=1000 loops=1)
               Index Cond: (cow_no = 123)
 Planning Time: 0.076 ms
 Execution Time: 1.689 ms
```

32ミリ秒が、1.7ミリ秒になりました（時間は PC によってちがいます）。

## EXPLAIN の読み方

`explain` は「どう探すつもりか」、`explain analyze` は「実際に動かして、どうだったか」を出します。下の行から先に動きます。

| 出てくる言葉 | 意味 |
| --- | --- |
| `Seq Scan` | 表を全部見る。行が少ない表なら、これがいちばん速い |
| `Rows Removed by Filter: 999000` | 見たけれど条件に合わなかった行の数。多いほどむだ |
| `Index Scan`・`Bitmap Index Scan` | 索引を使って、合う行だけを読む |
| `Index Cond` | 索引で使った条件 |
| `rows=996` / `rows=1000` | 予想した行の数 / 実際の行の数。大きくずれていたら `analyze` する |
| `Execution Time` | かかった時間 |

試しのデータの表（125行）で `explain` しても、ほとんど `Seq Scan` です。全部見ても一瞬なので、データベースが索引を使わないほうを選んでいます。

## どの列に索引を作るか

- **`where` でよく絞る列・`join` でつなぐ列・`order by` で並べる列**
- 主キーと `unique` の列には、自動で索引ができる
- 外部キーの列には、自動ではできない。よくつなぐなら作る

`database` のリポジトリでは、次の索引を作ってあります。

| 索引 | 速くなる SQL |
| --- | --- |
| `crow_detections (device_id, detected_at)` | 「この撃退器の、この期間に見つけたもの」 |
| `crow_shots (device_id, shot_at)` | 「この撃退器の、この期間に水を出したこと」 |
| `cow_events (farm_id, cow_no, occurred_at)` | 「この牛の出来事を、時刻の順に」 |
| `soil_readings (farm_id, measured_at)` | 「この牧場の、この期間の測定値」 |

2つの列の索引は、**左の列から** 使います。`(device_id, detected_at)` の索引は、「撃退器を決めて、期間で絞る」には効きますが、期間だけで絞るときには使われにくいです。

## 索引の代わりに払うもの

```sql
select pg_size_pretty(pg_relation_size('big')) as table_size,
       pg_size_pretty(pg_relation_size('big_cow')) as index_size;
```

```text
 table_size | index_size
------------+------------
 50 MB      | 7168 kB
```

- 索引も場所をとります（この例で表の約7分の1）
- 行を書くたびに、索引も書きかえるので、書き込みが少しおそくなります

なので、何にでも作るのではなく、おそい SQL を `explain analyze` で見つけてから作ります。

## まとめ

- 索引は、値を並べた見出し。合う行だけに飛べる
- `explain analyze` で、どう探したか（`Seq Scan` か `Index Scan` か）と時間を見る
- 絞る・つなぐ・並べる列に作る。2つの列の索引は左から使う
- 索引は場所をとり、書き込みをおそくする。おそい SQL を見つけてから作る

## 練習問題

```quiz
Q: 列の値を並べて、合う行だけに飛べるようにするものを何といいますか。
A: 索引 | インデックス | index
E: create index 名前 on 表 (列) で作ります。

Q: SQL を実際に動かして、どう探したかと時間を出す命令は何ですか（2語）。
A: explain analyze | EXPLAIN ANALYZE
E: explain だけなら、動かさずに予定だけを出します。

Q: 表を最初から最後まで全部見る探し方は、EXPLAIN で何と出ますか。
A: Seq Scan | seq scan
E: 行が少ない表なら、これがいちばん速いこともあります。

Q: (device_id, detected_at) の索引は、どちらの列から使われますか。
A: device_id | 左 | 左の列
E: 2つの列の索引は、左の列から使います。
```
