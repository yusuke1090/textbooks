# 12. Protecting data (roles, privileges, row level security)

Because customers' data goes into one database, it matters to decide "who can read and write which rows of which tables". PostgreSQL protects data with **roles**, **privileges** and **row level security (RLS)**. On your PC for now, you use only `postgres`, which can do everything. Before moving to AWS, you build what this chapter shows (stage 5 in the `database` README).

## Roles: the people and devices using the database

A **role** is the name a person or device uses to connect to the database. `postgres` can do anything and must never be given to devices or apps.

| Role | Used by | What it can do |
| --- | --- | --- |
| `postgres` (administrator) | You (creating and changing tables) | Anything |
| One role per device | The repeller, the receiver | Only write to the chosen tables |
| The app's role | The phone screen | Read its own farm's rows, write to the chosen tables |

## Privileges: deciding what each table allows

Create a role for the repeller and allow it **only to write** detections, sprays and events.

```sql
begin;
create role crow_device login password 'example';
grant insert on crow_detections, crow_shots, crow_events to crow_device;
set role crow_device;
insert into crow_detections (farm_id, device_id, detected_at, method, target, x, y)
values ('00000000-0000-0000-0000-000000000001', '00000000-0000-0000-0000-000000000201',
        '2026-12-01 06:00+09', 'motion', 'motion', 160, 120);
select count(*) from crow_detections;
reset role;
rollback;
```

```text
CREATE ROLE
GRANT
SET
INSERT 0 1
ERROR:  permission denied for table crow_detections
```

| SQL | Meaning |
| --- | --- |
| `create role name login password '…'` | Makes a role that can connect |
| `grant insert on table to role` | Allows writing to that table. Reading is `select`, changing is `update` |
| `revoke … from role` | Takes back what was allowed |
| `set role name` | Tries being that role (`reset role` to go back) |

Writing (`insert`) went through, and reading (`select`) was refused with `permission denied`. Even if the repeller's password leaks, nobody can read other farms' data with it.

- One role per device, so you can stop just the device you want to
- Allow only what is needed (the least privilege)
- Keep the password in a settings file on the device, never in Git

## Row level security: only your own farm's rows

Privileges work "per table". **Row level security** (RLS) decides "within the same table, only your own farm's rows".

As a test, add one observation from another farm and make the app's role see only its own farm's rows.

```sql
begin;
insert into farms (id, name) values ('00000000-0000-0000-0000-000000000002', '別の牧場');
insert into crow_reports (farm_id, observed_on, crows)
values ('00000000-0000-0000-0000-000000000002', '2026-11-30', 5);

create role app_user;
grant select on crow_reports to app_user;
alter table crow_reports enable row level security;
create policy own_farm on crow_reports for select to app_user
    using (farm_id = current_setting('app.farm_id')::uuid);

set role app_user;
set app.farm_id = '00000000-0000-0000-0000-000000000002';
select observed_on, crows from crow_reports;
set app.farm_id = '00000000-0000-0000-0000-000000000001';
select count(*) from crow_reports;
reset role;
select count(*) from crow_reports;
rollback;
```

```text
 observed_on | crows
-------------+-------
 2026-11-30  |     5

 count
-------
    14

 count
-------
    15
```

(`'別の牧場'` means "another farm".)

| Part | Meaning |
| --- | --- |
| `enable row level security` | Use per-row rules on this table |
| `create policy … using (…)` | The condition for rows that may be seen. Rows that do not match are treated as if they did not exist |
| `current_setting('app.farm_id')` | The farm number the connected app announced first with `set app.farm_id = …` |

As the other farm you see 1 row, as the sample farm 14 rows, and the administrator (`postgres`) sees all 15. Even if the app's code forgets `where farm_id = …`, other farms' rows are never returned.

- RLS does not apply to the table's owner (here, `postgres`). Use roles that do not own the tables for apps and devices
- `using` is the condition for rows to read, `with check` for rows that may be written
- When you build it for real, write it as a file and run it the way Chapter 8 shows, and put SQL that checks "other farms cannot be seen or written" in `checks/`

## Narrowing the ways in

- The Docker on your PC is `127.0.0.1:5432` (only from inside this PC)
- On AWS, do not put the database on the internet; open it only to the partners allowed to connect (Chapter 14)
- When connecting to AWS, encrypt the path (SSL). RDS PostgreSQL 15 and later refuses non-SSL connections from the start

## Summary

- Roles are the people and devices that connect. Make one per device and never hand out `postgres`
- With `grant`, allow reading and writing per table, only what is needed
- With row level security, limit a table to your own farm's rows. It does not apply to the table's owner
- Narrow the ways in, and use SSL on AWS

## Exercises

```quiz
Q: What is the first word of the SQL that allows writing to a table?
A: grant | GRANT
E: grant insert on table to role. To take it back, use revoke.

Q: What is the mechanism that decides which rows of the same table may be seen?
A: row level security | RLS | Row Level Security
E: Write the condition for visible rows with create policy.

Q: Row level security does not apply to the table's what?
A: owner | the owner
E: Use roles that do not own the tables for apps and devices.

Q: What is the idea of allowing only what is needed called?
A: least privilege | the least privilege | principle of least privilege
E: The repeller was allowed only to write.
```
