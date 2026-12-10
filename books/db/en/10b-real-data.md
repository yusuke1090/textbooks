# 11. Putting in real data

So far you have practised with sample data. In this chapter you put the company's real data into the PostgreSQL on your PC (Chapter 3): the crow repeller's records, and records people write (calvings, pregnancy checks and so on). Then you make them viewable by cow and by day in DBeaver.

## What goes where

| Data | First kept at (on the PC) | Tables it goes into |
| --- | --- | --- |
| Lines the repeller sends over USB | `~/farm-data/crow/date.csv` (a program makes one a day, step 3) | `crow_detections`, `crow_shots`, `crow_events` |
| Cow events (calving, insemination, pregnancy checks…) | `~/farm-data/cow_events.csv` (written by people) | `cow_events` |
| Crow observations (how many came, damage) | `~/farm-data/crow_reports.csv` (written by people) | `crow_reports` |
| Collar No. 0's microSD records | `~/farm-data/collar/` | Not put in (end of this chapter) |

- `~/farm-data` is a folder outside the repository, so that real data never goes into Git
- If the PC breaks, it is lost, so copy this folder to a USB stick too when you take the backup in Chapter 14
- The SQL that puts the data in is in the repository's `db/load/`. The program that keeps the repeller's records is `tools/crow_log.py`

## 1. Delete the sample data

If real and sample data mix, the numbers come out wrong. Type this in psql from Chapter 3 (`docker compose exec db psql -U postgres -d farm`) or in DBeaver's SQL editor.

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

Deleting the farm also deletes its devices, repeller records and cow records, because of `on delete cascade` (Chapter 7). If `count` is `0`, it worked.

If you want to practise again, run `sample.sql` from Chapter 3 to bring it back. When you finish practising, delete it again with these two lines.

## 2. Register your farm and crow repeller

```sql
insert into farms (name) values ('自分の牧場') returning id;
```

```text
                  id
--------------------------------------
 65eab984-a72d-49c8-b91b-af70b35c71dc
```

The number that comes out is your **farm number**. Write it down (it is different every time). Replace `'牧場の番号'` (farm number) below with it.

```sql
insert into devices (farm_id, kind, name) values ('牧場の番号', 'crow_repeller', '撃退器1号') returning id;
```

```text
                  id
--------------------------------------
 ed6f81d3-d73a-41e6-8db0-7c542c7fe743
```

This is the **repeller number**. You can see both numbers any time with `select id, name from farms;` and `select id, name from devices;`.

| What you see | Cause and fix |
| --- | --- |
| `invalid input syntax for type uuid` | You did not replace `'牧場の番号'` with the number you wrote down |
| `violates foreign key constraint "devices_farm_id_fkey"` | The farm number is wrong. Check it with `select id, name from farms;` |

## 3. Keep the repeller's records in files

The crow repeller (Appendix H of the Pico guide) sends a line over USB each time it finds something or sprays water. The Pico has no clock, so **the PC adds the time it received each line** and keeps it in a file. Put a PC (a Raspberry Pi is fine) next to the repeller and connect them with USB.

### Once only: install

```bash
sudo apt install python3-serial
sudo usermod -aG dialout $USER
```

| Command | What it does |
| --- | --- |
| `sudo apt install python3-serial` | Installs pyserial, which lets Python read a USB port |
| `sudo usermod -aG dialout $USER` | Adds you to the `dialout` group, so you can read the USB port (`/dev/ttyACM0`) |

Like the `docker` group in Chapter 3, the group **works only after you log in again**.

### Run it

Fix the repeller to the railing and plug in the AC adapter (Appendix H), then type this on the PC. **After that**, plug the repeller's USB into the PC.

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

- The second line ("not connected") appears because the USB is not plugged in yet. When you plug it in, it says `つながった` (connected)
- While the Pico is connected to a PC, it does not start guarding by itself (Appendix H). Each time the Pico starts, this program sends `g` to make it guard (`g を送った`). **Once the USB is in, it sprays water, so run it with the repeller on the railing, not on your desk**
- The middle column is the kind of line: `crow` (a crow from the AI camera), `shot` (sprayed water), `restarted` (it froze and restarted) and `other`
- If the USB comes out or the Pico restarts, it does not stop; it waits to reconnect. Stop it with Ctrl + C
- Leave the terminal open. It stops if the PC sleeps, so turn off automatic suspend in Ubuntu's Settings → Power

