# 12. 守る（ロール・権限・行レベルセキュリティ）

お客さんのデータを1つのデータベースに入れるので、「だれが、どの表の、どの行を、読めて書けるか」を決めておくことが大事です。PostgreSQL の **ロール**・**権限**・**行レベルセキュリティ（RLS）** で守ります。手元の今は、全部を扱える `postgres` だけで使っています。AWS に出す前に、この章の形で作ります（`database` の README の段階5）。

## ロール：データベースを使う人や機器

**ロール** は、データベースにつなぐ人や機器の名前です。`postgres` は何でもできるロールで、機器やアプリに渡してはいけません。

| ロール | 使う人・もの | できること |
| --- | --- | --- |
| `postgres`（管理者） | 自分（表を作る・直す） | 何でも |
| 機器ごとのロール | 撃退器・受信機 | 決めた表に、書くだけ |
| アプリのロール | スマホの画面 | 自分の牧場の行を、読む・決めた表に書く |

## 権限：表ごとに、できることを決める

撃退器のロールを作り、見つけたもの・水を出したこと・出来事を **書くことだけ** を許します。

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

| SQL | 意味 |
| --- | --- |
| `create role 名前 login password '…'` | つなげるロールを作る |
| `grant insert on 表 to ロール` | その表に書くことを許す。読むのは `select`、変えるのは `update` |
| `revoke … from ロール` | 許したことを取り消す |
| `set role 名前` | 試しに、そのロールになってみる（`reset role` で戻る） |

書くこと（`insert`）は通り、読むこと（`select`）は `permission denied`（許可がない）で断られました。撃退器のパスワードがもれても、ほかの牧場のデータを読まれることはありません。

- 1つの機器に、1つのロール。止めたい機器だけ、ロールを止められる
- 許すのは、いるものだけ（いちばん少ない権限）
- パスワードは機器の中の設定ファイルに置き、Git には入れない

## 行レベルセキュリティ：自分の牧場の行だけ

権限は「表ごと」です。「同じ表の中で、自分の牧場の行だけ」を決めるのが、**行レベルセキュリティ**（Row Level Security、RLS）です。

試しに、別の牧場の観察を1行入れて、アプリのロールからは自分の牧場の行しか見えないようにします。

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

| ところ | 意味 |
| --- | --- |
| `enable row level security` | この表で、行ごとの決まりを使う |
| `create policy … using (…)` | 見てよい行の条件。合わない行は、ないことになる |
| `current_setting('app.farm_id')` | つないだアプリが、最初に `set app.farm_id = …` で知らせた牧場の番号 |

別の牧場として見ると1行、試しの牧場として見ると14行、管理者（`postgres`）には全部の15行が見えます。アプリのコードで `where farm_id = …` を書き忘れても、ほかの牧場の行は返りません。

- 表の持ち主（ここでは `postgres`）には、RLS は効きません。アプリや機器には、表の持ち主ではないロールを使います
- `using` は読む行、`with check` は書いてよい行の条件です
- 本当に作るときは、8章のやり方でファイルにして流し、「ほかの牧場が見えない・書けない」ことを確かめる SQL を `checks/` に置きます

## つなぐ口をしぼる

- 手元の Docker は `127.0.0.1:5432`（この PC の中からだけ）
- AWS では、データベースをインターネットに出さず、つないでよい相手だけを開ける（14章）
- AWS につなぐときは、通り道を暗号にする（SSL）。RDS の PostgreSQL 15 以上は、SSL でないつなぎ方を最初から断る

## まとめ

- ロールは、つなぐ人や機器。機器ごとに作り、`postgres` は渡さない
- `grant` で、表ごとに読む・書くを許す。いるものだけ
- 行レベルセキュリティで、同じ表の中の自分の牧場の行だけにする。表の持ち主には効かない
- つなぐ口をしぼり、AWS では SSL を使う

## 練習問題

```quiz
Q: 表に書くことを許す SQL の最初の言葉は何ですか。
A: grant | GRANT
E: grant insert on 表 to ロール。取り消すのは revoke です。

Q: 同じ表の中で、見てよい行を決めるしくみを何といいますか。
A: 行レベルセキュリティ | RLS | Row Level Security | row level security
E: create policy で、見てよい行の条件を書きます。

Q: 行レベルセキュリティが効かないのは、表の何ですか。
A: 持ち主 | owner | 所有者
E: アプリや機器には、表の持ち主ではないロールを使います。

Q: 許すのは、いるものだけにする考え方を何といいますか。
A: いちばん少ない権限 | 最小権限 | least privilege | 最小権限の原則
E: 撃退器には、書くことだけを許しました。
```
