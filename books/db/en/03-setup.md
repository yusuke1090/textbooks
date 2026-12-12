# 3. Setting up PostgreSQL on your PC

You run PostgreSQL inside Docker on your own PC (Ubuntu), create the tables from the `database` repository, and load the sample data. For Docker basics, see the Docker textbook.

## 1. Get the repository

```bash
git clone https://github.com/makini-co/database.git ~/apps/database
cd ~/apps/database
```

`database` is a private repository, so fetch it while logged in to GitHub (see the GitHub textbook). If `ls` shows `compose.yaml` and `db`, it worked.

## 2. Install Docker and DBeaver

```bash
sudo apt install docker.io docker-compose-v2
sudo usermod -aG docker $USER
sudo snap install dbeaver-ce --classic
```

| Command | What it does |
| --- | --- |
| `sudo apt install docker.io docker-compose-v2` | Installs Docker itself and `docker compose` |
| `sudo usermod -aG docker $USER` | Adds you to the `docker` group, so you can type `docker` without `sudo` |
| `sudo snap install dbeaver-ce --classic` | Installs DBeaver, a tool for looking at tables (Chapter 4). Without `--classic` it is refused |

**The group only takes effect after you log in again.** Log out from the top right of the screen (the Wi-Fi, volume and battery icons) → the power icon → "Log Out", or restart. Once you are back in, check it.

```bash
docker compose version
```

```text
Docker Compose version 2.40.3+ds1-0ubuntu1
```

The version number is just an example. If a `docker` command says `permission denied`, you have not logged in again yet.

## 3. Choose a password

```bash
cp .env.example .env
```

Open `.env` and change `POSTGRES_PASSWORD=ここを変える` ("change this") to a password of your own. `.env` is listed in `.gitignore`, so it never goes into Git. Do not write the password in chats or the README.

## 4. Start PostgreSQL

```bash
docker compose up -d db
docker compose ps
```

```text
NAME            IMAGE         COMMAND                   SERVICE   CREATED          STATUS                    PORTS
database-db-1   postgres:17   "docker-entrypoint.s…"   db        32 minutes ago   Up 32 minutes (healthy)   127.0.0.1:5432->5432/tcp
```

If `STATUS` is `(healthy)` and `PORTS` is `127.0.0.1:5432->5432/tcp`, it worked. The first time takes a little while to download the PostgreSQL 17 image.

- `127.0.0.1:5432` means "you can connect on port 5432 only from inside this PC". Other machines on the same Wi-Fi cannot connect
- It is set to `restart: unless-stopped`, so it starts by itself when you restart the PC

## 5. Create the tables

```bash
docker compose run --rm dbmate up
```

```text
Applying: 20261201000001_common.sql
Applied: 20261201000001_common.sql in 7.450026ms
Applying: 20261201000002_cow.sql
Applied: 20261201000002_cow.sql in 4.714273ms
Applying: 20261201000003_soil.sql
Applied: 20261201000003_soil.sql in 1.251302ms
Applying: 20261201000004_crow.sql
Applied: 20261201000004_crow.sql in 4.42156ms
Applying: 20261207000001_crow_water.sql
Applied: 20261207000001_crow_water.sql in 9.064762ms
Applying: 20261207000002_cow_abortion.sql
Applied: 20261207000002_cow_abortion.sql in 881.076µs
Applying: 20261212000001_comments.sql
Applied: 20261212000001_comments.sql in 1.823604ms
```

**dbmate** is a tool that runs the files in `db/migrations` in order of their names (dates). It records how far it has got in a table inside the database called `schema_migrations`, so if you run `up` again, it skips what has already been run (Chapter 8).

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

Applied: 7
Pending: 0
```

If everything is `[X]` and it says `Pending: 0` (nothing left to run), it worked.

## 6. Load the sample data

```bash
docker compose exec -T db psql -U postgres -d farm < db/seeds/sample.sql
```

`db/seeds/sample.sql` is made-up data: two weeks of crow repeller records (the number of detections falls as the days go by) and one week of three cows. Running it again always gives the same contents.

## 7. Look inside with psql

`psql` is the text-only client that comes with PostgreSQL.

```bash
docker compose exec db psql -U postgres -d farm
```

When `farm=#` appears, you are connected. `\dt` lists the tables.

