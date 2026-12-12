# 3. 手元に PostgreSQL を用意する

自分の PC（Ubuntu）の Docker の中で PostgreSQL を動かし、`database` のリポジトリの表を作って、試しのデータを入れます。Docker の基本は、Docker の教科書を見てください。

## 1. リポジトリを取ってくる

```bash
git clone https://github.com/makini-co/database.git ~/apps/database
cd ~/apps/database
```

`database` は非公開のリポジトリなので、GitHub にログインした状態（GitHub の教科書）で取ってきます。`ls` で `compose.yaml` と `db` が見えれば成功です。

## 2. Docker と DBeaver を入れる

```bash
sudo apt install docker.io docker-compose-v2
sudo usermod -aG docker $USER
sudo snap install dbeaver-ce --classic
```

| コマンド | すること |
| --- | --- |
| `sudo apt install docker.io docker-compose-v2` | Docker の本体と、`docker compose` を入れる |
| `sudo usermod -aG docker $USER` | 自分を `docker` のグループに入れる。`sudo` なしで `docker` を打てるようになる |
| `sudo snap install dbeaver-ce --classic` | 表を見る道具 DBeaver を入れる（4章）。`--classic` がないと断られる |

**グループは、ログインし直してから効きます。** 画面の右上（Wi-Fi・音量・電池のマーク）→ 電源のマーク →「ログアウト」で入り直すか、再起動します。入り直したら、確かめます。

```bash
docker compose version
```

```text
Docker Compose version 2.40.3+ds1-0ubuntu1
```

版の数は例です。`docker` のコマンドで `permission denied`（許可がない）と出たら、まだログインし直していません。

## 3. パスワードを決める

```bash
cp .env.example .env
```

`.env` を開いて、`POSTGRES_PASSWORD=ここを変える` を、自分で決めた文字にします。`.env` は `.gitignore` に入っているので、Git には入りません。パスワードは、チャットや README に書かないでください。

## 4. PostgreSQL を動かす

```bash
docker compose up -d db
docker compose ps
```

```text
NAME            IMAGE         COMMAND                   SERVICE   CREATED          STATUS                    PORTS
database-db-1   postgres:17   "docker-entrypoint.s…"   db        32 minutes ago   Up 32 minutes (healthy)   127.0.0.1:5432->5432/tcp
```

`STATUS` が `(healthy)` で、`PORTS` が `127.0.0.1:5432->5432/tcp` なら成功です。初めてのときは、PostgreSQL 17 のイメージのダウンロードで少しかかります。

- `127.0.0.1:5432` は「この PC の中からだけ、5432番でつなげる」という意味です。同じ Wi-Fi のほかの機械からは、つなげません
- `restart: unless-stopped` にしてあるので、PC を起動し直しても自動で動きます

## 5. 表を作る

```bash
docker compose run --rm dbmate up
```

```text
Applying: 20261201000001_common.sql
Applied: 20261201000001_common.sql in 7.450026ms
Applying: 20261201000002_cow.sql
Applied: 20261201000002_cow.sql in 4.714273ms
Applying: 20261201000003_soil.sql
Applied: 20261201000003_soil.sql in 1.251302ms
Applying: 20261201000004_crow.sql
Applied: 20261201000004_crow.sql in 4.42156ms
Applying: 20261207000001_crow_water.sql
Applied: 20261207000001_crow_water.sql in 9.064762ms
Applying: 20261207000002_cow_abortion.sql
Applied: 20261207000002_cow_abortion.sql in 881.076µs
Applying: 20261212000001_comments.sql
Applied: 20261212000001_comments.sql in 1.823604ms
```

**dbmate** は、`db/migrations` のファイルを、名前（日時）の順に流す道具です。どこまで流したかを、データベースの中の `schema_migrations` という表に記録するので、もう一度 `up` しても、流したものは飛ばします（8章）。

```bash
docker compose run --rm dbmate status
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

全部が `[X]` で、`Pending: 0`（まだ流していないものが0）なら成功です。

## 6. 試しのデータを入れる

```bash
docker compose exec -T db psql -U postgres -d farm < db/seeds/sample.sql
```

`db/seeds/sample.sql` は、作りもののデータです。カラス撃退器の2週間ぶん（見つけた回数が、日がたつと減る）と、牛3頭の1週間ぶんが入ります。何回流しても、同じ中身になります。

## 7. psql で中を見る

`psql` は、PostgreSQL についてくる、文字だけのクライアントです。

```bash
docker compose exec db psql -U postgres -d farm
```

`farm=#` と出たら、つながっています。`\dt` で表の一覧を出します。

