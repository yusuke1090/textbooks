# 14. Operations (routine checks, backups, exports)

How you handle a database day to day after building it decides whether the data stays safe. The same ideas apply to the Docker on your PC and to AWS.

## Routine checks

| When | What to do | What to look at |
| --- | --- | --- |
| Daily (while devices are running) | Is device data arriving? | The latest time (`select max(detected_at) from crow_detections;`) |
| Weekly | Size | "Checking the size" below |
| Monthly | Take a backup and try restoring it once | "Backups" below |
| When you change tables | Did you follow the rules in Chapter 8? | `dbmate status`, the list of tables in the README |
| While using AWS | Money | AWS Budgets emails, the billing screen |

## Checking the size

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

`pg_total_relation_size` is the size including indexes. The sizes are examples; they change with how many times you have reloaded the data, and so on. Compare it with the README's "Capacity" estimates (about 60 MB a year for 50 cows, and so on) to see whether it is growing strangely.

## Backups

`pg_dump` writes the contents of the database out to a single file.

```bash
cd ~/apps/database
docker compose exec -T db pg_dump -U postgres -d farm -Fc > ~/farm-20261201.dump
```

`-Fc` is PostgreSQL's own format (small, and you can choose tables when restoring). With the sample data, the file is about 36 KB.

- **Backup files never go into the repository** (`*.dump` is in `.gitignore`), because they contain customers' data
- If the PC breaks, they are lost with it, so also copy them somewhere else, such as a USB stick
- On AWS RDS, as well as the automated backups (Chapter 13), take a manual snapshot before big changes

### Try restoring

A backup only counts if you can restore it. Restore it into a database with another name and compare the number of rows.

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

If it is the same 125 rows as the original `farm`, the restore works. When finished, remove it with `dropdb`.

## Exporting for machine learning and more

```bash
docker compose exec -T db psql -U postgres -d farm \
  -c "copy (select detected_at, x, y from crow_detections order by detected_at) to stdout with csv header" > crow.csv
```

```text
detected_at,x,y
2026-11-17 06:00:00+09,46,36
2026-11-17 06:09:00+09,99,67
```

`copy (…) to stdout` turns the result of the SQL into CSV and writes it to a file on your PC. The first line is the column names, followed by 125 rows. DBeaver's "Export Data" (Chapter 4) does the same.

- Exported files (`*.csv`, `*.parquet`) never go into the repository
- When handing data to others or using it for training, do not include farm names or email addresses, and replace farms with numbers

## Upgrading PostgreSQL

| Kind | Example | How |
| --- | --- | --- |
| Minor update | 17.12 → 17.13 | `docker compose pull db` → `docker compose up -d db`. The data can be used as it is |
| Major update | 17 → 18 | Changing the version in `compose.yaml` alone does not work. Take a backup and restore it into a database rebuilt with the new version |

On AWS RDS, minor updates can happen automatically in a chosen time window, and major updates are done from the console. Either way, try the new version on your PC first.

## Rules

- Never rewrite a file in `db/migrations` that has been run (Chapter 8)
- SQL that changes data starts with `begin;`. In DBeaver, switch to manual commit first (Chapters 6 and 4)
- Real data, exported files, backups and `.env` (passwords) never go into Git
- Do not give `postgres` to devices or apps; use roles with limited privileges (Chapter 12)
- Keep email addresses only in `users`; never copy them into other tables
- When you add or change tables, update the README's "Tables" and "Capacity"

## Summary

- Daily: is data arriving? Weekly: size. Monthly: a backup and a restore drill
- Take backups with `pg_dump -Fc`, and check them with `pg_restore` into a database with another name
- Export with `copy (…) to stdout with csv header`, and make customers unidentifiable before handing it over
- Minor updates are fine with `pull`, but major updates mean rebuilding from a backup

## Exercises

```quiz
Q: What command writes the contents of a database out to a single file?
A: pg_dump
E: With -Fc it becomes a small format that lets you choose tables when restoring.

Q: What command restores a file taken with pg_dump -Fc?
A: pg_restore
E: Restore into a database with another name and compare row counts to check it.

Q: When exporting SQL results as CSV, what do you write after copy (…) to (to make a file on your PC)?
A: stdout | STDOUT
E: Write the output of docker compose exec into a file with >.

Q: To go from PostgreSQL 17 to 18, does changing the version in compose.yaml alone work (yes or no)?
A: no | No
E: For a major update, take a backup and restore it into a database on the new version.
```
