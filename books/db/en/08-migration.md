# 8. Changing tables (migrations and dbmate)

After you start using a database, you will want to add columns or change rules. Writing each change as a numbered SQL file and running the files in order is called a **migration**. The `database` repository uses a tool called **dbmate**.

## Why use files?

If you type `alter table` straight into DBeaver, only the database on your PC changes, and nothing records what you changed. It drifts apart from the AWS database (Chapter 13) and from other people's PCs.

With the changes in files you can:

- Run **the same changes in the same order** on your PC, on AWS and on other people's PCs
- Keep a record in Git of when, what and why
- Undo a mistake with the SQL that reverses it (`down`)

## The shape of the files

```text
db/migrations/
├── 20261201000001_common.sql
├── 20261201000002_cow.sql
├── 20261201000003_soil.sql
├── 20261201000004_crow.sql
├── 20261207000001_crow_water.sql
├── 20261207000002_cow_abortion.sql
└── 20261212000001_comments.sql
```

The number at the start of the name is a date and time, and they run in this order. Inside, each file has two parts.

```sql
-- migrate:up
alter table crow_reports add column weather text check (weather in ('sunny', 'cloudy', 'rain', 'snow'));
comment on column crow_reports.weather is '天気。sunny は晴れ、cloudy はくもり、rain は雨、snow は雪';

-- migrate:down
alter table crow_reports drop column weather;
```

| Part | What you write |
| --- | --- |
| Under `-- migrate:up` | The change (create a table, add a column and so on) |
| Under `-- migrate:down` | The SQL that reverses it: the opposite of `up`, in the opposite order |

## Try adding a column

Add a weather column to the people's observations (`crow_reports`).

### 1. Make the file

```bash
docker compose run --rm dbmate new add_crow_reports_weather
```

```text
Creating migration: /db/migrations/20261212120306_add_crow_reports_weather.sql
```

A file containing only `-- migrate:up` and `-- migrate:down` appears in `db/migrations/`. The number at the front is the world standard time (9 hours behind Japan). `/db/migrations` is the location as seen from inside Docker, and is the same as `db/migrations` on your PC.

### 2. Write the contents

Write `up` and `down` as in the example in "The shape of the files" above.

### 3. Run it

```bash
docker compose run --rm dbmate up
```

```text
Applying: 20261212120306_add_crow_reports_weather.sql
Applied: 20261212120306_add_crow_reports_weather.sql in 2.399378ms
```

```bash
docker compose run --rm dbmate status
```

```text
[X] 20261201000001_common.sql
[X] 20261201000002_cow.sql
[X] 20261201000003_soil.sql
[X] 20261201000004_crow.sql
[X] 20261207000001_crow_water.sql
[X] 20261207000002_cow_abortion.sql
[X] 20261212000001_comments.sql
[X] 20261212120306_add_crow_reports_weather.sql

Applied: 8
Pending: 0
```

Check with `\d crow_reports` (psql) or DBeaver's Properties that the `weather` column has been added.

```text
 created_at  | timestamp with time zone |           | not null | now()
 weather     | text                     |           |          |
```

### 4. Undo a mistake

```bash
docker compose run --rm dbmate rollback
```

```text
Rolling back: 20261212120306_add_crow_reports_weather.sql
Rolled back: 20261212120306_add_crow_reports_weather.sql in 1.893984ms
```

The last file run is reversed with its `down` SQL.

| Command | What it does |
| --- | --- |
| `dbmate new name` | Makes a new file |
| `dbmate up` | Runs everything not yet run |
| `dbmate status` | Shows how far it has got |
| `dbmate rollback` | Reverses the last file run |

Put each one after `docker compose run --rm dbmate`.

### 5. Delete the practice file

`rollback` put the table back, but the file is still in `db/migrations/`. If you leave it, the next `dbmate up` adds the `weather` column again. Delete the file you made for practice.

```bash
rm db/migrations/*_add_crow_reports_weather.sql
docker compose run --rm dbmate status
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

If it says `Pending: 0` and the practice file is gone, it worked. When you really change a table, keep the file and put it in Git.

## Writing down what each column holds (comments and a list)

`create table` tells you the column names and types, but not which angle `pan` is or what unit it uses. So give tables and columns a **description** (a comment) and keep it in the database.

### Add descriptions (comment on)

```sql
comment on table crow_shots is '撃退器が水を出したこと。1回で1行';
comment on column crow_shots.pan is '左右の角度（度）';
```

Write them in the `up` of the same file that adds the table or column (the example in "The shape of the files" above). Dropping a column drops its description too, so nothing goes in `down`. In the `database` repository, the descriptions for the tables and columns that already existed are added all at once by `20261212000001_comments.sql`.

The descriptions show up here:

| Where | How |
| --- | --- |
| psql | `\d+ crow_shots` (the `+` adds Description at the right-hand end) |
| DBeaver | The table's Properties → "Columns" → "Comment" |
| The list (tbls, next) | Comment in `docs/schema` |

```text
    Column    |           Type           | … |  Description
