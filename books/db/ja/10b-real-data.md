# 11. 本物のデータを入れる

ここまでは、試しのデータで練習してきました。この章では、手元の PostgreSQL（3章）に会社の本物のデータを入れます。入れるのは、カラス撃退器の記録と、人が書く記録（分娩・妊娠など）です。入れたら、DBeaver で牛ごと・日ごとに見られるようにします。

## 何を、どこに置くか

| データ | まず残す所（PC） | 入れる表 |
| --- | --- | --- |
| 撃退器が USB で送る行 | `~/farm-data/crow/日付.csv`（3 で、プログラムが毎日作る） | `crow_detections`・`crow_shots`・`crow_events` |
| 牛の出来事（分娩・授精・妊娠鑑定など） | `~/farm-data/cow_events.csv`（人が書く） | `cow_events` |
| カラスの観察（来た数・被害） | `~/farm-data/crow_reports.csv`（人が書く） | `crow_reports` |
| 首輪0号の microSD の記録 | `~/farm-data/collar/` | 入れない（この章の最後） |

- `~/farm-data` は、リポジトリの外のフォルダです。本物のデータを Git に入れないためです
- PC がこわれるとなくなるので、14章のバックアップのときに、このフォルダも USB メモリなどに写します
- 入れるための SQL は、リポジトリの `db/load/` にあります。撃退器の記録を残すプログラムは `tools/crow_log.py` です

## 1. 試しのデータを消す

本物と試しのデータがまざると、数がおかしくなります。3章の psql（`docker compose exec db psql -U postgres -d farm`）か、DBeaver の SQL エディタで打ちます。

```sql
delete from farms where id = '00000000-0000-0000-0000-000000000001';
delete from users where id = '00000000-0000-0000-0000-000000000101';
select count(*) from farms;
```

```text
DELETE 1
DELETE 1
 count
-------
     0
```

牧場を消すと、`on delete cascade`（7章）で、その牧場の機器・撃退器の記録・牛の記録もいっしょに消えます。`count` が `0` なら成功です。

また練習したくなったら、3章の `sample.sql` を流せば戻ります。練習が終わったら、もう一度この2行で消します。

## 2. 自分の牧場と撃退器を登録する

```sql
insert into farms (name) values ('自分の牧場') returning id;
```

```text
                  id
--------------------------------------
 65eab984-a72d-49c8-b91b-af70b35c71dc
```

出てきた番号が **牧場の番号** です。書き留めます（番号は毎回ちがいます）。次の `'牧場の番号'` を、この番号にして打ちます。

```sql
insert into devices (farm_id, kind, name) values ('牧場の番号', 'crow_repeller', '撃退器1号') returning id;
```

```text
                  id
--------------------------------------
 ed6f81d3-d73a-41e6-8db0-7c542c7fe743
```

これが **撃退器の番号** です。2つの番号は、あとで `select id, name from farms;`・`select id, name from devices;` で、いつでも見られます。

| 出たもの | 原因と直し方 |
| --- | --- |
| `invalid input syntax for type uuid` | `'牧場の番号'` を、書き留めた番号にしていない |
| `violates foreign key constraint "devices_farm_id_fkey"` | 牧場の番号がちがう。`select id, name from farms;` で見直す |

## 3. 撃退器の記録をファイルに残す

撃退器（ピコの付録H）は、見つけたことや水を出したことを、USB で1行ずつ送ります。ピコには時計がないので、**PC が受け取った時刻を付けて**、ファイルに残します。撃退器のそばに PC（ラズパイでもよい）を置き、USB でつなぎます。

### 1回だけ：入れる

```bash
sudo apt install python3-serial
sudo usermod -aG dialout $USER
```

| コマンド | すること |
| --- | --- |
| `sudo apt install python3-serial` | Python から USB のポートを読む部品（pyserial）を入れる |
| `sudo usermod -aG dialout $USER` | 自分を `dialout` のグループに入れる。USB のポート（`/dev/ttyACM0`）を読めるようになる |

グループは、3章の `docker` と同じで、**ログインし直してから** 効きます。

### 動かす

撃退器を手すりに付け、AC アダプターをつないでから（付録H）、PC で次を打ちます。**そのあとで** 撃退器の USB を PC に差します。

