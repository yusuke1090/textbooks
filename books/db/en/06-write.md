# 6. Writing, changing and undoing

You learn `insert` to add data, `update` to change it, `delete` to remove it, and transactions, which let you undo mistakes.

**When you try the SQL in this chapter, always start with `begin;` and finish with `rollback;` to undo it.** The reason is the "real case" at the end of this chapter.

## Adding (insert)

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

- List the column names, then the values in the same order. Columns you leave out (`id`, `created_at` and so on) get their preset values (`default`)
- With `returning`, the inserted row comes straight back. Handy when you want to know its number (`id`)
- `'00000000-…-0001'` is the number of the sample farm (Chapter 7), and `'雨'` means "rain"

## Changing (update) and removing (delete)

```sql
update crow_reports set crows = 99 where observed_on = '2026-11-28';
delete from crow_reports where observed_on = '2026-11-28';
```

**If you forget `where`, every row in the table is changed or deleted.** Before running it, `select` with the same `where` to see how many rows it hits.

## Values that break the rules are refused

Each column of a table has rules (constraints; Chapter 7). A value that breaks the rules is refused.

```sql
insert into crow_reports (farm_id, observed_on, crows)
values ('00000000-0000-0000-0000-000000000001', '2026-12-01', -3);
```

```text
ERROR:  new row for relation "crow_reports" violates check constraint "crow_reports_crows_check"
```

The number of crows is set to be 0 or more (`check (crows >= 0)`), so `-3` is refused. Putting `'cat'` into the kind of detection (`target`) is likewise refused by `crow_detections_target_check`.

| Words in the error | Meaning |
| --- | --- |
| `violates check constraint` | Outside the allowed range (`-3` crows, `'cat'`) |
| `violates not-null constraint` | A column that must not be empty is empty |
| `duplicate key value violates unique constraint` | The same value is already there (primary key or `unique`) |
| `violates foreign key constraint` | The thing it points to (farm, device and so on) does not exist |

## Re-sending the same thing without adding more (upsert)

The barn receiver sends hourly totals (`cow_hourly`). When the internet drops, it may send the same hour again. A plain `insert` is refused.

```text
ERROR:  duplicate key value violates unique constraint "cow_hourly_pkey"
DETAIL:  Key (farm_id, cow_no, hour_start)=(00000000-0000-0000-0000-000000000001, 1, 2026-11-30 23:00:00+09) already exists.
```

With `on conflict`, it becomes "add it if missing, overwrite it if there". This is called an **upsert**.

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

`excluded` means "the row you tried to insert". However many times it is sent, there is still one row per hour.

## Making final or undoing together (transactions)

A **transaction** bundles several SQL statements into one. Start with `begin;`, make it final with `commit;`, or undo everything with `rollback;`.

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

Between `begin` and `rollback` it reads 99, but after `rollback` it is back to the original 1.

- If an error occurs inside a transaction, the following SQL is refused with `current transaction is aborted`. Start again with `rollback`
- Until you make it final, other people (other connections) see the values from before the change
- Even if the PC stops halfway, changes that were not made final do not remain

The four properties a database guarantees are known by their initials as **ACID**.

| Property | Meaning |
| --- | --- |
| Atomicity | All or nothing |
| Consistency | The rules (constraints) always hold |
| Isolation | Transactions running at the same time do not mix |
| Durability | Once final, it is not lost even if the system stops |

## A real case: forgetting `begin` and losing data

While making this textbook, we tried an example of "you can undo a `delete` with `rollback`". But we typed the following without writing `begin;` (**do not copy this**).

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

It says `WARNING: there is no transaction in progress`. With no `begin`, the `delete` was made final on the spot, and `rollback` did not bring it back.

What is more, deleting the repeller (`devices`) also deleted all its detections, sprays and aiming records with it. This is because the tables were made with `on delete cascade` (when the thing pointed to is deleted, delete these too; Chapter 7).

As it was sample data, running `sample.sql` from Chapter 3 again restored it. With real data, the only way back would be a backup (Chapter 14). Doing the same with `begin` lets you undo it like this.

```sql
begin;
delete from devices where name = 'ベランダの撃退器';
select count(*) from crow_detections;     -- 0 (deleted along with it)
rollback;
select count(*) from crow_detections;     -- 125 (back again)
```

In DBeaver, pressing Ctrl + Enter on a `delete` in auto-commit mode does the same thing (Chapter 4).

## Summary

- `insert … values … returning`, `update … set … where`, `delete from … where`
- `update` and `delete` without `where` affect every row. Check with `select` first
- Values that break the rules are refused with an error
- To avoid adding more when re-sending, use `on conflict … do update` (upsert)
- When changing data: `begin;` → check → `commit;` or `rollback;`

## Exercises

```quiz
Q: What SQL starts a transaction?
A: begin | begin; | start transaction
E: commit makes it final; rollback undoes it.

Q: What SQL undoes all the changes in a transaction?
A: rollback | rollback;
E: Without begin, there is nothing to undo and a warning appears.

Q: What is a write that means "add it if missing, overwrite it if there" called?
A: upsert
E: In PostgreSQL you write insert … on conflict … do update.

Q: What word makes insert return the inserted row?
A: returning | RETURNING
E: Use it when you want to know the number (id) chosen automatically.

Q: Which property in ACID means "all or nothing"?
A: Atomicity | atomicity | A
E: The others are consistency, isolation and durability.
```
