# 7. Designing tables

Deciding how to split data into tables and what columns and rules they have is called **design**. It is hard to change later, so it is where you should spend the most time before you start storing data. You learn the ideas using the tables of the `database` repository.

## What becomes a table

Tables hold **things** and **events**.

| Kind | Table | One row is |
| --- | --- | --- |
| Things | `farms`, `users`, `devices` | One farm, one person, one device |
| Events | `crow_detections`, `crow_shots`, `crow_events` | One detection, one spray, one event such as the tank running empty |
| Events (entered by people) | `crow_reports`, `cow_events` | One day's observation, one event |
| Summaries of measurements | `cow_hourly` | One cow for one hour |

If you cannot say in a few words what one row of a table is, the split is wrong.

## How the tables are linked

![How the tables are linked (shared tables and crow repeller tables)](images/en/db-er.svg)

Farms, users and devices are shared by cows, soil and the crow repeller alike. The tables for each kind of data all point to a farm and a device.

## Primary keys: the column that picks out one row

A **primary key** is the column that picks out exactly one row in a table. The same value cannot appear twice, and it cannot be empty.

| Table | Primary key | Type | Why |
| --- | --- | --- | --- |
| `farms`, `devices` | `id` | `uuid` | A number like `3f2a…` that never clashes anywhere in the world. Devices can make it themselves, and it gives away nothing about how many there are |
| `crow_detections` and so on | `id` | `bigint generated always as identity` | A number that goes up automatically: 1, 2, 3 … Suits events that arrive in large numbers |
| `cow_hourly` | `(farm_id, cow_no, hour_start)` | A set of three columns | "Farm, cow, hour" picks out one row, so re-sending does not duplicate it (the upsert in Chapter 6) |
| `farm_members` | `(farm_id, user_id)` | A set of two columns | The same person cannot be added to the same farm twice |

Which columns are primary keys and what they point to comes from the files in `db/migrations` in the `database` repository (`primary key`, `references`). DBeaver shows the database after those files have been run ("Properties" → "Constraints", "Foreign Keys" and "Diagram" in Chapter 4).

The sample farm's number `00000000-0000-0000-0000-000000000001` is a uuid made easy to read on purpose. Real ones are made automatically with `gen_random_uuid()`.

## Types: what kind of value goes in a column

| Type | What goes in | Columns using it |
| --- | --- | --- |
| `timestamptz` | A time (with time zone) | `detected_at`, `hour_start` |
| `date` | A date | `observed_on` |
| `smallint`, `integer`, `bigint` | Whole numbers (different sizes) | `x`, `crows`, `id` |
| `real` | Decimals | `x1`, `pan1`, `moisture` |
| `text` | Text | `name`, `note` |
| `uuid` | A number that never clashes | `farm_id`, `device_id` |

- **Always use `timestamptz` for times.** It remembers the time zone (`+09`) too, so whatever time zone the AWS server runs in, you can show Japan time correctly. UNIX time on the devices (seconds since 1970) is converted when it is sent
- Do not store numbers as text (`text`). You would no longer be able to compare or total them

## Rules (constraints): keeping wrong values out

| Rule | Example | What it refuses |
| --- | --- | --- |
| Must not be empty | `observed_on date not null` | An observation without a date |
| Range | `check (crows >= 0)` | `-3` crows |
| From a chosen list | `check (target in ('motion', 'crow', 'person'))` | `'cat'` |
| Never repeated | `email text not null unique` | A second person with the same email address |
| The partner exists | `references farms (id)` | A farm number that does not exist |

Write the rules **in the database**, not in the app. However many apps there are, and even if one of them is wrong, the database protects the data in the end.

## Foreign keys: pointing to rows in another table

A **foreign key** is the rule "the value in this column points to a row in that other table". The arrows in the figure are foreign keys.

The crow repeller's tables point to a device using a **set of two columns**, `(device_id, farm_id)`. If they pointed with the device number alone, you could by mistake put "farm B's repeller number into farm A's data". Pointing with the pair refuses it like this.

