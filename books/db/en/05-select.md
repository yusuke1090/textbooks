# 5. Reading with SQL (select)

The SQL for reading data is `select`. You can type the SQL in this chapter in DBeaver's SQL editor (Chapter 4) or in psql (Chapter 3). The results come from the sample data in Chapter 3.

## Choosing columns

```sql
select name, kind from devices order by name;
```

```text
       name       |     kind
------------------+---------------
 ベランダの撃退器 | crow_repeller
 牛舎の受信機     | gateway
```

(The names mean "the balcony repeller" and "the barn receiver".)

| Part | Meaning |
| --- | --- |
| `select name, kind` | The columns to show. `*` for all columns |
| `from devices` | Which table |
| `order by name` | The order. Largest first is `order by name desc` |

Without `order by`, the order of the rows is not fixed. Whenever you want the same order every time, always write it.

## Narrowing the rows (where) and limiting the number (limit)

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

`detected_at` is the time the repeller detected something. `+09` marks Japan time (9 hours ahead of the world standard).

```sql
select count(*) from crow_detections where detected_at >= '2026-11-30';
```

```text
 count
-------
     4
```

| Written as | Meaning |
| --- | --- |
| `=`, `<>` | Equal, not equal |
| `>`, `>=`, `<`, `<=` | Greater, at least, less, at most |
| `and`, `or`, `not` | And, or, not |
| `between 1 and 5` | From 1 to 5 inclusive |
| `in ('crow', 'person')` | Equal to any of these |
| `is null`, `is not null` | Whether the value is empty (`= null` cannot test this) |
| `like '%袋%'` | Text containing "袋" |

## Counting things together (aggregation)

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

This is each cow's average minutes of eating and walking per hour. Only cow 2 walks longer, because she was in heat on 28 November and walked a lot (in Chapter 10 you find those hours).

| Function | What it gives |
| --- | --- |
| `count(*)` | The number of rows |
| `count(column)` | The number of rows where that column is not empty |
| `sum`, `avg` | Total, average |
| `min`, `max` | The smallest and largest value |

- `group by cow_no` gathers the rows with the same `cow_no` and calculates per group
- `as eat_min` is the name given to the result column
- You divide by `60.0` rather than `60` because dividing whole numbers drops the decimals

### Narrowing after grouping (having)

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

`where` narrows the rows **before** grouping, and `having` narrows the results **after** grouping. `date(detected_at)` takes just the date out of a time (cut at Japan time; Chapter 10).

## Linking tables (join)

A spray (`crow_shots`) stores the number of the detection that triggered it (`crow_detections`) in `detection_id`. Link the two tables to show the detection time next to the spray angles.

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

- `as d` and `as s` are nicknames for the tables. `d.detected_at` means "`detected_at` of table `d`"
- `on s.detection_id = d.id` is the rule for linking them

### Keeping rows with no partner (left join)

`join` shows only rows that have a partner on both sides. To also count detections without a spray, use `left join`. Where there is no partner, the value is empty (`null`).

```sql
select count(*) as found, count(s.id) as shot
from crow_detections as d left join crow_shots as s on s.detection_id = d.id;
```

```text
 found | shot
-------+------
   125 |   94
```

It detected 125 times and sprayed 94 times. `count(s.id)` counts only the rows where `s.id` is not empty (there was a partner).

## Seeing how well the repeller works

Line up, day by day, the observations a person entered (`crow_reports`) and the number of detections by the repeller.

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

Both the crows a person saw (`crows`) and the repeller's detections (`found`) fell over the two weeks. Being able to link a device's records and a person's records by a key (here, the date) and compare them is the strength of keeping data in a database.

## The order you write SQL and the order it runs

| Order written | Order run | What it does |
| --- | --- | --- |
| `select` | 5 | Decides the columns to show |
| `from`, `join` | 1 | Decides the tables and links them |
| `where` | 2 | Narrows the rows |
| `group by` | 3 | Groups them |
| `having` | 4 | Narrows the grouped results |
| `order by` | 6 | Sorts |
| `limit` | 7 | Limits the number |

You cannot use a name given in `select` (such as `as found`) in `where`, because `where` runs first.

## Summary

- `select columns from table where condition order by order limit number`
- Aggregate with `count`, `sum`, `avg`, `min`, `max` and `group by`; narrow afterwards with `having`
- Link tables with `join … on`; to keep rows with no partner, use `left join`
- When you need an order, always use `order by`

## Exercises

```quiz
Q: What words decide the order of the rows (2 words)?
A: order by | ORDER BY
E: Without them, the order is not fixed.

Q: To find rows where the value is empty, you write `crows ___`. What goes in ___ (2 words)?
A: is null | IS NULL
E: With `= null`, no row is chosen.

Q: What word narrows the results grouped by group by?
A: having | HAVING
E: Narrowing the rows before grouping is where.

Q: What kind of join links tables while keeping rows with no partner?
A: left join | LEFT JOIN | left outer join
E: Where there is no partner, the value is null.

Q: With 125 detections and 94 sprays, what is `count(s.id)` (in a left join, s.id is null for detections without a spray)?
A: 94
E: count(column) counts only the rows where that column is not null.
```
