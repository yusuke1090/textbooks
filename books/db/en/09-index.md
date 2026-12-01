# 9. Making it fast (indexes and EXPLAIN)

As data grows, SQL can become slow. The tool for speeding it up is the **index**, and the tool for seeing how a query searches is **EXPLAIN**.

## What is an index?

![How an index works](images/en/db-index.svg)

It is the same as the index at the back of a book. Without an index, the database looks at every row of the table from first to last to find the rows that match. An index is a list of a column's values sorted in order, so it can jump straight to the rows with the value you want.

## Try it

Make a temporary table of a million rows and compare with and without an index. A table made with `create temp table` disappears when you close the psql or DBeaver connection.

```sql
create temp table big as
select g as id, timestamptz '2026-01-01 00:00+09' + g * interval '1 minute' as at,
       (g::bigint * 7919) % 1000 as cow_no
from generate_series(1, 1000000) as g;
analyze big;
```

`generate_series(1, 1000000)` makes the numbers from 1 to a million. `cow_no` gets values 0–999 scattered across them. `analyze` tells the database to look at what the table contains (roughly how many rows have each value).

### Without an index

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

### With an index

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

32 milliseconds became 1.7 milliseconds (times vary between PCs).

## Reading EXPLAIN

`explain` shows "how it plans to search", and `explain analyze` shows "what happened when it actually ran". The bottom lines run first.

| Words you see | Meaning |
| --- | --- |
| `Seq Scan` | Looks at the whole table. For small tables this is the fastest |
| `Rows Removed by Filter: 999000` | Rows it looked at that did not match. The more, the more waste |
| `Index Scan`, `Bitmap Index Scan` | Uses an index to read only the matching rows |
| `Index Cond` | The condition used with the index |
| `rows=996` / `rows=1000` | Expected rows / actual rows. If they differ a lot, run `analyze` |
| `Execution Time` | The time taken |

If you `explain` queries on the sample data's tables (125 rows), you mostly see `Seq Scan`. Looking at everything takes an instant, so the database chooses not to use an index.

## Which columns to index

- **Columns you often narrow by in `where`, link on in `join`, or sort by in `order by`**
- Primary keys and `unique` columns get an index automatically
- Foreign key columns do not. Add one if you link on them often

The `database` repository has these indexes.

| Index | The SQL it speeds up |
| --- | --- |
| `crow_detections (device_id, detected_at)` | "Detections by this repeller in this period" |
| `crow_shots (device_id, shot_at)` | "Sprays by this repeller in this period" |
| `cow_events (farm_id, cow_no, occurred_at)` | "This cow's events, in time order" |
| `soil_readings (farm_id, measured_at)` | "This farm's readings in this period" |

A two-column index is used **from the left column**. The `(device_id, detected_at)` index works for "pick a repeller, then narrow by period", but is unlikely to be used when narrowing by period alone.

## What an index costs

```sql
select pg_size_pretty(pg_relation_size('big')) as table_size,
       pg_size_pretty(pg_relation_size('big_cow')) as index_size;
```

```text
 table_size | index_size
------------+------------
 50 MB      | 7168 kB
```

- Indexes take space too (about a seventh of the table in this example)
- Every time a row is written, the index is updated too, so writing becomes a little slower

So instead of indexing everything, find the slow SQL with `explain analyze` first, then add the index.

## Summary

- An index is a sorted list of values that jumps straight to the matching rows
- `explain analyze` shows how it searched (`Seq Scan` or `Index Scan`) and the time
- Index columns used to narrow, link and sort. A two-column index is used from the left
- Indexes take space and slow writing. Find the slow SQL first, then add one

## Exercises

```quiz
Q: What is the sorted list of a column's values that lets the database jump to matching rows called?
A: index | an index
E: Create one with create index name on table (column).

Q: What command runs SQL for real and shows how it searched and the time (2 words)?
A: explain analyze | EXPLAIN ANALYZE
E: explain alone shows only the plan, without running it.

Q: How does EXPLAIN show a search that looks at the whole table from start to finish?
A: Seq Scan | seq scan
E: For a small table this can even be the fastest.

Q: Which column is a (device_id, detected_at) index used from?
A: device_id | left | the left column
E: A two-column index is used from the left column.
```