```text
farm=# \dt
               List of relations
 Schema |       Name        | Type  |  Owner
--------+-------------------+-------+----------
 public | cow_alerts        | table | postgres
 public | cow_events        | table | postgres
 public | cow_hourly        | table | postgres
 public | crow_calibrations | table | postgres
 public | crow_detections   | table | postgres
 public | crow_events       | table | postgres
 public | crow_reports      | table | postgres
 public | crow_shots        | table | postgres
 public | devices           | table | postgres
 public | farm_members      | table | postgres
 public | farms             | table | postgres
 public | schema_migrations | table | postgres
 public | soil_readings     | table | postgres
 public | users             | table | postgres
(14 rows)
```

SQL も打てます。最後の `;` を忘れると、続きを待ったままになります。

```text
farm=# select count(*) from crow_detections;
 count
-------
   125
(1 row)
```

| psql のコマンド | すること |
| --- | --- |
| `\dt` | 表の一覧 |
| `\d 表の名前` | 表の列・型・決まり・索引 |
| `\x` | 結果を縦に並べる（列が多いとき） |
| `\q` | 終わる |

## できるもの

| もの | いつできるか | 中身 |
| --- | --- | --- |
| `.env` | 3 で自分で作る | パスワード。Git に入れない |
| ボリューム `database_pgdata` | 4 で初めて動かしたとき | データベースの中身（表とデータ）。`docker volume ls` で見える |
| 表 `schema_migrations` | 5 で初めて `dbmate up` したとき | どのファイルまで流したかの記録 |

## 止める・消す

| コマンド | すること |
| --- | --- |
| `docker compose stop` | 止める。データは残る |
| `docker compose up -d db` | また動かす |
| `docker compose down` | 止めて片付ける。データは残る（ボリュームは消えない） |
| `docker compose down -v` | **データも消える**。作り直したいときだけ |

## パスワードを変える

`.env` の `POSTGRES_PASSWORD` が使われるのは、**初めて動かして、ボリュームを作ったときだけ** です。あとから `.env` を書きかえても、データベースのパスワードは変わりません（dbmate だけが新しいパスワードでつなごうとして、断られます）。変えるときは、次の3か所を同じにします。

1. データベースのパスワードを変える

```bash
docker compose exec db psql -U postgres -d farm -c '\password postgres'
```

```text
Enter new password for user "postgres":
Enter it again:
```

新しいパスワードを2回打ちます。打った文字は画面に出ません。何も出ずにもとの画面に戻れば成功です。コンテナの中からつなぐときはパスワードを聞かれないので、前のパスワードを忘れていても変えられます。

2. `.env` の `POSTGRES_PASSWORD` を、同じ文字に書きかえる。dbmate と、一覧を作る `tools/data_list.py`（8章）は、これでつなぐ
3. DBeaver で、左の `farm` を選んで F4 を押す。「接続 "farm" 構成」の画面の「パスワード」を書きかえ、「テスト接続」で「接続済み」と出たら「OK」

最後に `docker compose run --rm dbmate status` を打って、`Pending: 0` が出れば、`.env` も合っています。

## うまくいかないとき

| 出たもの | 原因と直し方 |
| --- | --- |
| `docker` のコマンドで `permission denied` | `docker` のグループが、まだ効いていない。ログインし直す |
| `required variable POSTGRES_PASSWORD is missing a value: .env に POSTGRES_PASSWORD を書いてください` | `.env` がない。3 をする |
| `address already in use`（5432） | ほかの PostgreSQL が動いている。`sudo systemctl stop postgresql` で止めるか、`compose.yaml` の左の番号を `5433` などに変える |
| `dbmate` で `connection refused` | PostgreSQL がまだ起き上がっていない。`docker compose ps` で `(healthy)` になるまで待つ |
| `dbmate` で `password authentication failed for user "postgres"` | `.env` とデータベースのパスワードがちがう。「パスワードを変える」の 1 で変えたか、2 で同じ文字にしたか |

## まとめ

- `docker compose up -d db` で PostgreSQL を動かし、`docker compose run --rm dbmate up` で表を作る
- `dbmate status` が `Pending: 0` なら、表は全部そろっている
- パスワードは `.env` に置き、Git に入れない
- データはボリュームに残る。`down -v` だけはデータが消える

## 練習問題

```quiz
Q: PostgreSQL を後ろで動かすコマンドは何ですか（compose.yaml のあるフォルダで）。
A: docker compose up -d db | docker compose up -d
E: `docker compose ps` で `(healthy)` になれば、つなげます。

Q: dbmate で、まだ流していない表の変更を流すコマンドは何ですか。
A: docker compose run --rm dbmate up | dbmate up | up
E: 流したファイルは `schema_migrations` に記録され、次からは飛ばされます。

Q: パスワードを書いておく、Git に入れないファイルの名前は何ですか。
A: .env | env
E: `.env.example` を写して作ります。

Q: psql で、表の一覧を出すコマンドは何ですか。
A: \dt | dt
E: `\d 表の名前` で、1つの表の列や決まりを見られます。

Q: データも消えてしまう、片付けのコマンドは何ですか。
A: docker compose down -v | down -v
E: `-v` を付けると、データの入ったボリュームまで消えます。
```
