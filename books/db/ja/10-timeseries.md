# 10. 時間ごとの集計とビュー

機器のデータは、ほとんどが「いつ・何があったか」の記録（時系列）です。日ごと・時間ごとにまとめたり、前の日とくらべたり、いつもとちがう時間を見つけたりする SQL を学びます。

## 日・週・時間でまとめる

`date_trunc` は、時刻を日や週の始まりに切りそろえます。

```sql
select date_trunc('week', detected_at) as week, count(*)
from crow_detections group by 1 order by 1;
```

```text
          week          | count
------------------------+-------
 2026-11-16 00:00:00+09 |    75
 2026-11-23 00:00:00+09 |    46
 2026-11-30 00:00:00+09 |     4
```

週の始まりは月曜日です。`group by 1` は「1番めの列でまとめる」の略です。

`extract` は、時刻から「何時か」などを取り出します。

```sql
select extract(hour from detected_at) as hour, count(*)
from crow_detections group by 1 order by 1;
```

```text
 hour | count
------+-------
    6 |    58
    7 |    44
   16 |    23
```

カラスは朝6〜7時台に多く来ていることがわかります。撃退器の見張る時間や、水を足す時間を決めるのに使えます。

| 書き方 | 取り出すもの |
| --- | --- |
| `date_trunc('day', t)`・`'week'`・`'month'`・`'hour'` | 日・週・月・時の始まり |
| `extract(hour from t)` | 時（0〜23） |
| `extract(dow from t)` | 曜日（0 が日曜） |
| `date(t)` | 日付 |

## 日本の時刻で区切る

`date_trunc` や `date` は、データベースの **時刻の設定**（`timezone`）で日を区切ります。手元の Docker は日本の時刻（`Asia/Tokyo`）にしてありますが、**AWS の RDS は、最初は世界の基準の時刻（UTC）** です。そのままだと、日本の朝9時で日が変わってしまいます。どこで動かしても日本の日付で区切りたいときは、時刻を日本の時刻に直してから区切ります。

```sql
select date(detected_at at time zone 'Asia/Tokyo') as day, count(*)
from crow_detections group by 1 order by 1;
```

## 前の行とくらべる（ウィンドウ関数）

**ウィンドウ関数** は、行をまとめずに、前後の行やまとまり全体を見て計算します。`over (…)` が目印です。

```sql
select date_trunc('day', detected_at) as day, count(*) as found,
       count(*) - lag(count(*)) over (order by date_trunc('day', detected_at)) as diff
from crow_detections group by 1 order by 1 limit 5;
```

```text
          day           | found | diff
------------------------+-------+------
 2026-11-17 00:00:00+09 |    14 |
 2026-11-18 00:00:00+09 |    14 |    0
 2026-11-19 00:00:00+09 |    14 |    0
 2026-11-20 00:00:00+09 |    11 |   -3
 2026-11-21 00:00:00+09 |    11 |    0
```

`lag(…)` は「1つ前の行の値」です。最初の日は前がないので、空になります。

### 3日の移動平均

```sql
select cow_no, date(hour_start) as day, round(sum(walk) / 60.0) as walk_min,
       round(avg(sum(walk) / 60.0) over (partition by cow_no order by date(hour_start)
                                          rows between 2 preceding and current row)) as avg3
from cow_hourly where cow_no = 2 group by cow_no, date(hour_start) order by day;
```

```text
 cow_no |    day     | walk_min | avg3
--------+------------+----------+------
      2 | 2026-11-24 |      108 |  108
      2 | 2026-11-25 |      108 |  108
      2 | 2026-11-26 |      108 |  108
      2 | 2026-11-27 |      108 |  108
      2 | 2026-11-28 |      445 |  220
      2 | 2026-11-29 |      108 |  220
      2 | 2026-11-30 |      108 |  220
```

2番の牛は、ふだん1日に108分歩きますが、11月28日だけ445分歩いています。`rows between 2 preceding and current row` は「2つ前から今の行まで」、つまりその日を入れた3日の平均です。