```bash
cd ~/apps/database
python3 tools/crow_log.py
```

```text
/dev/ttyACM0 を待つ。記録は ~/farm-data/crow/
つながっていない: [Errno 2] could not open port /dev/ttyACM0: [Errno 2] No such file or directory: '/dev/ttyACM0'
つながった
06:12:03.352 other     合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る
g を送った（見張りを始める）
06:12:03.353 other     見張りを始める
06:15:41.653 crow      カラス x 150 y 90 確かさ 74
06:15:42.402 other     追う 左右 83 上下 94（ずれ x 52 y -31）
06:15:43.057 shot      水を出す 左右 80 上下 95
```

- 2行めは、USB を差す前なので出ます。差すと `つながった` になります
- ピコは、PC につながっている間は、ひとりでに見張りを始めません（付録H）。このプログラムは、ピコが起きるたびに `g` を送って見張らせます。**USB を差すと水が出るようになるので、机の上ではなく、手すりに付けてから動かします**
- 真ん中の列が行の種類です。`crow`（AI カメラのカラス）・`shot`（水を出した）・`restarted`（固まってやり直した）・`other`（そのほか）
- USB が抜けても、ピコがやり直しても、止まらずにつながり直すのを待ちます。止めるのは Ctrl + C です
- ターミナルは開いたままにします。PC が眠ると止まるので、Ubuntu の「設定」→「電源」で、自動でサスペンドしないようにします

その日の最初の行が来たときに、`~/farm-data/crow/2026-12-08.csv` のような、日付の名前のファイルができます。中は次の形です。

```text
at,kind,x,y,score,pan,tilt,line
2026-12-08T06:15:41.653+09:00,crow,150,90,74,,,カラス x 150 y 90 確かさ 74
2026-12-08T06:15:43.057+09:00,shot,,,,80,95,水を出す 左右 80 上下 95
```

| 出たもの | 原因と直し方 |
| --- | --- |
| `No such file or directory: '/dev/ttyACM0'` のまま | USB が差さっていない。差しても変わらないときは、`ls /dev/ttyACM*` で名前を見て、`python3 tools/crow_log.py /dev/ttyACM1` のように付ける |
| `Permission denied: '/dev/ttyACM0'` | `dialout` のグループが、まだ効いていない。ログインし直す |
| `No module named 'serial'` | `python3-serial` を入れていない。venv の Python で動かしているときは、`/usr/bin/python3 tools/crow_log.py` で動かす |
| 行が途中で切れる・ときどき来ない | VS Code の Serial Monitor も同じポートを開いている。Serial Monitor を閉じる |

## 4. 記録を表に入れる

PC のファイルを、PostgreSQL の表に入れます。週に1回など、まとめて入れれば十分です。

```bash
cd ~/apps/database
docker compose cp ~/farm-data/crow db:/tmp/
docker compose exec -T db psql -U postgres -d farm -v ON_ERROR_STOP=1 -v dev=撃退器の番号 < db/load/crow.sql
```

| ところ | 意味 |
| --- | --- |
| `docker compose cp ~/farm-data/crow db:/tmp/` | PC のフォルダを、コンテナ `db` の中の `/tmp/crow` に写す。コンテナの中からは、PC のファイルが見えないため |
| `-v ON_ERROR_STOP=1` | エラーが出たら、そこで止める |
| `-v dev=撃退器の番号` | 2 で書き留めた撃退器の番号。SQL の中の `:'dev'` に入る |
| `< db/load/crow.sql` | 入れるための SQL のファイルを読ませる |

```text
BEGIN
CREATE TABLE
COPY 11
INSERT 0 4
INSERT 0 2
INSERT 0 1
COMMIT
```

`COPY 11` は、ファイルの行の数（列の名前の行は除く）です。そのあとの `INSERT 0 ○` の ○ が、表に足した行の数で、上から「見つけたもの」「水を出したこと」「やり直したこと」です。最後に `COMMIT` と出れば成功です。

### もう一度流しても増えない

同じ2行を、もう一度打ちます。

```text
BEGIN
CREATE TABLE
COPY 11
INSERT 0 0
INSERT 0 0
INSERT 0 0
COMMIT
```

