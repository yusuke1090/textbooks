# 1. What is a database?

In this textbook you use the [database](https://github.com/makini-co/database) repository to store data from farms, fields and a crow repeller in PostgreSQL, and learn how to use and think about databases along the way. Every example is the real result of running it on the repository's sample data (`db/seeds/sample.sql`). The sample data is written in Japanese, so some outputs contain Japanese names and notes.

## Why use a database?

You can keep data in CSV or Excel files too. While there is little of it, that is fine, but once you have more customers and devices sending data every day, problems appear.

| Problem | Files (CSV, Excel) | Database |
| --- | --- | --- |
| Several people writing at once | They overwrite each other and data is lost | Writing at the same time does not break anything |
| Wrong values | "-3 crows" or "cat" get in too | Values that break the rules (types, constraints) are refused |
| Links between tables | You compare separate files by eye | Tables are linked by keys, and you cannot point to something that does not exist |
| Size | Opening gets slow at a few hundred thousand rows | Even with tens of millions of rows, an index reads only the rows you need |
| Stopped halfway through writing | A half-written file is left behind | Either everything was written, or nothing was |
| Who sees what | You can only hand over the whole file | You decide which tables each person or device can read or write |

## Tables, rows and columns

A database keeps data in **tables**. A table is like an Excel sheet: one item across is a **row**, and each heading down is a **column**. For example, `crow_reports` (crow observations a person entered each day) looks like this.

```text
 observed_on | crows |       damage
-------------+-------+----------------------
 2026-11-17  |    11 | えさの袋をつつかれた
 2026-11-18  |    12 | えさの袋をつつかれた
 2026-11-19  |    10 | えさの袋をつつかれた
```

(The damage note says "pecked at the feed bags".) Unlike Excel, each column has a **type** (date, whole number, text and so on) and **rules** (must not be empty, 0 or more, and so on). A value that breaks the rules is refused when you try to put it in (Chapter 6).

## Relational databases and SQL

Using tables linked to one another through columns called keys is a **relational database (RDB)**. You give an RDB instructions in a shared language called **SQL**.

```sql
select observed_on, crows from crow_reports where crows >= 10;
```

This means "from `crow_reports`, give me `observed_on` and `crows` for the rows where `crows` is 10 or more". SQL is special in that you write only **what you want**, not how to find it.

There are several RDB products.

| Product | Features | Where it is used |
| --- | --- | --- |
| **PostgreSQL** | Free, with many features. Also available on clouds such as AWS | This textbook, the `database` repository |
| MySQL | Free. Widely used by web services | — |
| SQLite | No server; runs as a single file. Used inside one machine | The local records of the barn receiver (cow-monitor) |

## Servers and clients

![The whole picture of the database](images/en/db-overview.svg)

PostgreSQL runs as a **server** and keeps holding the data. People and programs connect as **clients** to its network port (`5432`) with a user name and password, and send SQL.

- Clients for looking at tables and typing SQL: **DBeaver** (Chapter 4), `psql` (Chapter 3)
- Devices and apps also write values as clients
- The server runs inside Docker on your own PC for now, on Neon during trials (Chapter 13), and on AWS later (Chapter 14)

How Docker, PostgreSQL and AWS fit together, and why we use Docker, are explained in Chapter 2.

## The shape of the repository

```text
database/
├── compose.yaml      settings to run PostgreSQL and dbmate in Docker
├── .env.example      a sample password file (copy to .env; never put it in Git)
├── db/
│   ├── migrations/   how the tables are made and changed (run in order; Chapter 8)
│   ├── seeds/        sample data (made up)
│   └── load/         SQL that puts real data (CSV) into the tables (Chapter 11)
├── tools/            a program that keeps the crow repeller's records in files (Chapter 11)
└── README.md         how to install, the list of tables, what comes next
```

All the tables for cows, soil and the crow repeller go into one database (named `farm`). The tables for farms (customers), users and devices are shared by every kind of data (Chapter 7).

## How this textbook is organized

| Part | Chapters | What you do |
| --- | --- | --- |
| Getting started | 1–4 | The overall setup (why Docker), setting up PostgreSQL on your PC, connecting with DBeaver |
| SQL and design | 5–8 | SQL for reading and writing, designing tables, changing tables |
| Going further | 9–12 | Speed (indexes), totals over time, putting in real data, protection (privileges) |
| AWS and operations | 13–14 | Move to AWS, routine checks and backups |

## Summary

- A database lets several people write data at once while keeping the rules, and finds things fast
- Data is kept in tables (rows and columns), and tables are linked by keys (a relational database)
- With SQL you write "what you want"
- PostgreSQL runs as a server, and DBeaver and devices connect to it as clients

## Exercises

```quiz
Q: What is one item across a table called?
A: row | a row | record
E: Each heading down is a "column".

Q: What is the shared language for giving instructions to a relational database?
A: SQL
E: You write only "what you want", and the database decides how to find it.

Q: What is the number of the network port PostgreSQL listens on?
A: 5432
E: Clients connect to this port with a user name and password.

Q: Which database has no server and runs as a single file?
A: SQLite
E: It is used for the barn receiver's local records. It suits use inside one machine.
```
