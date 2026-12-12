# 2. The overall setup (Docker, PostgreSQL, AWS)

This book uses several tools: PostgreSQL, Docker, dbmate, DBeaver, AWS and more. Before getting hands-on, look at the whole picture: what each one is for, and how they connect.

## The cast

| Name | What it is | Its job in this book | Think of it as |
| --- | --- | --- | --- |
| **PostgreSQL** | Database software (a server) | Stores the data and answers SQL | A warehouse |
| **Docker** | A tool that runs software inside boxes called "containers" | Runs PostgreSQL and dbmate on your PC | A prefab shed to put the warehouse in |
| **compose.yaml** | A file describing what Docker runs and how | Decides PostgreSQL's version, password, port and where the data lives | The shed's blueprint |
| **Volume** | A place outside the container for keeping data | Keeps the tables and data even when the container is rebuilt | A safe kept apart from the shed |
| **dbmate** | A tool that runs table changes in a set order | Runs the files in `db/migrations` (Chapter 8) | A builder working through renovation steps in order |
| **DBeaver, psql** | Clients that connect to the database | Look at tables, type SQL (Chapter 4) | The warehouse counter |
| **Neon** | A service that runs PostgreSQL for you on the internet | Where you and your partner see the same data during trials (Chapter 13) | A small free rented warehouse you can hand out keys to |
| **AWS RDS** | PostgreSQL run for you by AWS | The production home for customers' data (Chapter 14) | A rented warehouse with guards and backups |
| **GitHub (the database repository)** | A home for files and their history | Keeps the blueprint (`compose.yaml`) and the steps (`db/migrations`) the same on every PC | The blueprint archive |

The key point is that **PostgreSQL (the warehouse) is the same wherever it runs**; Docker and AWS differ only in "where and how it runs". On your PC it runs inside Docker, in production on AWS RDS, and both run the same PostgreSQL 17.

## Why use Docker?

There are two main ways to run PostgreSQL on your PC: install it directly on Ubuntu (`sudo apt install postgresql`), or run it inside Docker. This book uses Docker.

| | Installed directly (apt) | Inside Docker | AWS RDS (production) |
| --- | --- | --- | --- |
| PostgreSQL version | Whatever Ubuntu chose | The version in `compose.yaml` (`postgres:17`) | The version chosen on screen (17) |
| Where the settings live | Files scattered around the PC | One `compose.yaml`, kept in the repository | Settings in the AWS console |
| Making the same thing on another PC | Repeat the install and settings by hand | `git clone`, then `docker compose up -d db` | — |
| Starting over | Hard to remove | Remove with `docker compose down -v` and rebuild at once | Delete and rebuild (it costs money) |
| Backups and failures | Up to you | Up to you (Chapter 15) | Handled automatically by AWS |
| Best for | — | Development and practice on your PC | Customers' data |

There are five reasons to use Docker.

1. **You can match production's version.** Write `postgres:17` in `compose.yaml`, and both your PC and AWS RDS run PostgreSQL 17. With different versions, SQL that worked on your PC may fail in production
2. **The settings live in a file.** Which version, which password and which port are all written in `compose.yaml`, which is in the repository. On a new PC or a teammate's PC, `git clone` → `docker compose up -d db` makes the same thing. Nobody has to remember the steps
3. **It keeps the PC clean and is easy to rebuild.** PostgreSQL runs inside a box called a container and does not touch the PC's settings. Even if you break it while experimenting, `docker compose down -v` → `up` gets you back to a clean state
4. **Tools run in boxes too.** dbmate also runs in Docker, so the only thing to install on the PC is Docker
5. **Data is kept apart from the box.** The data lives in a volume, separate from the container (the box). For a minor PostgreSQL update, you replace only the box and keep using the data

On the other hand, **customers' data goes not into Docker but into AWS RDS**, because AWS takes care of daily backups, recovering from failures and updating PostgreSQL. The roles are split: Docker is "where you develop and experiment", RDS is "production".

## The setup now (on your PC, for development)

![The setup now (on your PC, for development)](images/en/db-local.svg)

On your own PC it works like this.

| Item | Where it is | What it does |
| --- | --- | --- |
| `~/apps/database` | A folder on the PC (the GitHub repository) | The blueprint and the steps. Only `.env` stays out of Git |
| Container `db` | Inside Docker | Keeps PostgreSQL 17 running |
| Volume `database_pgdata` | Inside Docker | The tables and data. Kept even when the container is rebuilt |
| Container `dbmate` | Inside Docker | Runs only when called, runs the changes, then disappears |
| DBeaver, psql | The PC | Connect to PostgreSQL at `localhost:5432` |

### What happens inside when you type a command

`docker compose up -d db` (Chapter 3):