When the first line of the day arrives, a file named after the date, such as `~/farm-data/crow/2026-12-08.csv`, is made. It looks like this.

```text
at,kind,x,y,score,pan,tilt,line
2026-12-08T06:15:41.653+09:00,crow,150,90,74,,,カラス x 150 y 90 確かさ 74
2026-12-08T06:15:43.057+09:00,shot,,,,80,95,水を出す 左右 80 上下 95
```

| What you see | Cause and fix |
| --- | --- |
| It stays at `No such file or directory: '/dev/ttyACM0'` | The USB is not plugged in. If plugging it in changes nothing, look at the name with `ls /dev/ttyACM*` and give it, as in `python3 tools/crow_log.py /dev/ttyACM1` |
| `Permission denied: '/dev/ttyACM0'` | The `dialout` group is not working yet. Log in again |
| `No module named 'serial'` | `python3-serial` is not installed. If you are running a venv's Python, run `/usr/bin/python3 tools/crow_log.py` |
| Lines are cut off, or some do not arrive | VS Code's Serial Monitor has the same port open. Close the Serial Monitor |

## 4. Put the records into the tables

Put the files on the PC into the PostgreSQL tables. Doing it in one go, about once a week, is enough.

```bash
cd ~/apps/database
docker compose cp ~/farm-data/crow db:/tmp/
docker compose exec -T db psql -U postgres -d farm -v ON_ERROR_STOP=1 -v dev=撃退器の番号 < db/load/crow.sql
```

| Part | Meaning |
| --- | --- |
| `docker compose cp ~/farm-data/crow db:/tmp/` | Copies the PC's folder to `/tmp/crow` inside the `db` container, because the PC's files cannot be seen from inside the container |
| `-v ON_ERROR_STOP=1` | Stops at the first error |
| `-v dev=撃退器の番号` | The repeller number you wrote down in step 2 (replace `撃退器の番号` with it). It goes into `:'dev'` in the SQL |
| `< db/load/crow.sql` | Feeds in the SQL file that puts the data in |

```text
BEGIN
CREATE TABLE
COPY 11
INSERT 0 4
INSERT 0 2
INSERT 0 1
COMMIT
```

`COPY 11` is the number of lines in the files (not counting the column-name lines). In each `INSERT 0 n` after it, n is the number of rows added: from the top, "found", "sprayed water" and "restarted". If it ends with `COMMIT`, it worked.

### Running it again adds nothing

Type the same two lines again.

```text
BEGIN
CREATE TABLE
COPY 11
INSERT 0 0
INSERT 0 0
INSERT 0 0
COMMIT
```

Rows already in the table (same repeller, same time) are skipped, so `0` rows are added. The files grow every day, but you **just copy them all and run them all every time**; you do not need to remember how far you got.

### What the SQL does

`db/load/crow.sql` wraps everything in `begin;` and `commit;` (Chapter 6). If an error happens partway, nothing goes in.

```sql
-- How long water is sprayed (milliseconds). Make it the same as SHOT_MS in the Pico program
\set ms 1500
-- tap for mains water, tank for a tank (plastic bottle and pump)
\set water tank

begin;

-- Put the repeller's farm into farm_id. A wrong number stops here with "no rows returned for \gset"
select farm_id from devices where id = :'dev' and kind = 'crow_repeller' \gset

-- Read all the files (tail -n +2 skips the column-name line of each file)
create temp table log (at timestamptz, kind text, x smallint, y smallint, score smallint,
                       pan smallint, tilt smallint, line text);
\copy log from program 'tail -q -n +2 /tmp/crow/*.csv' with csv

-- What it found (motion for something that moved, crow for the AI camera's crows)
insert into crow_detections (farm_id, device_id, detected_at, method, target, x, y, score)
select :'farm_id', :'dev', at, case kind when 'crow' then 'ai' else 'motion' end, kind, x, y, score
from log
where kind in ('motion', 'crow')
  and not exists (select 1 from crow_detections d where d.device_id = :'dev' and d.detected_at = log.at);

-- Sprayed water. The trigger is the newest find within the 5 seconds before
insert into crow_shots (farm_id, device_id, shot_at, pan, tilt, duration_ms, reason, detection_id, water)
select :'farm_id', :'dev', at, pan, tilt, :ms, 'auto',
       (select d.id from crow_detections d
        where d.device_id = :'dev' and d.detected_at between log.at - interval '5 seconds' and log.at
        order by d.detected_at desc limit 1),
       :'water'
from log
where kind = 'shot'
  and not exists (select 1 from crow_shots s where s.device_id = :'dev' and s.shot_at = log.at);

-- Froze and restarted
insert into crow_events (farm_id, device_id, happened_at, kind)
select :'farm_id', :'dev', at, 'restarted'
from log
where kind = 'restarted'
  and not exists (select 1 from crow_events e where e.device_id = :'dev' and e.happened_at = log.at);

commit;
```