```text
farm=# \dt
               List of relations
 Schema |       Name        | Type  |  Owner
--------+-------------------+-------+----------
 public | cow_alerts        | table | postgres
 public | cow_events        | table | postgres
 public | cow_hourly        | table | postgres
 public | crow_calibrations | table | postgres
 public | crow_detections   | table | postgres
 public | crow_events       | table | postgres
 public | crow_reports      | table | postgres
 public | crow_shots        | table | postgres
 public | devices           | table | postgres
 public | farm_members      | table | postgres
 public | farms             | table | postgres
 public | schema_migrations | table | postgres
 public | soil_readings     | table | postgres
 public | users             | table | postgres
(14 rows)
```

You can type SQL too. If you forget the final `;`, it keeps waiting for more.

```text
farm=# select count(*) from crow_detections;
 count
-------
   125
(1 row)
```

| psql command | What it does |
| --- | --- |
| `\dt` | Lists the tables |
| `\d table_name` | Shows a table's columns, types, rules and indexes |
| `\x` | Shows results vertically (when there are many columns) |
| `\q` | Quits |

## Things that appear

| Item | When it appears | What it is |
| --- | --- | --- |
| `.env` | You make it yourself in step 3 | The password. Never put it in Git |
| Volume `database_pgdata` | The first time you start it in step 4 | The contents of the database (tables and data). `docker volume ls` shows it |
| Table `schema_migrations` | The first `dbmate up` in step 5 | The record of which files have been run |

## Stopping and removing

| Command | What it does |
| --- | --- |
| `docker compose stop` | Stops it. The data stays |
| `docker compose up -d db` | Starts it again |
| `docker compose down` | Stops it and cleans up. The data stays (the volume is kept) |
| `docker compose down -v` | **Deletes the data too.** Only when you want to start over |

## Changing the password

`POSTGRES_PASSWORD` in `.env` is used **only the first time, when the volume is created**. Rewriting `.env` later does not change the database's password (only dbmate tries the new password, and is refused). To change it, make these three places match.

1. Change the database's password

```bash
docker compose exec db psql -U postgres -d farm -c '\password postgres'
```

```text
Enter new password for user "postgres":
Enter it again:
```

Type the new password twice. What you type does not appear on screen. If you get back to the prompt with no message, it worked. Connecting from inside the container does not ask for a password, so you can change it even if you have forgotten the old one.

2. Rewrite `POSTGRES_PASSWORD` in `.env` to the same text. dbmate and `tools/data_list.py` (Chapter 8), which makes the list of tables, connect with it
3. In DBeaver, select `farm` on the left and press F4. Rewrite "Password" in the connection settings window, press "Test Connection", and when it says "Connected", press "OK"

Finally, run `docker compose run --rm dbmate status`. If it shows `Pending: 0`, `.env` is right too.

## When it does not work

| What appears | Cause and fix |
| --- | --- |
| `permission denied` from a `docker` command | The `docker` group has not taken effect yet. Log in again |
| `required variable POSTGRES_PASSWORD is missing a value: .env に POSTGRES_PASSWORD を書いてください` | There is no `.env` ("write POSTGRES_PASSWORD in .env"). Do step 3 |
| `address already in use` (5432) | Another PostgreSQL is running. Stop it with `sudo systemctl stop postgresql`, or change the left-hand number in `compose.yaml` to `5433` or similar |
| `connection refused` from `dbmate` | PostgreSQL has not finished starting. Wait until `docker compose ps` shows `(healthy)` |
| `password authentication failed for user "postgres"` from `dbmate` | `.env` and the database have different passwords. Check that you changed it in step 1 of "Changing the password" and used the same text in step 2 |

## Summary

- Start PostgreSQL with `docker compose up -d db`, and create the tables with `docker compose run --rm dbmate up`
- If `dbmate status` shows `Pending: 0`, all the tables are there
- Keep the password in `.env`, and never put it in Git
- The data stays in a volume. Only `down -v` deletes it

## Exercises

```quiz
Q: What command starts PostgreSQL in the background (in the folder with compose.yaml)?
A: docker compose up -d db | docker compose up -d
E: Once `docker compose ps` shows `(healthy)`, you can connect.

Q: In dbmate, what command runs the table changes that have not been run yet?
A: docker compose run --rm dbmate up | dbmate up | up
E: Files that have been run are recorded in `schema_migrations` and skipped next time.

Q: What is the name of the file that holds the password and is never put in Git?
A: .env | env
E: You make it by copying `.env.example`.

Q: In psql, what command lists the tables?
A: \dt | dt
E: `\d table_name` shows one table's columns and rules.

Q: Which clean-up command deletes the data as well?
A: docker compose down -v | down -v
E: With `-v`, even the volume holding the data is deleted.
```