1. Reads `compose.yaml`
2. The first time, fetches the PostgreSQL 17 **image** (the template for containers) from the internet
3. Makes the container `db` from the image and attaches the volume
4. Connects `127.0.0.1:5432` on the PC to port 5432 inside the container (**port mapping**)
5. PostgreSQL starts inside the container. The first time, it creates the database `farm` with the password in `.env`

`docker compose run --rm dbmate up` (Chapters 3 and 8):

1. Makes a dbmate container, just once
2. Shows the PC's `db/` folder inside the container as `/db`
3. dbmate connects to PostgreSQL by the name `db` (containers in the same `compose.yaml` can call each other by service name)
4. Runs the files in `db/migrations` that have not been run yet
5. When finished, removes the container (`--rm`). The tables and data stay in `db`'s volume

When DBeaver connects to `localhost:5432` (Chapter 4), Docker receives the traffic arriving at port 5432 on the PC and passes it to PostgreSQL inside the container. From DBeaver's point of view, it is just as if PostgreSQL were installed on the PC.

## The setup later (on AWS, in production)

![The setup later (on AWS, in production)](images/en/db-prod.svg)

Once customers start using it, it takes this shape (Chapter 14).

| Item | What it does |
| --- | --- |
| RDS for PostgreSQL 17 | Holds customers' data. The tables are made from the same files as on your PC. No direct connections from the internet |
| The receiving point (API) | Receives data over HTTPS from repellers, receivers and phone screens, checks it, then writes it to the database. Built later |
| Bastion | Connects to RDS over a safe path, only when you manage it (DBeaver, dbmate) |
| Secrets Manager | Keeps the database password. It is never written anywhere |

### Why devices do not connect straight to the database

Repellers and receivers could write straight to the database with SQL. In production, though, a **receiving point (API)** sits in between.

- **No password on the devices.** Devices sit in fields and on balconies, where they can be stolen or taken apart. If a database password were inside, every customer's data would be at risk
- **The database stays off the internet.** If port 5432 were open to the outside, password-guessing traffic would arrive from all over the world
- **Checks happen in one place.** "Which farm does this device belong to?", "Is the value sensible?", "Is this a re-send of the same thing (the upsert in Chapter 6)?" are all checked at the receiving point
- **Devices only need to send over HTTPS.** Even a Wi-Fi microcontroller (ESP32, Pico W) can do that

This book does not cover building the receiving point. Which AWS service to build it with (Lambda, App Runner and so on) will be decided at that time.

## How your PC and production relate

Your PC and production are **separate warehouses built from the same blueprint**.

| | On your PC (development) | On AWS (production) |
| --- | --- | --- |
| PostgreSQL | Docker's `postgres:17` | RDS for PostgreSQL 17 |
| How the tables are made | Run `db/migrations` with dbmate | Run **the same files** with dbmate |
| Data | Sample data (`db/seeds`) | Customers' real data |
| Password | `.env` (never in Git) | Secrets Manager |
| How you connect | `localhost:5432` | Bastion and port forwarding (`localhost:15432`), SSL |
| Backups | `pg_dump` yourself (Chapter 15) | Automated backups |
| Time zone setting | Japan time (`Asia/Tokyo`) | World standard time (UTC). Chapter 10 |

When you change tables, it is always this order.

1. Write a file in `db/migrations` on your PC (Chapter 8)
2. On your PC, run `up` → `rollback` → `up` to check it
3. Push to GitHub to keep a record
4. Run the same file on Neon (Chapter 13) or AWS (Chapter 14) with dbmate

Breaking something on your PC does nothing to production. Only what you have checked on your PC reaches production.

## Summary

- PostgreSQL is the same everywhere. It runs inside Docker on your PC and on AWS RDS in production
- Docker is used because it matches production's version, keeps settings in a file, keeps the PC clean and easy to rebuild, and runs tools in boxes too
- On your PC: container `db` (PostgreSQL), a volume (the data), container `dbmate` (runs changes), DBeaver (to look)
- In production, RDS is hidden from the internet, and devices and customers go through the receiving point (API)
- Table changes are checked on your PC, then the same files are run in production

## Exercises

```quiz
Q: What is the place where data is kept so that it survives rebuilding the container?
A: volume | a volume
E: In this book it is called database_pgdata. docker compose down -v deletes it.

Q: What is the name of the file describing what Docker runs and how?
A: compose.yaml | compose.yml
E: It holds PostgreSQL's version, password, port and where the data lives.

Q: How do containers in the same compose.yaml reach each other?
A: service name | by service name | the service name | name
E: dbmate connects to PostgreSQL by the name db.

Q: Which AWS service is production for customers' data?
A: RDS | Amazon RDS
E: AWS takes care of backups and updates. The Docker on your PC is for development and practice.

Q: In production, what sits between the devices and the database instead of a direct connection?
A: API | an API | the API | receiving point
E: No password goes on the devices, and the database stays off the internet.
```