| Written as | Meaning |
| --- | --- |
| `\set ms 1500` | Sets the psql variable `ms`. `:ms` in the SQL becomes `1500`. You cannot put a comment after a `\set` line (the comment becomes part of the value) |
| `:'dev'` | Puts in the variable wrapped in `'…'`. If you forget `-v dev=…`, you get `syntax error at or near ":"` |
| `\gset` | Turns the result's column (`farm_id`) into a variable with the same name |
| `create temp table` | A table that lasts only for this connection (Chapter 9). The files are read into it first |
| `\copy … from program '…'` | Reads a command's output into a table. `\copy … from 'file'` reads one file |
| `not exists (…)` | True only when the query in brackets finds no rows. It skips rows already in |

When you change the Pico's `SHOT_MS`, or switch between mains water and a tank, fix the two `\set` lines at the top.

### Check what went in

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

These are the finds and sprays for each day (`left join` from Chapter 5, cutting days at Japan time from Chapter 10).

| What you see | Cause and fix |
| --- | --- |
| `no rows returned for \gset` | The repeller number is wrong. Check it with `select id, name from devices;` |
| `syntax error at or near ":"` | You forgot `-v dev=…` |
| `cannot open '/tmp/crow/*.csv'` | You forgot `docker compose cp`. `/tmp` is emptied when the container is made again, so copy every time |

## 5. Put in records people write

### Cow events

Records of calvings, inseminations, pregnancy checks and so on are the **answers** when you build the collar's behaviour model or look for signs of calving (the README's "Data for machine learning"). Write one event per line in Google Sheets (you can write on your phone in the barn, too).

```text
牛,日時,出来事,結果,メモ
12,2026-12-01 09:30,授精,,
12,2026-12-29 10:00,妊娠鑑定,あり,
7,2026-12-05 04:10,分娩,介助なし,分娩カメラで見た
```

The columns are cow, date and time, event, result and note. The column names and words are in Japanese, as the farm's records are.

| Column | What to write |
| --- | --- |
| 牛 (cow) | The cow's number (digits only). The same number as the collar's `COW_ID` |
| 日時 (date and time) | `2026-12-05 04:10` or `2026/12/5 4:10`. Read as Japan time |
| 出来事 (event) | One of the seven words in the next table |
| 結果 (result) | For a pregnancy check, yes or no (`あり`, `なし`); for a calving, whether it was assisted; for an illness, its name (mastitis and so on) |
| メモ (note) | Who saw it, whether it was seen on the calving camera, and so on |

| Word | Meaning | In the table |
| --- | --- | --- |
| `発情` | Heat seen | `estrus_seen` |
| `授精` | Insemination | `insemination` |
| `妊娠鑑定` | Pregnancy check | `pregnancy_check` |
| `分娩` | Calving | `calving` |
| `流産` | Abortion | `abortion` |
| `病気` | Illness | `illness` |
| `治療` | Treatment | `treatment` |

The first line is the column names. Open the sheet in a browser on the PC and choose File → Download → Comma-separated values (.csv). Rename the downloaded file to `~/farm-data/cow_events.csv`.

If you write it in LibreOffice Calc, save it with the file type "Text CSV". If it asks for the character set, choose "Unicode (UTF-8)", with "," as the separator.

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

`INSERT 0 3` means three rows went in. As in step 4, running it again gives `INSERT 0 0` (the same cow, time and event is skipped). You only need to keep adding lines to the file.

`db/load/cow_events.sql` turns the Japanese event words into the table's words (`分娩` → `calving` and so on) as it puts them in.

```sql
select :'farm', t.cow_no, k.kind, t.at, t.result, t.note
from t left join (values ('発情', 'estrus_seen'), ('授精', 'insemination'), ('妊娠鑑定', 'pregnancy_check'),
                         ('分娩', 'calving'), ('流産', 'abortion'), ('病気', 'illness'), ('治療', 'treatment')) as k (what, kind)
       on k.what = t.what
```

