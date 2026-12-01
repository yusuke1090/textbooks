# 5. SQL で読む（select）

データを読む SQL は `select` です。この章の SQL は、DBeaver の SQL エディタ（4章）か、psql（3章）で打てます。結果は、3章の試しのデータで動かしたものです。

## 列を選ぶ

```sql
select name, kind from devices order by name;
```

```text
       name       |     kind
------------------+---------------
 ベランダの撃退器 | crow_repeller
 牛舎の受信機     | gateway
```

| ところ | 意味 |
| --- | --- |
| `select name, kind` | 出す列。全部の列なら `*` |
| `from devices` | どの表から |
| `order by name` | 並べる順。大きい順は `order by name desc` |

`order by` を書かないと、行の順番は決まっていません。毎回同じ順で出てほしいときは、必ず書きます。

## 行をしぼる（where）・数を決める（limit）

```sql
select detected_at, x, y from crow_detections order by detected_at limit 5;
```

```text
      detected_at       |  x  |  y
------------------------+-----+-----
 2026-11-17 06:00:00+09 |  46 |  36
 2026-11-17 06:09:00+09 |  99 |  67
 2026-11-17 06:18:00+09 | 152 |  98
 2026-11-17 06:27:00+09 | 205 | 129
 2026-11-17 06:36:00+09 | 258 | 160
```

`detected_at` は、撃退器が何かを見つけた時刻です。`+09` は日本の時刻（世界の基準より9時間進んでいる）という印です。

```sql
select count(*) from crow_detections where detected_at >= '2026-11-30';
```

```text
 count
-------
     4
```

| 書き方 | 意味 |
| --- | --- |
| `=`、`<>` | 等しい、等しくない |
| `>`、`>=`、`<`、`<=` | 大きい・以上・小さい・以下 |
| `and`、`or`、`not` | かつ、または、ではない |
| `between 1 and 5` | 1以上5以下 |
| `in ('crow', 'person')` | どれかに等しい |
| `is null`、`is not null` | 値が空か（`= null` では調べられない） |
| `like '%袋%'` | 「袋」を含む文字 |

## まとめて数える（集計）

```sql
select cow_no, round(avg(eat) / 60.0, 1) as eat_min, round(avg(walk) / 60.0, 1) as walk_min
from cow_hourly group by cow_no order by cow_no;
```

```text
 cow_no | eat_min | walk_min
--------+---------+----------
      1 |     8.7 |      4.5
      2 |     9.0 |      6.5
      3 |     9.3 |      4.5
```

牛ごとの、1時間あたりの採食と歩いた時間（分）の平均です。2番の牛だけ歩く時間が長いのは、11月28日に発情してよく歩いたからです（10章で、その時間を見つけます）。

| 関数 | 求めるもの |
| --- | --- |
| `count(*)` | 行の数 |
| `count(列)` | その列が空でない行の数 |
| `sum`、`avg` | 合計、平均 |
| `min`、`max` | いちばん小さい・大きい値 |

- `group by cow_no` で、`cow_no` が同じ行をまとめて、まとまりごとに計算します
- `as eat_min` は、結果の列に付ける名前です
- `60` ではなく `60.0` で割るのは、整数どうしの割り算だと小数が切り捨てられるからです

### まとめたあとでしぼる（having）

```sql
select date(detected_at) as day, count(*) as found
from crow_detections group by day having count(*) >= 11 order by day;
```

```text
    day     | found
------------+-------
 2026-11-17 |    14
 2026-11-18 |    14
 2026-11-19 |    14
 2026-11-20 |    11
 2026-11-21 |    11
 2026-11-22 |    11
```

`where` はまとめる **前** の行を、`having` はまとめた **あと** の結果をしぼります。`date(detected_at)` は、時刻から日付だけを取り出します（日本の時刻で区切る。10章）。

## 表をつなぐ（join）

水を出したこと（`crow_shots`）には、きっかけになった見つけたもの（`crow_detections`）の番号が `detection_id` に入っています。2つの表をつないで、見つけた時刻と、水を出した角度を並べます。