```text
ERROR:  insert or update on table "crow_detections" violates foreign key constraint "crow_detections_device_id_farm_id_fkey"
DETAIL:  Key (device_id, farm_id)=(00000000-0000-0000-0000-000000000201, 00000000-0000-0000-0000-000000000002) is not present in table "devices".
```

When customers' data shares one database, build it like this so that nothing can point to another customer's things.

### When the thing pointed to is deleted

| Written as | When the partner is deleted | Where it is used |
| --- | --- | --- |
| `on delete cascade` | These rows are deleted too | Deleting a device deletes its records |
| `on delete set null (column)` | This column is emptied | Deleting an alert (`cow_alerts`) keeps the event (`cow_events`) |
| Not written | The delete is refused | — |

`cascade` is handy, but deleting one row can delete many rows with it (the "real case" in Chapter 6).

## Do not write the same thing in two places (normalization)

If you wrote the farm's name on every detection, changing the name would mean fixing tens of thousands of rows, and some would be missed. Write the name only once in `farms`, and have other tables point to it by number (`farm_id`). Splitting tables so that each fact is written in only one place is called **normalization**.

- Keep email addresses only in `users` (do not spread personal data)
- Keep device names only in `devices`
- Things you can calculate (such as counts per day) are not stored; count them with SQL each time (Chapter 10)

## Shapes to avoid

### One table that takes anything (the "tall" shape)

```text
 device | key      | value
--------+----------+-------
 A      | moisture | 31.2
 A      | crows    | 3
```

Any data fits, but you cannot give it types or rules (`value` becomes all text). The SQL for totals becomes long too. Make a table with typed columns for each kind of data.

### Adding numbered columns sideways

```text
 day | crow1 | crow2 | crow3 | …
```

There is nowhere to put a fourth. Something that repeats goes into another table, one row per occurrence (like `crow_detections`).

### Putting photos in the database

Photos are big; they make the database heavy and backups slow. Keep photos as files (later on AWS S3) and put only their location (the `photo` column) in the database.

## Naming rules

- Only lowercase letters and `_` (`crow_detections`). No capitals or Japanese
- Table names are `kind_contents` (`cow_`, `soil_`, `crow_`). Only the shared tables have no prefix
- Time columns end in `…_at` (`detected_at`), date columns in `…_on` (`observed_on`)
- Columns that point to something are `partner_id` (`farm_id`, `device_id`)

## Adding a new kind of data

For example, to add "cow weights", decide the following in this order, then create the table the way Chapter 8 shows.

1. What one row is (one measurement of one cow)
2. The prefix (`cow_`) and the table name (`cow_weights`)
3. The primary key (`id`) and what it points to (`farm_id`, and `(device_id, farm_id)` for the measuring device)
4. Columns and types (`measured_at timestamptz`, `kg real`) and rules (`check (kg > 0)`)
5. What happens when the partner is deleted (`cascade` or `set null`)

## Summary

- Tables hold "things" and "events". Split them so you can say in a few words what one row is
- A primary key picks out one row; a foreign key points to another table. Point with pairs so nothing can cross between customers
- Use `timestamptz` for times. Write rules in the database
- Do not write the same thing in two places. Avoid the tall shape, numbered columns and storing photos

## Exercises

```quiz
Q: What is the column that picks out one row in a table called?
A: primary key | a primary key | primary
E: The same value cannot appear twice, and it cannot be empty.

Q: What is the rule that points to a row in another table called?
A: foreign key | a foreign key | foreign
E: A value whose partner does not exist is refused.

Q: What is the type, with time zone, used to store times?
A: timestamptz | timestamp with time zone
E: Whatever time zone the server runs in, you can show Japan time correctly.

Q: What is splitting tables so each fact is written in only one place called?
A: normalization | normalisation
E: You no longer miss rows when a name changes.

Q: What do you write after on delete so that these rows are deleted along with the thing they point to?
A: cascade | on delete cascade
E: Handy, but many rows may be deleted together.
```