--------------+--------------------------+---+---------------------------------------------------
 id           | bigint                   | … | 水を出した回の番号（自動で増える）
 farm_id      | uuid                     | … | 牧場（farms.id）。device_id と組で devices を指す
 device_id    | uuid                     | … | 水を出した撃退器（devices.id）
 shot_at      | timestamp with time zone | … | 水を出した時刻
 pan          | smallint                 | … | 左右の角度（度）
```

The columns in the middle are left out as "…". The descriptions in this repository are written in Japanese.

### Make the list (tbls)

**tbls** reads the database and writes a list of tables and columns as Markdown. If you write the list by hand, you forget to update it when a table changes, and it drifts from the real thing. Made from the database, it always matches.

```bash
docker compose run --rm tbls doc --force
```

```text
docs/schema/schema.svg
docs/schema/public.farms.svg
…
docs/schema/public.crow_events.md
docs/schema/schema.json
```

If it lists the files it made, it worked. `--force` means "overwrite the list made last time". Without it, you are refused with `output ER diagram files already exists`.

| File | What is in it |
| --- | --- |
| `docs/schema/README.md` | The list of tables (name, number of columns, description) and a diagram of all the links |
| `docs/schema/public.<table>.md` | That table's columns (name, type, whether it may be empty, description, what it points to), rules (primary key, foreign keys, check) and indexes |
| `docs/schema/*.svg` | The link diagrams |
| `docs/schema/schema.json` | The same contents, in a form programs can read |

The settings (where to write, leaving out dbmate's `schema_migrations`, and so on) are in `.tbls.yml` in the `database` repository.

### Find missing descriptions

```bash
docker compose run --rm tbls lint
```

If it prints nothing, every table and column has a description. If a column has none, you see:

```text
public.crow_shots.test_col: column comment required.

1 detected
```

When you push to GitHub, the Actions check "表と列の一覧を確かめる" runs `db/migrations` on an empty database and looks for missing descriptions and a `docs/schema` you forgot to remake. If it turns red, run `tbls doc --force` on your PC and commit again.

## Rules

- **Never rewrite a file that has been run.** If you fix it after running it on your PC, AWS runs the fixed version and your PC the old one, and they drift apart. To fix something, add a new file
- A file that has not been run anywhere yet (before `dbmate up`) may be fixed
- Always write `down` too, and check on your PC that `up` → `rollback` → `up` works before putting it in Git
- When you add a table or column, write its description with `comment on` in the same file, and after running it remake the list with `tbls doc --force`. If the size changes a lot, also update "Capacity" in the README
- Run changes on AWS only after checking them on your PC (Chapter 13)

## Changes to be careful with

| Change | What to watch |
| --- | --- |
| Dropping a column (`drop column`) | The data in it is lost. `down` brings the column back but not the data. Take a backup first (Chapter 14) |
| Changing a type | On a big table, the table may be unusable while it changes. With many rows, add a new column and copy across |
| Adding `not null` | It fails if there are already empty rows. Fill them first |
| Renaming a table | Fix the devices and apps that use the name at the same time |

## Summary

- Write table changes as files in `db/migrations` (`up` and `down`) and run them with dbmate
- `new` → write the contents → `up` → check with `status`. Undo mistakes with `rollback`
- Never rewrite a file that has been run. Fix things with a new file
- Give tables and columns descriptions with `comment on`, and make the list from the database with `tbls doc`

## Exercises

```quiz
Q: What is writing table changes as numbered files and running them in order called?
A: migration | migrations | a migration
E: You can run the same changes in the same order on your PC and on AWS.

Q: In dbmate, what command reverses the last file run?
A: rollback | dbmate rollback
E: The SQL under -- migrate:down in the file runs.

Q: If you want to fix a file that has already been run, what do you do?
A: add a new file | a new file | new file
E: Rewriting a file that has been run makes your PC and AWS drift apart.

Q: What does the number at the start of a new dbmate file's name stand for?
A: date and time | the date and time | time | timestamp
E: It uses the world standard time (UTC). Files run in this order.

Q: What SQL gives a table or column a description of what it holds?
A: comment on | comment
E: The description is stored in the database and shows up in psql's \d+ and in DBeaver's Comment.
```