もう入っている行（同じ撃退器の、同じ時刻の行）は飛ばすので、足した行は `0` です。ファイルは毎日増えていきますが、**いつも全部を写して、全部を流せば** よく、どこまで入れたかを覚えておく必要はありません。

### SQL の中身

`db/load/crow.sql` は、全体を `begin;` と `commit;` ではさんでいます（6章）。途中でエラーが出ると、何も入りません。

```sql
-- 水を出す長さ（ミリ秒）。ピコのプログラムの SHOT_MS と同じにする
\set ms 1500
-- 水道なら tap、タンク（ペットボトルとポンプ）なら tank
\set water tank

begin;

-- 撃退器の牧場を farm_id に入れる。番号がちがうと「no rows returned for \gset」で止まる
select farm_id from devices where id = :'dev' and kind = 'crow_repeller' \gset

-- ファイルを全部読む（tail -n +2 で、ファイルごとの1行めの列の名前を飛ばす）
create temp table log (at timestamptz, kind text, x smallint, y smallint, score smallint,
                       pan smallint, tilt smallint, line text);
\copy log from program 'tail -q -n +2 /tmp/crow/*.csv' with csv

-- 見つけたもの（動いた所は motion、AI カメラのカラスは crow）
insert into crow_detections (farm_id, device_id, detected_at, method, target, x, y, score)
select :'farm_id', :'dev', at, case kind when 'crow' then 'ai' else 'motion' end, kind, x, y, score
from log
where kind in ('motion', 'crow')
  and not exists (select 1 from crow_detections d where d.device_id = :'dev' and d.detected_at = log.at);

-- 水を出したこと。きっかけは、5秒前までの一番新しい見つけたもの
insert into crow_shots (farm_id, device_id, shot_at, pan, tilt, duration_ms, reason, detection_id, water)
select :'farm_id', :'dev', at, pan, tilt, :ms, 'auto',
       (select d.id from crow_detections d
        where d.device_id = :'dev' and d.detected_at between log.at - interval '5 seconds' and log.at
        order by d.detected_at desc limit 1),
       :'water'
from log
where kind = 'shot'
  and not exists (select 1 from crow_shots s where s.device_id = :'dev' and s.shot_at = log.at);

-- 固まって、やり直したこと
insert into crow_events (farm_id, device_id, happened_at, kind)
select :'farm_id', :'dev', at, 'restarted'
from log
where kind = 'restarted'
  and not exists (select 1 from crow_events e where e.device_id = :'dev' and e.happened_at = log.at);

commit;
```

| 書き方 | 意味 |
| --- | --- |
| `\set ms 1500` | psql の変数 `ms` を決める。SQL の中の `:ms` が `1500` になる。`\set` の行の後ろにはコメントを書けない（コメントまで値になる） |
| `:'dev'` | 変数を `'…'` でかこんで入れる。`-v dev=…` を付け忘れると `syntax error at or near ":"` |
| `\gset` | 結果の列（`farm_id`）を、同じ名前の変数にする |
| `create temp table` | この接続のあいだだけの表（9章）。ファイルをいったんここに読む |
| `\copy … from program '…'` | コマンドの出力を表に読む。`\copy … from 'ファイル'` なら1つのファイル |
| `not exists (…)` | かっこの中の行が1つもないときだけ、という条件。もう入っている行を飛ばす |

ピコの `SHOT_MS` を変えたときや、水道とタンクを替えたときは、上の2行の `\set` を直します。

### 入ったかを見る

```sql
select date(d.detected_at at time zone 'Asia/Tokyo') as day, count(*) as found, count(s.id) as shot
from crow_detections as d left join crow_shots as s on s.detection_id = d.id
group by 1 order by 1;
```

```text
    day     | found | shot
------------+-------+------
 2026-12-08 |     4 |    2
```

日ごとの、見つけた回数と水を出した回数です（5章の `left join`、10章の日本の時刻で区切る）。

| 出たもの | 原因と直し方 |
| --- | --- |
| `no rows returned for \gset` | 撃退器の番号がちがう。`select id, name from devices;` で見直す |
| `syntax error at or near ":"` | `-v dev=…` を付け忘れた |
| `cannot open '/tmp/crow/*.csv'` | `docker compose cp` を忘れた。コンテナを作り直すと `/tmp` は空になるので、毎回写す |

