# 付録H. カラス撃退のシステムを作る

[roles]

![ハシブトガラス（大阪）](images/h-crow.jpg)

AI カメラでカラスを見分け、そこへノズルを向けて水をかけ、追い払う装置を作ります。PC もラズパイもいりません。AI カメラとピコだけで動きます。まず家のベランダの手すりに付けて試します。水なので、カラスにも、近くにいる牛や人にもけがはさせません。

AI カメラ（Grove Vision AI V2）にカラスと人を学習させるので、カラスにだけ水を出し、人がいるときは出しません。作る順は、首振りと水 → AI カメラ → 記録 → カラスをねらう、です。首振りと水は、AI カメラがなくても確かめられます。

## 全体の形

![出来上がりの 3D（部品を押すと名前と寸法・🧩 分解 で中を広げる・▶ 動かす で水をかける）](3d/crow.html)

```text
AI カメラ          カラスと人を見分け、写真の中の場所を出す（ケースに入れて、首振りの頭に付ける）
   │ I2C（2本）
   ▼
ピコ               カラスが写真の水の当たる所に来るまで首を動かし、水を出す
   ├─ サーボ 2つ          ノズルを左右・上下に向ける
   ├─ MOSFET モジュール   12V のポンプを回して、水の圧を上げる（水道なら、いらない）
   ├─ MOSFET モジュール   12V の電磁弁を開けて、水を出す
   └─ microSD             起きたことを書き残す（止まった・途切れたわけを、あとで調べる）
```

ピコだけでは、カラスを見分ける AI は回りません（メモリが 264KB しかない）。そこで、AI 用のチップ（NPU）が付いたマイコンの載った AI カメラに見分けてもらい、ピコはねらって水を出す役に回ります。

外に置くので、試作から雨に強い形にします。ピコの箱を上に置き、その下に首振り・カメラ・ノズルを逆さに吊るして、箱を屋根にします。それでも、横からの雨・はね返り・結露は屋根では防げないので、基板・カメラ・ポンプはゴムのパッキンの付いた箱（IP65）に入れ、サーボも防水の物にし、線とホースは1本の保護管にまとめます。

## 2人で作るとき

ハード（回路・形）とソフト（AI・プログラム）に分けると、2人で同時に進められます。節と買う物には、担当の印を付けています。教科書のサイトでは、一番上のボタンで「ハード担当」「ソフト担当」の分だけを出せます。

| 担当 | 作る物 | 買う物 |
| --- | --- | --- |
| [role:hw] | 首振りと水の回路、AI カメラの配線と頭のケース、microSD の配線、防水、手すりへの取り付け | 用意するもの（全部）、AI カメラの買う物のうちジャンパーワイヤー・頭のケース、記録の買う物（全部） |
| [role:sw] | カラスを見分ける AI（公開の写真で学習し、AI カメラに入れる） | AI カメラとカメラ、USB-C のケーブル |
| [role:both] | ピコのプログラム（どちらが書くかは2人で決める）。ねらいを合わせて見張らせる | — |

試す家は1つに決めます。ベランダでの試しはそこでするので、ハード担当は作った物をその家へ持っていきます。

## 用意するもの

[role:hw]

