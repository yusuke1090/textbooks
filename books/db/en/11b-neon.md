# 13. Sharing it on Neon during trials

While you try the repeller on your own farm, you will want your partner to see the same data. But the PostgreSQL in Docker on your PC (Chapter 3) only accepts connections from inside that PC. So until you start collecting customers' data, you put it on **Neon**, which you can use for free. From the day you collect customers' data, you use AWS (Chapter 14).

Neon's screens and free limits change often. What is written here was checked in December 2026. When you build it, also read Neon's official pages (Appendix A).

## What is Neon?

Neon is a service that runs PostgreSQL for you on the internet. Inside, it is ordinary PostgreSQL, so dbmate, psql and DBeaver, and the files in `db/migrations` and `db/load`, all work as they are.

![The setup during trials (Neon)](images/en/db-neon.svg)

| | Docker on your PC | Neon | AWS RDS (Chapter 14) |
| --- | --- | --- | --- |
| Who can connect | Only that PC | Anyone you invite, from anywhere | Only through the set route (bastion) |
| Where it lives | Your PC | Singapore (no Tokyo) | Tokyo |
| Cost | Free | Free on the Free plan (it stops if you go over) | Pay for running time and size |
| Used for | Practice, trying table changes first | Real data during trials | Customers' data |

### The free limits

| Item | Free limit (per project) |
| --- | --- |
| Size | 1 GB |
| Running time | 100 CU-hours a month (400 hours a month at the smallest size, 0.25 CU) |
| Stopping | Stops after 5 minutes unused. Starts again in under a second on the next connection |
| Going back in time | Up to 6 hours back |
| Data sent out | 5 GB a month |
| People you can invite | Any number |

One repeller's records come to a few MB a year (the "Size" section of the `database` README), well inside 1 GB. A stopped database uses no running time, so looking at it a few times a day does not reach 100 hours a month.

If you go over, this happens. No data is deleted.

| What you went over | What happens |
| --- | --- |
| Running time, data sent out | It stops until next month and you cannot connect |
| Size | You can no longer write (reading and exporting still work) |

Going over does not cost money. The Free plan has no card registered. You only pay if you do one of these:

- Press "**Upgrade**", choose a paid plan (Launch or Scale) and register a card
- Prepay "**AI gateway credits**" with a card

Your plan is shown under the organization's "**Billing**" as "Free Plan" and "$0 / month". This month's usage is shown at the top of "**Projects**" and goes back to 0 on the 1st of each month.

## Why only during trials

- **It cannot be in Japan.** The nearest place is Singapore. Customers' data goes to AWS in Tokyo
- **You can only go back 6 hours.** If you delete something by mistake, you may not get it back. Before important changes, export it yourself with `pg_dump` from Chapter 15
- **Everyone sees everything.** You have not built the row level security from Chapter 12 yet. Anyone you invite can see every farm's rows, so put in only your own farm's data
- **It stops if you go over.** Nobody guarantees the free limits

## 1. Sign up and create a project