## 5. 人が書く記録を入れる

### 牛の出来事

分娩・授精・妊娠鑑定などの記録は、首輪の判定や、分娩の兆しを探すときの **答え** になります（README の「機械学習に使うデータ」）。Google スプレッドシート（牛舎でもスマホで書ける）に、1回の出来事を1行で書きます。

```text
牛,日時,出来事,結果,メモ
12,2026-12-01 09:30,授精,,
12,2026-12-29 10:00,妊娠鑑定,あり,
7,2026-12-05 04:10,分娩,介助なし,分娩カメラで見た
```

| 列 | 書くもの |
| --- | --- |
| 牛 | 牛の番号（数だけ）。首輪の `COW_ID` と同じ番号 |
| 日時 | `2026-12-05 04:10` か `2026/12/5 4:10`。日本の時刻として読む |
| 出来事 | `発情`・`授精`・`妊娠鑑定`・`分娩`・`流産`・`病気`・`治療` のどれか |
| 結果 | 妊娠鑑定は `あり`・`なし`、分娩は `介助あり`・`介助なし`、病気は病名（`乳房炎` など） |
| メモ | だれが見たか、分娩カメラで見たか、など |

1行めは列の名前です。PC のブラウザで開き、「ファイル」→「ダウンロード」→「カンマ区切り形式（.csv）」で CSV にします。ダウンロードしたファイルを、`~/farm-data/cow_events.csv` に名前を変えて置きます。

LibreOffice Calc で書くときは、ファイルの種類を「テキスト CSV」にして保存します。文字コードを聞かれたら「Unicode (UTF-8)」、区切りは「,」にします。

```bash
cd ~/apps/database
docker compose cp ~/farm-data/cow_events.csv db:/tmp/
docker compose exec -T db psql -U postgres -d farm -v ON_ERROR_STOP=1 -v farm=牧場の番号 < db/load/cow_events.sql
```

```text
SET
BEGIN
CREATE TABLE
COPY 3
INSERT 0 3
COMMIT
```

`INSERT 0 3` で、3行が入りました。4 と同じで、もう一度流しても `INSERT 0 0` になります（同じ牛の、同じ日時の、同じ出来事は飛ばす）。ファイルには、行を足していくだけでかまいません。

`db/load/cow_events.sql` は、出来事の日本語を、表の言葉（`分娩` → `calving` など）に変えて入れます。

```sql
select :'farm', t.cow_no, k.kind, t.at, t.result, t.note
from t left join (values ('発情', 'estrus_seen'), ('授精', 'insemination'), ('妊娠鑑定', 'pregnancy_check'),
                         ('分娩', 'calving'), ('流産', 'abortion'), ('病気', 'illness'), ('治療', 'treatment')) as k (what, kind)
       on k.what = t.what
```

`values (…), (…)` は、その場で作る小さな表です。知らない言葉は `k.kind` が空（`null`）になり、`kind` は空にできないので、エラーで止まります。

- 入れたあとで直したいときは、ファイルを直して流し直しても変わりません（日時や出来事を変えると、別の行として足されます）。DBeaver で、手動コミットにしてから直します（4章）

| 出たもの | 原因と直し方 |
| --- | --- |
| `null value in column "kind"` | 出来事の言葉がちがう（`ぶんべん`、`分べん` など）。上の7つのどれかにする |
| `invalid input syntax for type timestamp with time zone: "12月6日"` | 日時の形がちがう。`2026-12-06 04:10` の形にする。`line 2` は、ファイルの2行め |
| `invalid input syntax for type integer: "3番"` | 牛の番号に文字が入っている。数だけにする |
| `invalid byte sequence for encoding "UTF8"` | 文字コードが UTF-8 でない（Shift-JIS など）。UTF-8 で保存し直す |
| `/tmp/cow_events.csv: No such file or directory` | `docker compose cp` を忘れた |
| `violates foreign key constraint "cow_events_farm_id_fkey"` | 牧場の番号がちがう |

### カラスの観察

