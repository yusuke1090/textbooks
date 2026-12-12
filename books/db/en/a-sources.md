# Appendix A. Sources

Neon and AWS prices and settings were checked in December 2026. When you build anything, check the current details on the official pages. The SQL examples and outputs were run on PostgreSQL 17.12 with the sample data of the `database` repository (`db/seeds/sample.sql`).

## PostgreSQL and tools

- [PostgreSQL 17 documentation](https://www.postgresql.org/docs/17/) (SQL, indexes, window functions, row level security, pg_dump)
- [dbmate](https://github.com/amacneil/dbmate) (the migration tool)
- [DBeaver](https://dbeaver.io/) (the tool for looking at databases)
- [psql](https://www.postgresql.org/docs/17/app-psql.html) (`\copy`, `\set`, `\gset`, `-v`, `ON_ERROR_STOP`; Chapter 11)
- [pyserial](https://pyserial.readthedocs.io/) (reading a USB port from Python; `crow_log.py` in Chapter 11)
- [The database repository](https://github.com/makini-co/database) (private)

## Neon

- [Neon Plans](https://neon.com/docs/introduction/plans) (the free limits, and what happens when you go over. Chapter 13)
- [Regions](https://neon.com/docs/introduction/regions) (where you can put it. No Tokyo)
- [Connect from any application](https://neon.com/docs/connect/connect-from-any-app) (the Connect dialog, Connection pooling)
- [Connect a GUI application](https://neon.com/docs/connect/connect-postgres-gui) (DBeaver, keep-alive)
- [Scale to zero](https://neon.com/docs/introduction/scale-to-zero) (stops after 5 minutes)
- [Manage roles](https://neon.com/docs/manage/roles), [Manage databases](https://neon.com/docs/manage/databases) (`neondb_owner`, `neondb`)

## AWS

- [AWS Free Tier now offers $200 in credits and 6-month free plan](https://aws.amazon.com/about-aws/whats-new/2025/07/aws-free-tier-credits-month-free-plan) (the free tier from 15 July 2025)
- [AWS Free Tier Terms](https://aws.amazon.com/free/terms)
- [Amazon RDS Free Tier](https://aws.amazon.com/rds/free)
- [Using SSL with a PostgreSQL DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/PostgreSQL.Concepts.General.SSL.html) (`rds.force_ssl` is 1 from the start in PostgreSQL 15 and later)
- [Amazon RDS User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/) (creating, backups, stopping, parameter groups)
- [Session Manager port forwarding](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-start.html) (`AWS-StartPortForwardingSessionToRemoteHost`)
- [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
