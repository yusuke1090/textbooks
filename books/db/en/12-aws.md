# 13. Running it on AWS (RDS)

Once customers start using it, the database should live not on your own PC but somewhere that is always running and hard to break. In this chapter you learn to create the same tables as on your PC in **RDS for PostgreSQL** on AWS (Amazon Web Services). For network words (VPC, subnets and so on), see also the network textbook.

AWS's screens and prices change often. What is written here was checked in December 2026. When you build it, follow AWS's official pages as well (Appendix A).

## What is RDS?

RDS is an AWS service that runs databases such as PostgreSQL for you.

| Docker on your PC | RDS |
| --- | --- |
| Stops when you close the PC | Always running |
| You take backups yourself (Chapter 14) | Taken automatically every day; you can go back to any moment within the days you choose |
| You update versions yourself | Minor updates can happen automatically in a time window you choose |
| Costs nothing | Costs money for the running time and size |

PostgreSQL itself is the same, so the files in `db/migrations` run as they are.

## Decide these first

### Money

- Since 15 July 2025, new accounts get a free tier in the form of "credits": 100 dollars when the account is made, and up to 100 dollars more for trying certain things (such as creating an RDS database)
- The free plan ends six months after the account is made, or when the credits run out
- First, set up **AWS Budgets** to email you when a month looks like going over a set amount. Stop or delete RDS you are not using (end of this chapter)

### Protecting the account

- Give the user tied to the sign-up email address (the root user) two-factor authentication (MFA), and do not use it day to day
- Do everyday work as your own user, created with IAM Identity Center or similar

### Where to put it

Use the **Tokyo region (ap-northeast-1)**. It is close to Japanese customers and devices, and keeps the data in Japan.

![How it looks on AWS](images/en/db-aws.svg)

## Creating PostgreSQL in RDS

Open "RDS" in the AWS console, and from "Create database" choose the following.

| Item | Choice | Why |
| --- | --- | --- |
| Creation method | Standard create | See and decide every item |
| Engine | PostgreSQL, version **17** | Match the Docker on your PC (`postgres:17`) |
| Template | Free tier, or Dev/Test | Keep it small while testing |
| DB instance identifier | `farm-db` | Its name inside AWS |
| Credentials | **Managed in AWS Secrets Manager** | AWS makes the password and keeps it. You never write it anywhere |
| Instance class | Something small such as `db.t4g.micro` | Small while testing; you can make it bigger later |
| Storage | General purpose SSD (gp3), 20 GiB | You can add more when it runs short |
| Public access | **No** | Nobody can connect directly from the internet |
| VPC security group | Create new | Decide later who may connect |
| Initial database name | `farm` | The same name as on your PC |
| Automated backups | On. Retention such as 7 days (1–35 days) | You can go back to any moment in that period |
| Encryption | On | Encrypts what is on the disk |
| Deletion protection | On | Prevents deleting it by mistake |

After you press "Create database", the status becomes "Available" in about ten minutes. Note the **endpoint** under "Connectivity & security" (a name like `farm-db.xxxx.ap-northeast-1.rds.amazonaws.com`). You can see the password in the Secrets Manager screen.

## Connecting from your PC

With public access set to "No", you cannot connect directly from your PC. Put a small **bastion** (an EC2 server) inside the VPC, and use **Session Manager port forwarding** to connect a port on your PC to the RDS port. The bastion does not need any port open to the internet.

What you need:

- A bastion EC2 (small), with the `AmazonSSMManagedInstanceCore` permission (an IAM role)
- In the RDS security group, allow **only port 5432, and only from the bastion's security group**
- On your PC, install the AWS CLI and the Session Manager plugin, and log in as your own user

Connect (keep this terminal open while connected):

```bash
aws ssm start-session --target i-0123456789abcdef0 \
  --document-name AWS-StartPortForwardingSessionToRemoteHost \
  --parameters host=farm-db.xxxx.ap-northeast-1.rds.amazonaws.com,portNumber=5432,localPortNumber=15432
```

