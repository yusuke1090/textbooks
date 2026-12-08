# 付録A. 出典

AWS の料金・設定は 2026年12月に調べたものです。作るときは、公式のページで今の内容を確かめてください。SQL の例と出力は、`database` のリポジトリの試しのデータ（`db/seeds/sample.sql`）で、PostgreSQL 17.12 を使って動かしたものです。

## PostgreSQL・道具

- [PostgreSQL 17 の文書](https://www.postgresql.org/docs/17/)（SQL・索引・ウィンドウ関数・行レベルセキュリティ・pg_dump）
- [dbmate](https://github.com/amacneil/dbmate)（マイグレーションの道具）
- [DBeaver](https://dbeaver.io/)（データベースを見る道具）
- [psql](https://www.postgresql.org/docs/17/app-psql.html)（`\copy`・`\set`・`\gset`・`-v`・`ON_ERROR_STOP`。11章）
- [pyserial](https://pyserial.readthedocs.io/)（Python から USB のポートを読む。11章の `crow_log.py`）
- [database のリポジトリ](https://github.com/maziwa-lab/database)（非公開）

## AWS

- [AWS Free Tier now offers $200 in credits and 6-month free plan](https://aws.amazon.com/about-aws/whats-new/2025/07/aws-free-tier-credits-month-free-plan)（2025年7月15日からの無料枠）
- [AWS Free Tier Terms](https://aws.amazon.com/free/terms)
- [Amazon RDS Free Tier](https://aws.amazon.com/rds/free)
- [Using SSL with a PostgreSQL DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/PostgreSQL.Concepts.General.SSL.html)（`rds.force_ssl` は PostgreSQL 15 以上で最初から 1）
- [Amazon RDS ユーザーガイド](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/)（作成・バックアップ・停止・パラメータグループ）
- [Session Manager のポート転送](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-start.html)（`AWS-StartPortForwardingSessionToRemoteHost`）
- [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