### 首振りと水

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:pico] | ピコ | 1枚 | [Amazon](https://www.amazon.co.jp/s?k=Raspberry+Pi+Pico) · [AliExpress](https://ja.aliexpress.com/w/wholesale-raspberry-pi-pico-rp2040.html) | いまの RP2040 のもの。無線はいらない |
| [buy:breadboard] | ブレッドボード | 1枚 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%96%E3%83%AC%E3%83%83%E3%83%89%E3%83%9C%E3%83%BC%E3%83%89+%E3%83%8F%E3%83%BC%E3%83%95) · [AliExpress](https://ja.aliexpress.com/w/wholesale-half-breadboard-400.html) | 付録G のもの |
| [buy:ds3218] | 防水サーボ DS3218（**180°** のもの） | 2個 | [Amazon](https://www.amazon.co.jp/s?k=DS3218+%E9%98%B2%E6%B0%B4+%E3%82%B5%E3%83%BC%E3%83%9C+180%E5%BA%A6) · [AliExpress](https://ja.aliexpress.com/w/wholesale-ds3218-waterproof-servo-180.html) | 首振り用。雨や水しぶきに強い（IP66）。270° の物もあるので、180° を選ぶ。1個 1,500〜2,500円くらい（**DS3218 servo 180**） |
| [buy:pantilt-std] | パン・チルトの台（標準サイズのサーボ用・アルミ）と、25歯の金属のサーボホーン | 1組（ホーンは2個） | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%91%E3%83%B3%E3%83%81%E3%83%AB%E3%83%88+%E3%83%96%E3%83%A9%E3%82%B1%E3%83%83%E3%83%88+MG996R+%E3%82%A2%E3%83%AB%E3%83%9F) · [AliExpress](https://ja.aliexpress.com/w/wholesale-pan-tilt-bracket-mg996r-25t-horn.html) | サーボ2つで、左右と上下に動く台。ホーン付きのセットが楽。1,000〜1,500円くらい（**pan tilt bracket MG996R 25T**） |
| [buy:pump] | 12V のダイヤフラムポンプ（RS-385 など） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=385+%E3%83%80%E3%82%A4%E3%83%A4%E3%83%95%E3%83%A9%E3%83%A0%E3%83%9D%E3%83%B3%E3%83%97+12V) · [AliExpress](https://ja.aliexpress.com/w/wholesale-385-diaphragm-pump-12v.html) | 水を吸い上げて押し出す。水に沈めなくてよい（自吸式）。700〜1,700円くらい（**385 diaphragm pump 12V**） |
| [buy:valve] | 12V の電磁弁（直動式・ふだんは閉じる。2W025-08 など） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=2W025-08+%E9%9B%BB%E7%A3%81%E5%BC%81+12V) · [AliExpress](https://ja.aliexpress.com/w/wholesale-2w025-08-solenoid-valve-12v.html) | 電気を流している間だけ開いて、水を通す。1,000〜1,500円くらい（**2W025-08 12V solenoid valve**） |
| [buy:barb] | ホースニップル（1/4 インチのねじ → 8mm のチューブ）とシールテープ | 2個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%9B%E3%83%BC%E3%82%B9%E3%83%8B%E3%83%83%E3%83%97%E3%83%AB+1%2F4+8mm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-1-4-bsp-hose-barb-8mm.html) | 電磁弁の2つの口に付ける。ねじにシールテープを巻いてから締める |
| [buy:tube-4m] | シリコンチューブ（内径 8mm・外径 12mm） | 4m | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%AA%E3%82%B3%E3%83%B3%E3%83%81%E3%83%A5%E3%83%BC%E3%83%96+%E5%86%85%E5%BE%848mm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-silicone-tube-8mm-id.html) | ポンプと電磁弁とノズルをつなぐ。柔らかいものにする（サーボが動かしやすい） |
| [buy:nozzle] | ノズル | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E7%9C%9F%E9%8D%AE+%E3%83%8E%E3%82%BA%E3%83%AB+8mm+%E3%83%9B%E3%83%BC%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-brass-nozzle-8mm-hose-barb.html) | チューブの先に差す。穴が 1〜2mm の金属のノズルか、ボールペンの軸 |
| [buy:bottle] | 2L のペットボトル | 1本 | — | 水を入れる |
| [buy:adapter5a] | AC アダプター 12V 5A（プラグ 5.5×2.1mm）と、DC ジャックのねじ端子 | 1組 | [Amazon](https://www.amazon.co.jp/s?k=AC%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC+12V+5A+PSE+DC%E3%82%B8%E3%83%A3%E3%83%83%E3%82%AF+%E7%AB%AF%E5%AD%90%E5%8F%B0) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dc-female-jack-screw-terminal-5.5x2.1.html) | ポンプ・電磁弁・サーボの電源。みな同時に動くので 5A。PSE マークのあるもの |
| [buy:buck5a] | DC-DC 降圧モジュール（5A・ねじ端子付き。XL4015 など） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=XL4015+5A+%E9%99%8D%E5%9C%A7+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://ja.aliexpress.com/w/wholesale-xl4015-5a-step-down-module.html) | 12V から、サーボ・AI カメラ・ピコの 5V を作る。サーボは動き出すときに1つで 2A くらい使うので、3A の LM2596 では足りない。300円くらい |
| [buy:mosfet] | MOSFET モジュール（D4184 など） | 2個 | [Amazon](https://www.amazon.co.jp/s?k=D4184+MOSFET+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://ja.aliexpress.com/w/wholesale-d4184-mosfet-module.html) | ポンプ用と電磁弁用。**3.3V** の合図で動くもの |
| [buy:1n4007] | ダイオード 1N4007 | 2本 | [Amazon](https://www.amazon.co.jp/s?k=1N4007+%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://ja.aliexpress.com/w/wholesale-1n4007-diode.html) | ポンプと電磁弁の横に1本ずつ。止めたときに出る逆向きの電気からピコを守る |
| [buy:1n5819] | ショットキーダイオード 1N5819 | 1本 | [Amazon](https://www.amazon.co.jp/s?k=1N5819+%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://ja.aliexpress.com/w/wholesale-1n5819-schottky-diode.html) | 5V からピコの VSYS へ。PC の USB とつないだままでも、電気がぶつからない |
| [buy:cap470] | 電解コンデンサ 470µF 16V | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E9%9B%BB%E8%A7%A3%E3%82%B3%E3%83%B3%E3%83%87%E3%83%B3%E3%82%B5+470uF+16V) · [AliExpress](https://ja.aliexpress.com/w/wholesale-470uf-16v-electrolytic-capacitor.html) | 5V の ＋ と − の列の間に。サーボが動き出すときの電圧の落ち込みをならす |
| [buy:jumper-mm] | ジャンパーワイヤー | オス-オス 15本くらい | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%82%AA%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-male.html) | サーボのコネクタ（メス）と、ねじ端子へ |
| [buy:tester] | テスター | 1台 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%87%E3%82%B8%E3%82%BF%E3%83%AB+%E3%83%86%E3%82%B9%E3%82%BF%E3%83%BC) · [AliExpress](https://ja.aliexpress.com/w/wholesale-digital-multimeter.html) | 降圧モジュールの電圧を合わせる（2章） |
| [buy:wattmeter] | DC 電力計（ワットメーター。SOURCE と LOAD の線が付いた物）と、DC ジャック・DC プラグのねじ端子 | 1組 | [Amazon](https://www.amazon.co.jp/s?k=DC+%E3%83%AF%E3%83%83%E3%83%88%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC+60V+100A) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dc-watt-meter-60v-100a.html) | 1日の電気の量を測る（「電気の量を測る」）。ソーラーで動かさないなら、いらない。2,000円くらい |

![サーボモーター（写真は小さい SG90。DS3218 は 40×20×40mm と大きいが、線は同じ3本）](images/h-servo.jpg)

- サーボの線は3本です。**オレンジが信号、赤が ＋（5V）、茶が −（GND）**。白が信号、黒が − の物もあります
- MOSFET モジュールは、**IRF520** のものを選ばないでください。3.3V の合図ではほとんど電気を通さず、ポンプも電磁弁も動きません
- 電磁弁は **直動式** を選んでください。安いプラスチックのもの（パイロット式）は、水の圧が弱いと開きません

### 手すりに付ける物

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:clamp-double] | ダブルスーパークランプ（カメラ用・挟む所が2つ） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%80%E3%83%96%E3%83%AB+%E3%82%B9%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF%E3%83%A9%E3%83%B3%E3%83%97) · [AliExpress](https://ja.aliexpress.com/w/wholesale-double-super-clamp.html) | 片方で手すり、もう片方で下のパイプを挟む。手すりの太さを測り、挟める幅（15〜50mm など）のものを選ぶ。3,000円くらい |
| [buy:post] | ステンレスのパイプ（外径 25mm・長さ 60cm くらい） | 1本 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E4%B8%B8%E3%83%91%E3%82%A4%E3%83%97+25mm+600mm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-stainless-steel-pipe-25mm.html) | 手すりの横に立てて、上の端に箱を付ける。中まで全部ステンレスの物（「巻パイプ」は、切り口からさびる）。91cm の物を切らずに使ってもよい。1,400円くらい |
| [buy:saddle] | サドルバンド（25mm のパイプ用・両側をねじで止める形・ステンレス） | 2個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E3%82%B5%E3%83%89%E3%83%AB%E3%83%90%E3%83%B3%E3%83%89+%E4%B8%A1%E3%82%B5%E3%83%89%E3%83%AB+25mm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-stainless-pipe-saddle-clamp-25mm.html) | 箱のうしろの面に、パイプを止める。「25A」は外径 34mm 用なので、まちがえない |
| [buy:box-150] | 防水の箱（**IP65**・15×15×7cm くらい） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+IP65+150x150x70) · [AliExpress](https://ja.aliexpress.com/w/wholesale-ip65-junction-box-150x150x70.html) | 「ピコの箱」。ふたにゴムのパッキンが付いていて、ねじで締めるもの。ブレッドボード・降圧モジュール・MOSFET モジュールを入れる。下に吊るす首振りの屋根にもなるので、小さくしない。1,300円くらい |
| [buy:m4] | M4 のねじ（長さ 15mm）・ナット・大きめのワッシャー（ステンレス） | 8組 | [Amazon](https://www.amazon.co.jp/s?k=M4+15mm+%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E3%81%AD%E3%81%98+%E3%83%8A%E3%83%83%E3%83%88+%E3%83%AF%E3%83%83%E3%82%B7%E3%83%A3%E3%83%BC+%E3%82%BB%E3%83%83%E3%83%88) · [AliExpress](https://ja.aliexpress.com/w/wholesale-m4-stainless-screw-nut-washer-set.html) | サドルバンドに4組、首振りの台に4組。箱に止める |
| [buy:safetywire-2] | 落下防止ワイヤー（カメラ用） | 2本 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%AB%E3%83%A1%E3%83%A9+%E8%90%BD%E4%B8%8B%E9%98%B2%E6%AD%A2%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC) · [AliExpress](https://ja.aliexpress.com/w/wholesale-camera-safety-wire.html) | 手すりと箱、箱と首振りの頭をつなぐ。どこかが外れても下に落ちない |
| [buy:ties] | 結束バンド | 少し | [Amazon](https://www.amazon.co.jp/s?k=%E7%B5%90%E6%9D%9F%E3%83%90%E3%83%B3%E3%83%89+%E8%80%90%E5%80%99%E6%80%A7) · [AliExpress](https://ja.aliexpress.com/w/wholesale-uv-resistant-cable-ties.html) | 保護管とケーブルを手すりとパイプに止める。日光に強い黒いもの |
| [buy:ties-long] | 長い結束バンド（35cm くらい・日光に強い黒いもの） | 4本 | [Amazon](https://www.amazon.co.jp/s?k=%E7%B5%90%E6%9D%9F%E3%83%90%E3%83%B3%E3%83%89+%E8%80%90%E5%80%99+370mm+%E9%BB%92) · [AliExpress](https://ja.aliexpress.com/w/wholesale-uv-resistant-cable-ties-370mm.html) | 首振りの頭に、カメラの箱とノズルをまとめて締める（予備2本） |
| [buy:spacer] | ゴムのかたまり（厚さ 15mm・3×4cm くらい） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B4%E3%83%A0%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF+15mm+%E9%BB%92) · [AliExpress](https://ja.aliexpress.com/w/wholesale-rubber-block-15mm.html) | 首振りの金具とカメラの箱の間にはさむ。400円くらい |

### 防水にする物

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:waterbox] | 防水の箱（**IP65**・20×15×10cm くらい） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+IP65+200x150x100) · [AliExpress](https://ja.aliexpress.com/w/wholesale-waterproof-junction-box-200x150x100.html) | 「水の箱」。ポンプと電磁弁を入れて、床に置く。透明なふたの物なら、水もれがすぐわかる。1,500円くらい |
| [buy:glands] | ケーブルグランド PG9（4〜8mm の線用）と PG16（10〜14mm 用） | PG9 を6個・PG16 を1個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%89+PG9+PG16+%E3%82%BB%E3%83%83%E3%83%88) · [AliExpress](https://ja.aliexpress.com/w/wholesale-pg9-pg16-cable-gland.html) | 箱の穴に付けて、線のまわりをゴムで締める部品。いろいろな大きさのセットで 1,000円くらい |
| [buy:pf28] | PF管 28（内径 28mm）と、PF管用コネクタ 28 | 1.5m・コネクタ1個 | [Amazon](https://www.amazon.co.jp/s?k=PF%E7%AE%A1+28+%E3%82%B3%E3%83%8D%E3%82%AF%E3%82%BF) · [AliExpress](https://ja.aliexpress.com/w/wholesale-flexible-corrugated-conduit-28mm.html) | 線とホースを1本にまとめる保護管。日光に強い、外で使う物。ホームセンターの電気の売り場にもある。1,000円くらい |
| [buy:cable4c-35] | 4芯の丸いケーブル（VCTF 0.3mm²・太さ 5mm くらい） | 3.5m | [Amazon](https://www.amazon.co.jp/s?k=VCTF+0.3sq+4%E8%8A%AF+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB) · [AliExpress](https://ja.aliexpress.com/w/wholesale-4-core-round-cable-22awg.html) | AI カメラ用（60cm）と、ポンプ・電磁弁用（2.4m） |
| [buy:cable2c] | 2芯の丸いケーブル（VCTF 0.75mm²・太さ 6.6mm くらい） | 部屋のコンセントから箱までの長さ＋1m | [Amazon](https://www.amazon.co.jp/s?k=VCTF+0.75sq+2%E8%8A%AF+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB) · [AliExpress](https://ja.aliexpress.com/w/wholesale-2-core-round-cable-18awg.html) | 12V を部屋から箱へ送る |
| [buy:dcpair] | DC ジャックと DC プラグのねじ端子（5.5×2.1mm） | 1個ずつ | [Amazon](https://www.amazon.co.jp/s?k=DC%E3%83%97%E3%83%A9%E3%82%B0+DC%E3%82%B8%E3%83%A3%E3%83%83%E3%82%AF+%E7%AB%AF%E5%AD%90%E5%8F%B0+5.5x2.1) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dc-power-plug-jack-screw-terminal-5.5x2.1.html) | 12V のケーブルの両端に付ける。部屋の側がジャック、箱の側がプラグ |
| [buy:stepdrill] | ステップドリル（35mm くらいまで） | 1本 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%83%E3%83%97%E3%83%89%E3%83%AA%E3%83%AB+35mm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-step-drill-bit-35mm.html) | 箱に丸い穴をあける。PG9 は 16mm、PG16 は 22mm、PF管のコネクタは 34mm |
| [buy:sealant] | 自己融着テープと、シリコーンシーラント（脱オキシム型か脱アルコール型） | 1つずつ | [Amazon](https://www.amazon.co.jp/s?k=%E8%87%AA%E5%B7%B1%E8%9E%8D%E7%9D%80%E3%83%86%E3%83%BC%E3%83%97+%E3%82%B7%E3%83%AA%E3%82%B3%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%BC%E3%83%A9%E3%83%B3%E3%83%88+%E8%84%B1%E3%82%A2%E3%83%AB%E3%82%B3%E3%83%BC%E3%83%AB%E5%9E%8B) · [AliExpress](https://ja.aliexpress.com/w/wholesale-self-fusing-silicone-tape.html) | すき間をふさぐ。酢のにおいのするシーラント（酢酸型）は、金属をさびさせるので選ばない |
| [buy:rubberwasher-m4] | ゴムのワッシャー（M4 用・8枚）と、熱収縮チューブ | 1組 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B4%E3%83%A0%E3%83%AF%E3%83%83%E3%82%B7%E3%83%A3%E3%83%BC+M4) · [AliExpress](https://ja.aliexpress.com/w/wholesale-m4-rubber-washer.html) | ねじの穴からの水を止める・はんだ付けした所をおおう |
| [buy:silicagel] | 乾燥剤（シリカゲル） | 5袋 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%AA%E3%82%AB%E3%82%B2%E3%83%AB+%E4%B9%BE%E7%87%A5%E5%89%A4+%E5%B0%8F%E8%A2%8B) · [AliExpress](https://ja.aliexpress.com/w/wholesale-silica-gel-packets.html) | 箱の中の湿気を取り、レンズの前がくもらないようにする |

## 首振りと水を作る

まず、首振りと水を作って確かめます。AI カメラはいらないので、AI カメラの学習と同時に進められます。

### プロジェクトを作る

[role:both]

1. VS Code の左のピコのアイコンを押し、Quick Access の **New C/C++ Project** を押す（4章）
2. 開いた画面を、写真の番号のとおりに設定する

![New C/C++ Project の画面（番号は下の表。この写真は ④⑤ に ☑ する前）](images/crow-new-project.png)

| 番号 | 項目 | 設定 |
| --- | --- | --- |
| ① | Name | `crow` と打つ。`crow.cpp` や `crow.uf2` の名前になる |
| ② | Board type | **Pico** のまま |
| ③ | Location | **Change** を押し、ホームの中の `dev` フォルダを選ぶ。`/home/ユーザー名/dev` と出ればよい（`~/dev/crow` ができる） |
| ④ | Console over USB | ☑ する。`printf` が PC（Serial Monitor）に届き、次の書き込みで BOOT ボタンを押さずにすむ |
| ⑤ | Generate C++ code | ☑ する。☐ のままだと `crow.c`（C 言語）ができる |

番号のないところ（Pico SDK version、Features、☑ ずみの Use project name as entry point file name、いちばん下の Debugger）は、そのままにします。サーボの PWM と AI カメラの I2C は、手順4で足します。

3. いちばん下の **Create** を押す。VS Code が `~/dev/crow` を開き直し、左に `crow.cpp` と `CMakeLists.txt` が出れば成功（初めてのときは SDK のダウンロードで数分かかる）
4. `CMakeLists.txt` の `target_link_libraries` に、`hardware_pwm` と `hardware_i2c` を足す

```cmake
target_link_libraries(crow
        pico_stdlib
        hardware_pwm
        hardware_i2c)
```

| 足した行 | 意味 |
| --- | --- |
| `hardware_pwm` | サーボに送るパルスを作る PWM（7章） |
| `hardware_i2c` | AI カメラとやりとりする I2C（あとの「カラスをねらう」で使う） |

### 首振りをつなぐ

[role:hw]

まず、首振りのサーボ2つをつなぎます。水（ポンプと電磁弁）は、サーボが回るのを確かめてから、あとの「水をつなぐ」でつなぎます。

ピコのピンは 3.3V で、ほんの少しの電気しか出せないので、サーボ・ポンプ・電磁弁は直接は動かせません。電気は 12V の AC アダプターから取り、次のように分けます。

| 電気 | 作り方 | 使うもの |
| --- | --- | --- |
| 12V | AC アダプター | ポンプと電磁弁（MOSFET モジュールが入れたり切ったりする） |
| 5V | 降圧モジュールで 12V から作る | サーボ2つ、AI カメラ、ピコの VSYS |

はじめに、降圧モジュールの出口を 5V に合わせます。合わせる前にサーボやピコをつなぐと、12V 近くがかかって壊れます。

1. AC アダプターの線を DC ジャックのねじ端子に差し、ねじ端子の ＋ を降圧モジュールの IN+、− を IN− に止める
2. アダプターをコンセントに差し、テスターを直流の電圧（V⎓）にして、OUT+ と OUT− に当てる
3. モジュールの青い部品の上の小さなねじを、ドライバーで回す。**5.0V** になったら止める（左に回すと下がるものが多い）。青い部品が2つあるなら、回すと電圧が変わるほう
4. アダプターをコンセントから抜く

![首振りと水の配線](images/aim-wiring.svg)

![首振りと水の回路図](images/aim-sch.svg)

図には、あとでつなぐ MOSFET モジュール2つ・ポンプ・電磁弁も入っています。ここでは、降圧モジュール・ピコ・サーボだけをつなぎます。

| つなぐもの | つなぐ先 |
| --- | --- |
| 降圧モジュールの OUT+・OUT− | ブレッドボードの下の ＋ の列・− の列 |
| 電解コンデンサ 470µF | 下の ＋ と − の列の間（足の長い方を ＋、帯のある短い方を −） |
| 下の − の列 | ピコの 38番（GND）の列 |
| ショットキーダイオード 1N5819 | 帯のない側を下の ＋ の列、帯のある側をピコの 39番（VSYS）の列 |
| 左右のサーボのオレンジ・上下のサーボのオレンジ | ピコの 9番（GP6）の列・10番（GP7）の列 |
| サーボの赤・茶（2つとも） | 降圧モジュールの OUT+・OUT−（ブレッドボードへの線と、同じ端子に3本ずつ） |

1. USB を外し、AC アダプターをコンセントから抜いておく
2. 降圧モジュールの OUT+ を下の ＋ の列、OUT− を下の − の列へ（ねじ端子にオス-オスのワイヤーを止めて差す）。コンデンサも ＋ と − の列の間に差す
3. 下の − の列とピコの 38番の列（i の穴）をつなぐ。ダイオード 1N5819 は、帯のない側を下の ＋ の列、帯のある側を 39番（VSYS）の列に差す
4. サーボのコネクタ（メス）にオス-オスのワイヤーを3本ずつ差して延ばす。左右のサーボのオレンジを 9番（GP6）の列、上下のサーボのオレンジを 10番（GP7）の列（どちらも a・b の穴）へ。赤2本は降圧モジュールの OUT+、茶2本は OUT− に、②の線といっしょにねじで止める

![動画: 首振りの配線と、サーボが回るまで](videos/servo-wiring.mp4)

- サーボの赤・茶は、ブレッドボードの列に差さないでください。動き出すときに1つで 2A くらい流れるので、ブレッドボードの細いばねが熱くなります
- サーボの 5V は、ピコの 3V3 や VBUS から取らないでください。サーボが動き出すときに大きな電気を使うので、ピコが止まります
- GND はつなぎます（ピコ・サーボ・降圧モジュール）。つながっていないと、サーボが合図を読めません

### 首振りを確かめる

[role:hw]

`crow.cpp` の中身を、次のプログラムに入れかえます。キーで首を動かし、水を出して、首振りと水を確かめるためのプログラムです。カラスをねらう本番のプログラムには、あとの「カラスをねらう」で入れかえます。

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "hardware/clocks.h"
#include "hardware/pwm.h"

// つないだ GP
const uint PAN = 6;                 // 左右のサーボ（オレンジの線）
const uint TILT = 7;                // 上下のサーボ
const uint PUMP = 22;               // ポンプの MOSFET モジュールの信号
const uint VALVE = 26;              // 電磁弁の MOSFET モジュールの信号
const int PAN_MIN = 45, PAN_MAX = 135;      // 首を振ってよい角度。水が自分のベランダの外へ出ないようにしぼる
const int TILT_MIN = 60, TILT_MAX = 120;
const bool PAN_FLIP = true, TILT_FLIP = true;   // 逆さに吊るすと、サーボの回る向きが反対になる

// サーボ: 20ms ごとに 0.5〜2.5ms のパルスを送ると、その長さで角度（0〜180度）が決まる
void servo_init(uint pin) {
    gpio_set_function(pin, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin);
    pwm_set_clkdiv(slice, clock_get_hz(clk_sys) / 1000000.0f);   // 1カウント = 1マイクロ秒
    pwm_set_wrap(slice, 19999);                                   // 20ms ごと
    pwm_set_enabled(slice, true);
}

void servo_set(uint pin, int deg) {
    if (pin == PAN ? PAN_FLIP : TILT_FLIP) deg = 180 - deg;       // 逆さに吊るした分を、ここでもどす
    pwm_set_gpio_level(pin, 500 + deg * 2000 / 180);              // 0度 → 0.5ms、180度 → 2.5ms
}

int limit(int v, int lo, int hi) {
    return v < lo ? lo : (v > hi ? hi : v);
}

// ms ミリ秒だけ水を出す
void shoot(int ms) {
    gpio_put(PUMP, 1);                 // MOSFET が電気を通して、ポンプが回る（水道のときは、つないでいない）
    sleep_ms(300);                     // 水の圧が上がるのを待つ
    gpio_put(VALVE, 1);                // 電磁弁が開いて、水が出る
    sleep_ms(ms);
    gpio_put(VALVE, 0);                // 先に弁を閉じると、水がすぱっと止まる
    gpio_put(PUMP, 0);
}

int main() {
    stdio_init_all();
    gpio_init(PUMP);
    gpio_set_dir(PUMP, GPIO_OUT);
    gpio_put(PUMP, 0);
    gpio_init(VALVE);
    gpio_set_dir(VALVE, GPIO_OUT);
    gpio_put(VALVE, 0);
    servo_init(PAN);
    servo_init(TILT);
    int pan = (PAN_MIN + PAN_MAX) / 2, tilt = (TILT_MIN + TILT_MAX) / 2;   // まず真ん中を向く
    servo_set(PAN, pan);
    servo_set(TILT, tilt);
    sleep_ms(3000);                    // Serial Monitor がつながるのを待つ
    printf("確かめる: a d で左右、w s で上下（大文字は5度）、f で水\n");
    while (true) {
        int c = getchar_timeout_us(100 * 1000);        // Serial Monitor からのキー（Enter の改行は使わない）
        if (c == PICO_ERROR_TIMEOUT || c == '\r' || c == '\n') continue;
        int step = (c >= 'A' && c <= 'Z') ? 5 : 1;
        if (c == 'a' || c == 'A') pan += step;
        if (c == 'd' || c == 'D') pan -= step;
        if (c == 'w' || c == 'W') tilt += step;
        if (c == 's' || c == 'S') tilt -= step;
        pan = limit(pan, PAN_MIN, PAN_MAX);
        tilt = limit(tilt, TILT_MIN, TILT_MAX);
        servo_set(PAN, pan);
        servo_set(TILT, tilt);
        if (c == 'f') shoot(300);                     // 0.3秒だけ出す
        printf("ねらい 左右 %d 上下 %d\n", pan, tilt);
    }
}
```

- 首振りは、本番では箱の下に逆さに吊るします。逆さだとサーボの回る向きが反対になるので、`PAN_FLIP`・`TILT_FLIP` が `true` のときは、`servo_set()` が角度を裏返します
- `servo_set()` は、角度を 20ms ごとのパルスの長さにしてサーボに送ります。`limit()` で、`PAN_MIN`〜`PAN_MAX` などの外へは向けません
- `shoot()` は、ポンプを回して 0.3秒たち、水の圧が上がってから電磁弁を開けます。止めるときは、弁を先に閉じます

1. 首振りを、本番と同じ逆さの向きにする。机のはしから出した板の下に、首振りの台を結束バンドでしっかり止める
2. AC アダプターをコンセントに差し、USB で PC につないで、**Compile → Run (USB)** で書き込む
3. Serial Monitor を開く。キーはどれも、下の入力欄に打って Enter で送る
4. `A`（大文字）を送ると左右のサーボが、`W` を送ると上下のサーボが、5度ずつ回る

DS3218 は力が強いので、電源を入れている間は、台の間に指を入れないでください。

```text
確かめる: a d で左右、w s で上下（大文字は5度）、f で水
ねらい 左右 95 上下 90              ← A を送った（左右のサーボが回る）
ねらい 左右 95 上下 95              ← W を送った（上下のサーボが回る）
```

キーを送るたびに、2つのサーボが少しずつ回れば成功です。首振りのうしろから前を見て、`a` で左、`w` で上を向くかも見ます。左右が逆なら `PAN_FLIP` を、上下が逆なら `TILT_FLIP` を `false` に変えて書き込み直します。変えたほうは、あとで入れる本番のプログラムでも同じに変えます。逆のままだと、首がカラスから離れるほうへ動きます。

| 出たもの | 原因と直し方 |
| --- | --- |
| `ねらい …` は出るのに、サーボが動かない | AC アダプター、降圧モジュールの 5V、サーボの赤・茶の向き、GND のつなぎ（下の − の列 ↔ 38番）を確かめる |
| サーボが動くと、ピコがやり直す（`確かめる: …` がまた出る） | 5V の電圧が落ちている。電解コンデンサを差す。降圧モジュールの出口が 5.0V か、テスターで測る |
| 首が `PAN_MIN`〜`PAN_MAX` の外へ向かない | 首を振ってよい角度を、プログラムでしぼっている。合わせるときは広げてから合わせる |

### 水をつなぐ

[role:hw]

サーボが回ったら、水をつなぎます。ポンプが水の圧を上げ、**電磁弁**（電気を流している間だけ開く弁）が開いている間だけ水が出ます。売る物と同じ形で、水道につなぐときはポンプがいりません。

ポンプと電磁弁は 12V なので、MOSFET モジュールを通して入れたり切ったりします。**MOSFET** は、ピコの小さな合図で、大きな電気を入れたり切ったりするスイッチです。図は「首振りをつなぐ」のものと同じです。

| つなぐもの | つなぐ先 |
| --- | --- |
| ポンプの MOSFET モジュールの信号・GND | ピコの 29番（GP22）の列・28番（GND）の列 |
| 電磁弁の MOSFET モジュールの信号・GND | ピコの 31番（GP26）の列・下の − の列 |
| DC ジャックのねじ端子の ＋・− | ポンプの MOSFET モジュールの VIN+・VIN−（降圧モジュールの IN+・IN− と、同じ端子に2本ずつ） |
| 電磁弁の MOSFET モジュールの VIN+・VIN− | ポンプの MOSFET モジュールの VIN+・VIN−（同じ端子に2本ずつ） |
| ポンプの ＋・− | ポンプの MOSFET モジュールの OUT+・OUT− |
| 電磁弁の2本の線 | 電磁弁の MOSFET モジュールの OUT+・OUT−（向きはどちらでもよい） |
| ダイオード 1N4007（2本） | 帯のある側を OUT+、帯のない側を OUT−（ポンプ・電磁弁と同じ端子に） |

1. USB を外し、AC アダプターをコンセントから抜いておく
2. ポンプの MOSFET モジュールの信号を 29番（GP22）の列、GND を 28番（GND）の列へ。電磁弁の MOSFET モジュールの信号を 31番（GP26）の列、GND を下の − の列へ
3. DC ジャックのねじ端子の ＋ をポンプの MOSFET モジュールの VIN+、− を VIN− にも止める（降圧モジュールへの線と2本ずつ）。その VIN+・VIN− から、電磁弁の MOSFET モジュールの VIN+・VIN− へも1本ずつ
4. ポンプの ＋・− と電磁弁の2本の線を、それぞれの MOSFET モジュールの OUT+・OUT− に止める。同じ端子にダイオード 1N4007 の足も入れる（帯のある側が OUT+）
5. 電磁弁の2つの口に、シールテープを巻いたホースニップルを締める
6. チューブを ボトル → ポンプ → 電磁弁 → ノズル の順につなぐ。吸う口のチューブはボトルの底まで入れる。ノズルは上下のサーボの金具に結束バンドで止める。電磁弁はポンプの近くに置く（首振りに付けると、重くて首がゆれる）

![動画: 水の配線と、水が出るまで](videos/pump-wiring.mp4)

- ダイオード 1N4007 の向きが逆だと、アダプターがショートします。ポンプが回らずダイオードが熱くなったら、すぐコンセントを抜いて向きを直してください
- ポンプのどちらが吸う口かは、本体に矢印か IN・OUT と書いてあります。電磁弁も、本体の矢印の向きに水が流れるようにつなぎます（逆だと、閉じていても水がもれる）
- ベランダに水道があれば、ポンプとボトルの代わりに、蛇口から電磁弁へホースでつなげます（水道の牧場と同じ形）。水道の圧ではシリコンチューブが外れるので、蛇口から電磁弁までは耐圧ホース（内径 8mm・外径 13mm くらい）にし、継ぎ目をホースバンドで締めます。使わないときは蛇口を閉めます

ノズルの先にバケツか洗面器を置いて、水が出るかを確かめます。プログラムは書き込み直さなくてかまいません。

1. AC アダプターをコンセントに差し、USB で PC につなぐ
2. Serial Monitor を開く
3. `f` を送る

```text
確かめる: a d で左右、w s で上下（大文字は5度）、f で水
ねらい 左右 90 上下 90              ← f を送った（0.3秒だけ水が出る）
```

ポンプが回り、電磁弁が「カチッ」と開いて、ノズルから水が 0.3秒だけ出れば成功です。初めは、チューブに水が上がってくるまで、何回か `f` を送ります。

| 出たもの | 原因と直し方 |
| --- | --- |
| `f` を送っても、ポンプが回らない | ダイオード 1N4007 の向き。ポンプの MOSFET モジュールの信号（29番）と GND（28番）。チューブがボトルの水に届いていない |
| ポンプは回るが、水が出ない | 電磁弁が「カチッ」と言わなければ、電磁弁の MOSFET モジュールの信号（31番）・GND・VIN の線。言うなら、ポンプの吸う口と出す口が逆か、電磁弁の矢印が逆 |
| 止めても、水がちょろちょろ出る | 電磁弁の矢印の向きが逆 |

## AI カメラを作る

カメラは、AI 用のチップの付いた **Grove Vision AI V2** です。**透明なふたの付いた小さな防水の箱に入れて、首振りの頭（ノズルの真上）に付けます**。AI カメラが「カラスの枠」と「人の枠」を見つけ、ピコに I2C で送ります。ピコは、カラスが写真の「水が当たる所」に来るまで首を動かし、来たら水を出します。人がいるときは水を出しません。

カメラがノズルといっしょに動くので、次のよいことがあります。

- ねらいを合わせるのは、印刷したカラスの写真1枚で1回だけ（「水が当たる所を測る」）
- カメラは、いつも水の飛ぶ先を見ている。水を出す所に人がいれば写真に写るので、止められる
- 首を振れば、カメラ1つで広い所を見られる。見張りの間は、首を左・真ん中・右と向けて見回す

かわりに、首を振っている間は、ほかの所は見えません。売る物では、動かないカメラを足して全体を見張るかを決めます（「売る物にするとき」）。

### 買う物

| 購入済 | もの | 数 | 担当 | 買う所 | メモ |
| --- | --- | --- | --- | --- | --- |
| [buy:grove-ai] | Grove Vision AI V2 のキット（**Vision AI Kit C3**） | 1個 | [role:sw] | [AliExpress](https://ja.aliexpress.com/item/1005007053329872.html) | Seeed の公式ストア。カラーは **Vision AI Kit C3** を選ぶ。AI カメラの基板・カメラ（OV5647-62 FOV）・帯の線が入るので、カメラは別に買わなくてよい（XIAO ESP32C3 も付くが、使わない）。5,105円（2026年12月） |
| [buy:usbc] | USB-C のケーブル（データの通るもの） | 1本 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=USB-C+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB+%E3%83%87%E3%83%BC%E3%82%BF%E8%BB%A2%E9%80%81) · [AliExpress](https://ja.aliexpress.com/w/wholesale-usb-c-data-cable.html) | PC とつなぐとき（モデルを送る・遠さを測る）だけ使う。見張らせるときの電気は、箱の中の 5V から取るので、充電器はいらない |
| [buy:jumper-mm4] | オス-オスのジャンパーワイヤー | 4本 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%82%AA%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-male.html) | 半分に切って、4芯のケーブルの両端に付ける（AI カメラの裏の口はメスなので、両端ともオス） |
| [buy:headcase-ip65] | 透明なふたの小さな防水の箱（**IP65**・6.3×5.8×3.5cm くらい） | 1個 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+IP65+%E9%80%8F%E6%98%8E+63x58x35) · [AliExpress](https://ja.aliexpress.com/w/wholesale-clear-cover-waterproof-box-63x58x35.html) | AI の基板とカメラを入れて、首振りの頭に付ける。カメラは透明なふた越しに見るので、レンズの穴はいらない。500〜1,000円くらい |

### AI カメラを用意する

[role:sw]

キットには4つ入っています。

| キットの中身 | 何か | 使うか |
| --- | --- | --- |
| 青い基板（Grove Vision AI V2） | AI カメラの本体。カメラの写真から、カラスと人を見つける。裏に XIAO 用の黒い口（メス）が付いている | 使う |
| 緑の小さな基板（OV5647-62） | カメラ。レンズの付いた面が前 | 使う |
| 帯の線（両端が青） | カメラと青い基板をつなぐ | 使う |
| 丸いケースに入った小さな基板（XIAO ESP32C3） | Wi-Fi の付いた小さなマイコン。青い基板の裏の口に差して、見つけた結果を受け取るためのもの | 使わない。結果はピコが受け取り、裏の口にはピコへの線を差す |

![動画: カメラと AI カメラの基板を、帯の線でつなぐ](videos/camera-ribbon.mp4)

1. 帯の線でカメラをつなぐ（USB-C は抜いておく）。AI カメラの基板の差し込み口（USB-C と反対の端）は、黒いつめを上に起こし、帯の青い面を上に向けて奥まで差し、つめを倒す。カメラの基板の差し込み口（裏の端）は、黒い棒の両端をつまんで 1〜2mm 引き出し、帯の青い面を外側に向けて奥まで差し、棒を押し戻す。どちらも、金属の線の面が基板の側になる。青い所は帯の端を固くする板なので、はがさない。帯を軽く引いても抜けなければよい
2. 基板の裏の、XIAO 用の黒い口（メス、7つずつ2列）は、はじめから付いている（はんだ付けはいらない）。基板の印字で、**D4（SDA）・D5（SCL）・GND・5V** の場所を確かめておく（5V は列の端で、GND のとなり）
3. Ubuntu で、AI カメラを sudo なしで使えるようにする（1回だけ）。3章の手順3の udev ルールに AI カメラの行を足したので、入れ直す

```bash
cd ~/apps/pico-studio
git pull
sudo cp 70-pico-studio.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules
```

4. AI カメラを USB-C で PC につなぎ（手順3の前からつないでいたら、一度抜いて差し直す）、`ls /dev/ttyACM*` と打つ。`/dev/ttyACM0` と出れば、PC が AI カメラを見つけている。ピコもつないでいると `/dev/ttyACM1` になることがある（そのときは、下のプログラムの `PORT` を直す）。何も出なければ、充電だけのケーブルでないかを見る
5. 次の `camera_check.py` を `~/dev/crow-model` に作り（フォルダは `mkdir -p ~/dev/crow-model` で作る）、`cd ~/dev/crow-model` してから `python3 camera_check.py` と打つ。モデルが入っていなくても、写真を1枚もらえる

```python
# camera_check.py  ― 使い方: python3 camera_check.py（AI カメラの基板とカメラが動くかを見る。モデルはいらない）
import base64
import json
import sys
import time

import serial                       # 3章で apt で入れた pyserial

PORT = "/dev/ttyACM0"               # AI カメラの USB。ls /dev/ttyACM* で確かめる


def ask(s, cmd, kind=0):
    """AT コマンドを送り、返事の data を返す。kind 0 は命令への返事、1 は撮った結果"""
    s.reset_input_buffer()
    s.write((cmd + "\r\n").encode())
    name = cmd[3:].split("=")[0]
    end = time.time() + 5
    while time.time() < end:
        try:
            msg = json.loads(s.readline())
        except ValueError:                               # 返事でない行・途中で切れた行
            continue
        if msg.get("name") == name and msg.get("type") == kind:
            if msg.get("code") != 0:
                sys.exit(f"{cmd} に失敗した: {msg}")
            return msg["data"]
    sys.exit(f"{cmd} の返事が来なかった")


with serial.Serial(PORT, 921600, timeout=1) as s:
    s.write(b"AT+BREAK\r\n")                             # 見張っている途中なら止める
    time.sleep(0.3)
    version = ask(s, "AT+VER?")
    print(f"AI カメラ: {ask(s, 'AT+NAME?')}（ソフト {version['software']}）")
    photo = ask(s, "AT+SAMPLE=1", kind=1)                # 1枚撮ってもらう
    with open("camera.jpg", "wb") as f:
        f.write(base64.b64decode(photo["image"]))
    w, h = photo["resolution"]
    print(f"写真を camera.jpg に残した（{w}×{h}）")
```

次の2行が出れば成功です。`xdg-open camera.jpg` で写真を開き、カメラの前の物が写っているかを見ます。ソフトの版の数は、買った時期でちがうことがあります。

```text
AI カメラ: Grove Vision AI V2（ソフト 2025.01.02）
写真を camera.jpg に残した（240×240）
```

| できるファイル | いつ・何か |
| --- | --- |
| `camera.jpg` | `camera_check.py` を打つたびに上書き。AI カメラが撮った写真（240×240 ドット） |

| 出たもの | 原因と直し方 |
| --- | --- |
| `Permission denied: '/dev/ttyACM0'` | udev ルールが入っていない。手順3をして、USB-C を差し直す |
| `No such file or directory: '/dev/ttyACM0'` | ポートの名前がちがう。手順4で出た名前を `PORT` に書く |
| `No module named 'serial'` | pyserial が入っていない。`sudo apt install python3-serial`（3章の手順3） |
| `AT+VER? の返事が来なかった` | ほかのプログラム（あとで作る `view.py` など）が、同じポートを読んでいる。止めてから打つ。止めても出るなら、USB-C を差し直す |
| `AT+SAMPLE=1 に失敗した` か `AT+SAMPLE=1 の返事が来なかった` | カメラが写真を撮れない。帯の線が抜けているか、向きが逆。USB-C を抜いて、手順1をやり直す |

Grove の4本の線の口は、使いません。この口の SDA・SCL は 5V で動くので、ピコのピンにつなぐと、ピコが壊れることがあります。XIAO 用の穴の SDA・SCL は 3.3V です。

Chrome の [SenseCraft AI](https://sensecraft.seeed.cc/ai/device/local/36) でも、できあいのモデルを入れて写真を見られますが、この本ではターミナルで行います。ほかのモデルを試すときも、同じコマンドで済みます。

### カラスの写真を用意する

[role:sw]

カラスだけを見つけるモデルは、自分で学習して作ります。学習の写真は、[Roboflow Universe](https://universe.roboflow.com/search?q=crow) で公開されている、カラスや人に枠の付いた写真を使います。自分で写真を集めて枠を付けるのは、公開の写真で足りないときだけにします（「見逃した写真を足す」）。

| データセット | 写真 | クラスの名前 | 写っている物 |
| --- | --- | --- | --- |
| [crow-d1qz0](https://universe.roboflow.com/crowshooter/crow-d1qz0)（CrowShooter） | 1,630枚 | `crow` | 木や地面のカラス |
| [crow-3punp](https://universe.roboflow.com/crow-zcym5/crow-3punp) | 1,556枚 | `0`・`crow` | 電線に並んだカラス。`0` の枠もカラス |
| [crow-a8zp8](https://universe.roboflow.com/crow-mcm8j/crow-a8zp8) | 1,000枚 | `crow` | カラス。枠のない写真が 39枚あるが、カラスが写っているので使わない |
| [crow-detection-xxwmt](https://universe.roboflow.com/crows/crow-detection-xxwmt) | 1,000枚 | `Dakheel - v1 …` | 首の灰色のカラスが多い。名前はおかしいが、枠はカラス |
| [Human Or Not Human](https://universe.roboflow.com/dataset-cbmvw/human-or-not-human-opsok) | 2,042枚 | `Human` | 防犯カメラに写った、道や店の人 |
| [People](https://universe.roboflow.com/school-moslk/people-jinpn) | 9,245枚 | `Non-Violence`・`Violence` | 天井のカメラに写った、部屋や廊下の人。暴力の見分け用だが、枠は1人ずつの人。5本の動画のコマなので、500枚だけ使う |

写真の数は 2026年12月の v1 のもので、学習の写真を反転や回転で増やした分も入っています。6つとも **CC BY 4.0** です。作った人の名前とリンクを出せば、売る物にも使えます。人は、人がいるときに水を出さないために学びます。人のデータセットには、非商用だけの写真がまじっているもの（People Detection など）もあるので、足すときはライセンスを見ます。遠くの小さなカラスや、カラスでない鳥（ハト・スズメ）の写真が足りないときは、[Crow counter v2](https://universe.roboflow.com/workspace-zuexi/crow-counter-v2) や [Crow Detection](https://universe.roboflow.com/codingfdefense/crow-detection-fn08n)（codingFdefense）も足します。

1. [Roboflow](https://app.roboflow.com/) のアカウントを作る（無料）
2. 表のリンクを開き、**Dataset** のタブで一番新しい版を選んで、**Download Dataset** を押す
3. 形式に **YOLOv8** を選び、**Download zip to computer** を選んで **Continue** を押す。`Crow.v1i.yolov8.zip` のような名前の zip が、ダウンロードのフォルダに来る。YOLOv8 は枠の書き方の名前で、YOLOX で学習するときもこれを選ぶ
4. 6つの zip を、`~/dev/crow-model/datasets` に移す（フォルダは作る）。zip のままでも、開いたフォルダでもよい

枠がどう付いているかを、写真に描いて見ておきます。次の `boxes.py` を `~/dev/crow-model` に作り、`python3 boxes.py datasets/Crow.v1i.yolov8.zip` と打ちます。zip の中の写真を1枚選んで、枠とクラスの名前を描いた `boxes.jpg` を作ります（打つたびに上書き）。zip を開いたフォルダなら、zip の代わりにフォルダを書きます（名前に空白があれば `"` で囲む）。フォルダの中の写真のパスを1つだけ書くと、その写真を描きます（`python3 boxes.py datasets/Crow.v1i.yolov8/train/images/Image_1283_jpg.rf.778777beea190754aa7087030aa12b63.jpg`）。

```python
# boxes.py  ― 使い方: python3 boxes.py datasets/Crow.v1i.yolov8.zip（開いたフォルダや、その中の写真1枚のパスでもよい。うしろに写真の名前を足すと、その写真）
import ast
import io
import random
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

COLORS = ["red", "lime", "cyan", "yellow", "magenta", "orange"]   # クラスの番号ごとの枠の色


def names_in(text):
    """data.yaml の names を読む（make_data.py と同じ）"""
    lines = re.split(r"^names:", text, flags=re.M)[1].splitlines()
    if lines[0].strip():
        return ast.literal_eval(lines[0].strip())
    names = []
    for line in lines[1:]:
        if not line.startswith((" ", "-")):
            break
        names.append(line.split(":", 1)[-1].strip(" -'\""))
    return names


src = Path(sys.argv[1]).resolve()
if src.suffix.lower() in (".jpg", ".jpeg", ".png"):  # 写真1枚: 枠は ../labels の同じ名前、名前は上の data.yaml
    root = next(p for p in src.parents if (p / "data.yaml").exists())
    files = ["data.yaml", str(src.relative_to(root)),
             str((src.parent.parent / "labels" / f"{src.stem}.txt").relative_to(root))]
    read = lambda n: (root / n).read_bytes()
elif src.is_dir():                                  # zip を開いたフォルダ
    files = [str(p.relative_to(src)) for p in src.rglob("*") if p.is_file()]
    read = lambda n: (src / n).read_bytes()
else:                                               # zip のまま
    z = zipfile.ZipFile(src)
    files = z.namelist()
    read = z.read
names = names_in(read(next(n for n in files if n.endswith("data.yaml"))).decode())
labels = [n for n in files if Path(n).parent.name == "labels" and n.endswith(".txt")
          and (len(sys.argv) < 3 or Path(n).stem.startswith(Path(sys.argv[2]).stem))]
if not labels:
    sys.exit("その名前の写真がない（images の中の名前を見る）")
label = Path(random.choice(labels))                 # 名前がなければ、毎回ちがう写真
photo = next(n for n in files if Path(n).parent == label.parent.parent / "images" and Path(n).stem == label.stem)

im = Image.open(io.BytesIO(read(photo))).convert("RGB")
W, H = im.size
draw = ImageDraw.Draw(im)
rows = [line.split() for line in read(str(label)).decode().splitlines() if line.strip()]
print(f"{photo}（{W}×{H}）")
for c, *v in rows:
    c, v = int(c), [float(a) for a in v]
    if len(v) > 4:                                  # 多角形の枠は、囲む四角にする
        x, y = v[0::2], v[1::2]
        v = [(min(x) + max(x)) / 2, (min(y) + max(y)) / 2, max(x) - min(x), max(y) - min(y)]
    x, y, w, h = v                                  # 真ん中と幅・高さ（写真の幅と高さを 1 とした割合）
    box = [round((x - w / 2) * W), round((y - h / 2) * H), round((x + w / 2) * W), round((y + h / 2) * H)]
    draw.rectangle(box, outline=COLORS[c % len(COLORS)], width=3)
    draw.text((box[0] + 4, box[1] + 2), names[c], fill=COLORS[c % len(COLORS)])
    print(f"  {c} {names[c]}  左上 ({box[0]}, {box[1]})  右下 ({box[2]}, {box[3]})")
im.save("boxes.jpg")
print(f"boxes.jpg に描いた（枠 {len(rows)}個）")
```

うまくいくと、写真の名前と大きさ（幅×高さのドット）、枠が1つ1行で出ます。枠の行は、左からクラスの番号と名前、枠の左上と右下の点（ドット）です。

```text
train/images/Image_1283_jpg.rf.778777beea190754aa7087030aa12b63.jpg（640×640）
  0 crow  左上 (196, 194)  右下 (410, 415)
boxes.jpg に描いた（枠 1個）
```

`xdg-open boxes.jpg` で開き、枠がカラスや人をちょうど囲んでいるかを見ます。打つたびにちがう写真になるので、zip ごとに5〜10回見ます。同じ写真をもう一度見るときは、1行目の名前をうしろに足します（`python3 boxes.py datasets/Crow.v1i.yolov8.zip Image_1283_jpg.rf.778777beea190754aa7087030aa12b63`）。名前の頭だけなら、その頭の写真の中から選びます。

| 出たもの | 原因と直し方 |
| --- | --- |
| 名前が `crow` でない（`0`、`Dakheel - v1 2023-06-28 8-30am` など） | 作った人が付けた名前。枠がカラスなら、次の `make_data.py` の `RENAME` に足す（足さないと、その枠は消える。表の3つは足してある） |
| カラスでない物に枠がある・カラスに枠がない | 枠のまちがい。多ければ、そのデータセットは使わない |
| `No module named 'PIL'` | 写真を読む道具がない。`sudo apt install python3-pil` で入れる |
| `can't open file '…/boxes.py'` | `boxes.py` のないフォルダで打った。`cd ~/dev/crow-model` してから打つ |

### 学習して AI カメラに入れる

[role:sw]

学習には、Megvii の **YOLOX** のいちばん小さい **YOLOX-Nano** を使います。ライセンスが **Apache-2.0** なので、売る物に入れても、プログラムを公開しなくてよく、取扱説明書にライセンスの文を載せるだけで済みます。よく使われる Ultralytics の YOLO（YOLOv8 など）は AGPL で、売る物に入れると、プログラムを全部公開するか、有料の契約がいります。

YOLOX は Seeed の手順にはないので、AI カメラのファームが読む形（YOLOv8 と同じ形の出口）に、変換のときにそろえます。学習には **NVIDIA の GPU** がいります（YOLOX の学習のコマンドは、GPU でしか動かない）。

学習の道具は、版を細かく決めて入れるので、PC 全体の Python とは別の環境（仮想環境）に入れます。まず、Python の版を選べる道具 uv を入れます（1回だけ）。

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env          # いま開いているターミナルでも uv を使えるようにする
```

`uv --version` で、`uv` と版の数が出れば成功です。

1. Python 3.12 の環境を作って、学習の道具を入れる

```bash
cd ~/dev/crow-model
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install torch==2.11.0 torchvision --index-url https://download.pytorch.org/whl/cu128
git clone https://github.com/Megvii-BaseDetection/YOLOX.git
uv pip install --no-deps --no-build-isolation -e ./YOLOX
uv pip install loguru thop ninja tabulate pycocotools tensorboard "onnx2tf[tensorflow]==2.6.9" ethos-u-vela pyserial==3.5 xmodem==0.4.7
python3 -c "import torch; print(torch.cuda.is_available())"
```

最後の行で `True` と出れば、GPU が使えます。ダウンロードは数GB あり、`.venv` は 9GB くらいになります。`pyserial` と `xmodem` は、AI カメラにモデルを書き込み、写真を見るのに使います（手順9・10）。

| 出たもの | 原因と直し方 |
| --- | --- |
| `False` | GPU が使えない。`nvidia-smi` で GPU の名前が出るかを見る。出なければ、NVIDIA のドライバを入れる |
| `No solution found` と `Python>=3.12` | 環境が 3.12 でない。`rm -rf .venv` で消して、`uv venv --python 3.12 .venv` からやり直す |

2. 次の `make_data.py` を `~/dev/crow-model` に作り、`python3 make_data.py datasets/*` と打つ。データセットごとにばらばらなクラスの番号を、`crow`（0）と `person`（1）に振り直して、YOLOX が読む形で `data` に入れる

```python
# make_data.py  ― 使い方: python3 make_data.py datasets/*（zip でも、開いたフォルダでもよい）
import ast
import io
import json
import random
import re
import shutil
import sys
import zipfile
from pathlib import Path

from PIL import Image               # 写真の大きさを読む（torchvision といっしょに入っている）

CROW, PERSON = 0, 1                 # 学習のクラスの番号。どのデータセットの枠も、この番号に振り直す
CLASSES = {                         # クラスの名前 → 学習のクラス（どのデータセットにも使う）
    "crow": CROW, "crows": CROW,
    "person": PERSON, "persons": PERSON, "people": PERSON, "human": PERSON,
    "pedestrian": PERSON, "pedestrians": PERSON,
}
RENAME = {                          # データセットごとに足す名前（data.yaml の project → {名前: クラス}）
    "crow-3punp": {"0": CROW},                                  # 「0」の枠もカラスだった
    "crow-detection-xxwmt": {"dakheel - v1 2023-06-28 8-30am": CROW},  # 名前はおかしいが、枠はカラス
    "people-jinpn": {"non-violence": PERSON, "violence": PERSON},   # 暴力の見分け用だが、枠は1人ずつの人
}
MAX = 2000                          # 1つのデータセットから使う写真の数（多いと学習が長くなる）
FEWER = {"people-jinpn": 500}       # MAX より少なく使うデータセット（5本の動画のコマで、場面が少ない）
OUT = Path("data")


class Folder:
    """開いたフォルダを、zip と同じ形で読む"""

    def __init__(self, path):
        self.path = path

    def namelist(self):
        return [p.relative_to(self.path).as_posix() for p in self.path.rglob("*") if p.is_file()]

    def read(self, name):
        return (self.path / name).read_bytes()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


def names_in(text):
    """data.yaml の names を読む（['crow', 'pigeon'] の形か、0: crow を並べる形）"""
    lines = re.split(r"^names:", text, flags=re.M)[1].splitlines()
    if lines[0].strip():
        return ast.literal_eval(lines[0].strip())
    names = []
    for line in lines[1:]:
        if not line.startswith((" ", "-")):
            break
        names.append(line.split(":", 1)[-1].strip(" -'\""))
    return names


shutil.rmtree(OUT, ignore_errors=True)
(OUT / "annotations").mkdir(parents=True)
coco = {split: {"images": [], "annotations": [],
                "categories": [{"id": CROW + 1, "name": "crow"}, {"id": PERSON + 1, "name": "person"}]}
        for split in ("train", "val")}
credits = []
for k, path in enumerate(map(Path, sys.argv[1:])):
    with Folder(path) if path.is_dir() else zipfile.ZipFile(path) as z:
        files = z.namelist()
        meta = next((n for n in files if n.endswith("data.yaml")), None)
        project = path.name
        if meta:                                        # Roboflow のデータセット
            text = z.read(meta).decode()
            names = names_in(text)
            found = {key: re.search(rf"{key}:\s*(.+)", text) for key in ("project", "url", "license")}
            project = found["project"][1].strip() if found["project"] else project
            credits.append(f"{project}: " + "  ".join(found[key][1].strip() if found[key] else "?"
                                                     for key in ("url", "license")))
        else:                                           # Label Studio の zip（自分の写真）
            names = z.read(next(n for n in files if n.endswith("classes.txt"))).decode().splitlines()
        rename = {**CLASSES, **RENAME.get(project, {})}
        table = [rename.get(n.strip().lower()) for n in names]   # データセットの番号 → 学習の番号（ない名前は None）
        photos = {(Path(n).parent.parent, Path(n).stem): n for n in files
                  if Path(n).parent.name == "images" and Path(n).suffix.lower() in (".jpg", ".jpeg", ".png")}
        labels = sorted(n for n in files if Path(n).parent.name == "labels" and n.endswith(".txt"))
        random.Random(0).shuffle(labels)
        used, boxes, empty = 0, [0, 0], 0
        for n in labels:
            if used == FEWER.get(project, MAX):
                break
            p = Path(n)
            photo = photos.get((p.parent.parent, p.stem))
            if photo is None:
                continue
            lines = [line.split() for line in z.read(n).decode().splitlines() if len(line.split()) >= 5]
            if meta and not lines:                      # 公開のデータセットの、枠が1つもない写真は使わない（付け忘れがある）
                empty += 1
                continue
            rows = []
            for v in lines:
                c = table[int(v[0])]
                if c is None:                           # 使わないクラス（ハト・車など）の枠は消す
                    continue
                v = [float(a) for a in v[1:]]
                if len(v) > 4:                          # 多角形の枠は、囲む四角にする
                    x, y = v[0::2], v[1::2]
                    v = [(min(x) + max(x)) / 2, (min(y) + max(y)) / 2, max(x) - min(x), max(y) - min(y)]
                rows.append((c, *v))
                boxes[c] += 1
            split = "val" if p.parent.parent.name in ("valid", "test") else "train"
            data = z.read(photo)
            w, h = Image.open(io.BytesIO(data)).size
            name = f"{k}-{used}{Path(photo).suffix.lower()}"   # データセットの番号-写真の番号
            (OUT / f"{split}2017").mkdir(exist_ok=True)
            (OUT / f"{split}2017" / name).write_bytes(data)
            images, anns = coco[split]["images"], coco[split]["annotations"]
            images.append({"id": len(images) + 1, "file_name": name, "width": w, "height": h, "source": project})
            for c, x, y, bw, bh in rows:                # 枠を、真ん中と幅（0〜1）から、左上と幅（ドット）に
                anns.append({"id": len(anns) + 1, "image_id": len(images), "category_id": c + 1,
                             "bbox": [(x - bw / 2) * w, (y - bh / 2) * h, bw * w, bh * h],
                             "area": bw * w * bh * h, "iscrowd": 0})
            used += 1
    print(f"{project}: 写真 {used}枚（カラスの枠 {boxes[0]}・人の枠 {boxes[1]}）" + (f"、枠のない写真 {empty}枚は使わない" if empty else ""))
    print("    振り直し: " + "、".join(f"{i}「{n}」→ {['crow', 'person'][c] if c is not None else '消す'}"
                                   for i, (n, c) in enumerate(zip(names, table))))

for split in coco:
    (OUT / "annotations" / f"{split}.json").write_text(json.dumps(coco[split]))
(OUT / "credits.txt").write_text("\n".join(credits) + "\n")
print(f"data を作った（学習 {len(coco['train']['images'])}枚・確かめ {len(coco['val']['images'])}枚）")
```

うまくいくと、データセットごとに使った写真と枠の数と、クラスの番号をどう振り直したかが出ます。

```text
crow-d1qz0: 写真 1630枚（カラスの枠 2320・人の枠 0）
    振り直し: 0「crow」→ crow
crow-detection-xxwmt: 写真 1000枚（カラスの枠 1570・人の枠 0）
    振り直し: 0「Dakheel - v1 2023-06-28 8-30am」→ crow
crow-3punp: 写真 1556枚（カラスの枠 2226・人の枠 0）
    振り直し: 0「0」→ crow、1「crow」→ crow
crow-a8zp8: 写真 961枚（カラスの枠 1395・人の枠 0）、枠のない写真 39枚は使わない
    振り直し: 0「crow」→ crow
human-or-not-human-opsok: 写真 2000枚（カラスの枠 0・人の枠 3973）
    振り直し: 0「Human」→ person
people-jinpn: 写真 500枚（カラスの枠 0・人の枠 2496）
    振り直し: 0「Non-Violence」→ person、1「Violence」→ person
data を作った（学習 5975枚・確かめ 1672枚）
```

`振り直し` の行は、データセットのクラスの番号と名前が、学習のどのクラスになったかです。カラスのデータセットなのに `→ 消す` と出たら、そのクラスの中身を `boxes.py` で見て、カラスなら `RENAME` に足します。`RENAME` のキーは、行の先頭に出る名前（`data.yaml` の `project`）です。2,000枚より多いデータセットは、`MAX` の 2,000枚だけ使います（`FEWER` に書いたものは、その枚数）。公開のデータセットの、枠が1つもない写真は使いません（crow-a8zp8 の 39枚は、カラスが写っているのに枠がなかった）。自分で枠を付けた写真（Label Studio）は、枠がなくても使います。

| できるファイル | いつ・何か |
| --- | --- |
| `data/train2017` | 学習に使う写真（2017 は、YOLOX が読む決まりの名前） |
| `data/val2017` | 学習のあとで確かめる写真（Roboflow の valid と test） |
| `data/annotations/train.json`・`val.json` | 写真ごとの枠（左上の x・y、幅、高さをドットで）と、クラスの名前 |
| `data/credits.txt` | 使ったデータセットのリンクとライセンス。売る物では、これを取扱説明書に載せる |

3. 枠の抜けを探す。公開の写真には、写っている人に枠が付いていないものがまじっています（カラスの写真に写りこんだ人や、人の写真で一部の人にしか枠がないもの）。そのまま学ぶと「この人は人でない」と覚えるので、COCO で学習ずみのモデル（`yolox_nano.pth`。人がわかる）で探して、学習から外します。次の `check_labels.py` を `~/dev/crow-model` に作り、次のように打つ

```bash
curl -LO https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_nano.pth
python3 check_labels.py
```

```python
# check_labels.py  ― 使い方: python3 check_labels.py（make_data.py のあと。枠の抜けた人が写っている写真を、学習から外す）
import json
from pathlib import Path

import cv2
import numpy as np
import torch
from yolox.data.data_augment import ValTransform
from yolox.exp import get_exp
from yolox.utils import postprocess

SCORE = 0.7                         # COCO のモデルが「人」と言う確かさ。これより上で、枠がなければ外す
SIZE = 416                          # yolox_nano.pth が学んだ写真の大きさ
D = Path("data")

model = get_exp(None, "yolox-nano").get_model().eval()   # COCO の 80種類で学んだモデル（0 が person）
model.load_state_dict(torch.load("yolox_nano.pth", map_location="cpu")["model"])
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
prep = ValTransform(legacy=False)


def iou(a, b):                      # 左上と右下の点の枠どうしの重なり
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    inter = max(w, 0) * max(h, 0)
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter + 1e-9)


skipped = []
for split, folder in (("train", "train2017"), ("val", "val2017")):
    path = D / "annotations" / f"{split}.json"
    data = json.loads(path.read_text())
    boxes = {i["id"]: [] for i in data["images"]}
    for a in data["annotations"]:
        x, y, w, h = a["bbox"]
        boxes[a["image_id"]].append((x, y, x + w, y + h))
    bad = set()
    for start in range(0, len(data["images"]), 32):            # 32枚ずつ見る
        batch = data["images"][start:start + 32]
        photos = [cv2.imread(str(D / folder / i["file_name"])) for i in batch]
        x = torch.from_numpy(np.stack([prep(p, None, (SIZE, SIZE))[0] for p in photos])).float().to(device)
        with torch.no_grad():
            found = postprocess(model(x), 80, SCORE, 0.45)
        for image, photo, f in zip(batch, photos, found):
            if f is None:
                continue
            r = min(SIZE / photo.shape[0], SIZE / photo.shape[1])  # 416 に縮めた割合
            for v in f.cpu().numpy():
                person = [t / r for t in v[:4]]
                if int(v[6]) == 0 and all(iou(person, b) < 0.3 for b in boxes[image["id"]]):
                    bad.add(image["id"])
                    skipped.append(f"{image['file_name']}\t{image.get('source', '?')}\t{v[4] * v[5]:.2f}")
                    break
    data["images"] = [i for i in data["images"] if i["id"] not in bad]
    data["annotations"] = [a for a in data["annotations"] if a["image_id"] not in bad]
    path.write_text(json.dumps(data))
    print(f"{split}: 枠のない人が写った写真 {len(bad)}枚を外した（のこり {len(data['images'])}枚）")

(D / "skipped.txt").write_text("\n".join(skipped) + "\n")
count = {}
for line in skipped:
    count[line.split("\t")[1]] = count.get(line.split("\t")[1], 0) + 1
for name, n in count.items():
    print(f"    {name}: {n}枚")
```

うまくいくと、外した写真の数が、データセットごとに出ます（RTX 5060 で30秒ほど）。

```text
train: 枠のない人が写った写真 41枚を外した（のこり 5934枚）
val: 枠のない人が写った写真 27枚を外した（のこり 1645枚）
    crow-d1qz0: 9枚
    crow-detection-xxwmt: 5枚
    crow-a8zp8: 4枚
    human-or-not-human-opsok: 49枚
    people-jinpn: 1枚
```

`human-or-not-human-opsok` が多いのは、写真の中の一部の人にしか枠がないものがあるためです。外した写真の名前は `data/skipped.txt` にあるので、何枚かを `xdg-open data/train2017/0-1285.jpg` のように開いて、枠のない人が写っているかを見ます。仮装や絵の人も外れますが、少しなので問題ありません。`make_data.py` を打ち直したら、これも打ち直します（`data` が作り直されるため）。

| できるファイル | いつ・何か |
| --- | --- |
| `yolox_nano.pth` | `curl` のあと。Megvii が COCO（80種類の物の写真）で学習したモデル。5 の学習も、ここから学び始める |
| `data/skipped.txt` | 外した写真の名前、データセット、人の確かさ（1行に1枚） |

| 出たもの | 原因と直し方 |
| --- | --- |
| `No module named 'yolox'` | 学習の道具の環境に入っていない。`source .venv/bin/activate` してから打つ |
| `No such file or directory: 'yolox_nano.pth'` | `curl` を打っていないか、ちがうフォルダで打った。`cd ~/dev/crow-model` して `curl` から打つ |

4. 次の `crow_exp.py`（学習の設定）を `~/dev/crow-model` に作る

```python
# crow_exp.py  ― YOLOX の学習の設定（いちばん小さい YOLOX-Nano を、192×192 の写真で学ぶ）
import torch.nn as nn
from yolox.exp import Exp as BaseExp


class Exp(BaseExp):
    def __init__(self):
        super().__init__()
        self.num_classes = 2                        # 0: crow、1: person
        self.depth, self.width = 0.33, 0.25         # YOLOX-Nano の大きさ
        self.input_size = self.test_size = (192, 192)  # AI カメラが見る写真の大きさ
        self.multiscale_range = 2                   # 学習中は 128〜256 の大きさでも学ぶ
        self.mosaic_prob, self.mosaic_scale = 0.5, (0.5, 1.5)
        self.enable_mixup = False
        self.act = "relu"                           # int8 にしても崩れにくい ReLU にする
        self.data_dir = "data"
        self.train_ann, self.val_ann = "train.json", "val.json"
        self.max_epoch = 100                        # 写真を全部見る回数
        self.exp_name = "crow"                      # 学習の結果は YOLOX_outputs/crow に入る

    def get_model(self):
        from yolox.models import YOLOX, YOLOPAFPN, YOLOXHead
        if "model" not in self.__dict__:
            ch = [256, 512, 1024]
            backbone = YOLOPAFPN(self.depth, self.width, in_channels=ch, act=self.act, depthwise=True)
            head = YOLOXHead(self.num_classes, self.width, in_channels=ch, act=self.act, depthwise=True)
            self.model = YOLOX(backbone, head)
            for m in self.model.modules():
                if isinstance(m, nn.BatchNorm2d):
                    m.eps, m.momentum = 1e-3, 0.03
            self.model.head.initialize_biases(1e-2)
        return self.model
```

`input_size` の 192 は、AI カメラが見る写真の大きさ（192×192）です。

5. 学習する

```bash
python3 -m yolox.tools.train -f crow_exp.py -d 1 -b 32 --fp16 -c yolox_nano.pth
```

3 で落とした `yolox_nano.pth`（COCO で学習したモデル）から学び始めるので、早く覚えます。RTX 5060（ノート PC 用）では、写真 5,900枚で 27分くらいかかりました。写真が多いほど長くなります。

画面には、次のような行が出ます（一部。数は例です）。

```text
2026-12-26 06:40:45 | WARNING  | yolox.utils.checkpoint:24 - Shape of head.cls_preds.0.weight in checkpoint is torch.Size([80, 64, 1, 1]), while shape of head.cls_preds.0.weight in model is torch.Size([2, 64, 1, 1]).
2026-12-26 06:54:11 | INFO     | yolox.core.trainer:270 - epoch: 47/100, iter: 30/186, gpu mem: 511Mb, mem: 7.1Gb, iter_time: 0.078s, data_time: 0.001s, total_loss: 3.5, iou_loss: 1.9, l1_loss: 0.0, conf_loss: 1.1, cls_loss: 0.5, lr: 2.517e-03, size: 128, ETA: 0:14:56
per class AP:
| class   | AP     | class   | AP     |
|:--------|:-------|:--------|:-------|
| crow    | 66.790 | person  | 26.642 |
2026-12-26 07:07:50 | INFO     | yolox.core.trainer:200 - Training of experiment is done and the best AP is 46.72
```

| 出たもの | 意味 |
| --- | --- |
| `Shape of head.cls_preds.0.weight …` の WARNING | 80種類を見分ける最後の層を、2種類（crow・person）に作り直した。問題ない |
| `epoch: 47/100` | 写真を全部見た回数。100 で終わる。`ETA` は残りの時間 |
| `total_loss` | まちがいの大きさ。だんだん小さくなる |
| `per class AP` の表 | 10 epoch ごとの、確かめの写真での成績（0〜100。大きいほどよい） |
| `Training of experiment is done` | 学習が終わった |

| 出たもの | 原因と直し方 |
| --- | --- |
| `CUDA out of memory` | GPU のメモリが足りない。`-b 32` を `-b 16` にする |
| `No such file or directory: 'data/annotations/train.json'` | `~/dev/crow-model` でない所で打った。`cd ~/dev/crow-model` してから打つ |

| できるファイル | いつ・何か |
| --- | --- |
| `YOLOX_outputs/crow/best_ckpt.pth` | 学習の間に、確かめの写真の成績がいちばんよかったときのモデル |
| `YOLOX_outputs/crow/train_log.txt` | 画面に出たものと同じ記録 |

6. 次の `export.py` を作り、`python3 export.py` と打つ。入り口を AI カメラの写真（RGB の 0〜1）に、出口を AI カメラのファームが読む形（YOLOv8 と同じ 1 × 6 × 756）に合わせて、数を整数（int8）にする

```python
# export.py  ― 使い方: python3 export.py（学習のあと。AI カメラで動く int8 の TFLite を作る）
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
import torch
import torch.nn.functional as F
from yolox.exp import get_exp
from yolox.utils import fuse_model

SIZE = 192                                          # crow_exp.py の input_size と同じ
CKPT = "YOLOX_outputs/crow/best_ckpt.pth"            # 学習でいちばん成績のよかったモデル

model = get_exp("crow_exp.py").get_model().eval()
model.load_state_dict(torch.load(CKPT, map_location="cpu", weights_only=False)["model"])

# 入り口: AI カメラは RGB の 0〜1 を入れるが、YOLOX は BGR の 0〜255 で学んだ。
# 最初の Focus（1ドットおきに4つに分けて並べる）と 3×3 の畳み込みを、同じ計算の 6×6 の畳み込み1つに
# 置き換え、重みを 255 倍して BGR を RGB に並べ替える（NPU は1ドットおきの切り出しが苦手）
stem = model.backbone.backbone.stem.conv
w = stem.conv.weight.data                           # 出口 × 12（4つ × BGR）× 3 × 3
kernel = torch.zeros(w.shape[0], 3, 6, 6)
for g, (dy, dx) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
    for c in range(3):
        kernel[:, 2 - c, dy::2, dx::2] = w[:, g * 3 + c] * 255
stem.conv = torch.nn.Conv2d(3, w.shape[0], 6, 2, 2, bias=False)
stem.conv.weight.data = kernel
model.backbone.backbone.stem = stem
fuse_model(model)


class Camera(torch.nn.Module):
    """出口を、AI カメラのファームが読む YOLOv8 の形（1 × (4 + クラス) × 756）にする。
    int8 では、つなぐ数どうしが同じ目盛りになるので、枠も確かさも 0〜1 にしてからつなぐ"""

    def __init__(self, model):
        super().__init__()
        self.model = model

    def forward(self, x):
        head, outs = self.model.head, []
        for k, f in enumerate(self.model.backbone(x)):    # 写真の 1/8・1/16・1/32 の大きさのます目
            stride = head.strides[k]
            f = head.stems[k](f)
            reg_feat = head.reg_convs[k](f)
            obj = head.obj_preds[k](reg_feat).flatten(2).sigmoid()       # 何かがある確かさ
            cls = head.cls_preds[k](head.cls_convs[k](f)).flatten(2).sigmoid()  # クラスごとの確かさ
            n, s = SIZE // stride, stride / SIZE
            gy, gx = torch.meshgrid(torch.arange(n), torch.arange(n), indexing="ij")
            pos = torch.stack([gx, gy]).reshape(1, 2, -1).float() * s    # ます目の位置（0〜1）
            p = head.reg_preds[k]                         # 枠の x・y・幅・高さを出す畳み込みを、2つに分ける
            xy = (F.conv2d(reg_feat, p.weight[:2] * s, p.bias[:2] * s).flatten(2) + pos).clamp(0, 1)
            wh = F.conv2d(reg_feat, p.weight[2:], p.bias[2:] + math.log(s)).flatten(2).clamp(max=0).exp()
            outs.append(torch.cat([xy, wh, obj * cls], 1))  # 枠の真ん中・幅と高さ・確かさ（どれも 0〜1）
        return torch.cat(outs, 2)


torch.onnx.export(Camera(model), torch.zeros(1, 3, SIZE, SIZE), "crow.onnx", opset_version=13,
                  input_names=["images"], output_names=["output"], dynamo=False)

# 数を整数（int8）にする。確かめの写真 200枚で、それぞれの数の範囲を決める
photos = sorted(Path("data/val2017").iterdir())[:200]
calib = [cv2.resize(cv2.imread(str(p)), (SIZE, SIZE))[:, :, ::-1] / 255 for p in photos]
np.save("calib.npy", np.array(calib, dtype=np.float32))
subprocess.run(["onnx2tf", "-i", "crow.onnx", "-o", "crow_tflite", "-tb", "tf_converter", "-oiqt",
                "-cind", "images", "calib.npy", "[[[[0,0,0]]]]", "[[[[1,1,1]]]]",
                "-v", "error"], check=True)
print("crow_tflite/crow_full_integer_quant.tflite を作った")
```

1分くらいかかります。途中で `DeprecationWarning`（古い書き出し方を使っている、という知らせ）などが出ますが、最後に `crow_tflite/crow_full_integer_quant.tflite を作った` と出れば成功です。

7. 次の `check.py` を作り、`python3 check.py` と打つ。確かめの写真のカラスを、AI カメラと同じ読み方で数えて、整数にする前のモデルとくらべる

```python
# check.py  ― 使い方: python3 check.py（確かめの写真のカラスを、AI カメラと同じ読み方で数える）
import json

import cv2
import numpy as np
import onnxruntime
from ai_edge_litert.interpreter import Interpreter

SIZE = 192
SCORE = 60                          # ピコのプログラムの SCORE と同じ（これ以上の枠だけ数える）
CROW = 0


def iou(a, b):
    w = min(a[0] + a[2] / 2, b[0] + b[2] / 2) - max(a[0] - a[2] / 2, b[0] - b[2] / 2)
    h = min(a[1] + a[3] / 2, b[1] + b[3] / 2) - max(a[1] - a[3] / 2, b[1] - b[3] / 2)
    inter = max(w, 0) * max(h, 0)
    return inter / (a[2] * a[3] + b[2] * b[3] - inter + 1e-9)


def boxes_of(v):
    """AI カメラのファーム（SSCMA-Micro の YOLOv8）と同じ読み方: 6 × 756 → (x, y, w, h, 確かさ, クラス)"""
    found = []
    for i in np.flatnonzero(v[4:].max(0) * 100 > SCORE):
        found.append((*v[:4, i] * SIZE, v[4:, i].max() * 100, v[4:, i].argmax()))
    found.sort(key=lambda b: -b[4])
    kept = []
    for b in found:                                 # 同じクラスで 45% より重なる枠は、確かさの低いほうを消す
        if all(b[5] != k[5] or iou(b, k) <= 0.45 for k in kept):
            kept.append(b)
    return kept


tflite = Interpreter("crow_tflite/crow_full_integer_quant.tflite")
tflite.allocate_tensors()
inp, out = tflite.get_input_details()[0], tflite.get_output_details()[0]
scale, zero = out["quantization"]
onnx = onnxruntime.InferenceSession("crow.onnx")

data = json.load(open("data/annotations/val.json"))
truth = {}
for a in data["annotations"]:
    if a["category_id"] == CROW + 1:
        truth.setdefault(a["image_id"], []).append(a["bbox"])
count = {"小数のモデル（crow.onnx）": [0, 0], "AI カメラの形（int8）": [0, 0]}
crows = 0
for image in data["images"]:
    photo = cv2.resize(cv2.imread("data/val2017/" + image["file_name"]), (SIZE, SIZE))[:, :, ::-1]
    sx, sy = SIZE / image["width"], SIZE / image["height"]
    real = [((x + w / 2) * sx, (y + h / 2) * sy, w * sx, h * sy) for x, y, w, h in truth.get(image["id"], [])]
    crows += len(real)
    tflite.set_tensor(inp["index"], (photo.astype(np.int16) - 128).astype(np.int8)[None])  # ファームと同じ
    tflite.invoke()
    results = {
        "小数のモデル（crow.onnx）": onnx.run(None, {"images": np.ascontiguousarray(photo.transpose(2, 0, 1)[None]) / np.float32(255)})[0][0],
        "AI カメラの形（int8）": (tflite.get_tensor(out["index"])[0].astype(np.float32) - zero) * scale,
    }
    for name, v in results.items():
        mine = [b for b in boxes_of(v) if b[5] == CROW]
        count[name][0] += sum(any(iou(b, r) >= 0.5 for b in mine) for r in real)   # 見つけたカラス
        count[name][1] += sum(all(iou(b, r) < 0.5 for r in real) for b in mine)    # カラスのいない所の枠

print(f"確かめの写真 {len(data['images'])}枚、カラス {crows}羽")
for name, (hit, wrong) in count.items():
    print(f"{name}: {hit}羽を見つけた・まちがい {wrong}")
```

うまくいくと、次のように出ます（数は例です）。

```text
確かめの写真 1645枚、カラス 1687羽
小数のモデル（crow.onnx）: 1386羽を見つけた・まちがい 84
AI カメラの形（int8）: 1362羽を見つけた・まちがい 103
```

| 出た数 | すること |
| --- | --- |
| AI カメラの形が、小数のモデルの9割以上 | 整数にしても崩れていない。次へ |
| AI カメラの形が、小数のモデルよりずっと少ない | 整数にしたときに崩れている。`crow_exp.py` に `self.act = "relu"` があるかを見て、学習し直す |

8. AI カメラの NPU で動く形にする

```bash
curl -LO https://files.seeedstudio.com/sscma/configs/vela_config.ini
vela --accelerator-config ethos-u55-64 --config vela_config.ini --system-config My_Sys_Cfg \
     --memory-mode My_Mem_Mode_Parent --output-dir vela crow_tflite/crow_full_integer_quant.tflite
```

出たものの中に、次の2行があれば成功です。`CPU operators` が 0 でないと、AI カメラでは動きません（ファームの CPU で動かせる計算が少ないため）。

```text
CPU operators = 0 (0.0%)
NPU operators = 203 (100.0%)
```

| できるファイル | いつ・何か |
| --- | --- |
| `crow.onnx` | `export.py` のあと。ほかの道具が読める形（ONNX）にした、小数のモデル |
| `crow_tflite/crow_full_integer_quant.tflite` | `export.py` のあと。数を整数（int8）にして小さくしたモデル |
| `vela/crow_full_integer_quant_vela.tflite` | `vela` のあと。AI カメラの NPU（Ethos-U55）で動く形。これを AI カメラに送る |

9. AI カメラにモデルを書き込む。次の `flash_model.py` を `~/dev/crow-model` に作る。AI カメラを USB-C でつなぎ、学習の環境のまま `python3 flash_model.py vela/crow_full_integer_quant_vela.tflite` と打つ。`→ 基板のリセットボタンを1回押す` と出たら、60秒のうちに、AI カメラの基板のリセットボタンを1回だけ押す。1分半くらいで終わる

```python
# flash_model.py  ― 使い方: python3 flash_model.py vela/crow_full_integer_quant_vela.tflite（学習の環境で）
# AI カメラにモデルを書き込み、名前とクラスを覚えさせ、5回見させて確かめる。
# 送る順は Himax の xmodem_send.py（MIT）と同じ: 書く場所の知らせ → モデル → 起こし直す
# https://github.com/HimaxWiseEyePlus/Seeed_Grove_Vision_AI_Module_V2/tree/main/xmodem
import argparse
import base64
import hashlib
import io
import json
import sys
import time
from pathlib import Path

import serial
import xmodem

PORT = "/dev/ttyACM0"               # AI カメラの USB
ADDRESS = 0x400000                  # AI カメラのソフトがモデルを読む場所（AT+MODEL? の address 4194304）
READY = b"Send data using the xmodem protocol from your terminal"
AGAIN = b"Do you want to end file transmission and reboot system? (y)"


def read_json(s):
    """1行読んで JSON にする。返事でない行・途中で切れた行は None"""
    try:
        return json.loads(s.readline())
    except ValueError:
        return None


def at(s, cmd, wait=3.0):
    """AT コマンドを1つ送り、その返事を返す。途中に来る見張りの結果は捨てる"""
    s.timeout = 0.5
    s.reset_input_buffer()
    s.write((cmd + "\r\n").encode())
    name = cmd[3:].split("=")[0]
    end = time.time() + wait
    while time.time() < end:
        msg = read_json(s)
        if msg and msg.get("name") == name and msg.get("type") == 0:
            return msg
    return None


def wait_for(s, text, seconds):
    """text の行が来るまで待つ。来なければ False"""
    s.timeout = 1
    end = time.time() + seconds
    while time.time() < end:
        if text in s.readline():
            return True
    return False


def enter_xmodem(s):
    """リセットボタンで起こし直してもらい、起きてすぐの間に「1」を送って、書き込みの形に入れる"""
    print("→ 基板のリセットボタンを1回押す（1回だけ。2回押すと、書き込みの形から抜ける）")
    s.timeout = 0.05
    buf, end = b"", time.time() + 60
    while time.time() < end:
        buf = (buf + s.read(256))[-400:]
        if READY in buf:
            return True
        s.write(b"1\r")
    return False


def quiet(s, gap=0.5, longest=5):
    """基板の字が止まるまで読み捨てる。字の途中で送り始めると、xmodem が字を合図とまちがえて失敗する"""
    s.timeout = gap
    end = time.time() + longest
    while s.read(256) and time.time() < end:
        pass


def send(modem, name, data, packet=128):
    """xmodem で送る。10% ごとに進みを出す"""
    total, shown = -(-len(data) // packet), [-1]

    def progress(n, ok, err):
        p = n * 10 // total
        if p != shown[0]:
            shown[0] = p
            print(f"\r  {name}: {p * 10}%（エラー {err}）", end="", flush=True)
    ok = modem.send(io.BytesIO(data), callback=progress)
    print()
    return ok


def main():
    p = argparse.ArgumentParser()
    p.add_argument("model")
    p.add_argument("--name", default="crow (YOLOX-Nano 192)")
    p.add_argument("--classes", nargs="+", default=["crow", "person"])
    a = p.parse_args()
    model = Path(a.model).resolve()
    data = model.read_bytes()
    print(f"モデル {model.name}（{len(data) / 1024:.0f} KB）、クラス {a.classes}")

    try:
        s = serial.Serial(PORT, 921600, timeout=0.5)
    except serial.SerialException as e:
        sys.exit(f"{PORT} を開けない（view.py などが開いていないか確かめる）: {e}")
    at(s, "AT+BREAK")                                          # 見張っている途中なら止める

    if not enter_xmodem(s):
        sys.exit("60秒のうちに書き込みの形に入れなかった。もう一度動かして、リセットボタンを押す")
    print("書き込みの形に入った")
    time.sleep(1)                                              # ここからは xmodem_send.py と同じ順
    s.reset_input_buffer()
    s.write(b"1\r")
    time.sleep(1)
    s.reset_input_buffer()
    s.write(b"n\r")
    quiet(s)                                                   # 字が止まるのを待つ
    s.timeout = 60
    modem = xmodem.XMODEM(getc=lambda n, timeout=1: s.read(n), putc=lambda d, timeout=1: s.write(d), mode="xmodem")
    head = bytes([0xC0, 0x5A, *ADDRESS.to_bytes(4, "little"), *(0).to_bytes(4, "little"), 0x5A, 0xC0]) + b"\xff" * 116
    if not send(modem, f"書く場所の知らせ（{ADDRESS:#x}）", head):
        sys.exit("書く場所の知らせを送れなかった。基板はそのまま。もう一度")
    if not wait_for(s, AGAIN, 30):
        sys.exit("基板から次の合図が来なかった")
    time.sleep(1)
    s.reset_input_buffer()
    s.write(b"n\r")
    quiet(s)                                                   # 字が止まるのを待つ
    s.timeout = 60
    if not send(modem, "モデル", data):
        sys.exit("モデルを送れなかった。もう一度書き込む（前のモデルは消えているかもしれない）")
    if not wait_for(s, AGAIN, 60):
        sys.exit("書き終わりの合図が来なかった")
    s.write(b"y\r")                                            # 書き終わり。基板を起こし直す
    print("書き終わった。基板を起こし直す")

    time.sleep(3)
    info = {"model_id": model.stem, "version": time.strftime("%Y-%m-%d", time.localtime(model.stat().st_mtime)),
            "model_name": a.name, "model_format": "tfLite", "task": "1", "author": "makini-co", "classes": a.classes,
            "arguments": {"task": "detect", "size": round(len(data) / 1024, 2), "conf": 60, "iou": 45},
            "checksum": hashlib.md5(data).hexdigest()}
    msg = at(s, 'AT+INFO="' + base64.b64encode(json.dumps(info, separators=(",", ":")).encode()).decode() + '"')
    print("名前とクラスを覚えさせた" if msg and msg["code"] == 0 else f"AT+INFO に失敗した: {msg}")

    s.timeout = 1
    s.reset_input_buffer()
    s.write(b"AT+INVOKE=5,0,1\r\n")                            # 5回見させる（写真は送らない）
    k, end = 0, time.time() + 15
    while k < 5 and time.time() < end:
        msg = read_json(s)
        if not msg or msg.get("name") != "INVOKE":
            continue
        if msg.get("code") != 0:
            print(f"  見させられない: {msg}")
            break
        if msg.get("type") == 1:
            k += 1
            d = msg["data"]
            boxes = [f"{a.classes[b[5]] if b[5] < len(a.classes) else b[5]} {b[4]}" for b in d["boxes"]]
            print(f"  {k}回め 推論 {d['perf'][1]}ミリ秒 枠 {boxes or 'なし'}")
    s.close()


if __name__ == "__main__":
    main()
```

送り方は、AI カメラのチップを作った Himax の [xmodem_send.py](https://github.com/HimaxWiseEyePlus/Seeed_Grove_Vision_AI_Module_V2/tree/main/xmodem)（MIT）と同じです。リセットのすぐあとに `1` を送ると、基板は書き込みの形（xmodem）で待つので、書く場所（0x400000。AI カメラのソフトがモデルを読む所）の知らせと、モデルを送ります。書いたあと、モデルの名前とクラスを `AT+INFO` で覚えさせ、5回見させて確かめます。

次のように、`書き終わった` と `名前とクラスを覚えさせた` のあとに5回分の行が出れば成功です。推論（1枚を見分ける時間）は 35ミリ秒くらいです。カメラの前にカラスも人もいなければ、枠は `なし` です。

```text
モデル crow_full_integer_quant_vela.tflite（919 KB）、クラス ['crow', 'person']
→ 基板のリセットボタンを1回押す（1回だけ。2回押すと、書き込みの形から抜ける）
書き込みの形に入った
  書く場所の知らせ（0x400000）: 100%（エラー 0）
  モデル: 100%（エラー 0）
書き終わった。基板を起こし直す
名前とクラスを覚えさせた
  1回め 推論 36ミリ秒 枠 なし
  2回め 推論 35ミリ秒 枠 なし
  3回め 推論 35ミリ秒 枠 なし
  4回め 推論 35ミリ秒 枠 なし
  5回め 推論 35ミリ秒 枠 なし
```

| 出たもの | 原因と直し方 |
| --- | --- |
| `60秒のうちに書き込みの形に入れなかった` | リセットボタンが押されなかった。もう一度打ち、`→` の行が出てから押す |
| `書く場所の知らせを送れなかった` | リセットボタンを2回押して、書き込みの形から抜けた。基板はそのまま。もう一度打って、1回だけ押す |
| `モデルを送れなかった` | 送る途中で USB-C が抜けたか、基板が起き直した。もう一度打つ（前のモデルは消えているかもしれないが、書き直せば戻る） |
| `/dev/ttyACM0 を開けない` | つながっていないか、udev ルールが入っていない（「AI カメラを用意する」の手順3・4） |
| `No module named 'xmodem'` | 学習の環境に入っていない（`source .venv/bin/activate`）か、手順1で `xmodem` を入れていない |
| `AT+INFO に失敗した` | 書き込みは済んでいる。もう一度打てば、名前とクラスも入る |

10. 写真と枠を見る。次の `view.py` を `~/dev/crow-model` に作り、学習の環境のまま `python3 view.py` と打つ。AI カメラの写真が3倍（720×720）の窓に出て、見つけた物に枠と点数が付く（`crow` は赤、`person` は黄）。カラスの写真を印刷するか、スマホの画面に出してカメラに見せ、`crow` の枠が付けば成功。**q** で終わり、**s** でそのときの写真を `shots/` に残す

```python
# view.py  ― 使い方: python3 view.py（学習の環境で。窓に出す。q で終わる。s でその写真を shots/ に残す）
#                    python3 view.py --save 20（窓は出さず、枠を描いた写真を 20枚 shots/ に残す）
# AI カメラの写真と枠を見る。クラスの名前は、flash_model.py で覚えさせた名前（AT+INFO）を使う。
import argparse
import base64
import json
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import serial

PORT = "/dev/ttyACM0"               # AI カメラの USB
COLORS = [(0, 0, 255), (0, 200, 255), (255, 128, 0), (0, 200, 0)]   # crow は赤、person は黄（BGR）
SHOTS = Path("shots")


def read_json(s):
    """1行読んで JSON にする。返事でない行・途中で切れた行は None"""
    try:
        return json.loads(s.readline())
    except ValueError:
        return None


def classes(s):
    """AI カメラに覚えさせたクラスの名前"""
    s.reset_input_buffer()
    s.write(b"AT+INFO?\r\n")
    end = time.time() + 3
    while time.time() < end:
        msg = read_json(s)
        if msg and msg.get("name") == "INFO?":
            try:
                return json.loads(base64.b64decode(msg["data"]["info"]))["classes"]
            except (KeyError, ValueError, TypeError):
                return []
    return []


def draw(img, boxes, names, scale):
    """枠 [x の真ん中, y の真ん中, 幅, 高さ, 点数, クラス] を、scale 倍にした写真に描く"""
    img = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_NEAREST)
    for cx, cy, w, h, score, c in boxes:
        x, y = int((cx - w / 2) * scale), int((cy - h / 2) * scale)
        color = COLORS[c % len(COLORS)]
        cv2.rectangle(img, (x, y), (x + int(w * scale), y + int(h * scale)), color, 2)
        label = f"{names[c] if c < len(names) else c} {score}"
        cv2.putText(img, label, (x + 4, max(y - 6, 16)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return img


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--save", type=int, default=0, help="窓を出さずに、この枚数を shots/ に残す")
    p.add_argument("--scale", type=int, default=3, help="写真を何倍にして出すか（240×240 なので 3 で 720）")
    a = p.parse_args()

    s = serial.Serial(PORT, 921600, timeout=1)
    s.write(b"AT+BREAK\r\n")                                  # 見張っている途中なら止める
    time.sleep(0.3)
    names = classes(s)
    print(f"クラス {names or '（名前なし）'}")
    s.reset_input_buffer()
    s.write(b"AT+INVOKE=-1,0,0\r\n")                          # ずっと見させ、写真も送ってもらう
    SHOTS.mkdir(exist_ok=True)
    n, t0 = 0, time.time()
    try:
        while True:
            msg = read_json(s)
            if msg and msg.get("name") == "INVOKE" and msg.get("code") != 0:
                sys.exit(f"見させられない（モデルが入っていないかもしれない）: {msg}")
            if not msg or msg.get("name") != "INVOKE" or msg.get("type") != 1 or "image" not in msg["data"]:
                continue
            d = msg["data"]
            jpg = np.frombuffer(base64.b64decode(d["image"]), np.uint8)
            img = cv2.imdecode(jpg, cv2.IMREAD_COLOR)        # 文字にした JPEG を、写真に戻す
            if img is None:
                continue
            n += 1
            shown = draw(img, d["boxes"], names, a.scale)
            if a.save:
                path = SHOTS / f"{time.strftime('%Y%m%d-%H%M%S')}-{n:03d}.jpg"
                cv2.imwrite(str(path), shown)
                print(f"{n}枚め 推論 {d['perf'][1]}ミリ秒 枠 {d['boxes']} → {path}")
                if n >= a.save:
                    break
                continue
            cv2.putText(shown, f"{n / (time.time() - t0):.0f} fps  q: end  s: save", (8, shown.shape[0] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            cv2.imshow("AI camera", shown)
            key = cv2.waitKey(1) & 0xFF
            if key == ord("q") or cv2.getWindowProperty("AI camera", cv2.WND_PROP_VISIBLE) < 1:
                break
            if key == ord("s"):
                path = SHOTS / f"{time.strftime('%Y%m%d-%H%M%S')}.jpg"
                cv2.imwrite(str(path), shown)
                print(f"残した: {path}")
    except KeyboardInterrupt:
        pass
    finally:
        s.write(b"AT+BREAK\r\n")                              # 見張りを止めて終わる
        s.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
```

ターミナルには、はじめに次の1行が出て、あとは窓に出ます。窓の左下の `fps` は、1秒に何枚見ているか（10 くらい）です。

```text
クラス ['crow', 'person']
```

窓を出せないとき（ssh でつないでいるときなど）は、`python3 view.py --save 5` と打つと、枠を描いた写真を5枚、`shots/` に残します。

```text
クラス ['crow', 'person']
1枚め 推論 35ミリ秒 枠 [] → shots/20261230-124604-001.jpg
2枚め 推論 36ミリ秒 枠 [] → shots/20261230-124604-002.jpg
3枚め 推論 36ミリ秒 枠 [] → shots/20261230-124604-003.jpg
4枚め 推論 36ミリ秒 枠 [] → shots/20261230-124605-004.jpg
5枚め 推論 36ミリ秒 枠 [] → shots/20261230-124605-005.jpg
```

枠の数は、左から、枠の真ん中の x・y、幅、高さ（AI カメラの写真の 240×240 ドットで）、点数、クラスの番号（0 が crow、1 が person）です。カメラの前に何もなければ `[]` です。

| できるファイル | いつ・何か |
| --- | --- |
| `shots/20261230-124604.jpg` | 窓で **s** を押したとき。枠を描いた写真（720×720） |
| `shots/20261230-124604-001.jpg` … | `--save` のとき。1枚ごとに番号が付く |

| 出たもの | 原因と直し方 |
| --- | --- |
| `見させられない（モデルが入っていないかもしれない）` | AI カメラにモデルが入っていない。手順9をやり直す |
| `クラス （名前なし）` | `flash_model.py` を使わずに入れたモデル（SenseCraft AI で入れたものなど）。枠には、名前の代わりにクラスの番号が出る |
| `QFontDatabase: Cannot find font directory` や `Ignoring XDG_SESSION_TYPE=wayland` | 気にしなくてよい。窓の字は OpenCV が描くので、窓はそのまま出る |

公開の写真は、AI カメラで撮る写真とは、遠さや明るさ、写り方がちがいます。足りるかは、次の「遠さと暗さを確かめる」で測ります。

### 遠さと暗さを確かめる

[role:sw]

首振りに付ける前に、AI カメラと PC だけで、カラスを何 m 先まで見つけられるかを測ります。首振りがまだできていなくても、先にやれます。このカメラで足りるかは、ここで決まります。

AI カメラが見分けに使う写真は 192×192 ドットと小さいので、遠いカラスはとても小さく写ります（下は計算で描いた図）。

![遠いカラスほど、写真には小さく写る](images/crow-size.svg)

1. カラスの写真を、くちばしの先から尾の先までが **55cm** くらいになるように印刷する（A3 を2枚つなぐ）。段ボールに貼り、カラスの形に切り抜く。この板は「水が当たる所を測る」でも使う
2. 広い所（駐車場など）に AI カメラと PC を持っていき、AI カメラを台に固定する。板を、カメラから **3m** の所に横向きに置く
3. 次の `ai_range.py` を `~/dev/crow-model` に作る。`view.py` を動かしていたら止め（**q**）、`python3 ai_range.py 3m` と打つ（学習の環境の中でも外でもよい）
4. 板を 5m・7m・10m に動かして、同じように測る（`python3 ai_range.py 5m` …）
5. 日の出のころか日の入りのころにも、5m と 10m を測る（`python3 ai_range.py 5m-asa` …）。カラスは朝早くから来る

```python
# ai_range.py  ― 使い方: python3 ai_range.py 10m（うしろの文字は、出る行と写真の名前になる）
import base64
import json
import sys
import time

import serial                       # 3章で apt で入れた pyserial

PORT = "/dev/ttyACM0"               # AI カメラの USB。ls /dev/ttyACM* /dev/ttyUSB* で確かめる
SHOTS = 20                          # 何枚見分けるか
SCORE = 60                          # ピコのプログラムの SCORE と同じ（これ以上の枠だけ数える）
CROW = 0                            # クラスの番号（data.yaml の 0: crow）

name = sys.argv[1]
done, found = 0, []                 # 見分けた枚数と、見つけたカラスの (確かさ, 幅, 高さ)
with serial.Serial(PORT, 921600, timeout=5) as s:
    s.write(b"AT+BREAK\r\n")        # 見分けている途中なら止める
    time.sleep(0.5)
    s.reset_input_buffer()
    while done < SHOTS:
        s.write(b"AT+INVOKE=1,0,0\r\n")                 # 1枚だけ見分けて、写真も送ってもらう
        data, t0 = None, time.time()
        while data is None and time.time() - t0 < 5:
            try:
                msg = json.loads(s.read_until(b"}\n").strip())
            except ValueError:
                continue
            if msg.get("type") == 1:                     # 見分けた結果（type 0 は命令への返事）
                data = msg.get("data")
        if not isinstance(data, dict):
            sys.exit("結果が来なかった")
        done += 1
        if done == 1 and data.get("image"):              # 1枚めは写真も残す
            with open(f"range-{name}.jpg", "wb") as f:
                f.write(base64.b64decode(data["image"]))
        crows = [b for b in data.get("boxes", []) if b[5] == CROW and b[4] >= SCORE]
        if crows:
            x, y, w, h, score, target = max(crows, key=lambda b: b[4])
            found.append((score, w, h))

print(f"{name}: {SHOTS}枚のうち {len(found)}枚で見つけた")
if found:
    score, w, h = (sum(v) / len(found) for v in zip(*found))
    print(f"    確かさの平均 {score:.0f}、枠の大きさ 横 {w:.0f} × 縦 {h:.0f} ドット")
```

#### 出た数の読み方

```text
5m: 20枚のうち 19枚で見つけた
    確かさの平均 78、枠の大きさ 横 36 × 縦 21 ドット
10m: 20枚のうち 6枚で見つけた
    確かさの平均 63、枠の大きさ 横 19 × 縦 11 ドット
```

数は例です。枠の大きさは、AI カメラが撮った写真（240×240）の点で出ます。1枚めの写真は `range-5m.jpg` のような名前で残るので、ぶれや白くなった所がないかも見ます。

| 出た数 | すること |
| --- | --- |
| 18枚以上 | その遠さは足りる |
| 10〜17枚 | その遠さで撮った写真を足して、学習し直す（「見逃した写真を足す」） |
| 9枚以下で、枠の横が 20ドットくらいまで | カラスが小さすぎる。学習し直してもだめなら、写る範囲の狭いレンズに替える（レンズを替えられる OV5647 のカメラがある） |
| 昼は見つけるのに、暗いときは 9枚以下 | 暗い時間の写真を足して学習し直す（「見逃した写真を足す」）。それでもだめなら、明るい時間だけ見張らせる |
| `結果が来なかった` | AI カメラにモデルが入っていないか、帯の線が抜けている。`view.py` が動いたままでも出る |
| `could not open port /dev/ttyACM0` | ポートの名前が違う。`ls /dev/ttyACM* /dev/ttyUSB*` で出た名前を `PORT` に書く |
| `Device or resource busy` | Chrome の SenseCraft AI のページが、ポートを使っている。閉じる |
| `No module named 'serial'` | pyserial が入っていない。`sudo apt install python3-serial`（3章の手順3）か、学習の環境に入って（`source .venv/bin/activate`）動かす |

ベランダでは **5m** が 18枚以上なら、次へ進みます。10m は、牛舎で売る物のレンズを決めるための数なので、書き留めておきます。板は動かないので、本物のカラスより見つけやすいことも覚えておいてください。

### 見逃した写真を足す

[role:sw]

公開の写真だけでは見つけられないとき（遠い・暗い・ほかの物をカラスとまちがえる）は、AI カメラで撮った写真を足して学習し直します。AI カメラを USB-C で PC につなぎ、`view.py` は止めておきます（1つのポートを2つのプログラムで読むと、返事を取り合う）。

```python
# ai_photos.py  ― 使い方: python3 ai_photos.py（止めるのは Ctrl+C）
import base64
import json
import time
from datetime import datetime
from pathlib import Path

import serial                       # 3章で apt で入れた pyserial

PORT = "/dev/ttyACM0"               # AI カメラの USB。ls /dev/ttyACM* /dev/ttyUSB* で確かめる
EVERY = 2                           # 何秒ごとに撮るか
OUT = Path("photos")

OUT.mkdir(exist_ok=True)
with serial.Serial(PORT, 921600, timeout=5) as s:
    s.write(b"AT+BREAK\r\n")        # 見分けている途中なら止める
    time.sleep(0.5)
    s.reset_input_buffer()
    while True:
        s.write(b"AT+SAMPLE=1\r\n")  # 1枚撮って、JPEG を送ってもらう
        image = None
        t0 = time.time()
        while image is None and time.time() - t0 < 5:
            line = s.read_until(b"}\n").strip()          # 知らせは \r{…}\n の形
            try:
                msg = json.loads(line)
            except ValueError:
                continue
            data = msg.get("data")
            if isinstance(data, dict):
                image = data.get("image")
        if image:
            name = OUT / (datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg")
            name.write_bytes(base64.b64decode(image))
            print(name)
        else:
            print("写真が来なかった")
        time.sleep(EVERY)
```

ベランダのカラスの来る所に向けて動かすと、`photos/20261201-071502.jpg` のような名前で、写真が2秒ごとにたまります。見逃した遠さや時間に、カラスが写った写真を 100枚くらい集めます。まちがえた物（黒い袋・ほかの鳥）が写った写真や、自分が写った写真も混ぜます。

| 出たもの | 原因と直し方 |
| --- | --- |
| `could not open port /dev/ttyACM0` | ポートの名前が違う。`ls /dev/ttyACM* /dev/ttyUSB*` で出た名前を `PORT` に書く |
| `Device or resource busy` | Chrome の SenseCraft AI のページが、ポートを使っている。閉じる |
| `写真が来なかった` がくり返し出る | AI カメラの帯の線が抜けている。差し直して、USB-C を差し直す |

1. 枠を付ける。[Label Studio](https://labelstud.io/) を `uvx --python 3.11 label-studio start` で開き（uv が別の環境に入れて動かす。ブラウザでページが開く）、Object Detection のプロジェクトを作って、ラベルを `crow` と `person` にする。写真を入れ、カラスと人を四角で囲む。まちがえた物には枠を付けない
2. **Export** で **YOLO** を選んでダウンロードし、zip のまま `~/dev/crow-model/datasets` に入れる
3. 「学習して AI カメラに入れる」の2（`python3 make_data.py datasets/*`）からやり直す。自分の写真も、公開の写真といっしょに学習に入る

### 首振りの頭に付ける

[role:hw]

AI カメラ（基板とカメラ）を、透明なふたの防水の箱に入れて、ノズルの真上に付けます。カメラは透明なふた越しに見るので、レンズの穴はあけません。穴は、線を出す1つだけです。

1. 箱のうしろの面の下のほうに、ステップドリルで 16mm の穴をあけ、ケーブルグランド PG9 を付ける（ゴムの輪が箱の外側、ナットが内側）
2. 空のまま水をかけて、中がぬれないかを確かめる（やり方は「水をかけて確かめる」）。AI カメラを入れるのは、合格してから
3. 4芯のケーブルを 60cm に切り、グランドに通す。オス-オスのワイヤー4本を半分に切り、ケーブルの両端にオスの側を、はんだ付けして熱収縮チューブをかぶせる。色は、赤が 5V、黒が GND、白が SDA、緑が SCL
4. AI カメラの基板を箱の奥に両面テープで止め、カメラは、レンズが透明なふたにつくくらい前に、スポンジの両面テープで止める（ふたとの間があくと、光が映って写真が白くなる）。箱の中の端のオスを、基板の裏の黒い口に「ピコにつなぐ」の表のとおりに差し、乾燥剤を1袋入れる
5. PC につないで、学習の環境で `python3 view.py` を動かし、窓の写真が上下さかさまでないか、ふたの縁が写っていないかを確かめてから、USB-C を抜き、ふたのねじを締める。グランドも、ケーブルを引いても動かないまで締める
6. ふたの上の縁に、プラスチックの板を 2cm くらい出して付け、ひさしにする（レンズの前に雨の粒が付きにくい）
7. 首振りを逆さに吊るしたまま、上下のサーボの金具の下に、ゴムのかたまり（15mm）・カメラの箱・ノズルの順に重ねる。カメラの箱は、写真が正しい向きになるように、さかさまにしない。長い結束バンド2本を金具の穴に通し、全部をまとめて締める。前から見て、レンズとノズルが縦に1本の線（左右の真ん中）に並び、同じ向きを向くようにする
8. ケーブルとチューブを、首振りのうしろでゆるい輪にして、結束バンドで台に留める。電源を入れる前に、首を手でゆっくり左右・上下いっぱいに回し、線が引っぱられないか、箱がほかの物に当たらないかを見る

### ピコにつなぐ

[role:hw]

AI カメラの4芯のケーブルを、ブレッドボードにつなぎます。

![AI カメラとピコの配線](images/ai-wiring.svg)

![AI カメラとピコの回路図](images/ai-sch.svg)

| AI カメラ（裏の XIAO 用の口） | 線の色 | つなぐ先 |
| --- | --- | --- |
| D4（SDA） | 白 | ピコの 16番（GP12）の列 |
| D5（SCL） | 緑 | ピコの 17番（GP13）の列 |
| GND | 黒 | 下の − の列 |
| 5V | 赤 | 下の ＋ の列（5V） |

AI カメラの電気は、サーボと同じ 5V から取ります。だから、外に USB-C のケーブルを出さずにすみます。「5V」の穴は、基板の中のダイオードを通って電源につながっているので、USB-C で PC につないだままでも、電気はぶつかりません。

赤い線を、ピコの 3V3 や AI カメラの 3V3 の穴に入れないでください。

## 記録を残す

ベランダに置いたまま何日も動かすと、止まっていた・水が出なかったことがあっても、そのとき何が起きたかはわかりません。そこで、Serial Monitor に出す行を、ピコにさした microSD カードにも書いておきます。あとでカードを PC で読むと、いつ途切れたかと、そのわけの見当がつきます。

| 残る行 | いつ | わかること |
| --- | --- | --- |
| `電源が入った`・`固まったので、やり直した（AI カメラとのやりとり）` など | 起動したとき | 電源が切れたのか、ピコが固まったのか。固まったときは、そのとき何をしていたか |
| `動いている 5V の最低 4.96V 通信の失敗 0回 …` | 1分ごと | その時刻までは動いていた。5V が下がっていないか、AI カメラとのやりとりが失敗していないか |
| `水を出す …`・`水を止めた 5V の最低 4.71V` | 水を出したとき | 水を出す間に、5V がどこまで下がったか |
| `AI カメラにつながらない`・`AI カメラが戻った（44秒）` など | そのつど | Serial Monitor と同じ行。AI カメラが何秒途切れたか |

- 時計の部品は付けません。PC から時刻を1回送ると、そのあとの行に時刻が付きます（「時刻を合わせる」）。送る前の行にも、PC で読むときに時刻が付きます
- 水を出す前に書いておくので、水を出している間に電源が落ちても、`水を出す` の行は残ります
- microSD が入っていなくても、途中で抜けても、見張りは続けます。1分ごとに試し直し、戻ったら続きから書きます
- 1日に書くのは 200KB くらいです。16GB のカードなら、何年分も入ります

### 買う物

| 購入済 | もの | 数 | 担当 | 買う所 | メモ |
| --- | --- | --- | --- | --- | --- |
| [buy:sd-slot] | microSD の差し込み口（AE-MICRO-SD-DIP） | 1個 | [role:hw] | [秋月電子](https://akizukidenshi.com/catalog/g/g105488/) | 足が10本の小さな基板。ピンヘッダーは付いてくるので、自分ではんだ付けする。300円 |
| [buy:sd-card] | microSD カード（16GB） | 1枚 | [role:hw] | [秋月電子](https://akizukidenshi.com/catalog/g/g129380/) · [Amazon](https://www.amazon.co.jp/s?k=microSD+16GB) | 買ったままの FAT32 で使う。1,450円 |
| [buy:r10k-2] | 抵抗 10kΩ | 2本 | [role:hw] | [秋月電子](https://akizukidenshi.com/catalog/g/g125103/) · [Amazon](https://www.amazon.co.jp/s?k=%E6%8A%B5%E6%8A%97+10k%CE%A9) | 5V を半分にして、ピコで測る。100本で 100円 |
| [buy:jumper-mf6] | オス-メスのジャンパーワイヤー | 6本 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%83%A1%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-female.html) | 差し込み口とピコをつなぐ。AI カメラで買った物の残りでよい |

### microSD をつなぐ

[role:hw]

1. 差し込み口の基板に、ピンヘッダー（10本）をはんだ付けする（2章）
2. USB を外し、AC アダプターをコンセントから抜く
3. 差し込み口のピンに、オス-メスのジャンパーワイヤーのメスを差し、オスを表のピコのピンの列に差す。まず電気の2本（④・⑥）、次に信号の4本

![microSD と、5V を測る線の配線](images/sd-wiring.svg)

![microSD と、5V を測る線の回路図](images/sd-sch.svg)

| 差し込み口 | ピコ | ピンの番号 |
| --- | --- | --- |
| ④ VDD | 3V3 | 36番 |
| ⑥ VSS | GND | 23番 |
| ② CD/DAT3（CS） | GP17 | 22番 |
| ③ CMD（MOSI） | GP19 | 25番 |
| ⑤ CLK（SCK） | GP18 | 24番 |
| ⑦ DAT0（MISO） | GP16 | 21番 |
| ①・⑧・⑨・⑩ | つながない | — |

- ④ VDD は **3V3（36番）** です。5V（＋ の列）につなぐと、カードが壊れます
- 差し込み口の番号は、基板の印字で確かめます。（ ）の中は、SPI でつなぐときの名前です

![動画: microSD と 5V を測る線を1つずつつなぎ、つなぐたびに確かめる](videos/sd-wiring.mp4)

### microSD を確かめる

[role:both]

1. VS Code のターミナルで、SD カードのライブラリ [no-OS-FatFS](https://github.com/carlk3/no-OS-FatFS-SD-SDIO-SPI-RPi-Pico) をプロジェクトの中にダウンロードする（付録I と同じ物）

```bash
cd ~/dev/crow
git clone --depth 1 --branch v3.6.2 https://github.com/carlk3/no-OS-FatFS-SD-SDIO-SPI-RPi-Pico.git sdcard
```

`ls sdcard/src` で `CMakeLists.txt` が見えれば成功です。

2. `CMakeLists.txt` を3か所変える（`add_executable` に `hw_config.c`、その上に1行、`target_link_libraries` に2つ）

```cmake
add_subdirectory(sdcard/src)

add_executable(crow crow.cpp hw_config.c)

target_link_libraries(crow
        pico_stdlib
        hardware_pwm
        hardware_i2c
        hardware_adc
        no-OS-FatFS-SD-SDIO-SPI-RPi-Pico)
```

| 変えたところ | 意味 |
| --- | --- |
| `add_subdirectory(sdcard/src)` | ライブラリの `CMakeLists.txt` を読んで、いっしょにビルドする |
| `hw_config.c` | microSD をどのピンにつないだかを、ライブラリに教えるファイル |
| `hardware_adc` | 5V を測る（8章） |
| `no-OS-FatFS-SD-SDIO-SPI-RPi-Pico` | SD カードに、PC で読めるファイルを書く |

3. `crow.cpp` と同じフォルダに `hw_config.c` を作る

```c
// microSD のつなぎ方（SD カードのライブラリが読む）
#include "hw_config.h"
#include "sd_timeouts.h"

static spi_t spi = {
    .hw_inst = spi0,                 // GP16〜GP19 は SPI0
    .miso_gpio = 16,                 // GP16（21番）← 差し込み口の ⑦ DAT0
    .mosi_gpio = 19,                 // GP19（25番）→ 差し込み口の ③ CMD
    .sck_gpio = 18,                  // GP18（24番）→ 差し込み口の ⑤ CLK
    .baud_rate = 12 * 1000 * 1000,   // 12MHz（線が長いと、速くすると失敗しやすい）
};

static sd_spi_if_t spi_if = {
    .spi = &spi,
    .ss_gpio = 17,                   // GP17（22番）→ 差し込み口の ② CD/DAT3
};

static sd_card_t sd_card = {
    .type = SD_IF_SPI,
    .spi_if_p = &spi_if,
};

size_t sd_get_num() { return 1; }

sd_card_t *sd_get_by_num(size_t num) {
    return num == 0 ? &sd_card : NULL;
}

// カードが返事をしないときに待つ長さ（ミリ秒）。ライブラリのまま（2秒・3回）だと、
// カードが抜けたときに 1回書くだけで何秒も止まるので、短くする
sd_timeouts_t sd_timeouts = {
    .sd_command = 500,
    .sd_command_retries = 2,
    .sd_lock = 2000,
    .sd_spi_read = 500,
    .sd_spi_write = 500,
    .sd_spi_write_read = 500,
    .spi_lock = 2000,
    .rp2040_sdio_command_R1 = 10,
    .rp2040_sdio_command_R2 = 2,
    .rp2040_sdio_command_R3 = 2,
    .rp2040_sdio_rx_poll = 1000,
    .rp2040_sdio_tx_poll = 5000,
    .sd_sdio_begin = 1000,
    .sd_sdio_stopTransmission = 200,
};
```

4. 同じフォルダに `sdlog.h` を作る。記録の仕組みはここにまとめてあり、本番のプログラム（「カラスをねらう」）もこれを使う

```cpp
#pragma once
// 見張りの記録: Serial Monitor に出す行を、microSD の CROW.CSV にも残す（付録H「記録を残す」）
// 1行は「起動からの秒,時刻,文」。時刻は TIME の行で合わせるまで空（PC の crow_sd.py が、あとで付ける）
#include <cstdarg>
#include <cstdio>
#include <cstring>
#include <ctime>
#include "pico/stdlib.h"
#include "hardware/adc.h"
#include "hardware/watchdog.h"
#include "ff.h"
#include "hw_config.h"

const int DOG_MS = 3000;            // これだけ watchdog_update() がなければ、やり直す（ウォッチドッグ）
const uint V5 = 27;                 // GP27（32番）: 5V を 10kΩ 2本で半分にしてつないだ
const char *const LOG_NAME = "CROW.CSV";
const uint32_t ALIVE = 0x43524f57;  // 電源が入ってから一度でも動いた印。電源が切れると消える

// ウォッチドッグの scratch[0]〜[3] は、ウォッチドッグでやり直しても消えない（電源が切れると 0 に戻る）
// [0]: 今の時刻（1970年からの秒）、[1]: 今していること（文字の場所）、[3]: ALIVE

// 今していること。固まってやり直したとき、記録に「（AI カメラとのやりとり）」のように出す
struct Doing {
    uint32_t before;
    explicit Doing(const char *what) : before(watchdog_hw->scratch[1]) { watchdog_hw->scratch[1] = (uint32_t)what; }
    ~Doing() { watchdog_hw->scratch[1] = before; }
};

FATFS log_fs;
FIL log_file;
bool log_ok = false;                // カードに書ける
absolute_time_t log_retry;          // 書けないとき、次に試す時刻
char log_buf[4096];                 // カードに書く前に、ためておく所
int log_used = 0;
int log_lost = 0;                   // ためきれずに捨てた行
volatile uint32_t log_base = 0;     // 時刻（1970年からの秒）− 起動からの秒。0 は、まだ時刻を知らない
const char *log_why = "";           // 起動したわけ
volatile uint16_t v5_minute = 4095, v5_shot = 4095;   // 5V の最低（ADC の数。1分ごとの行の分と、水を出した分）
repeating_timer_t log_timer;

uint32_t up_sec() {
    return (uint32_t)(time_us_64() / 1000000);
}

// 今の時刻を "2027-03-10 06:12:41" の形で。知らなければ空
void time_text(char *out, size_t size) {
    out[0] = '\0';
    if (log_base == 0) return;
    time_t t = (time_t)log_base + up_sec();
    struct tm tm;
    gmtime_r(&t, &tm);
    strftime(out, size, "%Y-%m-%d %H:%M:%S", &tm);
}

// printf と同じ形で1行出す。Serial Monitor に出し、microSD に書く分にもためる（書くのは log_write）
__attribute__((format(printf, 1, 2))) void note(const char *fmt, ...) {
    char s[160];
    va_list ap;
    va_start(ap, fmt);
    vsnprintf(s, sizeof(s), fmt, ap);
    va_end(ap);
    printf("%s", s);
    size_t n = strlen(s);
    while (n > 0 && (s[n - 1] == '\n' || s[n - 1] == '\r')) s[--n] = '\0';
    char when[24];
    time_text(when, sizeof(when));
    uint64_t ds = time_us_64() / 100000;                  // 0.1秒の数
    int room = sizeof(log_buf) - log_used;
    int k = snprintf(log_buf + log_used, room, "%lu.%u,%s,%s\n", (unsigned long)(ds / 10), (unsigned)(ds % 10), when, s);
    if (k < room) log_used += k;
    else log_lost++;                                      // ためる所がいっぱい。この行は捨てる
}

// 5ms ごとに 5V を測って最低を覚え、今の時刻を scratch[0] に入れておく（割り込みで動く）
bool log_sample(repeating_timer_t *) {
    uint32_t sum = 0;
    for (int i = 0; i < 4; i++) sum += adc_read();
    uint16_t v = sum / 4;
    if (v < v5_minute) v5_minute = v;
    if (v < v5_shot) v5_shot = v;
    if (log_base != 0) watchdog_hw->scratch[0] = log_base + up_sec();
    return true;
}

// 前に呼んでからの 5V の最低（V）。v5_minute か v5_shot を渡す
float v5_lowest(volatile uint16_t &low) {
    uint16_t v = low;
    low = 4095;
    return v * 3.3f / 4095 * 2;                           // 10kΩ 2本で半分にしてあるので、2倍に戻す
}

// カードを読めるようにして、CROW.CSV を足していく形で開く
bool log_open() {
    sd_get_by_num(0)->state.m_Status |= STA_NOINIT;      // 抜き差ししたカードでも、初めから話し直す
    f_unmount("");
    if (f_mount(&log_fs, "", 1) != FR_OK) return false;
    if (f_open(&log_file, LOG_NAME, FA_OPEN_APPEND | FA_WRITE) != FR_OK) return false;
    f_puts(f_size(&log_file) == 0 ? "up,time,line\n" : "\n", &log_file);   // 空の行で、前の分と分ける
    return true;
}

// ためた行を microSD に書く。書けたら true。水を出している間は呼ばない（カードが遅いと数秒かかる）
bool log_write() {
    if (log_used == 0) return log_ok;
    if (!log_ok && absolute_time_diff_us(get_absolute_time(), log_retry) > 0) return false;   // 次に試す時刻まで待つ
    Doing d("microSD に書く");
    bool dog = watchdog_hw->ctrl & WATCHDOG_CTRL_ENABLE_BITS;
    if (dog) watchdog_enable(8000, true);                // 書く間だけ、ウォッチドッグを 8秒に延ばす
    bool was = log_ok;
    if (!log_ok) log_ok = log_open();
    UINT done = 0;
    bool ok = log_ok && f_write(&log_file, log_buf, log_used, &done) == FR_OK && done == (UINT)log_used &&
              f_sync(&log_file) == FR_OK;                // f_sync でカードに書き切る（電源が切れても残る）
    if (dog) watchdog_enable(DOG_MS, true);
    if (!ok) {
        if (was) printf("microSD に書けない（1分ごとに試し直す）\n");
        log_ok = false;
        log_retry = make_timeout_time_ms(60000);
        return false;
    }
    log_used = 0;
    if (log_lost > 0) {
        int n = log_lost;
        log_lost = 0;
        note("microSD に書けなかった行 %d\n", n);
    }
    return true;
}

// 1分ごとに1回 true（「動いている」の行を出す）
bool log_minute() {
    static absolute_time_t next = make_timeout_time_ms(60000);
    if (absolute_time_diff_us(get_absolute_time(), next) > 0) return false;
    next = delayed_by_ms(next, 60000);
    return true;
}

// "TIME 2027-03-10 06:00:00" の、T のあとを読んで、時計を合わせる（T は呼ぶ前に読んである）
void log_read_time() {
    char s[32];
    int n = 0;
    while (n < 23) {
        int c = getchar_timeout_us(100 * 1000);
        if (c == PICO_ERROR_TIMEOUT) break;
        s[n++] = (char)c;
    }
    s[n] = '\0';
    struct tm tm = {};
    if (sscanf(s, "IME %d-%d-%d %d:%d:%d", &tm.tm_year, &tm.tm_mon, &tm.tm_mday, &tm.tm_hour, &tm.tm_min, &tm.tm_sec) != 6 ||
        tm.tm_year < 2024) {
        printf("時刻の形がちがう。TIME 2027-03-10 06:00:00 の形で送る\n");
        return;
    }
    tm.tm_year -= 1900;
    tm.tm_mon -= 1;
    uint32_t before = log_base;
    log_base = (uint32_t)mktime(&tm) - up_sec();          // TZ がないので、mktime は時刻をそのまま秒にする
    if (before == 0) note("時刻を合わせた\n");
    else note("時刻を合わせた（ずれ %+ld秒）\n", (long)(log_base - before));
}

// 始める。起動したわけを log_why に入れ、5V を測り始め、カードを開く（なくても先へ進む）
void log_begin() {
    static char why[96];
    if (watchdog_hw->scratch[3] != ALIVE) {
        log_why = "電源が入った";
    } else if (watchdog_enable_caused_reboot()) {
        uint32_t p = watchdog_hw->scratch[1];
        bool ok = p >= XIP_BASE && p < XIP_BASE + PICO_FLASH_SIZE_BYTES;   // プログラムの中の文字か
        snprintf(why, sizeof(why), "固まったので、やり直した（%s）", ok ? (const char *)p : "?");
        log_why = why;
        log_base = watchdog_hw->scratch[0];               // 止まる直前の時刻から続ける（1秒くらいずれる）
    } else {
        log_why = "やり直した（書き込みか、プログラムのエラー）";
    }
    watchdog_hw->scratch[0] = 0;
    watchdog_hw->scratch[1] = (uint32_t)"ほかの所";
    watchdog_hw->scratch[3] = ALIVE;
    adc_init();
    adc_gpio_init(V5);
    adc_select_input(V5 - 26);                            // GP26〜29 が ADC0〜3
    add_repeating_timer_ms(5, log_sample, nullptr, &log_timer);
    log_retry = get_absolute_time();
    log_ok = log_open();
    if (!log_ok) {
        printf("microSD が読めない（1分ごとに試し直す）\n");
        log_retry = make_timeout_time_ms(60000);
    }
}
```

- `note()` は `printf` と同じ形で Serial Monitor に出し、同じ行を `log_buf` にためます。`log_write()` が、ためた行を `CROW.CSV` に足して、`f_sync` でカードに書き切ります
- 1行は `起動からの秒,時刻,文` です。時刻は、合わせるまでは空です
- 5V は、5ms ごとに測って最低を覚えておきます（`log_sample()`）。水を出してサーボが動いた一瞬の落ち込みも、のがしません
- ウォッチドッグの `scratch` は、ウォッチドッグでやり直しても消えず、電源が切れると 0 に戻る記憶です。`scratch[3]` の印で「電源が入った」と「やり直した」を分け、`scratch[1]` に今していること（`Doing`）、`scratch[0]` に今の時刻を入れておきます
- カードに書いている間だけ、ウォッチドッグを 8秒に延ばします。カードによっては、書くのに数秒かかることがあるからです

5. ためしに、`crow.cpp` の中身を次のプログラムにして、microSD カードを差し、**Compile → Run (USB)** で書き込む

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "sdlog.h"

// microSD に書けるか・5V を測れるかを確かめる（2秒ごとに1行）
int main() {
    stdio_init_all();
    sleep_ms(3000);                               // Serial Monitor がつながるのを待つ
    log_begin();
    note("%s\n", log_why);
    for (int k = 1;; k++) {
        for (int t = 0; t < 20; t++) {            // 2秒待つ。その間に TIME の行が来たら、時刻を合わせる
            if (getchar_timeout_us(100 * 1000) == 'T') log_read_time();
        }
        note("ためし %d 回め 5V の最低 %.2fV\n", k, v5_lowest(v5_minute));
        printf(log_write() ? "  microSD に書いた\n" : "  microSD に書けない\n");
    }
}
```

Serial Monitor を開くと、次のように出ます。5V の数は、次の「5V を測る線をつなぐ」までは、でたらめでかまいません。

```text
電源が入った
ためし 1 回め 5V の最低 0.41V
  microSD に書いた
ためし 2 回め 5V の最低 0.38V
  microSD に書いた
```

`microSD に書いた` が出れば成功です。1行めは、もう一度書き込むと `やり直した（書き込みか、プログラムのエラー）` になります。

| 出たもの | 原因と直し方 |
| --- | --- |
| `microSD が読めない（1分ごとに試し直す）` と、`microSD に書けない` | カードが奥まで入っていない（カチッと鳴るまで押す）。②と⑦、③と⑤の入れ違い。④ が 3V3（36番）か。カードが FAT32 か exFAT か（PC でフォーマットし直す） |
| 書けていたのに、`microSD に書けない` になった | カードが抜けたか、線がゆるんだ。直すと、1分以内に `microSD に書いた` に戻る |
| ビルドで `ff.h: No such file or directory` | `sdcard` のフォルダが `~/dev/crow` の中にない。手順1をやり直す |
| ビルドで `undefined reference to 'sd_get_num'` | `add_executable` に `hw_config.c` を足していない |

### 5V を測る線をつなぐ

[role:hw]

1. USB を外し、AC アダプターをコンセントから抜く
2. 10kΩ の1本を、GP27（32番）の列と、下の − の列の間に差す
3. もう1本を、GP27（32番）の列と、下の ＋ の列（5V）の間に差す。− の列をまたいで、＋ の列に差す
4. USB を差すと、`5V の最低 0.00V` くらいが出る（AC アダプターを差していないので、＋ の列には電気が来ていない）
5. AC アダプターを差すと、`5V の最低 4.95V` くらいになれば成功

```text
ためし 9 回め 5V の最低 0.00V
  microSD に書いた
ためし 10 回め 5V の最低 4.96V
  microSD に書いた
```

テスターで ＋ と − の列を測った数と、0.1〜0.2V ずれていてもかまいません（抵抗と、ピコの 3.3V のずれ）。ピコが測れるのは 3.3V までなので、5V を 10kΩ 2本で半分の 2.5V にしてから GP27 に入れ、プログラムで2倍に戻しています。

| 出たもの | 原因と直し方 |
| --- | --- |
| アダプターを差しても `0.00V` のまま | 抵抗の足が 32番の列からずれている。＋ の列への抵抗が、− の列に差さっている |
| `6.60V` | − の列への抵抗が抜けている。GP27 に 5V がそのまま入りかけているので、すぐにアダプターを抜いて直す |
| `4.5V` より低い | 降圧モジュールの出口が低い。テスターで測り、5.0V に合わせ直す（「首振りをつなぐ」） |

### 時刻を合わせる

[role:sw]

ピコには、電源が切れても動く時計がありません。そこで PC から今の時刻を送ります。送ったあとは、ピコの中で時計が進み、行に時刻が付きます。

- Serial Monitor の下の欄に、`TIME 2027-03-10 06:00:00` の形で今の時刻を打って送る。`時刻を合わせた` が出れば成功
- ターミナルからなら、Serial Monitor を閉じて `python3 crow_sd.py time` と打つ（`crow_sd.py` は「記録を読む」で作る。初めてのときは `sudo apt install python3-serial`）

```text
時刻を合わせた
```

| 出たもの | 原因と直し方 |
| --- | --- |
| `時刻の形がちがう。TIME 2027-03-10 06:00:00 の形で送る` | 年月日と時刻の間は空白1つ。`TIME` は大文字 |
| `返事がない。…`（crow_sd.py） | Serial Monitor が開いている。閉じてから打つ |
| 2回めに `時刻を合わせた（ずれ +4秒）` | 前に合わせてから、ピコの時計が4秒遅れた。1か月で1分くらいずれることがある |

- 固まってやり直しても、時刻は続きます。電源が切れると消えるので、停電のあとの行は、また合わせるまで時刻なしになります
- 見に行ったときに時刻を送れば、その起動の分は、時刻を送る前の行にも、PC で読むときに時刻が付きます

### 記録を読む

[role:sw]

PC で `CROW.CSV` を読んで、途切れた所と数をまとめるプログラムです。`~/dev/crow` に `crow_sd.py` を作ります。

```python
#!/usr/bin/env python3
"""カラス撃退器の記録（microSD の CROW.CSV）を読んで、途切れた所と数をまとめる。ピコの時計も合わせる。

使い方:
  python3 crow_sd.py time [ポート]            ピコに今の時刻を送る（ポートを書かなければ /dev/ttyACM0）
  python3 crow_sd.py CROW.CSV                 記録を読んで、途切れた所と数を出す
  python3 crow_sd.py CROW.CSV --csv フォルダ    データベースに入れる CSV も、日ごとに作る（データベースの教科書 11章）
"""
import csv
import re
import sys
import time
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

BOOT = ("電源が入った", "固まったので、やり直した", "やり直した")    # 起動したときの行
TROUBLE = ("AI カメラ", "microSD", "見失った（AI", "見失った（写真", "見失った（2秒")
V5 = re.compile(r"5V の最低 ([\d.]+)V")
LOW = 4.5                                  # 5V がこれより下がったら知らせる
GAP = 90                                   # 行がこれだけ（秒）なければ知らせる（「動いている」は1分ごと）
# データベースに入れる行（database の tools/crow_log.py と同じ形）
COLUMNS = ["at", "kind", "x", "y", "score", "pan", "tilt", "line"]
PATTERNS = [("crow", re.compile(r"^カラス x (?P<x>\d+) y (?P<y>\d+) 確かさ (?P<score>\d+)")),
            ("shot", re.compile(r"^水を出す 左右 (?P<pan>\d+) 上下 (?P<tilt>\d+)")),
            ("restarted", re.compile(r"^固まったので、やり直した"))]


def send_time(port):
    import serial                          # sudo apt install python3-serial
    with serial.Serial(port, 115200, timeout=0.5) as s:
        s.write(f"TIME {datetime.now():%Y-%m-%d %H:%M:%S}\n".encode())
        end = time.time() + 3
        while time.time() < end:
            line = s.readline().decode("utf-8", "replace").strip()
            if line.startswith("時刻"):
                print(line)
                return
    print("返事がない。ピコのプログラムが動いているか、Serial Monitor を閉じたかを確かめる")


def read(path):
    """行を起動ごとに分ける。[[[秒, 時刻, 文], …], …]。時刻のない行には、同じ起動の時刻のある行から付ける"""
    boots, prev = [], None
    with open(path, encoding="utf-8", errors="replace") as f:
        for raw in f:
            parts = raw.rstrip("\n").split(",", 2)
            if len(parts) < 3 or parts[0] == "up":
                continue
            try:
                up = float(parts[0])
                when = datetime.strptime(parts[1], "%Y-%m-%d %H:%M:%S") if parts[1] else None
            except ValueError:
                continue                   # 電源が切れて、途中で終わった行
            if not boots or parts[2].startswith(BOOT) or up < prev:
                boots.append([])
            boots[-1].append([up, when, parts[2]])
            prev = up
    for rows in boots:
        base = next((w - timedelta(seconds=u) for u, w, _ in rows if w), None)
        if base:
            for r in rows:
                r[1] = base + timedelta(seconds=r[0])
    return boots


def hm(t):
    return f"{t:%m-%d %H:%M:%S}" if t else "時刻なし"


def length(sec):
    sec = int(sec)
    return f"{sec // 3600}時間{sec // 60 % 60}分" if sec >= 3600 else f"{sec // 60}分{sec % 60}秒" if sec >= 60 else f"{sec}秒"


def report(boots):
    print("== 途切れた所")
    found = 0
    for i, rows in enumerate(boots):
        start, said = rows[0], []                  # said: [(起動からの秒, 出す文)]
        if i > 0:
            last = boots[i - 1][-1]
            s = f"{hm(start[1])}  {start[2]}。直前の行は {hm(last[1])} の「{last[2]}」"
            if start[2] == "電源が入った":
                if start[1] and last[1]:
                    s += f"（そこから 約{length((start[1] - last[1]).total_seconds())}）"
                s += ("\n    → 水を出す・首を動かす所で落ちた。5V が下がった見込み（アダプター・降圧モジュール・コンデンサ）"
                      if last[2].startswith(("水を出す", "追う")) else "\n    → 停電か、コンセント・アダプターが抜けた見込み")
            said.append((start[0], s))
        for a, b in zip(rows, rows[1:]):
            if b[0] - a[0] > GAP:
                said.append((a[0], f"{hm(a[1])}  {length(b[0] - a[0])} 行がない（ピコが止まっていたか、microSD に書けなかった）"))
        for up, when, text in rows[1:]:
            m = V5.search(text)
            low = m and float(m[1]) < LOW
            if text.startswith(TROUBLE) or low:
                said.append((up, f"{hm(when)}  {text}" + (f"  ← 5V が {LOW}V より下がった" if low else "")))
        for _, s in sorted(said, key=lambda x: x[0]):
            print(s)
        found += len(said)
    if found == 0:
        print("なし")

    n, lows = Counter(), []
    for rows in boots:
        n["動いていた秒"] += rows[-1][0] - rows[0][0]
        n[rows[0][2].split("（")[0]] += 1
        for _, _, text in rows:
            for key in ("カラス x", "水を出す", "合わなかった", "見失った", "人がいるので止める", "AI カメラにつながらない",
                        "AI カメラが映らない"):
                n[key] += text.startswith(key)
            for key in ("通信の失敗", "捨てた知らせ"):
                m = re.search(key + r" (\d+)回", text)
                n[key] += int(m[1]) if m else 0
            lows += [float(v) for v in V5.findall(text)]
    print("\n== 数")
    print(f"起動 {len(boots)}回（電源が入った {n['電源が入った']}・固まった {n['固まったので、やり直した']}・"
          f"書き込みかエラー {n['やり直した']}）、動いていた時間 {length(n['動いていた秒'])}")
    print(f"カラスを見つけた {n['カラス x']}回、水を出した {n['水を出す']}回、合わなかった {n['合わなかった']}回、"
          f"見失った {n['見失った']}回、人がいて止めた {n['人がいるので止める']}回")
    print(f"AI カメラにつながらない {n['AI カメラにつながらない']}回、映らない {n['AI カメラが映らない']}回、"
          f"通信の失敗 {n['通信の失敗']}回、捨てた知らせ {n['捨てた知らせ']}回")
    if lows:
        print(f"5V の最低 {min(lows):.2f}V")


def write_csv(boots, folder):
    """時刻のわかる行を、database の crow_log.py と同じ列の CSV にして、日ごとのファイル（日付-sd.csv）に書く"""
    days = {}
    for rows in boots:
        for _, when, text in rows:
            if not when:
                continue
            row = dict.fromkeys(COLUMNS, "")
            row.update(at=when.astimezone().isoformat(timespec="milliseconds"), kind="other", line=text)
            for kind, pattern in PATTERNS:
                m = pattern.match(text)
                if m:
                    row.update(kind=kind, **m.groupdict())
                    break
            days.setdefault(when.date(), []).append(row)
    folder.mkdir(parents=True, exist_ok=True)
    for day, rows in sorted(days.items()):
        path = folder / f"{day}-sd.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, COLUMNS)
            w.writeheader()
            w.writerows(rows)
        print(path, f"{len(rows)}行")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
    elif args[0] == "time":
        send_time(args[1] if len(args) > 1 else "/dev/ttyACM0")
    else:
        boots = read(args[0])
        report(boots)
        if "--csv" in args:
            write_csv(boots, Path(args[args.index("--csv") + 1]).expanduser())


if __name__ == "__main__":
    main()
```

1. AC アダプターをコンセントから抜いてから、microSD カードを抜く（書いている途中で抜くと、カードの中がこわれることがある）
2. PC に差し、ファイルの画面で `CROW.CSV` を `~/dev/crow/sd/` にコピーする（`sd` のフォルダは作る）
3. カードをピコに戻し、アダプターを差す。中は消さなくてよい（続きに足していく）
4. ターミナルで読む

```bash
cd ~/dev/crow
python3 crow_sd.py sd/CROW.CSV
```

```text
== 途切れた所
03-11 05:56:10  電源が入った。直前の行は 03-11 05:56:04 の「水を出す 左右 86 上下 88」（そこから 約5秒）
    → 水を出す・首を動かす所で落ちた。5V が下がった見込み（アダプター・降圧モジュール・コンデンサ）
03-11 07:26:07  AI カメラにつながらない
03-11 07:26:51  AI カメラが戻った（44秒）
03-11 22:21:43  固まったので、やり直した（AI カメラとのやりとり）。直前の行は 03-11 22:21:10 の「動いている 5V の最低 4.96V 通信の失敗 0回 捨てた知らせ 0回 見分けた結果 0回 見張り中」

== 数
起動 3回（電源が入った 2・固まった 1・書き込みかエラー 0）、動いていた時間 40時間40分
カラスを見つけた 2回、水を出した 2回、合わなかった 0回、見失った 0回、人がいて止めた 0回
AI カメラにつながらない 1回、映らない 0回、通信の失敗 2回、捨てた知らせ 1回
5V の最低 4.70V
```

`== 途切れた所` が `なし` なら、ずっと動いていました。出た行は、次のように読みます。

| 出た行 | 見当 | 直し方 |
| --- | --- | --- |
| `電源が入った`。直前が `水を出す`・`追う` | 水を出す・首を動かすときに 5V が下がり、ピコが落ちた | 降圧モジュールが 5A のものか、470µF が差さっているか、AC アダプターが 5A か |
| `電源が入った`。直前が `動いている` | 停電か、コンセント・アダプター・DC ジャックが抜けた | プラグと、DC ジャックのねじを確かめる |
| `固まったので、やり直した（AI カメラとのやりとり）` | I2C の線が雑音を拾った | 16番・17番・38番のゆるみ。AI カメラの4芯のケーブルを、ポンプと電磁弁の線から離す |
| `固まったので、やり直した（microSD に書く）` | カードが返事をしなくなった | カードを差し直す。直らなければ、別のカードにする |
| `固まったので、やり直した（ほかの所）` | プログラムのどこかで止まった | 直前の行を見て、プログラムのその所を調べる |
| `… 行がない` | ピコが止まっていたか、microSD に書けなかった | 前後の行を見る。そのあとに `電源が入った` がなければ、カードの抜けかゆるみ |
| `AI カメラにつながらない` がよく出る | AI カメラの 5V か GND が途切れた | 赤と黒の線のゆるみ |
| `5V が 4.5V より下がった` | 水を出す・首を動かすときに、電気が足りない | 1行め（ピコが落ちた）と同じ |
| `通信の失敗` が毎日何回もある | I2C の線が長いか、雑音 | AI カメラのケーブルを、ポンプと電磁弁の線から離す |

`--csv フォルダ` を付けると、時刻のわかる行を、データベースに入れる形（[データベースの教科書の11章](https://yusuke1090.github.io/textbooks/?b=db#ch=10)と同じ列）の CSV にして、日ごとに書きます。PC につないで記録した日の分は、同じ行が2つ入るので、入れません。

## カラスをねらう

首振りと水、AI カメラ、記録ができたら、ピコのプログラムを本番のものに入れかえ、水が当たる所を測って、見張らせます。

### ピコのプログラム

[role:both]

`crow.cpp` の中身を次のプログラムに入れかえて、**Compile → Run (USB)** で書き込みます。「首振りを確かめる」のプログラムに、AI カメラとのやりとりと、カラスを追う所と、記録を足したものです。`sdlog.h`・`hw_config.c`・`CMakeLists.txt` は、「記録を残す」で作ったものをそのまま使います。

```cpp
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/clocks.h"
#include "hardware/i2c.h"
#include "hardware/pwm.h"
#include "hardware/watchdog.h"
#include "tusb.h"
#include "sdlog.h"                      // 記録（microSD）

// つないだ GP
const uint PAN = 6, TILT = 7;       // サーボ
const uint PUMP = 22;               // ポンプの MOSFET モジュールの信号
const uint VALVE = 26;              // 電磁弁の MOSFET モジュールの信号
const uint SDA = 12, SCL = 13;      // AI カメラの D4（SDA）・D5（SCL）
const uint8_t AI = 0x62;            // AI カメラの I2C のアドレス

// 学習したときのクラスの番号（data.yaml の names の順）
const int CROW = 0, PERSON = 1;
const int SCORE = 60;               // カラスは、確かさ（0〜100）がこれ以上の枠だけねらう
const int PERSON_SCORE = 30;        // 人は、確かさがこれ以上なら止める（低めにして、見落とさない）

// ねらいを合わせて書きかえる数: 水がカラスに当たるときの、写真の中のカラスの真ん中（写真は 240×240）
const int TX = 120, TY = 148;
const float DEG_PER_PX = 0.25f;     // 写真の1点が何度か（OV5647-62 で、だいたい 0.25度）
const float GAIN = 0.6f;            // 1回に、ずれの何割だけ首を動かすか（行き過ぎないように 1 より小さく）
const int NEAR_PX = 8;              // カラスが TX・TY からこの点数まで近づいたら、水を出す
const int PAN_MIN = 45, PAN_MAX = 135;
const int TILT_MIN = 60, TILT_MAX = 120;
const bool PAN_FLIP = true, TILT_FLIP = true;   // 逆さに吊るすと、サーボの回る向きが反対になる
const int SHOT_MS = 1500, SWEEP = 4, REST_MS = 10000, WAIT_MS = 10000;
const int SETTLE_MS = 300;          // 首を動かしてから、写真がぶれなくなるまで待つ
const int TURN_MS = 700;            // 見回しで大きく首を回してから、止まって写真がぶれなくなるまで待つ
const int CHASE_MS = 4000;          // カラスを追うのはここまで。合わなければ、あきらめて見張りに戻る
const int LOOK_MS = 3000;           // 見張りの間、1か所を見る長さ（左・真ん中・右・真ん中の順に見回す）
const int CHECK_MS = 60000, RETRY_MS = 10000;   // 知らせがこれだけなければ、映っているかを確かめる（映らない間は RETRY_MS ごと）

// ---- 首振りと水
void servo_init(uint pin) {
    gpio_set_function(pin, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin);
    pwm_set_clkdiv(slice, clock_get_hz(clk_sys) / 1000000.0f);   // 1カウント = 1マイクロ秒
    pwm_set_wrap(slice, 19999);                                   // 20ms ごと
    pwm_set_enabled(slice, true);
}

void servo_set(uint pin, int deg) {
    if (pin == PAN ? PAN_FLIP : TILT_FLIP) deg = 180 - deg;       // 逆さに吊るした分を、ここでもどす
    pwm_set_gpio_level(pin, 500 + deg * 2000 / 180);              // 0度 → 0.5ms、180度 → 2.5ms
}

int limit(int v, int lo, int hi) {
    return v < lo ? lo : (v > hi ? hi : v);
}

void shoot(int p, int t, int ms, int sweep) {
    Doing d("水を出す");
    servo_set(PAN, p);
    servo_set(TILT, t);
    gpio_put(PUMP, 1);
    sleep_ms(300);
    gpio_put(VALVE, 1);
    for (int k = 0; k < ms / 100; k++) {
        servo_set(PAN, limit(p + (k % 2 ? sweep : -sweep), PAN_MIN, PAN_MAX));
        sleep_ms(100);
        watchdog_update();
    }
    gpio_put(VALVE, 0);
    gpio_put(PUMP, 0);
    servo_set(PAN, p);
}

void rest(int ms) {
    for (int t = 0; t < ms; t += 100) {
        sleep_ms(100);
        watchdog_update();
    }
}

// ---- AI カメラとのやりとり（Seeed のライブラリ Seeed_Arduino_SSCMA と同じ形）
// 1回ごとに 0x10、命令（1: 受け取る、2: 送る、3: 何文字あるか）、長さ（2バイト）を先に送る

// 1分ごとの「動いている」の行に出す数
int i2c_errors = 0;                 // I2C のやりとりが途中で失敗した回数
int dropped = 0;                    // 途中で切れたり、あふれたりして捨てた知らせ
int results = 0;                    // AI カメラから来た、見分けた結果

// I2C で送る・受け取る。50ms で返事がなければあきらめる（線がおかしくても、ここで止まらない）
bool ai_check(int r, int n) {
    if (r == n) return true;
    i2c_errors++;
    if (r == PICO_ERROR_TIMEOUT) i2c_init(i2c0, 100 * 1000);   // 止まった I2C を、やり直す
    return false;
}

bool ai_send(const uint8_t *b, int n) {
    return ai_check(i2c_write_timeout_us(i2c0, AI, b, n, false, 50 * 1000), n);
}

bool ai_recv(uint8_t *b, int n) {
    return ai_check(i2c_read_timeout_us(i2c0, AI, b, n, false, 50 * 1000), n);
}

// AI カメラに命令の文字（AT+… で始まり \r\n で終わる）を送る
void ai_write(const char *s) {
    Doing d("AI カメラとのやりとり");
    uint8_t buf[4 + 64];
    size_t n = strlen(s);
    if (n > 64) return;
    buf[0] = 0x10; buf[1] = 2; buf[2] = n >> 8; buf[3] = n & 0xFF;
    memcpy(buf + 4, s, n);
    sleep_ms(2);                                  // AI カメラが受け取れるまで少し待つ
    ai_send(buf, 4 + n);
}

// AI カメラが送りたい文字の数。返事がないときは -1
int ai_available() {
    Doing d("AI カメラとのやりとり");
    const uint8_t cmd[6] = {0x10, 3, 0, 0, 0, 0};
    sleep_ms(2);
    int r = i2c_write_timeout_us(i2c0, AI, cmd, 6, false, 50 * 1000);
    if (r == PICO_ERROR_TIMEOUT) i2c_init(i2c0, 100 * 1000);
    if (r != 6) return -1;                        // 返事がない（電源が切れた・線が抜けた）
    uint8_t n[2] = {0, 0};
    sleep_ms(2);
    if (!ai_recv(n, 2)) return 0;
    return (n[0] << 8) | n[1];
}

// AI カメラから len 文字（250 まで）受け取る。うまくいけば true
bool ai_read(char *out, int len) {
    Doing d("AI カメラとのやりとり");
    const uint8_t cmd[6] = {0x10, 1, (uint8_t)(len >> 8), (uint8_t)(len & 0xFF), 0, 0};
    sleep_ms(2);
    if (!ai_send(cmd, 6)) return false;
    sleep_ms(2);
    return ai_recv((uint8_t *)out, len);
}

// AI カメラからの知らせ（\r{…}\n の形）を1つ msg に入れる。1: 入れた、0: まだそろっていない、-1: AI カメラが返事をしない
char rx[2048];
int rx_len = 0;

int ai_message(char *msg, int size) {
    int n = ai_available();
    if (n < 0) return -1;
    while (n > 0) {
        int k = n < 250 ? n : 250;
        if (rx_len + k >= (int)sizeof(rx)) {          // あふれたら捨てる
            rx_len = 0;
            dropped++;
        }
        if (!ai_read(rx + rx_len, k)) {               // 途中で失敗した。途中まで来ている知らせも捨てる
            if (rx_len > 0) dropped++;
            rx_len = 0;
            return 0;
        }
        rx_len += k;
        n -= k;
    }
    rx[rx_len] = '\0';
    char *end = strstr(rx, "}\n");
    if (end == nullptr) return 0;
    int len = end + 2 - rx;
    int m = len < size - 1 ? len : size - 1;
    memcpy(msg, rx, m);
    msg[m] = '\0';
    memmove(rx, rx + len, rx_len - len + 1);          // 残りを前へ
    rx_len -= len;
    return 1;
}

// 枠: 真ん中の場所 (x, y)、幅と高さ、確かさ（0〜100）、クラスの番号
struct Box {
    int x, y, w, h, score, target;
};

// 知らせの中の "boxes": [[x, y, w, h, score, target], …] を読む。読めた枠の数を返す
int read_boxes(const char *s, Box *out, int max) {
    const char *p = strstr(s, "\"boxes\"");
    if (p == nullptr || (p = strchr(p, '[')) == nullptr) return 0;
    int n = 0;
    while (n < max) {
        p++;
        while (*p == ' ') p++;
        if (*p != '[') break;                         // ] なら、枠はおしまい
        Box b;
        if (sscanf(p + 1, "%d ,%d ,%d ,%d ,%d ,%d", &b.x, &b.y, &b.w, &b.h, &b.score, &b.target) != 6) break;
        out[n++] = b;
        if ((p = strchr(p, ']')) == nullptr) break;   // この枠の終わり
        p++;
        while (*p == ' ') p++;
        if (*p != ',') break;                         // , なら次の枠
    }
    return n;
}

// 知らせの中の "type"（0: 命令への返事、1: 見分けた結果）や "code"（0 ならうまくいった）の数を読む。なければ -1
int read_int(const char *s, const char *key) {
    const char *p = strstr(s, key);
    int v = -1;
    if (p != nullptr && (p = strchr(p, ':')) != nullptr) sscanf(p + 1, "%d", &v);
    return v;
}

// 見分けた結果から、いちばん確かなカラスを crow に入れ、人がいるかを person に入れる。カラスがいれば true
bool pick(const char *msg, Box *crow, bool *person) {
    Box boxes[10];
    int n = read_boxes(msg, boxes, 10);
    bool found = false;
    *person = false;
    for (int i = 0; i < n; i++) {
        if (boxes[i].target == PERSON && boxes[i].score >= PERSON_SCORE) *person = true;
        if (boxes[i].target == CROW && boxes[i].score >= SCORE && (!found || boxes[i].score > crow->score)) {
            *crow = boxes[i];
            found = true;
        }
    }
    return found;
}

// 映っているかを確かめる。1回だけ見分けてもらうと、何もいなくても結果が1つ返ってくる
bool checking = false;                            // 確かめている
absolute_time_t asked;                            // 確かめを頼んだ時刻

void check_camera() {
    ai_write("AT+INVOKE=1,0,1\r\n");
    checking = true;
    asked = get_absolute_time();
}

// 見張りの形: ずっと見分けて、結果（枠）が変わったときだけ送ってもらう
void watch() {
    static char m[2048];
    while (ai_message(m, sizeof(m)) == 1) {
    }                                             // 前の知らせは捨てる（首を動かす前や、動いている間の写真の結果）
    rx_len = 0;                                   // 途中まで来ている知らせも捨てる
    ai_write("AT+INVOKE=-1,1,1\r\n");
}

// 首を止めた今の写真を、1回だけ見分けてもらう。結果が来たら nullptr、来なければそのわけを返す
// 命令への返事（type 0）のあとに来た結果だけ使う（それより前の結果は、首を動かす前の写真）
const char *look(Box *crow, bool *found, bool *person) {
    static char m[2048];
    while (ai_message(m, sizeof(m)) == 1) {
    }                                             // たまっている知らせは捨てる
    ai_write("AT+INVOKE=1,0,1\r\n");
    bool replied = false;
    absolute_time_t t0 = get_absolute_time();
    while (absolute_time_diff_us(t0, get_absolute_time()) < 2000 * 1000LL) {
        watchdog_update();
        int got = ai_message(m, sizeof(m));
        if (got < 0) return "AI カメラが返事をしない";
        if (got == 0) {
            sleep_ms(20);
            continue;
        }
        int type = read_int(m, "\"type\"");
        if (type == 0) replied = true;
        if (type == 1 && replied) {
            if (read_int(m, "\"code\"") > 0) return "写真が撮れなかった";
            results++;
            *found = pick(m, crow, person);
            return nullptr;
        }
    }
    return "2秒たっても結果が来ない";
}

// ずれ（点）を、首を動かす角度にする。NEAR_PX の中なら動かさない。小さくても1度は動かす
int deg_for(int d) {
    if (abs(d) <= NEAR_PX) return 0;
    int s = (int)(d * DEG_PER_PX * GAIN);
    return s != 0 ? s : (d > 0 ? 1 : -1);
}

// カラスが写真の TX・TY に来るまで首を動かし、来たら水を出す
void chase(Box crow, int &pan, int &tilt) {
    absolute_time_t t0 = get_absolute_time();
    while (true) {
        int dx = crow.x - TX, dy = crow.y - TY;
        if (abs(dx) <= NEAR_PX && abs(dy) <= NEAR_PX) {
            note("水を出す 左右 %d 上下 %d\n", pan, tilt);
            log_write();                          // 水を出す前に書いておく（出している間に電源が落ちても、残る）
            v5_lowest(v5_shot);
            shoot(pan, tilt, SHOT_MS, SWEEP);
            note("水を止めた 5V の最低 %.2fV\n", v5_lowest(v5_shot));
            rest(REST_MS);
            return;
        }
        if (absolute_time_diff_us(t0, get_absolute_time()) > CHASE_MS * 1000LL) {
            note("合わなかった（首の範囲の外か、カラスが動き続けた）\n");
            return;
        }
        pan = limit(pan - deg_for(dx), PAN_MIN, PAN_MAX);       // カラスが右（x が大きい）なら、右（角度が小さいほう）へ
        tilt = limit(tilt - deg_for(dy), TILT_MIN, TILT_MAX);   // カラスが下（y が大きい）なら、下へ
        servo_set(PAN, pan);
        servo_set(TILT, tilt);
        note("追う 左右 %d 上下 %d（ずれ x %d y %d）\n", pan, tilt, dx, dy);
        rest(SETTLE_MS);
        bool found = false, person = false;
        const char *why = look(&crow, &found, &person);
        if (why != nullptr || !found) {
            note("見失った（%s）\n", why != nullptr ? why : "カラスがいない");
            return;
        }
        if (person) {
            note("人がいるので止める\n");
            return;
        }
    }
}

// 何秒たったか
int secs_since(absolute_time_t t) {
    return (int)(absolute_time_diff_us(t, get_absolute_time()) / 1000000);
}

// 1分ごとに「動いている」の行を出し、ためた行を microSD に書く
void keep_log(bool guard) {
    if (log_minute()) {
        note("動いている 5V の最低 %.2fV 通信の失敗 %d回 捨てた知らせ %d回 見分けた結果 %d回%s\n", v5_lowest(v5_minute),
             i2c_errors, dropped, results, guard ? " 見張り中" : "");
        i2c_errors = dropped = results = 0;
    }
    log_write();
}

int main() {
    stdio_init_all();
    gpio_init(PUMP);
    gpio_set_dir(PUMP, GPIO_OUT);
    gpio_put(PUMP, 0);
    gpio_init(VALVE);
    gpio_set_dir(VALVE, GPIO_OUT);
    gpio_put(VALVE, 0);
    servo_init(PAN);
    servo_init(TILT);
    int pan = (PAN_MIN + PAN_MAX) / 2, tilt = (TILT_MIN + TILT_MAX) / 2;
    servo_set(PAN, pan);
    servo_set(TILT, tilt);
    i2c_init(i2c0, 100 * 1000);                   // 100kHz
    gpio_set_function(SDA, GPIO_FUNC_I2C);
    gpio_set_function(SCL, GPIO_FUNC_I2C);
    gpio_pull_up(SDA);
    gpio_pull_up(SCL);
    sleep_ms(3000);                               // Serial Monitor がつながるのを待つ
    log_begin();                                  // 記録を始める（microSD がなくても先へ進む）
    note("%s\n", log_why);                        // 電源が入った・固まったので、やり直した など
    for (int k = 0; ai_available() < 0; k++) {
        if (k == 0) note("AI カメラが見つからない\n");
        else printf("AI カメラが見つからない\n");
        keep_log(false);
        sleep_ms(1000);
    }
    check_camera();                               // まず映っているかを確かめる（映っていたら見張りの形にする）
    watchdog_enable(DOG_MS, true);                // 3秒 watchdog_update() がなければ、やり直す
    printf("合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る\n");

    static char msg[2048];
    bool guard = false, touched = false;
    absolute_time_t start = get_absolute_time();
    absolute_time_t shown = start;                // 合わせるときに、最後に枠を出した時刻
    absolute_time_t looked = start;               // 見張りで、首を今の所へ向けた時刻
    int spot = 0;                                 // 見回しの何か所めか
    bool lost = false;                            // AI カメラが返事をしない（電源が切れた）
    bool blind = false;                           // 映らない（帯の線が抜けた）
    absolute_time_t lost_at = start, blind_at = start;   // つながらなくなった・映らなくなった時刻
    absolute_time_t heard = start;                // AI カメラから、最後に見分けた結果が来た時刻
    while (true) {
        watchdog_update();
        keep_log(guard);
        int c = getchar_timeout_us(0);
        if (c == 'T') {                           // TIME 2027-03-10 06:00:00（時計を合わせる）
            log_read_time();
            continue;
        }
        if (c != PICO_ERROR_TIMEOUT && c != '\r' && c != '\n') {
            touched = true;
            int step = (c >= 'A' && c <= 'Z') ? 5 : 1;
            if (c == 'a' || c == 'A') pan += step;
            if (c == 'd' || c == 'D') pan -= step;
            if (c == 'w' || c == 'W') tilt += step;
            if (c == 's' || c == 'S') tilt -= step;
            pan = limit(pan, PAN_MIN, PAN_MAX);
            tilt = limit(tilt, TILT_MIN, TILT_MAX);
            servo_set(PAN, pan);
            servo_set(TILT, tilt);
            if (c == 'f') shoot(pan, tilt, 300, 0);
            if (c == 'g') {
                guard = !guard;
                note(guard ? "見張りを始める\n" : "合わせる\n");
            } else {
                printf("ねらい 左右 %d 上下 %d\n", pan, tilt);
            }
        }
        // PC に USB でつながっている間（tud_mounted）は、ひとりでに見張らない
        if (!guard && !touched && !tud_mounted() && absolute_time_diff_us(start, get_absolute_time()) > WAIT_MS * 1000LL) {
            guard = true;
            note("見張りを始める\n");
        }
        // 見張りの間は、首を左・真ん中・右・真ん中と向けて見回す（カメラは首といっしょに動く）
        // 映っているかを確かめている間（checking）は、向きを変えない
        if (guard && !checking && absolute_time_diff_us(looked, get_absolute_time()) > LOOK_MS * 1000LL) {
            const int spots[4] = {PAN_MIN, (PAN_MIN + PAN_MAX) / 2, PAN_MAX, (PAN_MIN + PAN_MAX) / 2};
            spot = (spot + 1) % 4;
            pan = spots[spot];
            tilt = (TILT_MIN + TILT_MAX) / 2;
            servo_set(PAN, pan);
            servo_set(TILT, tilt);
            rest(TURN_MS);                            // 首が止まるまで待つ。動いている間のぶれた写真は使わない
            watch();                                  // 止まった所から、見分け直してもらう
            looked = get_absolute_time();
        }

        int got = ai_message(msg, sizeof(msg));
        if (got < 0) {                                // I2C の返事がない（電源が切れた）
            if (!lost) {
                note("AI カメラにつながらない\n");
                lost_at = get_absolute_time();
            }
            lost = true;
            sleep_ms(20);
            continue;
        }
        if (lost) {                                   // 電源が戻った。命令を忘れているので、確かめから始める
            note("AI カメラが戻った（%d秒）\n", secs_since(lost_at));
            rest(3000);                               // 立ち上がるのを待つ
            lost = false;
            check_camera();
            continue;
        }
        if (got == 0) {                               // 知らせはまだない
            if (checking && absolute_time_diff_us(asked, get_absolute_time()) > 3000 * 1000LL) {   // 3秒たっても結果が来ない
                if (!blind) {
                    note("AI カメラが映らない。帯の線を確かめる\n");
                    blind_at = get_absolute_time();
                }
                blind = true;
                checking = false;
                heard = get_absolute_time();
            }
            if (!checking && absolute_time_diff_us(heard, get_absolute_time()) > (blind ? RETRY_MS : CHECK_MS) * 1000LL) check_camera();
            sleep_ms(20);
            continue;
        }
        if (read_int(msg, "\"code\"") > 0) {          // AI カメラが写真を撮れなかった
            if (!blind) {
                note("AI カメラが映らない。帯の線を確かめる\n");
                blind_at = get_absolute_time();
            }
            blind = true;
            checking = false;
            heard = get_absolute_time();
            continue;
        }
        if (read_int(msg, "\"type\"") != 1) continue; // 命令への返事。見分けた結果ではない
        heard = get_absolute_time();
        results++;
        if (blind) note("AI カメラが映った（%d秒）\n", secs_since(blind_at));
        blind = false;
        if (checking) {                               // 確かめの結果が来た。見張りの形に戻す
            checking = false;
            watch();
        }
        Box crow;
        bool person = false;
        if (!pick(msg, &crow, &person)) continue;
        if (!guard) {                                 // 合わせるときは、1秒に1回だけ出す
            if (absolute_time_diff_us(shown, get_absolute_time()) < 1000 * 1000) continue;
            shown = get_absolute_time();
        }
        note("カラス x %d y %d 確かさ %d%s\n", crow.x, crow.y, crow.score, person ? "（人もいる）" : "");
        if (guard && !person) {
            chase(crow, pan, tilt);
            watch();                                  // 見張りの形に戻す（追う間に頼んだ1回だけの見分けを、ずっとに）
            looked = heard = get_absolute_time();
        }
    }
}
```

- カラスが見つかると、`chase()` で追います。カラスの枠の真ん中 (x, y) と、水が当たる所（`TX`・`TY`）のずれに、写真の1点の角度 `DEG_PER_PX` を掛けて、首を動かす角度にします。一度に全部は動かさず、`GAIN`（6割）だけ動かします。`SETTLE_MS`（0.3秒）待ってから `look()` でもう一度見て、ずれが `NEAR_PX`（8点）までになったら水を出します
- `look()` は、首を止めてから撮った写真で見分けてもらいます。`AT+INVOKE=1,0,1`（1回だけ）を送り、その命令への返事より後に来た結果だけを使います。首を動かしている間の、ぶれた写真の結果を使わないためです
- `CHASE_MS`（4秒）たっても合わないとき（カラスが首の範囲の外にいる・動き続けている）は、あきらめて見張りに戻ります
- 見張りの間は、`LOOK_MS`（3秒）ごとに、首を左・真ん中・右・真ん中と向けて見回します。カメラが首といっしょに動くので、カメラ1つで広く見られます。首を回している間の写真はぶれるので、回したあと `TURN_MS`（0.7秒）待ち、`watch()` でたまった結果を捨てて、止まった所から見分け直してもらいます
- `watch()` の `AT+INVOKE=-1,1,1` で、AI カメラはずっと見分け続け、結果が変わったときだけ `{"type": 1, "name": "INVOKE", … "boxes": [[95, 80, 30, 24, 87, 0]]}` のような知らせを送ってきます。`-1` は「ずっと」、真ん中の `1` は「変わったときだけ」、最後の `1` は「写真は送らず、結果だけ」です
- 枠の6つの数は、真ん中の x・y、幅、高さ、確かさ（0〜100）、クラスの番号（0 がカラス、1 が人）です
- 人の枠があるときは、カラスがいても水を出しません（`（人もいる）` と出ます）。人は、確かさが `PERSON_SCORE`（30）と低くても止めます。カラスを逃すより、人に水をかけるほうが困るからです
- 何もいない間は、知らせは来ません。24時間見張るので、むだなやりとりをしないためです
- そのかわり、知らせが `CHECK_MS`（1分）来なければ、`check_camera()` で映っているかを確かめます。`AT+INVOKE=1,0,1`（1回だけ・変わらなくても送る）なら、何もいなくても結果が1つ返ってきます。返ってきたら見張りの形に戻します。3秒たっても来ないときや、`"code"` が 0 でない（写真が撮れない）ときは、`AI カメラが映らない。帯の線を確かめる` と出して、10秒ごとに確かめ直します
- AI カメラは、電源が切れると命令を忘れます。ピコは I2C の返事がなくなったら `AI カメラにつながらない` と出し、返事が戻ったら確かめから始めます
- `shoot()` は、首を向けながらポンプを回し、0.3秒たって水の圧が上がってから電磁弁を開けます。出している間は左右に `SWEEP`（4度）ずつ振ります。少しずれても、どこかで当たるようにするためです。水を出したら `REST_MS`（10秒）休みます
- `tud_mounted()` は、USB で PC につながっているかです。つながっている間は、ひとりでに見張りを始めません。机で試しているときに、PC のそばで水が出ないようにするためです
- `watchdog_enable(DOG_MS, true)` は、3秒（`DOG_MS`）`watchdog_update()` がないと、ピコが固まったとみてやり直させます（ウォッチドッグ。17章）。ベランダに置きっぱなしでも、止まったままになりません
- 記録に残す行は、`printf` のかわりに `note()` で出します。Serial Monitor にも同じ行が出ます。`合わせる: …` や `ねらい …` のように、合わせるときだけの行は `printf` のままです
- `keep_log()` は、1分ごとに `動いている …` の行を出し、ためた行を microSD に書きます。水を出す前にも `log_write()` で書いてから出します
- `Doing d("水を出す")` は、今していることを覚えておく印です。その中で固まると、やり直したあと `固まったので、やり直した（水を出す）` と出ます
- AI カメラとの I2C は、50ms で返事がなければあきらめます（`i2c_write_timeout_us`）。線がおかしいときに、返事を待ったまま止まらないためです。失敗した回数は、1分ごとの行の `通信の失敗` に出ます
- `T` で始まる行（`TIME …`）が来たら、時刻を合わせます（「時刻を合わせる」）

書き込んだら、まずつながったかを確かめます。Serial Monitor を開き、印刷したカラスの写真をカメラに見せます。`カラス x 52 y 47 確かさ 82` のように出れば、AI カメラからピコまでつながっています。

### 水が当たる所を測る

[role:both]

水がカラスに当たるときに、カラスが写真のどこに写っているか（`TX`・`TY`）を測ります。AI カメラは写真を 240×240 で撮り、カラスの位置もこの点で返します（見分けるときだけ 192×192 に縮めます）。真ん中は (120, 120) です。水は遠くへ飛ぶほど下に落ちるので、ノズルはカラスより少し上を向きます。カメラもいっしょに上を向くので、カラスは写真の真ん中より少し下に写ります。

1. 「遠さと暗さを確かめる」で作った**カラスの板**を、カラスがよくとまる所（手すりなど）に置く
2. AC アダプターをコンセントに差し、USB で PC につなぐ。Serial Monitor を開く
3. `a` `d`（左右）と `w` `s`（上下）で、ノズルを印刷したカラスに向ける。`f` を押すと 0.3秒だけ水が出るので、カラスに当たるまで直す
4. 当たったら、そのとき出ている `カラス x 122 y 151` の x と y を書き留める
5. 書き留めた数を、プログラムの `TX` と `TY` に書き、もう一度書き込む
6. `g` で見張りを始め、印刷したカラスを少しずらして置く。首がカラスのほうへ動いて水が当たれば、合わせ終わり

```cpp
const int TX = 122, TY = 151;       // 書き留めた数の例
```

#### Serial Monitor の読み方

```text
やり直した（書き込みか、プログラムのエラー）
合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る
カラス x 65 y 59 確かさ 82        ← 印刷したカラスを置いた
ねらい 左右 96 上下 84
カラス x 122 y 151 確かさ 85      ← f で水が当たった。この x と y を TX・TY に
見張りを始める
カラス x 188 y 112 確かさ 74
追う 左右 83 上下 94（ずれ x 66 y -39）
追う 左右 80 上下 96（ずれ x 26 y -15）
水を出す 左右 80 上下 96
カラス x 126 y 88 確かさ 71（人もいる）
```

| 出たもの | 原因と直し方 |
| --- | --- |
| `AI カメラが見つからない` がくり返し出る | SDA（16番）と SCL（17番）の入れ違い、GND、AI カメラの 5V（赤い線）を確かめる。AC アダプターを差していないと、AI カメラに電気が来ない。Grove の口ではなく XIAO 用の穴につないでいるか |
| 何も出ない（カラスを見せても） | AI カメラにモデルが入っていない。PC につないで `python3 view.py` を動かし、カラスに枠が付くか確かめる。付かなければ、`flash_model.py` で入れ直す（「学習して AI カメラに入れる」の手順9） |
| `AI カメラにつながらない` | AI カメラの 5V か GND の線が抜けた。差し直すと `AI カメラが戻った（12秒）` のように途切れた長さが出て、ひとりでに見張りに戻る |
| `AI カメラが映らない。帯の線を確かめる` | カメラの帯の線が抜けたか、裏返し。AC アダプターを抜いてから帯の線を差し直し、アダプターを差す（AI カメラは、電源を入れたときにカメラを探す）。直ると `AI カメラが映った（…秒）` と出る |
| `microSD が読めない（1分ごとに試し直す）` | カードが入っていない。記録は残らないが、見張りはそのまま動く（「microSD を確かめる」） |
| `カラス …` は出るのに、確かさがいつも低い | 学習の写真が足りない。ベランダで撮った写真を足して、学習し直す（「見逃した写真を足す」） |
| 人にも `カラス` と出る | `crow` と `person` のクラスの番号が逆。`data/data.yaml` の `names` を見て、`CROW`・`PERSON` を直す |
| `追う …` が何回も出て、首が行ったり来たりする | 1回に動かしすぎている。`GAIN` を小さく（0.4 など）する |
| 首が、カラスから離れるほうへ動く | `a` で左、`w` で上を向くかを見る。逆なら `PAN_FLIP`・`TILT_FLIP` を変える。合っているなら、カメラが上下さかさま。PC につないで `python3 view.py` の窓を見ながら、写真が正しい向きになるように付け直す |
| `合わなかった` がよく出る | カラスが首の範囲（`PAN_MIN` など）の外にいる。とまる所が範囲に入るように、手すりの横のパイプを回して、箱の向きを直す |
| `見失った（カラスがいない）` がよく出る | 首を動かしたあとの写真がぶれている。`SETTLE_MS` を大きく（500 など）する |
| 首を回すたびに、何もいないのに `カラス …` と `見失った` が出る | 見回しのあと、首がまだゆれている。`TURN_MS` を大きく（1000 など）する。クランプとサドルバンドのゆるみも見る |
| 水がカラスの上や下を通る | カラスまでの遠さが、合わせたときと違う（遠いほど水は下に落ちる）。カラスがよくとまる所で合わせ直す |
| 首を振ると、線が引っぱられる | 首振りのうしろの輪を大きくする |

### 見張らせる

[role:both]

合わせ終わったら、`g` を押すと見張りを始めます。PC につながずに AC アダプターだけで動かすときは、電源を入れて 10秒たつと、ひとりでに見張りを始めます（ピコの電気は、降圧モジュールからダイオード 1N5819 を通って VSYS に入ります）。見つけた・水を出した記録は、microSD の `CROW.CSV` に残ります（「記録を読む」）。PC を USB でつないだまま見張らせると、そのままデータベースに入れることもできます。やり方は[データベースの教科書の11章](https://yusuke1090.github.io/textbooks/?b=db#ch=10)です（PC のプログラムが `g` を送ります）。

```text
見張りを始める
カラス x 188 y 112 確かさ 74
追う 左右 83 上下 94（ずれ x 66 y -39）
水を出す 左右 80 上下 96
水を止めた 5V の最低 4.71V
動いている 5V の最低 4.71V 通信の失敗 0回 捨てた知らせ 0回 見分けた結果 3回 見張り中
```

| 出たもの | 原因と直し方 |
| --- | --- |
| 何もいないのに `水を出す` が出る | カラスでない物（黒い袋・ほかの鳥）を `カラス` と見ている。`SCORE` を大きく（70 など）する。その物の写真も学習に足して、学習し直す |
| カラスが来ても `カラス …` が出ない | 遠くて小さいか、暗い。`SCORE` を小さく（50 など）する。ベランダで撮ったカラスの写真を足して、学習し直す（「見逃した写真を足す」） |
| `固まったので、やり直した（…）` が出る | ピコが3秒以上止まり、ウォッチドッグがやり直させた。（ ）の中が、そのときしていたこと。`AI カメラとのやりとり` なら、AI カメラの線（16番・17番・38番）がゆるんでいないかを見る |

### 電気の量を測る

[role:hw]

コンセントがない所では、ソーラーパネルと電池で動かします。その大きさを決めるために、1日に使う電気の量（**Wh**。W × 時間）を測ります。AC アダプターと装置の間に、電気を足していく **DC 電力計**をはさみます。コンセントでしか使わないなら、とばしてかまいません。

![電力計のつなぎ方](images/watt-wiring.svg)

1. AC アダプターをコンセントから抜き、ピコの USB も抜く（USB からも電気が入ると、少なく出る）
2. 電力計の SOURCE の赤を新しい DC ジャックの ＋、黒を − に止める。LOAD の赤を DC プラグの ＋、黒を − に止める。線が太くて入らなければ、先の細い線を少し切って減らす
3. 新しいジャックに AC アダプターのプラグを差し、LOAD の側のプラグを装置の DC ジャックに差す
4. 印刷したカラスを片づけて、アダプターをコンセントに差す。画面に 12V くらいが出て、10秒たつと見張りが始まる
5. そのまま3時間動かし、**Wh** の数を読む。**8倍**すると、見張りの1日分になる

| 3時間の Wh | 1日分 | 意味 |
| --- | --- | --- |
| 7.5 まで | 60Wh まで | 50W のパネルと、12V 20Ah の電池で足りる |
| 7.5〜12 | 60〜100Wh | パネルを 100W にする |
| 12 より多い | 100Wh より多い | 使いすぎ。サーボのコネクタを2つとも抜いて測り直し、大きく減るなら、首が止まっている間はサーボの電気を切る |
| ずっと 0.0 | — | SOURCE と LOAD が逆。すぐに抜いて、つなぎ直す |

- 水を出す分は入っていません。10m 届く 60W のポンプで1日100回出しても、5Wh くらいです
- 表のパネルと電池の大きさは、京都・舞鶴・新潟・帯広の19年分の日射で計算したものです（パネルは南向き・60度。日かげと雪は入れていない）。実物ではまだ確かめていません

### 変えたいとき

| 変えたいこと | 直すところ |
| --- | --- |
| 水を出す長さ・休む長さ | `SHOT_MS`・`REST_MS`（ミリ秒） |
| 首を振ってよい範囲 | `PAN_MIN`・`PAN_MAX`・`TILT_MIN`・`TILT_MAX`（度）。水が下の階やとなりへ出ない所にしぼる |
| 当たる広さ | `SWEEP` を大きくする（8 など） |
| もっと遠くまで飛ばす | ノズルの穴を小さくする。噴霧器用の強いダイヤフラムポンプ（0.5MPa 以上）と、その電流に合う AC アダプターに替える |
| カラスと見る確かさ | `SCORE`（人で止める確かさは `PERSON_SCORE`） |
| 見回す速さ | `LOOK_MS`（ミリ秒） |
| 記録に残す行を足す | その行の `printf` を `note` にする |

## ベランダの手すりに付ける

[role:hw]

![手すりへの付け方（横から見た図）](images/mount.svg)

部屋の中で全部動いたら、箱を防水にして手すりに付けます。箱は3つです。ピコの箱、その下に吊るした頭の箱（AI カメラ）、床の水の箱（ポンプと電磁弁）です。ピコの箱は、首振りの屋根にもなります。ピコの箱と水の箱は、空のまま穴をあけて水をかけ、ぬれないのを確かめてから中身を入れます。

### 箱に穴をあける

ピコの箱は、ふたを上にして使います。雨がたまるふたには、穴をあけません。穴は、雨のかからない底と、うしろの面だけにあけます。

ピコの箱:

1. 底の、うしろの面から 2cm の所に、ステップドリルで 16mm の穴を4つ、3cm おきに横に並べてあける。ケーブルグランド PG9 を、ゴムの輪を箱の外側にして付け、内側からナットを締める
2. 板から外した首振りの台を、底の真ん中に当て、台の穴に合わせて 4.5mm の穴を4つあける。サーボの軸が下を向くように、M4 のねじ4本で止める。箱の外側にゴムのワッシャー、内側に大きめのワッシャーとナット。穴のまわりにシリコーンシーラントを塗ってから締める
3. うしろの面の左右の真ん中に、サドルバンド2つを上下に 3.5cm あけて当て、4.5mm の穴を4つあける。パイプの上の端を通し、2 と同じように M4 のねじ4本で止める
4. 箱を手でゆすって、うしろの面がたわむなら、内側にアルミの板を当てて締め直す

水の箱:

1. 横の面の上のほうに 34mm の穴をあけ、PF管のコネクタを付ける
2. 反対の面に、12V のケーブル用の 16mm の穴（PG9）と、ボトルへのチューブ用の 22mm の穴（PG16）をあけ、グランドを付ける
3. 底のすみに、水抜きの 5mm の穴を1つあける。チューブが外れても、水がたまらない
4. ポンプと電磁弁は、あとで底から 1cm くらい浮かせて止める（ゴムの足か、プラスチックのスペーサー）

### 水をかけて確かめる

1. グランドに、使うケーブルとチューブを通して締める。サーボの線2本は、自己融着テープを巻いて丸い1本にしてから通す。すぐには使わない穴は、短いケーブルを通してふさぐ
2. 箱の中にティッシュを広げて入れ、ふたを、ねじを対角の順に少しずつ締めて閉める
3. じょうろで、上と横から 5分くらい水をかける。ピコの箱は、本番と同じ向き（ふたが上）にして、下からもはね返りをまねて少しかける。シーラントを塗ったときは、1日おいて固まってから
4. 外の水をふいてから開ける。ティッシュがかわいていれば合格

| ぬれた所 | 原因と直し方 |
| --- | --- |
| ふたのまわり | パッキンがみぞから出ているか、ごみをはさんでいる。ふいてはめ直し、ねじを対角の順に締める |
| グランドの下 | グランドの締めが足りないか、線が細い。線に自己融着テープを巻いて太くし、締め直す |
| 底とうしろのねじ・ふたのねじ | ゴムのワッシャーを入れ忘れたか、シーラントが切れている。外して塗り直す |

IP65 は、雨や水しぶきに耐えるという印です。水に沈める、高圧洗浄機をかける、には耐えません。穴をあけた箱が IP65 のままかは、だれも保証してくれないので、必ず自分で水をかけて確かめます。ピコの箱が屋根になっても、風の強い日は首振りと頭の箱にも雨が当たるので、頭の箱も同じように確かめます。

### 中身を入れて、手すりに付ける

1. 水の箱にポンプと電磁弁を入れ、4芯のケーブルにはんだ付けして、熱収縮チューブをかぶせる。赤と黒がポンプの ＋ と −、白と緑が電磁弁
2. PF管を水の箱のコネクタに差し、チューブ・4芯のケーブル・12V のケーブルの3本を、管に通して上から出す。12V のケーブルは、水の箱の反対の面のグランドから入れる
3. ピコの箱の底に、ブレッドボード・降圧モジュール・MOSFET モジュールを両面テープで止め（ブレッドボードは前のほう）、乾燥剤を2袋入れる。microSD の差し込み口は、ふたを開けたらカードを抜ける所に止める。線を下からグランドに通してからつなぐ。前から見て左から 12V、ポンプと電磁弁（4芯）、AI カメラ（4芯）、サーボの2本。12V のケーブルの先には DC プラグを付けて、箱の中の DC ジャックに差す。全部のグランドとふたを締める
4. ダブルクランプの片方で手すりを挟み、もう片方で箱のパイプを縦に挟む。箱の底が手すりより 25cm くらい高くなるようにし、首振りの頭を手で左右・上下いっぱいに回して、手すりやパイプに当たらないかを見る。パイプを回して、ノズルとカメラを**自分のベランダの中**（カラスの来る所）に向け、クランプを締める
5. 落下防止ワイヤーを2本付ける。1本は手すりと箱のサドルバンド、もう1本は首振りの台のねじと頭の金具（首が動く分だけゆるめる）
6. 水の箱を手すりの足もとに置き、PF管を手すりの縦の棒に沿って立てて、結束バンド3本で止める。管の上の口は、パイプの手すり側（首振りの反対側。頭が当たらない）に沿って箱のすぐ下まで伸ばし、パイプに止め、自己融着テープを巻いてふさぐ。管から出た線は、そのまま下からグランドに入れる。下から入れるので、線を伝った水は箱に入らない。首振りの頭へ行くチューブとケーブルだけは、首が動く分のゆるい輪を残す
7. 12V のケーブルの部屋の側に DC ジャックを付け、AC アダプターを差す（＋ と − を、箱の側のプラグとそろえる）。アダプターと 100V のコンセントは部屋の中に置き、外へ出すのは 12V のケーブルだけにする

- 水は、自分のベランダの中だけに出します。下の階・となり・道に出ないように、`PAN_MIN` などで首の範囲をしぼってください
- 夜と留守のときは、コンセントを抜いて止めます。台風の前と、氷点下になる夜は、ポンプと電磁弁の水を抜いて、全部を部屋に入れます（凍るとポンプと電磁弁が割れる）
- ねらいを合わせ直す、プログラムを書きかえる、時刻を合わせるときは、雨の降らない日に、ピコの箱のふたを上げてピコに USB をつなぎます。ケーブルを横から出してふたを軽く締め、終わったらケーブルを抜いて、元どおりに締めます
- 月に1回、箱を開けて、中がぬれていないかを見て、乾燥剤を替えます。透明なふたの水あかもふきます。microSD の `CROW.CSV` をコピーして読み（「記録を読む」）、時刻を合わせます
- マンションなどでは、手すりに物を付けてよいかを、管理の決まりで確かめてください
- カラスを傷つけたり捕まえたりしてはいけません（鳥獣保護管理法）。この装置は、水で驚かせて寄せつけないためのものです

## 売る物にするとき

この付録の形は、家のベランダで仕組みを確かめるためのものです。牛舎で売る物にするときは、次の所を変えます。

| 所 | 担当 | この付録 | 売る物 |
| --- | --- | --- | --- |
| 取り付け | [role:hw] | 手すりに立てたパイプに箱を付け、その下に首を吊るす | 牛舎の梁に、同じように首を下にして吊るす（柱なら、横に出した腕から吊るす）。金具は U ボルトなどで、脚立の上で1人で付けられる |
| 見た目 | [role:hw] | 首振りのサーボとチューブが外に出ている | 首振りもまとめて、箱の下の1つのカバーに入れる。外に出るのは電源とホースの2本だけ |
| 線とホース | [role:hw] | PF管1本にまとめ、手すりに結束バンドで止める | 牛がかんだり、首や角に引っかけたりするので、金属か硬い樹脂の管1本にまとめ、柱に金具でぴったり留める。垂れた輪は作らない。首振りの線は、カバーの中だけを通す |
| カメラ | [role:both] | 首振りの頭のカメラ1つ（首を振っている間、ほかの所は見えない） | レンズは「遠さと暗さを確かめる」の 10m の数で決める。首を振っている間も見たいなら、動かないカメラを足して全体を見張り、頭のカメラでねらう。足すカメラも AI カメラなら、ピコのもう1組の I2C（i2c1）につなぐ。広角（160度）にすると、写真が 192×192 ドットなので 10m 先のカラスは4ドットくらいになり、見つけられない。頭のカメラの線は首を振るたびに曲がるので、回る範囲を決めて、ゆるい輪にする |
| 頭のケース | [role:hw] | 透明なふたの防水の箱（IP65） | 窓は外してふける形にし、傷の付きにくいガラスか硬い膜の付いた板にする。線の出口はケーブルグランドで下へ。通気ベントも付ける。寒い朝に霜で見えなくならないよう、窓のふちに小さなヒーター |
| 首振り | [role:hw] | 防水サーボ DS3218 | ステッピングモーターと静かなドライバー。すり減る所が少なく、牛が驚きにくい（防水のサーボは、中のギアがすり減る） |
| 水 | [role:hw] | ペットボトル・ポンプ・電磁弁（水道でも試せる） | 水道でもタンクでも使える形。本体はいつも電磁弁で水を出し、水道ならそのままつなぐ（ポンプがいらず長持ち）。水道がない所は、タンクとポンプのセットを水道の代わりにつなぐ（ポンプは撃つときだけ回る）。プログラムはどちらも同じ。寒い間は管を空にして待ち、撃つときだけ水を入れる（蛇口のそばの弁の箱に、元の弁と水抜きの弁。ホースが破れても水が出続けない）。とても寒い朝は撃たない（落ちた水が凍って牛がすべる）。首振りの回る所に回転継手を入れ、ホースが曲げ疲れで割れないようにする |
| 電源 | [role:hw] | AC アダプター（部屋の中）から 12V のケーブル | コンセント（100V）があれば PSE の付いた AC アダプター、なければソーラーパネルと電池。装置はどちらも同じ 12V で動く。アダプターと電池は牛の届かない所に置き、ヒューズはその側に入れる。電池は、0℃より下で充電すると傷むので、低温で充電を止める保護の付いたリン酸鉄リチウムにする。曇りや雪が続いたら、電池を外して家でも充電できるようにする |
| 回路 | [role:hw] | ブレッドボード | 1枚の基板（KiCad で描く）。ヒューズ、逆につないでも壊れない保護、防水のコネクタ。箱に通気ベント（結露を防ぐ）、基板にコーティング（さびを防ぐ） |
| ねらいの合わせ方 | [role:sw] | PC の Serial Monitor | スマホの画面かボタン |
| 見てわかる所 | [role:both] | Serial Monitor | 動いているかのランプ（緑・赤）と、近くで作業するときに押す「1時間止める」ボタン |
| AI | [role:sw] | Grove Vision AI V2 | 同じ NPU 付きのボード。売る物には録画がいらないので、ラズパイ 5 を使うより1台約2万円安い。何年手に入るかもくらべる。学習した YOLOX は Apache-2.0 なので、YOLOX のライセンスの文を取扱説明書に載せる。学習の写真は Roboflow の公開のもの（CC BY 4.0）なので、出典（`data/credits.txt`）を取扱説明書に載せる |
| 録画 | [role:sw] | しない（PC を USB でつなぐと、見つけた・水を出した記録だけ残る） | 売る物もしない。売る前の試験の間だけ、市販の防水カメラをそばに置いて録画し、見逃しと効き目を数える。記録は、ピコが microSD に残す |

牛舎では、ほこりやクモの巣でカメラの窓が汚れる、アンモニアでさびる、高圧洗浄の水がかかる、牛がなめたりかじったりする、ということも起きます。窓は外して拭ける形にして、ねじはステンレスにし、牛の届かない高さに付けます。

安く作るときも、ヒューズ、PSE の付いた電源、防水、ピコの安全の止め（首の範囲・水を出す長さ）は削りません。牛や人、火事にかかわる所だからです。結露の通気ベントやホースの回転継手のように、数百円で何年ももつようになる所も削りません。

## まとめ

- Grove Vision AI V2 を透明なふたの防水の箱に入れて首振りの頭に付け、学習したカラスと人の枠を I2C でピコに送る。カラスがいて人がいないときだけ水を出す
- 首振りはサーボ2つ（GP6・GP7）。20ms ごとの 0.5〜2.5ms のパルスで角度が決まる
- カメラが首といっしょに動くので、カラスが写真の水の当たる所（`TX`・`TY`）に来るまで首を動かしてから、水を出す
- ポンプと電磁弁は 12V。MOSFET モジュール（GP22・GP26）で入れたり切ったりし、それぞれにダイオード 1N4007 を付ける。ポンプを先に回し、0.3秒たってから電磁弁を開ける。サーボ・AI カメラ・ピコの 5V は、降圧モジュール（5A）で 12V から作る
- AI カメラは、Grove の口（5V）ではなく、XIAO 用の穴の SDA・SCL（3.3V）でピコにつなぐ
- 外に置くので、首振りをピコの箱の下に吊るして箱を屋根にし、防水の箱（IP65）・ケーブルグランド・防水サーボも使い、線とホースは保護管1本にまとめる。穴をあけたら、中身を入れる前に水をかけて確かめる
- Serial Monitor に出す行を、microSD（SPI・GP16〜19）にも書き残す。1分ごとの `動いている` の行・起動したわけ・5V の最低（GP27）で、いつ・なぜ途切れたかを PC で調べる。時刻は PC から送る
- 水は自分のベランダの中だけに出し、首の範囲をプログラムでしぼる
- 売る物にするときは、牛舎の柱に付ける金具・1つのカバー・長持ちする首振り（ステッピングモーター）・水道でもタンクでも使える電磁弁・コンセントでもソーラーでも動く電源・結露しない箱・基板・スマホで合わせる形に変える。AI は NPU 付きのボードのままにして、原価を下げる

## 練習問題

```quiz
Q: サーボの3本の線のうち、ピコの GP につなぐのは何色ですか。
A: オレンジ | 橙 | オレンジ色
E: オレンジが信号です。赤は 5V（＋）、茶は GND（−）で、5V は降圧モジュールから取ります。

Q: サーボの角度を決めるパルスは、何ミリ秒ごとに送りますか。
A: 20 | 20ms | 20ミリ秒
E: 20ms ごとに 0.5〜2.5ms のパルスを送り、その長さで 0〜180度が決まります。`pwm_set_wrap(slice, 19999)` が 20ms です。

Q: 降圧モジュールの出口は、サーボをつなぐ前に何 V に合わせますか。
A: 5 | 5V | 5.0V | 5.0
E: 合わせる前は 12V 近くが出ていることがあり、サーボやピコが壊れます。テスターで測りながら、小さなねじを回して合わせます。

Q: 水を出すとき、ポンプと電磁弁のどちらを先に動かしますか。
A: ポンプ | ポンプを先に | ぽんぷ
E: ポンプを回して 0.3秒たち、水の圧が上がってから電磁弁を開けます。止めるときは、電磁弁を先に閉じると水がすぱっと止まります。水道につなぐときはポンプがなく、電磁弁だけで同じように動きます。

Q: AI カメラ（Grove Vision AI V2）の I2C のアドレスは、16進数でいくつですか。
A: 0x62 | 62
E: ピコは 0x62 に、AT+… の命令を送り、枠の知らせを受け取ります。

Q: AI カメラが見分けに使う写真は、横が何ドットですか。
A: 192 | 192ドット | 192 ドット
E: 192×192 ドットです。小さいので、62度のレンズだと 10m 先のカラスは長さ 15ドットくらいにしか写りません。だから首振りに付ける前に、何 m 先まで見つけられるかを測ります。

Q: 水がカラスに当たるとき、カラスは写真の真ん中より上と下の、どちらに写りますか。
A: 下 | した | 下に写る
E: 水は遠くへ飛ぶほど下に落ちるので、ノズルはカラスより少し上を向きます。カメラもノズルといっしょに上を向くので、カラスは写真の真ん中より少し下に写ります。だから `TY` は 120 より大きくなります。

Q: AI カメラの Grove の4本の線の口の SDA・SCL は、何 V で動きますか。
A: 5V | 5 | 5ボルト
E: Grove の口の SDA・SCL は 5V で動きます。ピコのピンは 3.3V までなので、XIAO 用の穴の SDA・SCL（3.3V）につなぎます。

Q: 見張らせるとき、AI カメラの電気は XIAO 用の穴のどこから入れますか。
A: 5V | 5Vの穴 | 5V の穴
E: 箱の中の 5V から、赤い線で「5V」の穴に入れます。USB-C は、PC とつないでモデルを送ったり、遠さを測ったりするときだけ使います。

Q: 5V を 10kΩ 2本で半分にして GP27 に入れました。5V が 4.8V のとき、GP27 は何 V ですか。
A: 2.4 | 2.4V
E: 半分の 2.4V です。ピコの ADC は 3.3V までしか測れないので、半分にしてから入れ、プログラムで2倍に戻します。− の列への抵抗が抜けると、GP27 に 5V がそのまま入りかけるので気をつけます。

Q: 記録に時刻を付けるため、PC からピコに送る行は、何という字で始まりますか。
A: TIME | time
E: `TIME 2027-03-10 06:00:00` の形で送ります。ピコには電源が切れても動く時計がないので、停電のあとは、また送るまで時刻なしになります。

Q: ピコの箱に線を入れる穴（ケーブルグランド）は、ふたと底の、どちらにあけますか。
A: 底 | そこ | 底の面
E: ふたには雨がたまるので、雨のかからない底にあけます。線は、グランドより低い所で一度たるませると、伝った水が箱に入りません。

Q: 見張りを3時間動かすと、電力計が 6Wh でした。1日では何 Wh ですか。
A: 48 | 48Wh
E: 1日は3時間の8倍なので、6 × 8 = 48Wh です。60Wh までなら、50W のパネルと 12V 20Ah の電池で足りる計算です。
```