Use the bastion's ID for `i-0123…` and the endpoint you noted for `host=`. When `Waiting for connections...` appears, port `15432` on your PC is connected to RDS. It uses a different number so it does not clash with the Docker on your PC (5432).

### From DBeaver

Create a new connection as in Chapter 4, changing only these.

| Field | What to enter |
| --- | --- |
| Host, port | `localhost`, `15432` |
| Database | `farm` |
| Username, password | The ones stored in Secrets Manager |
| Connection name | A name you can tell apart from the local `farm`, such as `farm-aws` |
| SSL | Top right, "+ SSH, SSL, ..." → "SSL" adds the tab; set "SSL mode" to `require` |

RDS PostgreSQL 15 and later refuses connections without SSL from the start (`rds.force_ssl` is 1).

## Running the table changes

Run the `db/migrations` you checked on your PC on AWS with the same dbmate. In the `database` folder, create a settings file for AWS, `.env.aws` (files starting with `.env.` never go into Git).

```text
DATABASE_URL=postgres://postgres:password@127.0.0.1:15432/farm?sslmode=require
```

With port forwarding still connected, run it in another terminal.

```bash
cd ~/apps/database
docker run --rm --network host --env-file .env.aws -v "$PWD/db:/db" ghcr.io/amacneil/dbmate:2 \
  --migrations-dir /db/migrations --no-dump-schema status
```

Change `status` to `up` to run them. The output looks the same as in Chapter 3, and when it reaches `Pending: 0`, the same tables as on your PC are in place.

- `--network host` lets Docker connect to port `15432` on your PC
- Before running anything on an AWS database holding real data, check `up` → `rollback` → `up` on your PC (Chapter 8)

## The time zone setting

RDS's time zone setting (`timezone`) starts in the world standard time (UTC). Write SQL that cuts by Japanese dates with `at time zone 'Asia/Tokyo'`, as in Chapter 10. To make the whole database use Japan time, set `timezone` to `Asia/Tokyo` in an RDS "parameter group".

## Stopping and deleting

| Action | What happens |
| --- | --- |
| Stop it for a while | Charges for running time stop (disk charges continue). **It starts again by itself after 7 days** |
| Delete it | Turn off deletion protection first. Take a "final snapshot" so you can restore it later |
| The bastion EC2 | Stop it when not in use; delete it when no longer needed |

When you finish testing, delete RDS and the bastion, and check AWS Budgets that the amount is not growing.

## Before putting customers' data in

- Build the row level security from Chapter 12 and check that "other farms cannot be seen or written"
- Use roles with limited privileges for devices and apps, not `postgres`
- Practise restoring an automated backup under another name once (Chapter 14)

## Summary

- RDS runs PostgreSQL for you on AWS and takes backups. Tables are created from the same files as on your PC
- Tokyo region, PostgreSQL 17, no public access, Secrets Manager, deletion protection
- From your PC, connect through a bastion with Session Manager port forwarding, and use SSL
- Set up budget alerts, and stop or delete what you are not using. A stopped instance restarts after 7 days

## Exercises

```quiz
Q: What is the name of the AWS service that runs PostgreSQL and other databases for you?
A: RDS | Amazon RDS
E: AWS takes backups and makes minor updates automatically.

Q: What is the name (code) of the Tokyo region?
A: ap-northeast-1
E: It is close to Japanese customers and devices, and keeps the data in Japan.

Q: To stop anyone connecting to the RDS database directly from the internet, what do you set public access to?
A: no | No | off
E: From your PC, connect through a bastion and port forwarding.

Q: After how many days does a stopped RDS instance start again by itself?
A: 7 | seven | 7 days
E: If you are not using it, take a final snapshot and delete it.

Q: In RDS PostgreSQL 15 and later, what is the setting that refuses connections without SSL?
A: rds.force_ssl | force_ssl
E: It is 1 (refuse) from the start. DBeaver and dbmate connect with SSL.
```