撃退器の効き目をくらべるための、人が見た数です（5章の「撃退器の効き目を見る」）。1日1行で `~/farm-data/crow_reports.csv` に書きます。

```text
日付,カラスの数,被害,メモ
2026-12-06,8,えさの袋をつつかれた,
2026-12-07,5,,雨
```

```bash
docker compose cp ~/farm-data/crow_reports.csv db:/tmp/
docker compose exec -T db psql -U postgres -d farm -v ON_ERROR_STOP=1 -v farm=牧場の番号 < db/load/crow_reports.sql
```

`INSERT 0 2` と出れば成功です。もう入っている日は飛ばします。

## 6. 牛ごと・日ごとに見る

DBeaver の SQL エディタ（4章）で打ちます。

```sql
select cow_no, occurred_at, kind, result, note from cow_events order by cow_no, occurred_at;
```

```text
 cow_no |      occurred_at       |      kind       |  result  |       note
--------+------------------------+-----------------+----------+------------------
      7 | 2026-12-05 04:10:00+09 | calving         | 介助なし | 分娩カメラで見た
     12 | 2026-12-01 09:30:00+09 | insemination    |          |
     12 | 2026-12-29 10:00:00+09 | pregnancy_check | あり     |
```

撃退器の日ごとの数は、4 の「入ったかを見る」の SQL です。よく見る SQL は、10章のビューにして、8章のやり方でファイルにしておくと、毎回打たずにすみます。

## 首輪0号の記録は入れない

首輪0号の microSD の記録（`LOG001.CSV` など）は、データベースに入れず、ファイルのまま `~/farm-data/collar/` に置きます。

- 1秒に25回の記録で、1頭1日に約216万行・約100MB になる
- 時刻が「電源を入れてからのミリ秒」で、そのままでは日時がわからない
- 使うのは行動判定のモデルを作るときだけで、cow-monitor の `make_features.py` がファイルを直接読む

答えになる分娩・妊娠の記録は、5 で `cow_events` に入れます。microSD のファイルは、牛の番号と付けた日がわかる名前（`cow12-2026-12-01-LOG001.CSV` など）にして置くと、あとで記録と合わせやすくなります。

## ふだんの流れ

| いつ | すること |
| --- | --- |
| いつも | `crow_log.py` のターミナルが動いているか見る |
| 出来事があった日 | `cow_events.csv`・`crow_reports.csv` に1行足す |
| 週に1回 | 4・5 の `docker compose cp` と `psql` を流す。そのあと14章のバックアップ |

## まとめ

- 本物を入れる前に、試しのデータを消し、自分の牧場と撃退器を登録する
- 撃退器の行は、`tools/crow_log.py` が PC の時刻を付けて、日ごとの CSV に残す
- CSV は、`docker compose cp` でコンテナに写し、`db/load/` の SQL で表に入れる。もう入っている行は飛ばすので、何回流してもよい
- エラーが出たら、何も入らない（`begin`・`commit` と `ON_ERROR_STOP`）
- 首輪0号の生データは、ファイルのまま置く

## 練習問題

```quiz
Q: PC のファイルを、動いているコンテナの中に写すコマンドは何ですか（compose.yaml のあるフォルダで）。
A: docker compose cp
E: コンテナの中からは、PC のファイルが見えません。docker compose cp ~/farm-data/crow db:/tmp/ のように写します。

Q: psql で、エラーが出たらそこで止めるために、-v で付ける設定は何ですか。
A: ON_ERROR_STOP=1 | ON_ERROR_STOP
E: 全体が begin と commit の間にあるので、止まると何も入りません。

Q: 同じファイルを2回流したとき、2回めの INSERT 0 のあとに出る数はいくつですか。
A: 0
E: もう入っている行は not exists で飛ばします。

Q: ピコには時計がありません。撃退器の記録の時刻は、どこで付けますか。
A: PC | パソコン | ラズパイ
E: crow_log.py が、受け取ったときの PC の時刻を付けて CSV に残します。

Q: 首輪0号の microSD の生データは、データベースに入れますか（はい・いいえ）。
A: いいえ | 入れない | no
E: 1頭1日に約216万行と多く、時刻も電源を入れてからのミリ秒なので、ファイルのまま置きます。
```