| 書き方 | 意味 |
| --- | --- |
| `over (order by …)` | この順に並べて計算する |
| `partition by cow_no` | 牛ごとに分けて計算する（まとめはしない） |
| `lag(x)`・`lead(x)` | 1つ前・1つ後の行の値 |
| `row_number()` | 何番めか |
| `avg(x) over (…)` | まとまり全体や、決めた範囲の平均 |

### いつもとちがう時間を見つける

1時間ごとに歩いた秒数が、その牛のいつもの3倍を超えた時間を探します。

```sql
select cow_no, hour_start, walk, usual
from (select cow_no, hour_start, walk, round(avg(walk) over (partition by cow_no)) as usual
      from cow_hourly) as t
where walk > 3 * usual order by hour_start limit 3;
```

```text
 cow_no |       hour_start       | walk | usual
--------+------------------------+------+-------
      2 | 2026-11-28 06:00:00+09 | 1400 |   390
      2 | 2026-11-28 07:00:00+09 | 1400 |   390
      2 | 2026-11-28 08:00:00+09 | 1400 |   390
```

いつも1時間に390秒のところ、1400秒歩いています。発情の兆候です。cow-monitor の知らせ（`cow_alerts`）は、受信機の中でこのような判定をしています。

**まちがえやすいところ**：かっこの中（副問い合わせ）に分けずに、`where walk > 900` と同じ SQL に書くと、ウィンドウ関数は **絞ったあと** の行だけで平均を計算します。`usual` が 1400 になり、「いつも」と比べられません。`where` はウィンドウ関数より先に動くからです（5章の「動く順」）。

## よく使う SQL に名前を付ける（ビュー）

**ビュー** は、`select` に名前を付けて、表のように使えるようにしたものです。データはためず、使うたびに元の表から計算します。

```sql
create view crow_daily as
select date(d.detected_at at time zone 'Asia/Tokyo') as day, count(*) as found, count(s.id) as shot
from crow_detections as d left join crow_shots as s on s.detection_id = d.id
group by 1;

select * from crow_daily order by day desc limit 3;
```

```text
    day     | found | shot
------------+-------+------
 2026-11-30 |     4 |    3
 2026-11-29 |     4 |    3
 2026-11-28 |     6 |    4
```

DBeaver やスマホの画面からは、長い SQL の代わりに `crow_daily` を読むだけですみます。ビューを作るのも表の変更なので、本当に使うときは8章のやり方でファイルにして流します。ここで作ったのは練習なので、消しておきます（残すと、あとで同じ名前のビューをファイルで作るときに `already exists` で断られます）。

```sql
drop view crow_daily;
```

## まとめ

- `date_trunc`・`extract` で、日・週・時ごとにまとめる
- 日本の日付で区切るときは `at time zone 'Asia/Tokyo'`。AWS の RDS は最初は UTC
- ウィンドウ関数（`over`）で、前の日との差・移動平均・いつもとのちがいを出す。`where` は先に動く
- よく使う SQL は、ビューにして名前で呼ぶ

## 練習問題

```quiz
Q: 時刻を日や週の始まりに切りそろえる関数は何ですか。
A: date_trunc
E: date_trunc('week', t) は、その週の月曜日の0時になります。

Q: 1つ前の行の値を返すウィンドウ関数は何ですか。
A: lag | lag()
E: 1つ後の行は lead です。

Q: ウィンドウ関数で、牛ごとに分けて計算するときに over の中に書く言葉は何ですか（2語）。
A: partition by | PARTITION BY
E: group by とちがい、行はまとめずに残ります。

Q: select に名前を付けて、表のように使えるようにしたものを何といいますか。
A: ビュー | view
E: データはためず、使うたびに元の表から計算します。

Q: AWS の RDS の時刻の設定は、最初は何になっていますか。
A: UTC | utc | 世界の基準の時刻
E: 日本の日付で区切るときは at time zone 'Asia/Tokyo' を付けます。
```
