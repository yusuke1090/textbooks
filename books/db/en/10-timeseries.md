# 10. Totals over time, and views

Most device data are records of "when, and what happened" (time series). You learn SQL for totals by day or hour, comparing with the previous day, and finding hours that are unusual.

## Grouping by day, week and hour

`date_trunc` rounds a time down to the start of a day, week and so on.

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

Weeks start on Monday. `group by 1` is short for "group by the first column".

`extract` takes a part such as "which hour" out of a time.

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

You can see the crows come mostly between 6 and 8 in the morning. This helps decide when the repeller should keep watch and when to top up the water.

| Written as | What it takes out |
| --- | --- |
| `date_trunc('day', t)`, `'week'`, `'month'`, `'hour'` | The start of the day, week, month or hour |
| `extract(hour from t)` | The hour (0–23) |
| `extract(dow from t)` | The day of the week (0 is Sunday) |
| `date(t)` | The date |

## Cutting days at Japan time

`date_trunc` and `date` cut days according to the database's **time zone setting** (`timezone`). The Docker on your PC is set to Japan time (`Asia/Tokyo`), but **AWS RDS starts in the world standard time (UTC)**. Left as it is, the day would change at 9 a.m. in Japan. To cut by Japanese dates wherever it runs, convert the time to Japan time first, then cut.

```sql
select date(detected_at at time zone 'Asia/Tokyo') as day, count(*)
from crow_detections group by 1 order by 1;
```

## Comparing with the previous row (window functions)

**Window functions** calculate by looking at nearby rows or a whole group, without collapsing the rows. `over (…)` is the sign.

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

`lag(…)` is "the value from the row before". The first day has no row before, so it is empty.

### A 3-day moving average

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

Cow 2 usually walks 108 minutes a day, but walked 445 minutes on 28 November. `rows between 2 preceding and current row` means "from two rows before up to this row": the average of three days including that day.

| Written as | Meaning |
| --- | --- |
| `over (order by …)` | Calculate in this order |
| `partition by cow_no` | Calculate separately for each cow (without collapsing rows) |
| `lag(x)`, `lead(x)` | The value from the row before / after |
| `row_number()` | The position in order |
| `avg(x) over (…)` | The average of the whole group or a chosen range |

### Finding unusual hours

Look for hours when a cow walked more than three times her usual number of seconds.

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

Usually 390 seconds an hour, she walked 1400. It is a sign of heat. The cow-monitor alerts (`cow_alerts`) make this kind of judgement inside the receiver.

**An easy mistake:** if you do not split it into the brackets (a subquery) and write `where walk > 900` in the same SQL, the window function calculates the average using only the rows **after** narrowing. `usual` becomes 1400 and you can no longer compare with "usual". This is because `where` runs before window functions ("the order it runs" in Chapter 5).

## Naming SQL you use often (views)

A **view** gives a name to a `select` so you can use it like a table. It stores no data; it calculates from the original tables each time you use it.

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

DBeaver or a phone screen can simply read `crow_daily` instead of the long SQL. Creating a view is a table change too, so when you really use it, write it as a file and run it the way Chapter 8 shows. The one made here is for practice, so delete it (if you leave it, making a view with the same name from a file later is refused with `already exists`).

```sql
drop view crow_daily;
```

## Summary

- Group by day, week and hour with `date_trunc` and `extract`
- To cut by Japanese dates, use `at time zone 'Asia/Tokyo'`. AWS RDS starts in UTC
- Window functions (`over`) give the difference from the previous day, moving averages and differences from usual. `where` runs first
- Turn SQL you use often into a view and call it by name

## Exercises

```quiz
Q: What function rounds a time down to the start of a day or week?
A: date_trunc
E: date_trunc('week', t) gives midnight on that week's Monday.

Q: What window function returns the value from the row before?
A: lag | lag()
E: The row after is lead.

Q: In a window function, what do you write inside over to calculate separately for each cow (2 words)?
A: partition by | PARTITION BY
E: Unlike group by, the rows are kept, not collapsed.

Q: What is a select given a name and used like a table called?
A: view | a view
E: It stores no data and calculates from the original tables each time.

Q: What is AWS RDS's time zone setting at first?
A: UTC | utc
E: To cut by Japanese dates, add at time zone 'Asia/Tokyo'.
```
