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

1. Press ① "New connection"
2. Choose **PostgreSQL** (the elephant) from the list and press "Next"
3. Fill it in like this

| Field | What to enter |
| --- | --- |
| Host | `localhost` |
| Port | `5432` |
| Database | `farm` |
| Username | `postgres` |
| Password | The password in `.env`. Tick "Save password" and you won't be asked again |

4. Press "Test Connection" at the bottom left. The first time, a "Download driver files" dialog appears; press "Download" (it fetches the PostgreSQL parts from the internet)
5. If "Connected" appears, it worked. Press "Finish"

The button names can differ slightly between DBeaver versions.

## Looking at tables

`farm` appears in the list ②. Open the ＞ on the left in this order.

```text
farm → Databases → farm → Schemas → public → Tables
```

Tables such as `crow_detections` are listed. Double-click a table to open its tab on the right.

| Tab | What you see |
| --- | --- |
| Properties | Column names, types and whether they may be empty (the same as `\d` in Chapter 3) |
| Data | The rows, laid out like Excel. Type `crows >= 10` in the box at the top to show only those rows |
| ER Diagram | A diagram of this table and the tables linked to it (Chapter 7) |

If the "Data" tab of `crow_shots` shows the spray angles and lengths in the `pan`, `tilt` and `duration_ms` columns, you are connected.

## Typing SQL

1. Select `farm` in the list ②, then press ③ "SQL". An empty SQL editor opens
2. Type this

```sql
select observed_on, crows from crow_reports order by observed_on;
```

3. Put the cursor on that line and press **Ctrl + Enter**. The result appears below

| Keys | What they do |
| --- | --- |
| Ctrl + Enter | Runs the one SQL statement where the cursor is |
| Alt + X | Runs every statement in the editor in order |
| Ctrl + Space | Suggests table and column names |

The SQL you write is kept as a file under "Scripts" at the bottom left.

## Switch to "manual commit" before changing data

DBeaver starts in **auto-commit** mode. The moment you press Ctrl + Enter on an `update` or `delete`, it is made final in the database, and you cannot take it back.

When you change data, use the transaction button on the toolbar to switch to **manual commit**. In manual mode you can check first and then choose "Commit" (make final) or "Rollback" (undo). Chapter 6 explains how transactions work.

## Exporting data

Right-click a table → "Export Data" → "CSV" to save its contents as a CSV file. This is how you export data for machine learning. Exported files never go into the `database` repository (Chapter 13).

## When it does not work

| What appears | Cause and fix |
| --- | --- |
| `Connection refused` | PostgreSQL is not running. `docker compose up -d db` |
| `password authentication failed for user "postgres"` | The password is wrong. Check `.env` |
| The driver download never finishes | Check you are online, then press "Test Connection" again |
| No tables are visible | Have you opened "Tables" under `public`? Did you run `dbmate up` in Chapter 3? |

## Summary

- In DBeaver, connect with New connection → PostgreSQL → localhost, 5432, farm, postgres
- Double-click a table to see its columns (Properties), contents (Data) and links (ER Diagram)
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