1. On [neon.com](https://neon.com), press "Sign up" and sign in with a Google or GitHub account (a GitHub organization account cannot sign in)
2. Answer the first-time questions. Use the company name (such as `Makini`) for the organization. For what you will use it for, choose ① "**Work**"

![What you will use it for (Work)](images/neon-use.png)

3. For inviting your team, choose ① "**Not now**". Invite them after the tables and real data are in (step 7)

![Inviting your team (Not now)](images/neon-invite.png)

4. If asked which AI tool you use, any choice is fine. Type `farm` as the project name in box ①. But a project made here **is made with Postgres 18 without asking the version** (make it again in step 8). You may also skip it with "I don't need a project yet" below the box

![The project name](images/neon-name.png)

5. For the region, choose ① "**AWS Asia Pacific 1 (Singapore)**". You use no other features, so choose ② "**Just Postgres for now**"

![The region and other features](images/neon-extras.png)

6. Do not use the screen with a prompt for an AI. Go on to Neon's screens with ① "**My app is connected**"

![The screen with a prompt for an AI (IDs hidden in grey)](images/neon-ready.png)

7. If a project with version 18 was made, delete it with "Settings" → "Delete project" on the left
8. Press "**New project**" in the project list and choose the following

| Item | Choose | Why |
| --- | --- | --- |
| Name | `farm` | Same name as on your PC |
| Postgres version | **17** | Matches Docker on your PC (`postgres:17`) and AWS |
| Region | **AWS Asia Pacific (Singapore)** | Nearest to Japan. **Cannot be changed later** |

## 2. Write the connection string in .env

Press "**Connect**" on the project page to see the string for connecting.

1. Turn **Connection pooling** **off**. It may be on at first
2. In the "Connection string" box, copy **the whole line** that starts with `postgresql://`. Do not copy only the password
3. Paste it at the bottom of `~/apps/database/.env`, right after `NEON_URL=`

![The Connect dialog (connection string hidden in grey)](images/neon-connect.png)

① is the Connection pooling switch (grey means off), and ② is the connection string.

If you forgot to turn Connection pooling off and pasted a host with `-pooler` in it, delete just `-pooler` in `.env` to use the door without bundling.

This dialog shows the password as it is. If you send a picture of the screen to a chat or anywhere else, make a new password with "**Reset password**" and copy it again.

```text
NEON_URL=postgresql://neondb_owner:password@ep-xxx.c-5.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
```

| Part | Meaning |
| --- | --- |
| `neondb_owner` | The user (role) that exists from the start |
| `password` | The password Neon made. **Never put it in a chat or in Git**. `.env` is not in Git |
| `ep-xxx.c-5.ap-southeast-1.aws.neon.tech` | The name of Neon's door (the host). `ap-southeast-1` is Singapore. With Connection pooling on, it becomes `ep-xxx-pooler....` |
| `neondb` | The database that exists from the start. You change it to `farm` later |
| `sslmode=require` | Use SSL (encryption). Neon refuses connections without SSL |

Connection pooling is a door that bundles connections when many apps connect at once (its name has `-pooler` in it). dbmate and psql open only one connection, so use the door without bundling.

## 3. Check that it connects

On a PC where you got the repository earlier, update it first (the Neon tools were added later).

```bash
cd ~/apps/database
git pull
```

`compose.yaml` has two tools for Neon. They connect to `NEON_URL` in `.env`.

| Tool | What it does |
| --- | --- |
| `neon` | Opens psql on Neon. `~/farm-data` is visible inside as `/tmp` |
| `dbmate-neon` | Runs table changes on Neon |

```bash
cd ~/apps/database
docker compose run --rm neon -c 'select current_user, current_database()'
```

```text
 current_user | current_database
--------------+------------------
 neondb_owner | neondb
(1 row)
```

If the user and database names appear, you are connected. Also check that the version is 17.

```bash
docker compose run --rm neon -c 'show server_version'
```

```text
 server_version
-----------------
 17.12 (8929cf4)
(1 row)
```

If it starts with `18`, go back to steps 1.7 and 1.8 and make it again with 17. To use the same name as `farm` on your PC, create `farm`.

```bash
docker compose run --rm neon -c 'create database farm'
```

```text
CREATE DATABASE
```

In `.env`, change `/neondb?` in `NEON_URL` to `/farm?`, and check again.

```bash
docker compose run --rm neon -c 'select current_user, current_database()'
```

```text
 current_user | current_database
--------------+------------------
 neondb_owner | farm
(1 row)
```

| What you see | Cause and fix |
| --- | --- |
| `.env に NEON_URL を書いてください` ("write NEON_URL in .env") | `.env` has no `NEON_URL=` line, or nothing after `=` |
| `password authentication failed for user 'neondb_owner'` | Wrong password. Copy it again from the Connect dialog |
| `connection to server on socket "/var/run/postgresql/.s.PGSQL.5432" failed` | What follows `NEON_URL=` is not one whole line starting with `postgresql://` (for example, only the password) |

## 4. Create the tables

Run the `db/migrations` you checked on your PC (Chapter 8) on Neon with the same dbmate.

```bash
docker compose run --rm dbmate-neon up
```

```text
Applying: 20261201000001_common.sql
Applied: 20261201000001_common.sql in 832.102507ms
…
Applying: 20261212000001_comments.sql
Applied: 20261212000001_comments.sql in 1.394128695s
```

Each file prints `Applying:` (started) and `Applied:` (finished). Each takes about a second because of the round trip to Singapore (the numbers differ every time). Check what was run.

```bash
docker compose run --rm dbmate-neon status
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

When you see `Pending: 0`, Neon has the same tables as your PC. Whenever you change tables, always **check `up` → `rollback` → `up` on your PC first**, then run it on Neon.

| What you see | Cause and fix |
| --- | --- |
| `Error: invalid url, have you set your --url flag or DATABASE_URL environment variable?` | Nothing after `NEON_URL=` in `.env` |

## 5. Put in your farm and repeller

Put the farm and repeller you registered on your PC in Chapter 11 into Neon too, **with the same IDs**. With the same IDs, the same `-v dev=repeller ID` works on both your PC and Neon. On your PC, `select id, name from farms;` and `select id, name from devices;` show the IDs.

```bash
docker compose run --rm neon
```

When psql opens, type the following (replace `'farm ID'` and `'repeller ID'` with the IDs from your PC).

```sql
insert into farms (id, name) values ('farm ID', 'My farm');
insert into devices (id, farm_id, kind, name) values ('repeller ID', 'farm ID', 'crow_repeller', 'Repeller No. 1');
```

```text
INSERT 0 1
INSERT 0 1
```

Close psql with `\q`.

## 6. Load the records

Use the same SQL as steps 4 and 5 of Chapter 11. Inside `neon`, `~/farm-data` is visible as `/tmp`, so you do not need `docker compose cp`.

```bash
docker compose run --rm -T neon -v ON_ERROR_STOP=1 -v dev=repeller_ID < db/load/crow.sql
docker compose run --rm -T neon -v ON_ERROR_STOP=1 -v farm=farm_ID < db/load/cow_events.sql
docker compose run --rm -T neon -v ON_ERROR_STOP=1 -v farm=farm_ID < db/load/crow_reports.sql
```

The output looks the same as in Chapter 11. `COMMIT` at the end means success, and however many times you run it, rows already in are not added again.

| What you see | Cause and fix |
| --- | --- |
| `cannot open '/tmp/crow/*.csv'` | There are no CSVs in `~/farm-data/crow`. It is an error, so nothing goes in |

## 7. Invite your partner

1. In Neon, press the organization name at the top left → "**People**" → "**Invite member**"
2. Enter your partner's email address, set the role to **Admin**, and send. With both of you as admins, nothing is stuck when one of you is away
3. Your partner makes a Neon account from the email and signs in. Seeing the `farm` project means success

People you invite can open the Connect dialog themselves and see the password. You never have to send the password by email or chat.

Your partner only needs to do these two things. Steps 1 and 3 to 6 are already done.

- To look in DBeaver: do step 8
- To use `neon` and `dbmate-neon` from their own PC: get the `database` repository (Chapter 3) and, as in step 2, write `NEON_URL=` in their own `.env`. Choose `farm` for "Database" in the Connect dialog

## 8. Connect from DBeaver

As in Chapter 4, open the connection settings with "New Connection" at the top left (the plug icon) → **PostgreSQL** → "Next". Enter the following in the numbered places.

![DBeaver's connection settings (numbers match the table below; shown in Japanese)](images/dbeaver-neon.png)

| No. | Field | What to enter |
| --- | --- | --- |
| ① | Host | The part of the Connect string after `@` and before `/` (`ep-xxx.c-5.ap-southeast-1.aws.neon.tech`, without `-pooler`) |
| ② | Port | `5432` (leave it) |
| ③ | Database | `farm` |
| ④ | Username | `neondb_owner` |
| ⑤ | Password | The part of the Connect string between `neondb_owner:` and `@` (the same as in `NEON_URL` in `.env`). Tick "Save password" |
| ⑥ | + SSH, SSL, ... | Press it, choose "SSL", and set "SSL mode" to `require` on the tab that appears |
| ⑦ | Connection name | Something like `farm-neon`, to tell it apart from `farm` on your PC |
| ⑧ | Test Connection | "Connected" means success. Press "Finish" |

Choosing SSL in ⑥ adds the "SSL" tab ①. Set "SSL mode" ② to `require`. Leave the certificate fields empty.

![The SSL tab (shown in Japanese)](images/dbeaver-neon-ssl.png)

Once connected, ① "farm-neon" appears on the left, and "Databases" → "farm" → "Schemas" → "public" → "Tables" lists tables with the same names as on your PC.

![Connected (host name hidden in grey; shown in Japanese)](images/dbeaver-neon-tree.png)

The numbers ② such as `32K` and `24K` are the size of each table, not the number of rows. Even an empty table takes 8K to 64K for its indexes and so on. Seeing the tables does not mean the data on your PC was copied. Step 4 made empty tables, and the only rows are the one each in `farms` and `devices` from step 5. Open a table and check its "Data" tab.

- DBeaver cannot read a string with the username and password in it (`postgresql://...`) as it is. Enter them one field at a time
- Leave "**Keep-Alive (seconds)**" in the connection settings at **0 (off)**. If you set it, DBeaver sends SQL at fixed intervals, Neon never stops, and you use up the free running time
- After 5 minutes unused, Neon stops and the connection drops. **It stops even while DBeaver stays connected**. After that, DBeaver does not reconnect by itself unless you touch it, so no running time is used (checked in December 2026 with the time Neon started, `select pg_postmaster_start_time();`)
- When you next open a table or type SQL, DBeaver reconnects and Neon starts again. If it does not connect, right-click `farm-neon` on the left → "Invalidate/Reconnect"

### Telling it apart from your PC (connection type)

`farm` (your PC) and `farm-neon` sit side by side on the left, so to avoid changing real data by mistake, set the **connection type** of `farm-neon` to **Production**.

1. Right-click `farm-neon` on the left → "**Edit Connection**" (F4)
2. Under "Connection settings" on the left, choose "**General**" → set "**Connection type**" to "**Production**" and press "OK"

The `farm-neon` screens turn red, and changes are no longer committed automatically.

![The connection type set to Production (shown in Japanese)](images/dbeaver-neon-prod.png)

| No. | Meaning |
| --- | --- |
| ① Commit | Makes changes final. After fixing rows, check them, then press it |
| ② Rollback | Cancels changes |
| ③ Green number | The number of steps not yet made final. If you only looked at a table (`select`), you can roll back |

## 9. Rules for two people

| Task | Rule |
| --- | --- |
| Changing tables | No `alter table` in DBeaver. One person writes `db/migrations`, checks it on their PC, then runs it with `dbmate-neon` (Chapter 8) |
| Fixing or deleting rows | Tell the other person first. Use `begin`, check, then `commit` (Chapter 6) |
| Before big changes | Export with `pg_dump` (Chapter 15). Neon can only go back 6 hours |
| The plan | Do not press "Upgrade". You are both Admins, so either of you could switch to a paid plan. Decide together before changing it |

## When you move to AWS

- Before you start collecting customers' data, create RDS as in Chapter 14 and run the same `db/migrations`
- If you want to take the trial data along, export it from Neon with `pg_dump --data-only` and load it into RDS (Chapter 15)
- After moving, delete the Neon project with "Settings" → "Delete project"

## Summary

- Neon is PostgreSQL on the internet. Inside it is the same, so dbmate, psql, DBeaver and the repository's files work as they are
- It lives in Singapore (no Tokyo). Do not put customers' data in it; only your own farm's data during trials
- The connection string is `NEON_URL` in `.env`. Turn Connection pooling off and use SSL
- Invite your partner to the Neon organization. Never send the password
- It stops after 5 minutes unused (even with DBeaver connected). Leave DBeaver's keep-alive interval at 0
- Set the connection type of `farm-neon` in DBeaver to Production to tell it apart from your PC

## Exercises

```quiz
Q: After how many minutes unused does Neon stop?
A: 5 | 5 minutes | five
E: While stopped, it uses no free running time. It starts again as soon as you connect.

Q: Which Neon region is nearest to Japan?
A: Singapore | ap-southeast-1
E: There is no Tokyo. The region cannot be changed later, so choose it when you create the project.

Q: In which file of the database repository do you write Neon's connection string?
A: .env
E: .env is not in Git. Write it after NEON_URL=.

Q: On Neon's free plan, how many hours back can you go after a mistake?
A: 6 | 6 hours
E: Before big changes, export it yourself with pg_dump from Chapter 15.

Q: If you set DBeaver's keep-alive interval, what happens to Neon (stops / never stops)?
A: never stops | does not stop | doesn't stop
E: SQL arrives at fixed intervals, so you use up the free running time. Leave it at 0 (off).
```
