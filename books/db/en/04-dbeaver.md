# 4. Looking and working with DBeaver

**DBeaver** is a free tool for looking at database tables much like Excel, and for typing SQL. Besides PostgreSQL, it can connect to MySQL, SQLite and more. In this chapter you connect to the PostgreSQL you started in Chapter 3.

## Opening it

If you installed it in Chapter 3, type `dbeaver-ce` in a terminal or open "DBeaver" from the app list. The command is `dbeaver-ce`, not `dbeaver`.

## The first screen

![DBeaver's first screen (numbers match the table below; shown in Japanese)](images/dbeaver-start.png)

| No. | Name | What it does |
| --- | --- | --- |
| ① | New connection | Adds a way to connect to a database (the plug icon) |
| ② | Connections | The list of connected databases. At first there is only the bundled practice database, "DBeaver Sample Database (SQLite)" |
| ③ | SQL | Opens the screen for typing SQL (the SQL editor) |
| ④ | Common actions | A list of key shortcuts. Shift + Ctrl + N also creates a new connection |

You do not need the "AI chat" on the right. You can close it with ×.

## Connecting to PostgreSQL

First check with `docker compose ps` from Chapter 3 that PostgreSQL is running and `(healthy)`.

1. Press ① "New connection" on the first screen
2. Choose **PostgreSQL** (the elephant) from the list and press "Next"
3. If "Select a driver" appears, keep the top one, "PostgreSQL", and press "Next"
4. Fill in ①–③ in the figure below. Host (`localhost`), port (`5432`) and username (`postgres`) are already filled in

![Settings for connecting to PostgreSQL (numbers match the table and steps; shown in Japanese)](images/dbeaver-connect.png)

| No. | Field | What to enter |
| --- | --- | --- |
| ① | Database | `farm`. It starts as `postgres`, so change it |
| ② | Password | The password in `.env`. If "Save password" is ticked, you won't be asked again |
| ③ | Connection name | `farm`. The name shown in the list on the left (it starts as `PostgreSQL@localhost`) |

5. Press ④ "Test Connection". The first time, "Download driver files" appears; press "Download" (it fetches the PostgreSQL parts from the internet)
6. If "Connected" appears, it worked. Close it with "OK", then press ⑤ "Finish"

The screens in this chapter are DBeaver 26.3. Button names and layout can differ slightly between versions.

## Looking at tables

`farm` appears in the list ② of the first screen. Open the ＞ on the left in this order.

```text
farm → Databases → farm → Schemas → public → Tables
```

Tables such as `crow_detections` are listed. Double-click a table to open its tab on the right.

![The "Data" tab of crow_shots (shown in Japanese)](images/dbeaver-data.png)

Double-click ① `crow_shots` and open the ② "Data" tab. If the ④ `pan`, `tilt` and `duration_ms` columns show the spray angles and lengths, you are connected. Type a condition in box ③ and press Enter to show only those rows (`crows >= 10` on `crow_reports` gives 3 rows).

| Tab | What you see |
| --- | --- |
| Properties | Column names, types and whether they may be empty (the same as `\d` in Chapter 3). "Constraints" below shows the primary key, and "Foreign Keys" what it points to (Chapter 7) |
| Data | The rows, laid out like Excel. Columns with a gold key mark by their name are the primary key |
| Diagram | A diagram of this table and the tables linked to it (Chapter 7) |

## Typing SQL

![Running SQL in the SQL editor (shown in Japanese)](images/dbeaver-sql.png)

1. Select `farm` in the list on the left, then press ① "SQL". An empty SQL editor (`<farm> Script`) opens
2. Type it as in ②

```sql
select observed_on, crows from crow_reports order by observed_on;
```

3. Put the cursor on that line and press **Ctrl + Enter**. The result appears below in ③ (14 rows)

| Keys | What they do |
| --- | --- |
| Ctrl + Enter | Runs the one SQL statement where the cursor is |
| Alt + X | Runs every statement in the editor in order |
| Ctrl + Space | Suggests table and column names |

The SQL you write is kept as a file under "Scripts" at the bottom left.

## Switch to "manual commit" before changing data

DBeaver starts in **auto-commit** mode. The moment you press Ctrl + Enter on an `update` or `delete`, it is made final in the database, and you cannot take it back.

When you change data, open the SQL editor first, then press ① "Switch to manual commit (None)" on the toolbar. ② changes from "Auto" to "None".

![Running an update in manual commit mode (shown in Japanese)](images/dbeaver-manual.png)

| No. | Name | What it does |
| --- | --- | --- |
| ① | Switch to manual commit (None) | Press it for manual mode. Press it again to go back to auto |
| ② | SQL not yet made final | "Auto" in auto mode, "None" in manual mode with nothing pending. The figure shows one `update` run |
| ③ | Commit | Makes it final |
| ④ | Rollback | Undoes it. ② goes back to "None" |

Until you commit, other connections (psql and so on) still see the old values. Chapter 6 explains how transactions work.

## Exporting data

Right-click a table → "Export Data" → "CSV" to save its contents as a CSV file. This is how you export data for machine learning. Exported files never go into the `database` repository (Chapter 15).

## When it does not work

| What appears | Cause and fix |
| --- | --- |
| `Connection refused` | PostgreSQL is not running. `docker compose up -d db` |
| `password authentication failed for user "postgres"` | The password is wrong. Check `.env` |
| The driver download never finishes | Check you are online, then press "Test Connection" again |
| No tables are visible | Have you opened "Tables" under `public`? Did you run `dbmate up` in Chapter 3? |

## Summary

- In DBeaver, connect with New connection → PostgreSQL → localhost, 5432, farm, postgres
- Double-click a table to see its columns (Properties), contents (Data) and links (Diagram)
- In the SQL editor, run statements one at a time with Ctrl + Enter
- Switch to manual commit before changing data

## Exercises

```quiz
Q: What command opens DBeaver (when installed with snap)?
A: dbeaver-ce
E: `dbeaver` is not found.

Q: When connecting to the PostgreSQL on your PC, what do you enter as the host?
A: localhost | 127.0.0.1
E: compose.yaml only allows connections from inside this PC.

Q: In the SQL editor, which keys run the one statement where the cursor is?
A: Ctrl + Enter | ctrl+enter | Ctrl+Enter
E: Running everything in order is Alt + X.

Q: What is the mode DBeaver starts in, where SQL is made final the moment you run it?
A: auto-commit | autocommit | auto commit
E: Switch to manual commit before changing data.
```