`values (…), (…)` is a small table made on the spot. For a word it does not know, `k.kind` is empty (`null`), and since `kind` cannot be empty, it stops with an error.

- To fix a row after it is in, changing the file and running it again does not help (if you change the time or the event, it is added as another row). Fix it in DBeaver, after switching to manual commit (Chapter 4)

| What you see | Cause and fix |
| --- | --- |
| `null value in column "kind"` | The event word is wrong (a typo, or written in hiragana). Use one of the seven words above |
| `invalid input syntax for type timestamp with time zone: "12月6日"` | The date and time is in the wrong form. Write it like `2026-12-06 04:10`. `line 2` means the second line of the file |
| `invalid input syntax for type integer: "3番"` | There are letters in the cow's number. Use digits only |
| `invalid byte sequence for encoding "UTF8"` | The file is not UTF-8 (Shift-JIS, for example). Save it again as UTF-8 |
| `/tmp/cow_events.csv: No such file or directory` | You forgot `docker compose cp` |
| `violates foreign key constraint "cow_events_farm_id_fkey"` | The farm number is wrong |

### Crow observations

These are the numbers people saw, to compare with how well the repeller works ("Seeing whether the repeller works" in Chapter 5). Write one line a day in `~/farm-data/crow_reports.csv`: date, number of crows, damage and note.

```text
日付,カラスの数,被害,メモ
2026-12-06,8,えさの袋をつつかれた,
2026-12-07,5,,雨
```

```bash
docker compose cp ~/farm-data/crow_reports.csv db:/tmp/
docker compose exec -T db psql -U postgres -d farm -v ON_ERROR_STOP=1 -v farm=牧場の番号 < db/load/crow_reports.sql
```

If it says `INSERT 0 2`, it worked. Days already in are skipped.

## 6. Look by cow and by day

Type this in DBeaver's SQL editor (Chapter 4).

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

For the repeller's numbers per day, use the SQL in "Check what went in" in step 4. If you make the SQL you use often into a view (Chapter 10) and write it as a file the way Chapter 8 shows, you do not have to type it each time.

## Collar No. 0's records stay out

Collar No. 0's microSD records (`LOG001.CSV` and so on) do not go into the database. Keep them as files in `~/farm-data/collar/`.

- It records 25 times a second: about 2.16 million rows and about 100 MB per cow per day
- The time is "milliseconds since power on", so the date and time are not known as they are
- They are used only when building the behaviour model, and cow-monitor's `make_features.py` reads the files directly

The calving and pregnancy records that are the answers go into `cow_events` in step 5. If you name the microSD files with the cow number and the day the collar went on (such as `cow12-2026-12-01-LOG001.CSV`), they are easier to match with the records later.

## The usual routine

| When | What to do |
| --- | --- |
| Always | Check that the `crow_log.py` terminal is running |
| On a day something happens | Add a line to `cow_events.csv` or `crow_reports.csv` |
| Once a week | Run the `docker compose cp` and `psql` lines from steps 4 and 5, then take the backup in Chapter 14 |

## Summary

- Before putting in real data, delete the sample data and register your farm and repeller
- `tools/crow_log.py` adds the PC's time to the repeller's lines and keeps them in a CSV per day
- Copy the CSV files into the container with `docker compose cp` and put them into tables with the SQL in `db/load/`. Rows already in are skipped, so you can run it any number of times
- If there is an error, nothing goes in (`begin`/`commit` and `ON_ERROR_STOP`)
- Collar No. 0's raw data stays as files

## Exercises

```quiz
Q: What command copies a file from the PC into a running container (in the folder with compose.yaml)?
A: docker compose cp
E: The PC's files cannot be seen from inside the container. Copy them like docker compose cp ~/farm-data/crow db:/tmp/.

Q: What setting do you give psql with -v so that it stops at the first error?
A: ON_ERROR_STOP=1 | ON_ERROR_STOP
E: Everything is between begin and commit, so when it stops, nothing goes in.

Q: When you run the same file twice, what number comes after INSERT 0 the second time?
A: 0
E: Rows already in are skipped with not exists.

Q: The Pico has no clock. Where is the time of the repeller's records added?
A: PC | computer | Raspberry Pi
E: crow_log.py adds the PC's time when it receives each line and keeps it in a CSV.

Q: Does Collar No. 0's raw microSD data go into the database (yes or no)?
A: no | No
E: It is about 2.16 million rows per cow per day, and its time is milliseconds since power on, so it stays as files.
```