```sql
select d.detected_at, s.pan, s.tilt
from crow_detections as d join crow_shots as s on s.detection_id = d.id
order by d.detected_at limit 3;
```

```text
      detected_at       | pan | tilt
------------------------+-----+------
 2026-11-17 06:00:00+09 |  98 |   85
 2026-11-17 06:09:00+09 |  92 |   90
 2026-11-17 06:18:00+09 |  85 |   94
```

- `as d`、`as s` は表のあだ名です。`d.detected_at` は「`d` の表の `detected_at`」
- `on s.detection_id = d.id` が、つなぐ決まりです

### 相手がいなくても残す（left join）

`join` は、両方に相手がいる行だけを出します。見つけたけれど水を出さなかった行も数えたいときは、`left join` にします。相手がいないところは空（`null`）になります。

```sql
select count(*) as found, count(s.id) as shot
from crow_detections as d left join crow_shots as s on s.detection_id = d.id;
```

```text
 found | shot
-------+------
   125 |   94
```

125回見つけて、94回水を出しました。`count(s.id)` は、`s.id` が空でない（相手がいた）行だけを数えます。

## 撃退器の効き目を見る

人が入力した観察（`crow_reports`）と、撃退器が見つけた回数を、日ごとに並べます。

```sql
select r.observed_on, r.crows, count(d.detected_at) as found
from crow_reports as r left join crow_detections as d on date(d.detected_at) = r.observed_on
group by r.observed_on, r.crows order by r.observed_on;
```

```text
 observed_on | crows | found
-------------+-------+-------
 2026-11-17  |    11 |    14
 2026-11-18  |    12 |    14
 2026-11-19  |    10 |    14
 2026-11-20  |     8 |    11
 2026-11-21  |     9 |    11
 2026-11-22  |     7 |    11
 2026-11-23  |     5 |     8
 2026-11-24  |     6 |     8
 2026-11-25  |     4 |     8
 2026-11-26  |     2 |     6
 2026-11-27  |     3 |     6
 2026-11-28  |     1 |     6
 2026-11-29  |     0 |     4
 2026-11-30  |     0 |     4
```

人が見たカラスの数（`crows`）も、撃退器が見つけた回数（`found`）も、2週間でへっています。機器の記録と人の記録を、キー（ここでは日付）でつないでくらべられるのが、データベースにためるよさです。

## SQL を書く順と、動く順

| 書く順 | 動く順 | すること |
| --- | --- | --- |
| `select` | 5 | 出す列を決める |
| `from`・`join` | 1 | 表を決めて、つなぐ |
| `where` | 2 | 行をしぼる |
| `group by` | 3 | まとめる |
| `having` | 4 | まとめた結果をしぼる |
| `order by` | 6 | 並べる |
| `limit` | 7 | 数を決める |

`where` に、`select` で付けた名前（`as found` など）を使えないのは、`where` のほうが先に動くからです。

## まとめ

- `select 列 from 表 where 条件 order by 順 limit 数`
- 集計は `count`・`sum`・`avg`・`min`・`max` と `group by`。まとめたあとは `having`
- 表をつなぐのは `join … on`。相手がいない行も残すなら `left join`
- 順番がほしいときは、必ず `order by`

## 練習問題

```quiz
Q: 行の並ぶ順を決める言葉は何ですか（2語）。
A: order by | ORDER BY
E: 書かないと、順番は決まっていません。

Q: 値が空の行を探す条件は、`crows ___` と書きます。___ に入る言葉は何ですか（2語）。
A: is null | IS NULL
E: `= null` では、どの行も選ばれません。

Q: group by でまとめた結果をしぼる言葉は何ですか。
A: having | HAVING
E: まとめる前の行をしぼるのは where です。

Q: 相手のいない行も残して表をつなぐのは、何という join ですか。
A: left join | LEFT JOIN | left outer join
E: 相手がいないところは null になります。

Q: 125回見つけて94回水を出したとき、`count(s.id)` は何になりますか（left join で、水を出さなかった行の s.id は null）。
A: 94
E: count(列) は、その列が null でない行だけを数えます。
```
