# 付録H. カラス撃退のシステムを作る

[roles]

![ハシブトガラス（大阪）](images/h-crow.jpg)

カメラでカラスを見つけ、そこへノズルを向けて水をかけ、追い払う装置を作ります。PC はいりません。マイコンだけで動きます。まず家のベランダの手すりに付けて試します。水なので、カラスにも、近くにいる牛や人にもけがはさせません。

2つの段に分けて作ります。首振りと水の部分は、どちらの段でも同じです。

| 段 | 見つける物 | カラスかどうか |
| --- | --- | --- |
| 第1段 | OV7670 のカメラとピコ。前の写真とくらべて、動いた所 | 見分けない。動けば人や猫にも水が出る |
| 第2段 | AI カメラ（Grove Vision AI V2）。小さなケースに入れて首振りの頭に載せ、学習したカラスの枠を見つける | 見分ける。人がいるときは水を出さない |

## 全体の形

![出来上がりの 3D（部品を押すと名前と寸法・🧩 分解 で中を広げる・▶ 動かす で水をかける）](3d/crow.html)

```text
カメラ             カラス（第1段は動いた物）を見つけ、写真の中の場所を出す（第2段はケースに入れて首振りの頭に載せる）
   │
   ▼
ピコ               写真の中の場所から、首振りの角度を決める
   ├─ サーボ 2つ          ノズルを左右・上下に向ける
   ├─ MOSFET モジュール   12V のポンプを回して、水の圧を上げる（水道なら、いらない）
   └─ MOSFET モジュール   12V の電磁弁を開けて、水を出す
```

ピコだけでは、カラスを見分ける AI は回りません（メモリが 264KB しかない）。第2段では、AI 用のチップ（NPU）が付いたマイコンの載った AI カメラに見分けてもらい、ピコはねらって水を出す役に回ります。

## 2人で作るとき

ハード（回路・形）とソフト（AI・プログラム）に分けると、2人で同時に進められます。節と買う物には、担当の印を付けています。教科書のサイトでは、一番上のボタンで「ハード担当」「ソフト担当」の分だけを出せます。

| 担当 | 作る物 | 買う物 |
| --- | --- | --- |
| [role:hw] | 首振りと水の回路、カメラの配線、手すりへの取り付け | 用意するもの（全部）、第2段のピンヘッダーとジャンパーワイヤー |
| [role:sw] | カラスを見分ける AI（写真を集めて学習し、AI カメラに入れる） | 第2段の AI カメラとカメラ、USB-C のケーブルと充電器 |
| [role:both] | ピコのプログラム（どちらが書くかは2人で決める）。ねらいを合わせて見張らせる | — |

試す家は1つに決めます。ベランダでの試しも AI カメラの写真集めもそこでするので、ハード担当は作った物をその家へ持っていきます。

## 用意するもの

[role:hw]

### カメラ（第1段）

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:ov7670] | OV7670 のカメラ（18ピン） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=OV7670+%E3%82%AB%E3%83%A1%E3%83%A9+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://ja.aliexpress.com/w/wholesale-ov7670-camera-module.html) | 2列×9本のピンのもの。FIFO 付き（22本）は動かない。300円くらい（**OV7670 camera module**） |
| [buy:jumper-mf-cam] | オス-メスのジャンパーワイヤー（10cm） | 18本 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%83%A1%E3%82%B9+10cm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-female-10cm.html) | カメラのピンとブレッドボードをつなぐ。長いと写真が乱れやすい |

### 首振りと水（2つの段で使う）

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:pico] | ピコ | 1枚 | [Amazon](https://www.amazon.co.jp/s?k=Raspberry+Pi+Pico) · [AliExpress](https://ja.aliexpress.com/w/wholesale-raspberry-pi-pico-rp2040.html) | いまの RP2040 のもの。無線はいらない |
| [buy:breadboard] | ブレッドボード | 1枚 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%96%E3%83%AC%E3%83%83%E3%83%89%E3%83%9C%E3%83%BC%E3%83%89+%E3%83%8F%E3%83%BC%E3%83%95) · [AliExpress](https://ja.aliexpress.com/w/wholesale-half-breadboard-400.html) | 付録G のもの |
| [buy:mg90s] | サーボ MG90S | 2個 | [Amazon](https://www.amazon.co.jp/s?k=MG90S+%E3%82%B5%E3%83%BC%E3%83%9C) · [AliExpress](https://ja.aliexpress.com/w/wholesale-mg90s-servo.html) | 首振り用。ギアが金属で、チューブを動かしても壊れにくい。アリエクで1個 300円くらい（**MG90S servo**） |
| [buy:pantilt] | パン・チルトの台（SG90・MG90S 用） | 1組 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%91%E3%83%B3%E3%83%81%E3%83%AB%E3%83%88+%E3%83%96%E3%83%A9%E3%82%B1%E3%83%83%E3%83%88+SG90) · [AliExpress](https://ja.aliexpress.com/w/wholesale-pan-tilt-bracket-sg90.html) | サーボ2つで、左右と上下に動く台。200円くらい（**pan tilt bracket SG90**） |
| [buy:pump] | 12V のダイヤフラムポンプ（RS-385 など） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=385+%E3%83%80%E3%82%A4%E3%83%A4%E3%83%95%E3%83%A9%E3%83%A0%E3%83%9D%E3%83%B3%E3%83%97+12V) · [AliExpress](https://ja.aliexpress.com/w/wholesale-385-diaphragm-pump-12v.html) | 水を吸い上げて押し出す。水に沈めなくてよい（自吸式）。700円くらい（**385 diaphragm pump 12V**） |
| [buy:valve] | 12V の電磁弁（直動式・ふだんは閉じる。2W025-08 など） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=2W025-08+%E9%9B%BB%E7%A3%81%E5%BC%81+12V) · [AliExpress](https://ja.aliexpress.com/w/wholesale-2w025-08-solenoid-valve-12v.html) | 電気を流している間だけ開いて、水を通す。1,000〜1,500円くらい（**2W025-08 12V solenoid valve**） |
| [buy:barb] | ホースニップル（1/4 インチのねじ → 8mm のチューブ）とシールテープ | 2個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%9B%E3%83%BC%E3%82%B9%E3%83%8B%E3%83%83%E3%83%97%E3%83%AB+1%2F4+8mm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-1-4-bsp-hose-barb-8mm.html) | 電磁弁の2つの口に付ける。ねじにシールテープを巻いてから締める |
| [buy:tube] | シリコンチューブ（内径 8mm） | 2m | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%AA%E3%82%B3%E3%83%B3%E3%83%81%E3%83%A5%E3%83%BC%E3%83%96+%E5%86%85%E5%BE%848mm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-silicone-tube-8mm-id.html) | ポンプと電磁弁とノズルをつなぐ。柔らかいものにする（サーボが動かしやすい） |
| [buy:nozzle] | ノズル | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E7%9C%9F%E9%8D%AE+%E3%83%8E%E3%82%BA%E3%83%AB+8mm+%E3%83%9B%E3%83%BC%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-brass-nozzle-8mm-hose-barb.html) | チューブの先に差す。穴が 1〜2mm の金属のノズルか、ボールペンの軸 |
| [buy:bottle] | 2L のペットボトル | 1本 | — | 水を入れる |
| [buy:adapter] | AC アダプター 12V 3A と、DC ジャックのねじ端子 | 1組 | [Amazon](https://www.amazon.co.jp/s?k=AC%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC+12V+3A+PSE+DC%E3%82%B8%E3%83%A3%E3%83%83%E3%82%AF+%E7%AB%AF%E5%AD%90%E5%8F%B0) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dc-female-jack-screw-terminal-5.5x2.1.html) | ポンプ・電磁弁・サーボの電源。みな同時に動くので 3A。PSE マークのあるもの |
| [buy:lm2596] | DC-DC 降圧モジュール（LM2596） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=LM2596+%E9%99%8D%E5%9C%A7+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://ja.aliexpress.com/w/wholesale-lm2596-step-down-module.html) | 12V から、サーボとピコの 5V を作る。200円くらい |
| [buy:mosfet] | MOSFET モジュール（D4184 など） | 2個 | [Amazon](https://www.amazon.co.jp/s?k=D4184+MOSFET+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB) · [AliExpress](https://ja.aliexpress.com/w/wholesale-d4184-mosfet-module.html) | ポンプ用と電磁弁用。**3.3V** の合図で動くもの |
| [buy:1n4007] | ダイオード 1N4007 | 2本 | [Amazon](https://www.amazon.co.jp/s?k=1N4007+%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://ja.aliexpress.com/w/wholesale-1n4007-diode.html) | ポンプと電磁弁の横に1本ずつ。止めたときに出る逆向きの電気からピコを守る |
| [buy:1n5819] | ショットキーダイオード 1N5819 | 1本 | [Amazon](https://www.amazon.co.jp/s?k=1N5819+%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://ja.aliexpress.com/w/wholesale-1n5819-schottky-diode.html) | 5V からピコの VSYS へ。PC の USB とつないだままでも、電気がぶつからない |
| [buy:cap470] | 電解コンデンサ 470µF 16V | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E9%9B%BB%E8%A7%A3%E3%82%B3%E3%83%B3%E3%83%87%E3%83%B3%E3%82%B5+470uF+16V) · [AliExpress](https://ja.aliexpress.com/w/wholesale-470uf-16v-electrolytic-capacitor.html) | 5V の ＋ と − の列の間に。サーボが動き出すときの電圧の落ち込みをならす |
| [buy:jumper-mm] | ジャンパーワイヤー | オス-オス 15本くらい | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%82%AA%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-male.html) | サーボのコネクタ（メス）と、ねじ端子へ |
| [buy:tester] | テスター | 1台 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%87%E3%82%B8%E3%82%BF%E3%83%AB+%E3%83%86%E3%82%B9%E3%82%BF%E3%83%BC) · [AliExpress](https://ja.aliexpress.com/w/wholesale-digital-multimeter.html) | 降圧モジュールの電圧を合わせる（2章） |

![サーボモーター（SG90。MG90S も同じ形）](images/h-servo.jpg)

- サーボの線は3本です。**オレンジが信号、赤が ＋（5V）、茶が −（GND）**
- MOSFET モジュールは、**IRF520** のものを選ばないでください。3.3V の合図ではほとんど電気を通さず、ポンプも電磁弁も動きません
- 電磁弁は **直動式** を選んでください。安いプラスチックのもの（パイロット式）は、水の圧が弱いと開きません

### 手すりに付ける物

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:clamp] | スーパークランプ（カメラ用、1/4 インチのネジ付き） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF%E3%83%A9%E3%83%B3%E3%83%97+%E3%82%AB%E3%83%A1%E3%83%A9+1%2F4) · [AliExpress](https://ja.aliexpress.com/w/wholesale-super-clamp-camera-mount.html) | 手すりを挟む。手すりの太さを測り、挟める幅（15〜50mm など）のものを選ぶ。1,000円くらい |
| [buy:ballhead] | ミニ自由雲台（1/4 インチ） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%9F%E3%83%8B+%E8%87%AA%E7%94%B1%E9%9B%B2%E5%8F%B0+1%2F4) · [AliExpress](https://ja.aliexpress.com/w/wholesale-mini-ball-head-camera.html) | 箱の向きを変えて止める。500円くらい |
| [buy:box] | ふた付きのプラスチックの箱（11.5×9×5.5cm くらい） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+%E3%83%97%E3%83%A9%E3%82%B9%E3%83%81%E3%83%83%E3%82%AF+115x90x55) · [AliExpress](https://ja.aliexpress.com/w/wholesale-waterproof-junction-box-115x90x55.html) | ブレッドボード・降圧モジュール・MOSFET モジュールを入れる。100円ショップ |
| [buy:nut] | 1/4 インチのナット（カメラ用）とワッシャー | 1組 | [Amazon](https://www.amazon.co.jp/s?k=1%2F4%E3%82%A4%E3%83%B3%E3%83%81+%E3%83%8A%E3%83%83%E3%83%88+%E3%82%AB%E3%83%A1%E3%83%A9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-camera-1-4-inch-nut.html) | 箱の底を雲台に止める |
| [buy:safetywire] | 落下防止ワイヤー（カメラ用） | 1本 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%AB%E3%83%A1%E3%83%A9+%E8%90%BD%E4%B8%8B%E9%98%B2%E6%AD%A2%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC) · [AliExpress](https://ja.aliexpress.com/w/wholesale-camera-safety-wire.html) | 手すりと箱をつなぐ。クランプが外れても下に落ちない |
| [buy:ties] | 結束バンド | 少し | [Amazon](https://www.amazon.co.jp/s?k=%E7%B5%90%E6%9D%9F%E3%83%90%E3%83%B3%E3%83%89+%E8%80%90%E5%80%99%E6%80%A7) · [AliExpress](https://ja.aliexpress.com/w/wholesale-uv-resistant-cable-ties.html) | チューブと線を手すりに止める |

## 第1段: 動いた所をねらう

カメラの前で何かが動いたら、その場所へノズルを向けて水を出します。カラスかどうかは見分けないので、人や猫にも水が出ます。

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

番号のないところ（Pico SDK version、Features、☑ ずみの Use project name as entry point file name、いちばん下の Debugger）は、そのままにします。サーボの PWM とカメラのライブラリは Features にないので、手順5で足します。

3. いちばん下の **Create** を押す。VS Code が `~/dev/crow` を開き直し、左に `crow.cpp` と `CMakeLists.txt` が出れば成功（初めてのときは SDK のダウンロードで数分かかる）
4. VS Code のターミナルで、カメラのライブラリ [PicoCamera](https://github.com/umeiko/PicoCamera) をプロジェクトの中にダウンロードする

```bash
cd ~/dev/crow
git clone --depth 1 --branch 0.4.2 https://github.com/umeiko/PicoCamera.git
```

`Cloning into 'PicoCamera'...` のあとに `You are in 'detached HEAD' state.` と出ますが、版を 0.4.2 に決めてダウンロードしたためで、問題ありません。`ls PicoCamera` で `CMakeLists.txt` と `src` が見えれば成功です。

5. `CMakeLists.txt` に2か所足す（`target_link_libraries` の上に1行と、その中に `hardware_pwm` と `pico_camera`）

```cmake
add_subdirectory(PicoCamera)

target_link_libraries(crow
        pico_stdlib
        hardware_pwm
        pico_camera)
```

| 足した行 | 意味 |
| --- | --- |
| `add_subdirectory(PicoCamera)` | `PicoCamera` フォルダの中の `CMakeLists.txt` も読んで、ライブラリをビルドする |
| `hardware_pwm` | サーボに送るパルスを作る PWM（7章） |
| `pico_camera` | カメラのライブラリを `crow` のプログラムで使う |

### カメラをつなぐ

[role:hw]

![カメラの中のイメージセンサー（OV7670）。光を受けて、点ごとの明るさを数にする](images/image-sensor.jpg)

アリエクの **OV7670 camera module**（300円くらい）を使います。**2列×9本（18本）のピン**のものです。**FIFO 付き**（裏に「AL422B」という大きいチップがあり、ピンが 22本）は別の物で、この付録のプログラムでは動きません。メスをカメラのピンに、オスをブレッドボードに差すオス-メスのジャンパーワイヤーを 18本使います（10cm がよい。長いと写真が乱れやすい）。

| 線 | 役目 |
| --- | --- |
| 3.3V・GND | 電源 |
| SIOC・SIOD | カメラの設定を書き込む。I2C と同じしくみ（10章） |
| XCLK | ピコからカメラに送る時計（1秒に1000万回）。これがないとカメラは動かない |
| VSYNC・HREF・PCLK | 「写真の始まり」「行の始まり」「次の1バイト」の合図 |
| D0〜D7 | 写真のデータ。8本で1回に1バイト送る |
| RESET・PWDN | やり直しと電源オフ。使わないので、RESET は 3.3V、PWDN は GND につなぐ |

![カメラとピコの配線](images/camera-wiring.svg)

![カメラとピコの回路図](images/camera-sch.svg)

| カメラ | 基板の印字 | ピコ | ピンの番号 |
| --- | --- | --- | --- |
| 3.3V | 3.3V | 3V3(OUT) | 36番 |
| GND | DGND | GND | 38番 |
| SIOC | SCL | GP13 | 17番 |
| SIOD | SDA | GP12 | 16番 |
| VSYNC | VS | GP2 | 4番 |
| HREF | HS | GP3 | 5番 |
| PCLK | PLK | GP4 | 6番 |
| XCLK | XLK | GP5 | 7番 |
| D0〜D3 | D0〜D3 | GP14〜GP17 | 19・20・21・22番 |
| D4〜D7 | D4〜D7 | GP18〜GP21 | 24・25・26・27番 |
| RESET | RET | 3V3(OUT) | 36番 |
| PWDN | PWDN | GND | 38番 |

18本を一度につなぐと、動かないときに、どの線がおかしいのかわかりません。次の「カメラを確かめる」で、4回に分けて、1回ごとに確かめながらつなぎます。差し方は、どの回も同じです。

1. 線を差すときは、USB を外しておく
2. ピコをブレッドボードに差す（付録G と同じ。真ん中の溝をまたぐ）。横から見て、足が奥まで入っているか確かめる。足が「ハ」の字に開いていると入りません（7章）
3. カメラの基板に書いてある名前（表の「基板の印字」）を見て、メスを **1本ずつ** 差す。SIOC が「SCL」、VSYNC が「VS」のように、短い名前で書いてある基板が多いです
4. オスは、表のピンの番号と **同じ縦の列** の、空いている穴に差す。上の列（1〜20番）は a・b、下の列（21〜40番）は i・j の穴が空いています
5. RET（RESET）は 36番の列、PWDN は 38番の列に差す。同じ縦の列に2本入って大丈夫です（中でつながっています）

- D0〜D7 は、**続いた8本**（GP14〜GP21）にしてください。カメラのライブラリの決まりです
- レンズに保護フィルムが貼ってあれば、はがします
- 半分サイズのブレッドボードに、ピコを縦に（USB を上に）差すときは、左の列が上から 1・2・3 … 20番、右の列が上から 40・39・38 … 21番と並びます。行 k の左がピン k、右がピン 41−k です

### カメラを確かめる

[role:hw]

USB で PC につなぎ、4回に分けて線を足します。1回ごとに Serial Monitor で確かめて、成功してから次へ進みます。線を足すときは、いつも USB を外します。

![動画: カメラを4回に分けてつなぎ、1回ごとに確かめる](videos/camera-wiring.mp4)

#### ① 電源と時計の6本

| カメラ（基板の印字） | ピコ | ピンの番号 |
| --- | --- | --- |
| 3.3V・RET | 3V3(OUT) | 36番 |
| DGND・PWDN | GND | 38番 |
| XLK | GP5 | 7番 |
| PLK | GP4 | 6番 |

カメラは、ピコから時計（XLK）が届くと、PLK の線を動かし始めます。それを数えて、電気と時計が届いているかを確かめます。`crow.cpp` の中身を次のプログラムにして、**Compile → Run (USB)** で書き込みます。初めての Compile は、カメラのライブラリもビルドするので少し長くかかります。

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "hardware/pwm.h"

const uint XCLK = 5;   // XLK（ピコからカメラへの時計）
const uint PCLK = 4;   // PLK（カメラが動かす線）

int main() {
    stdio_init_all();
    gpio_init(PCLK);
    gpio_set_dir(PCLK, GPIO_IN);
    gpio_set_function(XCLK, GPIO_FUNC_PWM);          // XLK に時計を出す
    uint slice = pwm_gpio_to_slice_num(XCLK);
    pwm_set_wrap(slice, 11);                         // 125MHz ÷ 12 ≒ 10MHz
    pwm_set_gpio_level(XCLK, 6);                     // 半分の時間だけ 1
    pwm_set_enabled(slice, true);
    while (true) {
        sleep_ms(1000);
        int n = 0;
        bool last = gpio_get(PCLK);
        for (int i = 0; i < 200000; i++) {           // 20万回読んで、0 と 1 が入れ替わった回数を数える
            bool v = gpio_get(PCLK);
            if (v != last) {
                n++;
                last = v;
            }
        }
        printf("PLK が変わった回数 %d → %s\n", n, n > 0 ? "カメラに電気と時計が届いている" : "届いていない");
    }
}
```

- `gpio_set_function()` と `pwm_set_wrap()` で、XLK に約 10MHz の時計を出します
- `gpio_get(PCLK)` を20万回読んで、0 と 1 が入れ替わった回数を数えます

```text
PLK が変わった回数 66670 → カメラに電気と時計が届いている
```

0 でない数が出れば成功です（数は例です）。

| 出たもの | 原因と直し方 |
| --- | --- |
| `PLK が変わった回数 0 → 届いていない` | 3.3V・DGND・XLK・PLK のどれかが届いていない。印字と列を見直し、RET が 36番、PWDN が 38番の列か確かめる。ピコの足がブレッドボードの奥まで入っているかも見る（実際にあった例: ピンヘッダが傾いて付いていて、足が入っていなかった。7章） |

#### ② SCL・SDA の2本

| カメラ（基板の印字） | ピコ | ピンの番号 |
| --- | --- | --- |
| SCL | GP13 | 17番 |
| SDA | GP12 | 16番 |

`crow.cpp` の中身を、カメラを探して写真を撮る次のプログラムに入れかえて、書き込みます。③・④では、このプログラムのまま、線を足して USB を差し直すだけです。

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "PicoCamera.h"

// カメラのつなぎ方（配線の表と同じ GP の番号）
camera_config_t camera_config() {
    camera_config_t c = {};
    c.pin_sccb_sda = 12;               // SIOD
    c.pin_sccb_scl = 13;               // SIOC
    c.pin_vsync = 2;
    c.pin_href = 3;
    c.pin_pclk = 4;
    c.pin_xclk = 5;
    c.pin_d0 = 14; c.pin_d1 = 15; c.pin_d2 = 16; c.pin_d3 = 17;   // D0〜D7 は GP14〜GP21（続いた8本）
    c.pin_d4 = 18; c.pin_d5 = 19; c.pin_d6 = 20; c.pin_d7 = 21;
    c.pin_reset = -1;                  // RESET は 3.3V、PWDN は GND につないだので、
    c.pin_pwdn = -1;                   // ピコからは動かさない
    c.xclk_freq_hz = 10000000;         // カメラに送る時計（10MHz）
    c.sccb_i2c_port = 0;               // GP12・GP13 は I2C0
    c.pixel_format = PIXFORMAT_RGB565; // 1つの点の色を2バイトで送る
    c.frame_size = FRAMESIZE_QVGA;     // 320×240
    c.fb_count = 1;
    return c;
}

// 写真の明るさ（0〜255）。全部の点の、緑の平均
int brightness(const camera_fb_t *fb) {
    size_t n = fb->len / 2;                                         // 点の数（1つの点が2バイト）
    uint32_t sum = 0;
    for (size_t i = 0; i < n; i++) {
        uint16_t px = (fb->buf[2 * i] << 8) | fb->buf[2 * i + 1];   // 上の桁のバイトが先に来る
        sum += (px >> 5) & 0x3F;                                    // 緑（0〜63）
    }
    return (int)(sum * 255 / (63 * n));
}

int main() {
    stdio_init_all();
    sleep_ms(3000);                    // Serial Monitor がつながるのを待つ
    camera_config_t config = camera_config();
    pico_camera_err_t err = pico_camera_init(&config);
    while (err != PICO_CAMERA_OK) {
        printf("カメラの準備に失敗: %s\n", pico_camera_err_str(err));
        sleep_ms(1000);
    }
    printf("カメラ: %s\n", pico_camera_sensor_info_get()->name);
    while (true) {
        camera_fb_t *fb = pico_camera_fb_get();
        if (fb == nullptr) {
            printf("撮れなかった\n");
        } else {
            printf("%u×%u の写真 %u バイト  明るさ %d\n",
                   (unsigned)fb->width, (unsigned)fb->height, (unsigned)fb->len, brightness(fb));
            pico_camera_fb_return(fb);
        }
        sleep_ms(1000);
    }
}
```

- `pico_camera_init()` が、カメラを探して設定し、写真を入れる場所（153,600 バイト）をメモリにとります
- `pico_camera_fb_get()` で1枚撮り、使い終わったら `pico_camera_fb_return()` で場所を返します。返さないと、次の1枚が撮れません
- `PIXFORMAT_RGB565` は、1つの点の色を2バイトで表す形です（赤5ビット・緑6ビット・青5ビット）。320×240 なら 320×240×2 = 153,600 バイトです
- `brightness()` は、全部の点の緑（0〜63）の平均を 0〜255 にします。緑は、人の目が明るさをいちばん強く感じる色です

```text
カメラ: OV7670
撮れなかった
撮れなかった
```

`カメラ: OV7670` と出れば成功です。カメラが SCL・SDA で返事をしています。`撮れなかった` は、③・④の線がまだないためです。

| 出たもの | 原因と直し方 |
| --- | --- |
| `カメラの準備に失敗: no sensor detected on the SCCB bus (check wiring/power)` | カメラと話せない。3.3V・GND・SIOC（GP13）・SIOD（GP12）・XCLK（GP5）を確かめる。SIOC と SIOD の入れ違いが多い。配線が合っていてもこれが出るときは、SIOC と SIOD を、それぞれ 4.7kΩ〜10kΩ の抵抗で 3.3V の列につなぐ。実際にあった例: カメラ側のメスを並びの順に差していき、全部が1本ずつずれて、SCL の線が DGND に差さっていた。印字を見て1本ずつ差し直す |
| `カメラの準備に失敗: invalid argument (check pins, pixel_format, frame_size)` | プログラムのピンの番号が違う。D0〜D7 は続いた8本、SIOD は偶数の GP |
| `カメラ: OV7670` のあと何も出ない | 写真が大きすぎて、メモリが足りずにピコが止まった。`c.frame_size` を `FRAMESIZE_QVGA` にする |

#### ③ VS・HS の2本

| カメラ（基板の印字） | ピコ | ピンの番号 |
| --- | --- | --- |
| VS | GP2 | 4番 |
| HS | GP3 | 5番 |

USB を外して2本を足し、USB を差し直します（書き込み直さなくてかまいません）。

```text
カメラ: OV7670
320×240 の写真 153600 バイト  明るさ 0
```

`撮れなかった` が写真の行に変われば成功です。データの線がまだないので、明るさは 0 です。

| 出たもの | 原因と直し方 |
| --- | --- |
| `撮れなかった` のまま | VS・HS・PLK のどれかが抜けている |

#### ④ D0〜D7 の8本

| カメラ（基板の印字） | ピコ | ピンの番号 |
| --- | --- | --- |
| D0〜D3 | GP14〜GP17 | 19・20・21・22番 |
| D4〜D7 | GP18〜GP21 | 24・25・26・27番 |

23番は GND なので飛ばします。USB を差し直すと、1秒ごとに写真の明るさが出ます（数は例です）。

```text
カメラ: OV7670
320×240 の写真 153600 バイト  明るさ 93
320×240 の写真 153600 バイト  明るさ 81
320×240 の写真 153600 バイト  明るさ 6      ← レンズを手でふさいだ
```

明るさが 0 でなくなり、レンズを手でふさぐと小さくなり、手を離すと戻れば成功です。

| 出たもの | 原因と直し方 |
| --- | --- |
| 明るさが 0 のまま、または手でふさいでも変わらない | D0〜D7 のどれかが抜けているか、順番が違う |

### 写真を PC に映す

[role:hw]

明るさの数だけでは、ちゃんと写っているか（向き・ピント・色）はわかりません。写真を USB で PC に送って、窓に映します。手すりに付けたあと、カメラがベランダのどこを見ているかを確かめるのにも使えます。

`crow.cpp` の中身を次のプログラムに入れかえて、**Compile → Run (USB)** で書き込みます。`camera_config()` は上と同じです。

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "PicoCamera.h"

// カメラのつなぎ方（配線の表と同じ GP の番号）
camera_config_t camera_config() {
    camera_config_t c = {};
    c.pin_sccb_sda = 12;               // SIOD
    c.pin_sccb_scl = 13;               // SIOC
    c.pin_vsync = 2;
    c.pin_href = 3;
    c.pin_pclk = 4;
    c.pin_xclk = 5;
    c.pin_d0 = 14; c.pin_d1 = 15; c.pin_d2 = 16; c.pin_d3 = 17;   // D0〜D7 は GP14〜GP21（続いた8本）
    c.pin_d4 = 18; c.pin_d5 = 19; c.pin_d6 = 20; c.pin_d7 = 21;
    c.pin_reset = -1;                  // RESET は 3.3V、PWDN は GND につないだので、
    c.pin_pwdn = -1;                   // ピコからは動かさない
    c.xclk_freq_hz = 10000000;         // カメラに送る時計（10MHz）
    c.sccb_i2c_port = 0;               // GP12・GP13 は I2C0
    c.pixel_format = PIXFORMAT_RGB565; // 1つの点の色を2バイトで送る
    c.frame_size = FRAMESIZE_QVGA;     // 320×240
    c.fb_count = 1;
    return c;
}

int main() {
    stdio_init_all();
    camera_config_t config = camera_config();
    pico_camera_err_t err = pico_camera_init(&config);
    while (true) {
        int ch = getchar_timeout_us(100000);           // PC からの1文字を待つ（0.1秒ごと）
        if (ch != 'c') continue;                       // c が来たら1枚撮る
        if (err != PICO_CAMERA_OK) {
            printf("ERR %s\n", pico_camera_err_str(err));
            continue;
        }
        camera_fb_t *fb = pico_camera_fb_get();
        if (fb == nullptr) {
            printf("ERR 撮れなかった\n");
            continue;
        }
        printf("RGB %u %u\n", (unsigned)fb->width, (unsigned)fb->height);   // 1行目: 写真の幅と高さ
        stdio_put_string((const char *)fb->buf, (int)fb->len, false, false);   // 写真をそのまま送る
        stdio_flush();
        pico_camera_fb_return(fb);
    }
}
```

PC が `c` を1文字送ると、ピコは次の形で1枚返します。

```text
RGB 320 240        ← 1行目: 写真の幅と高さ
（色のデータ 320×240×2 = 153600 バイト）
```

- 先に幅と高さを送るので、PC は「幅×高さ×2」バイトを読めば1枚が終わったとわかります
- `printf()` は `\n` を `\r\n` に変えて送ります。写真のデータの中にも `\n` と同じ値があるので、写真は変えずに送る `stdio_put_string()` を使います（最後の `false` が「変えない」）

#### PC のプログラム

OpenCV（写真を扱う Python のライブラリ）を入れます。pyserial は2章で入れています。仮想環境ではなく、PC 全体の Python に apt で入れます。

```bash
sudo apt install python3-opencv
```

次のプログラムを `~/dev/crow/camera_view.py` という名前で保存します。

```python
# camera_view.py  ― 使い方: python3 camera_view.py
import os, time
import cv2
import numpy as np
import serial

PORT = "/dev/ttyACM0"   # ピコの USB。ls /dev/ttyACM* で確かめる
SAVE_DIR = "photos"     # s を押した写真を入れるフォルダ
SCALE = 2               # 窓に映すときの倍率（320×240 は小さいので2倍）


def to_image(data, w, h):
    """RGB565（1つの点が2バイト）を、OpenCV の画像（点ごとに 青・緑・赤 の 0〜255）にする"""
    px = np.frombuffer(data, ">u2").reshape(h, w)     # 2バイトずつ。上の桁のバイトが先
    r = ((px >> 11) & 0x1F) << 3                       # 赤 5ビット
    g = ((px >> 5) & 0x3F) << 2                        # 緑 6ビット
    b = (px & 0x1F) << 3                               # 青 5ビット
    return np.dstack([b, g, r]).astype(np.uint8)


def get_photo(ser):
    """ピコに c を送って、写真を1枚受け取る。だめなら None"""
    ser.write(b"c")
    while True:
        line = ser.readline().decode(errors="replace").strip()
        if line == "":
            print("ピコから返事がありません。PC に映すほうの crow.cpp を書き込んだか確かめてください")
            return None
        if line.startswith("RGB "):
            w, h = map(int, line.split()[1:])
            data = ser.read(w * h * 2)
            if len(data) < w * h * 2:
                print("写真が途中で切れました")
                return None
            return to_image(data, w, h)
        print("ピコ:", line)            # ERR … などの知らせ
        if line.startswith("ERR"):
            return None


def save(img):
    name = time.strftime(f"{SAVE_DIR}/%Y%m%d_%H%M%S.jpg")
    cv2.imwrite(name, img)
    print("保存しました:", name)


ser = serial.Serial(PORT, 115200, timeout=3)
ser.reset_input_buffer()
os.makedirs(SAVE_DIR, exist_ok=True)
print("s で保存、q で終了")
count, start = 0, time.time()
while True:
    img = get_photo(ser)
    if img is None:
        time.sleep(1)
        continue
    cv2.imshow("camera", cv2.resize(img, None, fx=SCALE, fy=SCALE, interpolation=cv2.INTER_NEAREST))
    count += 1
    if time.time() - start >= 5:                # 5秒ごとに速さを出す
        print(f"{img.shape[1]}×{img.shape[0]}  1秒に {count / (time.time() - start):.1f} 枚")
        count, start = 0, time.time()
    key = cv2.waitKey(1) & 0xFF
    if key == ord("s"):
        save(img)
    elif key == ord("q"):
        break
ser.close()
cv2.destroyAllWindows()
```

| ところ | すること |
| --- | --- |
| `get_photo()` | `c` を送り、`RGB 320 240` の行を待って、幅×高さ×2 バイト読む。`ERR` の行が来たら、そのまま表示する |
| `to_image()` | 2バイトずつの色（RGB565）から赤・緑・青を取り出し、それぞれ 0〜255 に広げて、OpenCV の画像（点ごとの色の表）にする |
| `cv2.waitKey(1)` | 窓を描き直し、押されたキーを受け取る。これがないと窓が固まる |

#### 動かす

1. VS Code の Serial Monitor を止める（Pico Studio を使っていたら「切断」）。同じポートは1つのソフトしか使えません
2. ターミナルで実行する

```bash
cd ~/dev/crow
python3 camera_view.py
```

3. `camera` という窓が開いて、写真が次々に映る。窓を選んだ状態で **s** を押すと保存、**q** で終わる

うまくいくと、ターミナルに次のように出ます（1秒の枚数は例です）。

```text
s で保存、q で終了
320×240  1秒に 2.0 枚
保存しました: photos/20261201_071502.jpg
```

カメラの前で手を振ると窓の中の手も動き、色が目で見たのと同じなら成功です。**s** を押すと、`~/dev/crow/photos/` に、押した日付と時刻の名前で JPEG ができます。1枚 150KB を USB で送るので、1秒に 2枚くらいです。

| 出たもの | 原因と直し方 |
| --- | --- |
| `could not open port /dev/ttyACM0: [Errno 16] Device or resource busy` | Serial Monitor か Pico Studio がポートを使っている。止める |
| `could not open port /dev/ttyACM0: [Errno 2] No such file or directory` | ピコがつながっていないか、ポートの名前が違う。`ls /dev/ttyACM*` で出た名前を `PORT` に書く |
| `ModuleNotFoundError: No module named 'cv2'` | OpenCV がない。`sudo apt install python3-opencv` |
| `ピコから返事がありません` | ピコに PC に映すほうの `crow.cpp` が入っていない。書き込み直す |
| `ピコ: 320×240 の写真 153600 バイト  明るさ 118` が流れる | 「カメラを確かめる」のプログラムのまま。PC に映すほうを書き込む |
| `ピコ: ERR no sensor detected …` | カメラと話せない。「カメラを確かめる」の表と同じように配線を見る |
| 色がおかしい・しま模様になる | D0〜D7 の順番が違う。配線の表と同じか確かめる |
| 写真が白っぽい・ぼやける | レンズの保護フィルムをはがす。レンズを少し回すとピントが合う |
| 上下が逆に映る | カメラが逆さに付いている。ねらいは写真の中の場所で合わせるので、そのままで大丈夫 |

### 首振りをつなぐ

[role:hw]

PC の窓にカメラの写真が映ったら、首振りのサーボ2つをつなぎます。水（ポンプと電磁弁）は、サーボが回るのを確かめてから、あとの「水をつなぐ」でつなぎます。

ピコのピンは 3.3V で、ほんの少しの電気しか出せないので、サーボ・ポンプ・電磁弁は直接は動かせません。電気は 12V の AC アダプターから取り、次のように分けます。

| 電気 | 作り方 | 使うもの |
| --- | --- | --- |
| 12V | AC アダプター | ポンプと電磁弁（MOSFET モジュールが入れたり切ったりする） |
| 5V | 降圧モジュールで 12V から作る | サーボ2つと、ピコの VSYS |

はじめに、降圧モジュールの出口を 5V に合わせます。合わせる前にサーボやピコをつなぐと、12V 近くがかかって壊れます。

1. AC アダプターの線を DC ジャックのねじ端子に差し、ねじ端子の ＋ を降圧モジュールの IN+、− を IN− に止める
2. アダプターをコンセントに差し、テスターを直流の電圧（V⎓）にして、OUT+ と OUT− に当てる
3. モジュールの青い部品の上の小さなねじを、ドライバーで回す。**5.0V** になったら止める（左に回すと下がるものが多い）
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
| サーボの赤・茶（2つとも） | 下の ＋ の列・− の列 |

1. USB を外し、AC アダプターをコンセントから抜いておく。カメラの配線はそのまま
2. 降圧モジュールの OUT+ を下の ＋ の列、OUT− を下の − の列へ（ねじ端子にオス-オスのワイヤーを止めて差す）。コンデンサも ＋ と − の列の間に差す
3. 下の − の列とピコの 38番の列（i の穴）をつなぐ。ダイオード 1N5819 は、帯のない側を下の ＋ の列、帯のある側を 39番（VSYS）の列に差す
4. サーボのコネクタ（メス）にオス-オスのワイヤーを3本ずつ差して延ばす。左右のサーボのオレンジを 9番（GP6）の列、上下のサーボのオレンジを 10番（GP7）の列（どちらも a・b の穴）、赤を下の ＋ の列、茶を下の − の列へ

![動画: 首振りの配線と、サーボが回るまで](videos/servo-wiring.mp4)

- サーボの 5V は、ピコの 3V3 や VBUS から取らないでください。サーボが動き出すときに大きな電気を使うので、ピコが止まります
- GND はつなぎます（ピコ・サーボ・降圧モジュール）。つながっていないと、サーボが合図を読めません

### 首振りを確かめる

[role:hw]

`crow.cpp` の中身を、次のプログラムに入れかえます。動いた所を見つけて、首を振って水を出す、この段の本番のプログラムです。ここではまず、キーでサーボが動くかを確かめます。PC に USB でつないでいる間は「合わせる」のままで、水はキーの `f` でしか出ません。PC につながずに電源を入れると、10秒たって「見張る」になります。

```cpp
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/clocks.h"
#include "hardware/pwm.h"
#include "hardware/watchdog.h"
#include "tusb.h"
#include "PicoCamera.h"

// つないだ GP
const uint PAN = 6;                 // 左右のサーボ（オレンジの線）
const uint TILT = 7;                // 上下のサーボ
const uint PUMP = 22;               // ポンプの MOSFET モジュールの信号
const uint VALVE = 26;              // 電磁弁の MOSFET モジュールの信号

// ねらいを合わせて書きかえる数（写真の中の場所と、そこに水が当たった角度）
const float X1 = 80, Y1 = 60, PAN1 = 100, TILT1 = 80;      // 的1
const float X2 = 240, Y2 = 180, PAN2 = 80, TILT2 = 100;    // 的2（的1 と、左右も上下もはなれた所）
const int PAN_MIN = 45, PAN_MAX = 135;      // 首を振ってよい角度。水が自分のベランダの外へ出ないようにしぼる
const int TILT_MIN = 60, TILT_MAX = 120;

// 見つけ方と水の出し方
const int BLOCK = 16;               // 16×16 の点を1つのます目にして、明るさをくらべる
const int NX = 320 / BLOCK;         // ます目の数（横 20）
const int NY = 240 / BLOCK;         // ます目の数（縦 15）
const int DIFF = 30;                // ます目の明るさ（0〜255）がこれだけ変わったら「動いた」
const int COUNT = 2;                // 動いたます目がこれ以上なら、ねらう
const int TOO_MANY = 60;            // これより多いときは、日がかげった・明かりがついた。ねらわない
const int SHOT_MS = 1500;           // 水を出す長さ（ミリ秒）
const int SWEEP = 4;                // 水を出しながら左右に振る角度（ねらいのずれを補う）
const int REST_MS = 10000;          // 水を出したあと休む長さ（ミリ秒）
const int WAIT_MS = 10000;          // PC につながずに電源を入れたら、これだけたって見張る

// カメラのつなぎ方（配線の表と同じ GP の番号）
camera_config_t camera_config() {
    camera_config_t c = {};
    c.pin_sccb_sda = 12;               // SIOD
    c.pin_sccb_scl = 13;               // SIOC
    c.pin_vsync = 2;
    c.pin_href = 3;
    c.pin_pclk = 4;
    c.pin_xclk = 5;
    c.pin_d0 = 14; c.pin_d1 = 15; c.pin_d2 = 16; c.pin_d3 = 17;   // D0〜D7 は GP14〜GP21（続いた8本）
    c.pin_d4 = 18; c.pin_d5 = 19; c.pin_d6 = 20; c.pin_d7 = 21;
    c.pin_reset = -1;
    c.pin_pwdn = -1;
    c.xclk_freq_hz = 10000000;
    c.sccb_i2c_port = 0;
    c.pixel_format = PIXFORMAT_RGB565;
    c.frame_size = FRAMESIZE_QVGA;     // 320×240
    c.fb_count = 1;
    return c;
}

// サーボ: 20ms ごとに 0.5〜2.5ms のパルスを送ると、その長さで角度（0〜180度）が決まる
void servo_init(uint pin) {
    gpio_set_function(pin, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin);
    pwm_set_clkdiv(slice, clock_get_hz(clk_sys) / 1000000.0f);   // 1カウント = 1マイクロ秒
    pwm_set_wrap(slice, 19999);                                   // 20ms ごと
    pwm_set_enabled(slice, true);
}

void servo_set(uint pin, int deg) {
    pwm_set_gpio_level(pin, 500 + deg * 2000 / 180);              // 0度 → 0.5ms、180度 → 2.5ms
}

int limit(int v, int lo, int hi) {
    return v < lo ? lo : (v > hi ? hi : v);
}

// 写真の中の場所 → 角度。的1 と的2 の2点を通る、まっすぐの線で決める
int pan_for(float x) {
    return limit((int)(PAN1 + (x - X1) * (PAN2 - PAN1) / (X2 - X1)), PAN_MIN, PAN_MAX);
}

int tilt_for(float y) {
    return limit((int)(TILT1 + (y - Y1) * (TILT2 - TILT1) / (Y2 - Y1)), TILT_MIN, TILT_MAX);
}

// (p, t) の角度に向けて、ms ミリ秒だけ水を出す。出している間は、左右に sweep 度ずつ振る
void shoot(int p, int t, int ms, int sweep) {
    servo_set(PAN, p);
    servo_set(TILT, t);
    gpio_put(PUMP, 1);                 // MOSFET が電気を通して、ポンプが回る（水道のときは、つないでいない）
    sleep_ms(300);                     // 首が向くのと、水の圧が上がるのを待つ
    gpio_put(VALVE, 1);                // 電磁弁が開いて、水が出る
    for (int k = 0; k < ms / 100; k++) {
        servo_set(PAN, limit(p + (k % 2 ? sweep : -sweep), PAN_MIN, PAN_MAX));
        sleep_ms(100);
        watchdog_update();
    }
    gpio_put(VALVE, 0);                // 先に弁を閉じると、水がすぱっと止まる
    gpio_put(PUMP, 0);
    servo_set(PAN, p);
}

// ms ミリ秒休む。休んでいる間も、ウォッチドッグに「動いている」と知らせる
void rest(int ms) {
    for (int t = 0; t < ms; t += 100) {
        sleep_ms(100);
        watchdog_update();
    }
}

// ます目ごとの明るさ（0〜255。緑の平均）を grid に入れる
void block_brightness(const camera_fb_t *fb, uint8_t grid[NY][NX]) {
    static uint32_t sum[NY][NX];
    memset(sum, 0, sizeof(sum));
    for (int y = 0; y < NY * BLOCK; y++) {
        for (int x = 0; x < NX * BLOCK; x++) {
            size_t i = 2 * (y * 320 + x);                           // 点 (x, y) のバイトの場所
            uint16_t px = (fb->buf[i] << 8) | fb->buf[i + 1];       // 上の桁のバイトが先に来る
            sum[y / BLOCK][x / BLOCK] += (px >> 5) & 0x3F;           // 緑（0〜63）
        }
    }
    for (int by = 0; by < NY; by++)
        for (int bx = 0; bx < NX; bx++)
            grid[by][bx] = sum[by][bx] * 255 / (63 * BLOCK * BLOCK);
}

// 前の写真とくらべて、明るさが DIFF 以上変わったます目の数を返す。
// (x, y) には、変わったます目の真ん中（写真の点の場所）を入れる
int find_motion(const uint8_t now[NY][NX], const uint8_t before[NY][NX], float &x, float &y) {
    int n = 0;
    float sx = 0, sy = 0;
    for (int by = 0; by < NY; by++)
        for (int bx = 0; bx < NX; bx++)
            if (abs(now[by][bx] - before[by][bx]) >= DIFF) {
                n++;
                sx += bx;
                sy += by;
            }
    if (n > 0) {
        x = (sx / n + 0.5f) * BLOCK;
        y = (sy / n + 0.5f) * BLOCK;
    }
    return n;
}

int main() {
    stdio_init_all();
    gpio_init(PUMP);
    gpio_set_dir(PUMP, GPIO_OUT);
    gpio_put(PUMP, 0);
    gpio_init(VALVE);
    gpio_set_dir(VALVE, GPIO_OUT);
    gpio_put(VALVE, 0);
    sleep_ms(3000);                    // Serial Monitor がつながるのを待つ
    if (watchdog_enable_caused_reboot()) printf("固まったので、やり直した\n");
    camera_config_t config = camera_config();
    pico_camera_err_t err = pico_camera_init(&config);
    while (err != PICO_CAMERA_OK) {
        printf("カメラの準備に失敗: %s\n", pico_camera_err_str(err));
        sleep_ms(1000);
    }
    servo_init(PAN);
    servo_init(TILT);
    int pan = (PAN_MIN + PAN_MAX) / 2, tilt = (TILT_MIN + TILT_MAX) / 2;   // まず真ん中を向く
    servo_set(PAN, pan);
    servo_set(TILT, tilt);
    watchdog_enable(3000, true);       // 3秒 watchdog_update() がなければ、固まったとみて、やり直す
    printf("合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る\n");

    static uint8_t now[NY][NX], before[NY][NX];
    bool first = true;                 // 1枚めは、くらべる相手がいない
    bool guard = false;                // true: 見張る（見つけたら水を出す）
    bool touched = false;              // キーが押されたか
    absolute_time_t start = get_absolute_time();
    while (true) {
        watchdog_update();
        int c = getchar_timeout_us(0);                 // Serial Monitor からのキー（Enter の改行は使わない）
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
            if (c == 'f') {
                shoot(pan, tilt, 300, 0);              // 0.3秒だけ、振らずに出す
                first = true;
            }
            if (c == 'g') {
                guard = !guard;
                printf(guard ? "見張りを始める\n" : "合わせる\n");
            } else {
                printf("ねらい 左右 %d 上下 %d\n", pan, tilt);
            }
        }
        // PC に USB でつながっている間（tud_mounted）は、ひとりでに見張らない
        if (!guard && !touched && !tud_mounted() && absolute_time_diff_us(start, get_absolute_time()) > WAIT_MS * 1000LL) {
            guard = true;
            printf("見張りを始める\n");
        }

        camera_fb_t *fb = pico_camera_fb_get();
        if (fb == nullptr) {
            printf("撮れなかった\n");
            continue;
        }
        block_brightness(fb, now);
        pico_camera_fb_return(fb);
        float x = 0, y = 0;
        int moved = find_motion(now, before, x, y);
        memcpy(before, now, sizeof(now));
        if (first) {
            first = false;
            continue;
        }
        if (moved < COUNT || moved > TOO_MANY) continue;
        printf("動いた所 x %.0f y %.0f（ます目 %d）\n", x, y, moved);
        if (guard) {
            int p = pan_for(x), t = tilt_for(y);
            printf("水を出す 左右 %d 上下 %d\n", p, t);
            shoot(p, t, SHOT_MS, SWEEP);
            rest(REST_MS);
            first = true;              // 休んでいる間に景色が変わるので、くらべ直す
        }
    }
}
```

- `find_motion()` は、写真を 16×16 の点の「ます目」（横20×縦15）に分け、前の写真から明るさが変わったます目を数えます。変わったます目の真ん中が、動いた物のいる場所（x は 0〜320、y は 0〜240）です
- `pan_for()`・`tilt_for()` は、その場所を角度にします。的1 と的2 の2つで、「写真のこの場所なら、この角度で水が当たる」を測っておき、その間を、まっすぐの線で決めます
- `shoot()` は、首を向けながらポンプを回し、0.3秒たって水の圧が上がってから電磁弁を開けます。出している間は左右に `SWEEP`（4度）ずつ振ります。少しずれても、どこかで当たるようにするためです
- 水を出したら `REST_MS`（10秒）休み、そのあとの1枚めはくらべません。水しぶきや首の動きを「動いた」と思わないためです
- `tud_mounted()` は、USB で PC につながっているかです。つながっている間は、ひとりでに見張りを始めません。机で試しているときに、PC のそばで水が出ないようにするためです
- `watchdog_enable(3000, true)` は、3秒 `watchdog_update()` がないと、ピコが固まったとみてやり直させます（ウォッチドッグ。17章）。ベランダに置きっぱなしでも、止まったままになりません

1. AC アダプターをコンセントに差し、USB で PC につないで、**Compile → Run (USB)** で書き込む
2. Serial Monitor を開く。キーはどれも、下の入力欄に打って Enter で送る
3. `A`（大文字）を送ると左右のサーボが、`W` を送ると上下のサーボが、5度ずつ回る

```text
合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る
ねらい 左右 95 上下 90              ← A を送った（左右のサーボが回る）
ねらい 左右 95 上下 95              ← W を送った（上下のサーボが回る）
```

キーを送るたびに、2つのサーボが少しずつ回れば成功です。思った向きと逆に回ってもかまいません（ねらいは、当たった角度をそのまま書いて合わせます）。

| 出たもの | 原因と直し方 |
| --- | --- |
| `ねらい …` は出るのに、サーボが動かない | AC アダプター、降圧モジュールの 5V、サーボの赤・茶の向き、GND のつなぎ（下の − の列 ↔ 38番）を確かめる |
| サーボが動くと、ピコがやり直す（`合わせる: …` がまた出る） | 5V の電圧が落ちている。電解コンデンサを差す。降圧モジュールの出口が 5.0V か、テスターで測る |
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
6. チューブを ボトル → ポンプ → 電磁弁 → ノズル の順につなぐ。吸う口のチューブはボトルの底まで入れる。ノズルは上下のサーボの金具に結束バンドで止める。電磁弁はポンプの近くに置く（首振りの台に載せると、重くてサーボが回らない）

![動画: 水の配線と、水が出るまで](videos/pump-wiring.mp4)

- ダイオード 1N4007 の向きが逆だと、アダプターがショートします。ポンプが回らずダイオードが熱くなったら、すぐコンセントを抜いて向きを直してください
- ポンプのどちらが吸う口かは、本体に矢印か IN・OUT と書いてあります。電磁弁も、本体の矢印の向きに水が流れるようにつなぎます（逆だと、閉じていても水がもれる）
- ベランダに水道があれば、ポンプとボトルの代わりに、蛇口から電磁弁へホースでつなげます（水道の牧場と同じ形）。水道の圧ではシリコンチューブが外れるので、蛇口から電磁弁まではホースにし、継ぎ目をホースバンドで締めます。使わないときは蛇口を閉めます

ノズルの先にバケツか洗面器を置いて、水が出るかを確かめます。プログラムは書き込み直さなくてかまいません。

1. AC アダプターをコンセントに差し、USB で PC につなぐ
2. Serial Monitor を開く
3. `f` を送る

```text
合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る
ねらい 左右 90 上下 90              ← f を送った（0.3秒だけ水が出る）
```

ポンプが回り、電磁弁が「カチッ」と開いて、ノズルから水が 0.3秒だけ出れば成功です。初めは、チューブに水が上がってくるまで、何回か `f` を送ります。

| 出たもの | 原因と直し方 |
| --- | --- |
| `f` を送っても、ポンプが回らない | ダイオード 1N4007 の向き。ポンプの MOSFET モジュールの信号（29番）と GND（28番）。チューブがボトルの水に届いていない |
| ポンプは回るが、水が出ない | 電磁弁が「カチッ」と言わなければ、電磁弁の MOSFET モジュールの信号（31番）・GND・VIN の線。言うなら、ポンプの吸う口と出す口が逆か、電磁弁の矢印が逆 |
| 止めても、水がちょろちょろ出る | 電磁弁の矢印の向きが逆 |

### ねらいを合わせる

[role:both]

ベランダで、カラスの来る所に2つの的（空き缶など）を置いて合わせます。的1 と的2 は、カメラから見て左上と右下のように、左右も上下もはなします。

1. AC アダプターをコンセントに差し、USB で PC につなぐ。Serial Monitor を開く
2. 的1 の前で手を振る。`動いた所 x 72 y 56` のように出たら、その x と y を書き留める
3. `a` `d`（左右）と `w` `s`（上下）で、ノズルを的1 に向ける。`f` を押すと 0.3秒だけ水が出るので、的1 に当たるまで直す。当たったときの `ねらい 左右 95 上下 88` を書き留める
4. 的2 でも、2・3 をする
5. 書き留めた数を、プログラムの `X1` `Y1` `PAN1` `TILT1`（的1）と `X2` `Y2` `PAN2` `TILT2`（的2）に書き、もう一度書き込む

```cpp
const float X1 = 72, Y1 = 56, PAN1 = 95, TILT1 = 88;       // 的1（書き留めた数の例）
const float X2 = 236, Y2 = 172, PAN2 = 74, TILT2 = 104;    // 的2
```

#### Serial Monitor の読み方

```text
合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る
動いた所 x 72 y 56（ます目 5）      ← 的1 の前で手を振った
ねらい 左右 95 上下 90              ← A を送った
ねらい 左右 95 上下 89              ← s を送った
ねらい 左右 95 上下 88              ← s を送った
ねらい 左右 95 上下 88              ← f を送った。水が的1 に当たった
```

| 出たもの | 原因と直し方 |
| --- | --- |
| 手を振っても `動いた所` が出ない | 手が小さく写っている。的の近くで、大きく振る。「写真を PC に映す」で、的がカメラに写っているか確かめる |
| 水が的に届かない | ノズルを少し上に向ける。それでも届かないときは、ノズルの穴を小さくするか、カメラと首振りを的に近づける |

### 見張らせる

[role:both]

合わせ終わったら、`g` を押すと見張りを始めます。PC につながずに AC アダプターだけで動かすときは、電源を入れて 10秒たつと、ひとりでに見張りを始めます（ピコの電気は、降圧モジュールからダイオード 1N5819 を通って VSYS に入ります）。見つけた・水を出した記録を残したいときは、PC を USB でつないだまま見張らせます。やり方は[データベースの教科書の11章](https://yusuke1090.github.io/textbooks/?b=db#ch=10)です（PC のプログラムが `g` を送ります）。

```text
見張りを始める
動いた所 x 168 y 104（ます目 4）
水を出す 左右 91 上下 89
```

| 出たもの | 原因と直し方 |
| --- | --- |
| 何もいないのに `水を出す` が出る | 葉や洗濯物がゆれた。`COUNT` を大きくする（4 など）。カメラに日が直接当たらない向きにする |
| カラスが来ても `動いた所` が出ない | 遠くて小さい。`COUNT` を 1 に、`DIFF` を 20 にする。カメラをカラスの来る所に近づける |
| 水がカラスのいた所から外れる | 的を、カラスがよくとまる所（手すり・物干し竿）に置いて、合わせ直す |
| `固まったので、やり直した` が出る | ピコが3秒以上止まり、ウォッチドッグがやり直させた。カメラの線がゆるんで、写真が撮れずに止まったことが多い。線が奥まで入っているかを見る |

### 変えたいとき

| 変えたいこと | 直すところ |
| --- | --- |
| 水を出す長さ・休む長さ | `SHOT_MS`・`REST_MS`（ミリ秒） |
| 首を振ってよい範囲 | `PAN_MIN`・`PAN_MAX`・`TILT_MIN`・`TILT_MAX`（度）。水が下の階やとなりへ出ない所にしぼる |
| 当たる広さ | `SWEEP` を大きくする（8 など） |
| もっと遠くまで飛ばす | ノズルの穴を小さくする。噴霧器用の強いダイヤフラムポンプ（0.5MPa 以上）と、その電流に合う AC アダプターに替える |

## 第2段: AI でカラスだけをねらう

カメラを、AI 用のチップの付いた **Grove Vision AI V2** に替えて、**小さなケースに入れて、首振りの頭（ノズルの真上）に載せます**。AI カメラが「カラスの枠」と「人の枠」を見つけ、ピコに I2C で送ります。ピコは、カラスが写真の「水が当たる所」に来るまで首を動かし、来たら水を出します。人がいるときは水を出しません。首振りと水の配線は、第1段のままです。

カメラがノズルといっしょに動くので、次のよいことがあります。

- ねらいを合わせるのは、的1つで1回だけ。第1段のように、2つの的で写真の場所と角度の関係を測らなくてよい
- カメラは、いつも水の飛ぶ先を見ている。水を出す所に人がいれば写真に写るので、止められる
- 首を振れば、カメラ1つで広い所を見られる。見張りの間は、首を左・真ん中・右と向けて見回す

かわりに、首を振っている間は、ほかの所は見えません。売る物では、動かない広角のカメラも足して全体を見張ります（「売る物にするとき」）。

```text
AI カメラ（Grove Vision AI V2）   ケースに入れて首振りの頭に載せる。写真を撮って、学習したカラス・人の枠を出す
   │ I2C（2本）
   ▼
ピコ                              カラスの枠が、写真の水の当たる所に来るまで首を動かす
```

### 買う物

| 購入済 | もの | 数 | 担当 | 買う所 | メモ |
| --- | --- | --- | --- | --- | --- |
| [buy:grove-ai] | Grove Vision AI Module V2 | 1個 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=Grove+Vision+AI+Module+V2) · [AliExpress](https://ja.aliexpress.com/w/wholesale-grove-vision-ai-v2.html) | Seeed の AI カメラの基板（カメラは別）。2,500〜3,500円くらい（スイッチサイエンスなど） |
| [buy:ov5647] | OV5647-62 FOV のカメラ（ラズパイ用） | 1個 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=OV5647+%E3%82%AB%E3%83%A1%E3%83%A9+%E3%83%A9%E3%82%BA%E3%83%91%E3%82%A4+62%E5%BA%A6) · [AliExpress](https://ja.aliexpress.com/w/wholesale-ov5647-62-fov-camera.html) | 帯の線でつなぐカメラ。Seeed で 8ドルくらい |
| [buy:header] | ピンヘッダー（1列・7本） | 2本 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%94%E3%83%B3%E3%83%98%E3%83%83%E3%83%80+1%E5%88%97+2.54mm) · [AliExpress](https://ja.aliexpress.com/w/wholesale-pin-header-2.54mm-single-row.html) | AI カメラの XIAO 用の穴に、はんだ付けする |
| [buy:usbc] | USB-C のケーブルと USB の充電器（5V 1A 以上） | 1組 | [role:sw] | [Amazon](https://www.amazon.co.jp/s?k=USB-C+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB+%E5%85%85%E9%9B%BB%E5%99%A8+%E3%82%BB%E3%83%83%E3%83%88) · [AliExpress](https://ja.aliexpress.com/w/wholesale-usb-c-cable-charger-5v.html) | AI カメラの電源。首といっしょに動くので、細くて曲がりやすいケーブル（1m 以上）。作るときは PC につなぐ |
| [buy:jumper-mf] | オス-メスのジャンパーワイヤー（30cm） | 3本 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC+%E3%82%AA%E3%82%B9+%E3%83%A1%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-dupont-jumper-wire-male-to-female.html) | AI カメラとピコをつなぐ。首が動いても引っぱられない長さ |
| [buy:headcase] | 小さなプラスチックのケース（中が 45×28×26mm より大きく、外が 55×35×35mm くらいまで） | 1個 | [role:hw] | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%97%E3%83%A9%E3%82%B9%E3%83%81%E3%83%83%E3%82%AF%E3%82%B1%E3%83%BC%E3%82%B9+%E5%B0%8F%E5%9E%8B+%E9%9B%BB%E5%AD%90%E5%B7%A5%E4%BD%9C) · [AliExpress](https://ja.aliexpress.com/w/wholesale-small-plastic-project-box.html) | AI の基板とカメラを入れて、首振りの頭に載せる。軽いもの。100円ショップの小物ケースでもよい |

### AI カメラを用意する

[role:sw]

1. AI カメラの帯の線の差し込み口の、黒いつめを起こし、カメラの帯の線を、金色の面を基板の側に向けて奥まで差す。つめを戻す
2. 基板の裏の XIAO 用の穴（7つずつ2列）に、ピンヘッダーをはんだ付けする（2章）。穴の横の印字で、**D4（SDA）・D5（SCL）・GND** の場所を確かめておく
3. USB-C で PC につなぎ、Chrome で [SenseCraft AI](https://sensecraft.seeed.cc/ai/) を開く。**Grove Vision AI V2** を選んで **Connect** を押し、出てきたポートを選ぶ
4. できあいのモデル（人を見つける **Person Detection** など）を選んで送る。1〜2分、ページを閉じずに待つ
5. 右の画面にカメラの写真が映り、自分に枠が付けば成功

Grove の4本の線の口は、使いません。この口の SDA・SCL は 5V で動くので、ピコのピンにつなぐと、ピコが壊れることがあります。XIAO 用の穴の SDA・SCL は 3.3V です。

### カラスの写真を集める

[role:sw]

カラスだけを見つけるモデルは、自分で学習して作ります。まず、AI カメラで写真を集めます。AI カメラを USB-C で PC につなぎ、SenseCraft AI のページは閉じておきます（同じポートは1つのソフトしか使えない）。

```python
# ai_photos.py  ― 使い方: python3 ai_photos.py（止めるのは Ctrl+C）
import base64
import json
import time
from datetime import datetime
from pathlib import Path

import serial                       # 2章で apt で入れた pyserial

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

ベランダのカラスの来る所に向けて動かすと、`photos/20261201-071502.jpg` のような名前で、写真が2秒ごとにたまります。カラスが写った写真を 200枚以上集めます。カラスがなかなか来ないときは、スマホで撮ったカラスの写真も足します。自分が写った写真も混ぜておくと、「人」も学習できます。

| 出たもの | 原因と直し方 |
| --- | --- |
| `could not open port /dev/ttyACM0` | ポートの名前が違う。`ls /dev/ttyACM* /dev/ttyUSB*` で出た名前を `PORT` に書く |
| `Device or resource busy` | SenseCraft AI のページが開いている。閉じる |
| `写真が来なかった` がくり返し出る | AI カメラの帯の線が抜けている。差し直して、USB-C を差し直す |

### 学習して AI カメラに入れる

[role:sw]

Seeed の手順（2026年11月）は、ultralytics 8.2.8 の YOLOv8 を使います。この版は Python 3.11 で動かします。

学習の道具は、版を細かく決めて入れるので、PC 全体の Python とは別の環境（仮想環境）に入れます。まず、Python の版を選べる道具 uv を入れます（1回だけ）。

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env          # いま開いているターミナルでも uv を使えるようにする
```

`uv --version` で、`uv` と版の数が出れば成功です。

1. 枠を付ける。[Label Studio](https://labelstud.io/) を `uvx --python 3.11 label-studio start` で開き（uv が別の環境に入れて動かす。ブラウザでページが開く）、Object Detection のプロジェクトを作って、ラベルを `crow` と `person` にする。写真を入れ、カラスと人を四角で囲む
2. **Export** で **YOLO** を選んでダウンロードし、`~/dev/crow-model/data` に開く。`images`・`labels`・`classes.txt` ができる。`classes.txt` の1行めが `crow`、2行めが `person` か確かめる
3. 同じフォルダに `data.yaml` を作る（`ユーザー名` は自分の名前）

```yaml
path: /home/ユーザー名/dev/crow-model/data
train: images
val: images
names:
  0: crow
  1: person
```

写真が少ないうちは、学習と確かめに同じ写真を使います（確かさが実際より高く出ます）。

4. Python 3.11 の環境を作って、学習する

```bash
cd ~/dev/crow-model
uv venv --python 3.11 .venv
source .venv/bin/activate
uv pip install ultralytics==8.2.8 "torch<2.6" "torchvision<0.21" ethos-u-vela
yolo train detect model=yolov8n.pt data=data/data.yaml imgsz=192 epochs=100 device=cpu
```

`imgsz=192` は、AI カメラが見る写真の大きさ（192×192）です。AI カメラでは 240×240 より大きくしないでください。終わると `runs/detect/train/weights/best.pt` ができます。

5. AI カメラで動く形にする

```bash
yolo export model=runs/detect/train/weights/best.pt format=tflite imgsz=192 int8
curl -LO https://files.seeedstudio.com/sscma/configs/vela_config.ini
vela --accelerator-config ethos-u55-64 --config vela_config.ini --system-config My_Sys_Cfg \
     --memory-mode My_Mem_Mode_Parent --output-dir vela \
     runs/detect/train/weights/best_saved_model/best_full_integer_quant.tflite
```

| できるファイル | いつ・何か |
| --- | --- |
| `runs/detect/train/weights/best.pt` | 学習のあと。いちばん成績のよかったときのモデル |
| `runs/detect/train/weights/best_saved_model/best_full_integer_quant.tflite` | `yolo export` のあと。数を整数（int8）にして小さくしたモデル |
| `vela/best_full_integer_quant_vela.tflite` | `vela` のあと。AI カメラの NPU（Ethos-U55）で動く形。これを AI カメラに送る |

6. SenseCraft AI のページで AI カメラにつなぎ、**Upload Custom AI Model** を押す。名前、ファイル（`…_vela.tflite`）、クラス（`0: crow`、`1: person`）を入れて送る。カラスの写真をカメラに見せて、`crow` の枠が付けば成功

### 首振りの頭に付ける

[role:hw]

AI カメラ（基板とカメラ）を小さなケースに入れて、ノズルの真上に付けます。カメラはむき出しにせず、レンズだけをケースの前の穴から出します。ケースと合わせて 30g くらいと軽いので、MG90S のままで動きます。

1. ケースの前の面の真ん中に、レンズが通る穴（直径 10mm くらい）をあける。うしろの面には、線を通す穴をあける
2. AI カメラの基板をケースの底に両面テープで止め、カメラはレンズが前の穴から出るように、前の面の内側に両面テープで止める。SenseCraft AI の画面で、写真が上下さかさまになっていないかを確かめる
3. ケースを、ノズルの台（上下のサーボの金具）の上に、両面テープと結束バンドで止める。ノズルはケースの下を通し、上から見てレンズとノズルが同じ線の上（左右の真ん中）に並び、同じ向きを向くようにする
4. ジャンパーワイヤー3本と USB-C のケーブルを、首振りの台のうしろでゆるい輪にして、結束バンドで台に留める
5. 電源を入れる前に、首を手でゆっくり左右・上下いっぱいに回し、線が引っぱられないか、ケースがほかの物に当たらないかを見る

箱の前の面の窓（第1段のカメラ用）は、雨が入らないようにテープでふさぎます。

### ピコにつなぐ

[role:hw]

OV7670 の 18本の線を外し、AI カメラの3本をつなぎます。GP12・GP13 は、第1段でカメラの SIOD・SIOC に使っていたピンです。

![AI カメラとピコの配線](images/ai-wiring.svg)

![AI カメラとピコの回路図](images/ai-sch.svg)

| AI カメラ（XIAO 用の穴） | ピコ | ピンの番号 |
| --- | --- | --- |
| D4（SDA） | GP12 | 16番 |
| D5（SCL） | GP13 | 17番 |
| GND | GND | 38番 |

線は、首振りの台のうしろの輪を通して、箱の中へ入れます。AI カメラの電気は USB-C から取ります（作るときは PC、ベランダでは USB の充電器）。

### ピコのプログラム

[role:both]

1. **New C/C++ Project** を、第1段の「プロジェクトを作る」の写真のとおりに設定して作る。違うのは ① Name だけで、`crow_ai` と打つ（`~/dev/crow_ai` ができる）
2. `CMakeLists.txt` の `target_link_libraries` に `hardware_i2c` と `hardware_pwm` を足す

```cmake
target_link_libraries(crow_ai
        pico_stdlib
        hardware_i2c
        hardware_pwm)
```

3. `crow_ai.cpp` の中身を次のプログラムにして、**Compile → Run (USB)** で書き込む

```cpp run
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/clocks.h"
#include "hardware/i2c.h"
#include "hardware/pwm.h"
#include "hardware/watchdog.h"
#include "tusb.h"

// つないだ GP
const uint PAN = 6, TILT = 7;       // サーボ（第1段と同じ）
const uint PUMP = 22;               // ポンプの MOSFET モジュールの信号
const uint VALVE = 26;              // 電磁弁の MOSFET モジュールの信号
const uint SDA = 12, SCL = 13;      // AI カメラの D4（SDA）・D5（SCL）
const uint8_t AI = 0x62;            // AI カメラの I2C のアドレス

// 学習したときのクラスの番号（data.yaml の names の順）
const int CROW = 0, PERSON = 1;
const int SCORE = 60;               // カラスは、確かさ（0〜100）がこれ以上の枠だけねらう
const int PERSON_SCORE = 30;        // 人は、確かさがこれ以上なら止める（低めにして、見落とさない）

// ねらいを合わせて書きかえる数: 水がカラスに当たるときの、写真の中のカラスの真ん中（写真は 192×192）
const int TX = 96, TY = 118;
const float DEG_PER_PX = 0.25f;     // 写真の1点が何度か（OV5647-62 で、だいたい 0.25度）
const float GAIN = 0.6f;            // 1回に、ずれの何割だけ首を動かすか（行き過ぎないように 1 より小さく）
const int NEAR_PX = 8;              // カラスが TX・TY からこの点数まで近づいたら、水を出す
const int PAN_MIN = 45, PAN_MAX = 135;
const int TILT_MIN = 60, TILT_MAX = 120;
const int SHOT_MS = 1500, SWEEP = 4, REST_MS = 10000, WAIT_MS = 10000;
const int SETTLE_MS = 300;          // 首を動かしてから、写真がぶれなくなるまで待つ
const int CHASE_MS = 4000;          // カラスを追うのはここまで。合わなければ、あきらめて見張りに戻る
const int LOOK_MS = 3000;           // 見張りの間、1か所を見る長さ（左・真ん中・右・真ん中の順に見回す）
const int CHECK_MS = 60000, RETRY_MS = 10000;   // 知らせがこれだけなければ、映っているかを確かめる（映らない間は RETRY_MS ごと）

// ---- 首振りと水（第1段と同じ）
void servo_init(uint pin) {
    gpio_set_function(pin, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin);
    pwm_set_clkdiv(slice, clock_get_hz(clk_sys) / 1000000.0f);   // 1カウント = 1マイクロ秒
    pwm_set_wrap(slice, 19999);                                   // 20ms ごと
    pwm_set_enabled(slice, true);
}

void servo_set(uint pin, int deg) {
    pwm_set_gpio_level(pin, 500 + deg * 2000 / 180);              // 0度 → 0.5ms、180度 → 2.5ms
}

int limit(int v, int lo, int hi) {
    return v < lo ? lo : (v > hi ? hi : v);
}

void shoot(int p, int t, int ms, int sweep) {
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

// AI カメラに命令の文字（AT+… で始まり \r\n で終わる）を送る
void ai_write(const char *s) {
    uint8_t buf[4 + 64];
    size_t n = strlen(s);
    if (n > 64) return;
    buf[0] = 0x10; buf[1] = 2; buf[2] = n >> 8; buf[3] = n & 0xFF;
    memcpy(buf + 4, s, n);
    sleep_ms(2);                                  // AI カメラが受け取れるまで少し待つ
    i2c_write_blocking(i2c0, AI, buf, 4 + n, false);
}

// AI カメラが送りたい文字の数。返事がないときは -1
int ai_available() {
    const uint8_t cmd[6] = {0x10, 3, 0, 0, 0, 0};
    sleep_ms(2);
    if (i2c_write_blocking(i2c0, AI, cmd, 6, false) != 6) return -1;
    uint8_t n[2] = {0, 0};
    sleep_ms(2);
    i2c_read_blocking(i2c0, AI, n, 2, false);
    return (n[0] << 8) | n[1];
}

// AI カメラから len 文字（250 まで）受け取る
void ai_read(char *out, int len) {
    const uint8_t cmd[6] = {0x10, 1, (uint8_t)(len >> 8), (uint8_t)(len & 0xFF), 0, 0};
    sleep_ms(2);
    i2c_write_blocking(i2c0, AI, cmd, 6, false);
    sleep_ms(2);
    i2c_read_blocking(i2c0, AI, (uint8_t *)out, len, false);
}

// AI カメラからの知らせ（\r{…}\n の形）を1つ msg に入れる。1: 入れた、0: まだそろっていない、-1: AI カメラが返事をしない
char rx[2048];
int rx_len = 0;

int ai_message(char *msg, int size) {
    int n = ai_available();
    if (n < 0) return -1;
    while (n > 0) {
        int k = n < 250 ? n : 250;
        if (rx_len + k >= (int)sizeof(rx)) rx_len = 0;    // あふれたら捨てる
        ai_read(rx + rx_len, k);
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
    }                                             // 前の知らせは捨てる
    ai_write("AT+INVOKE=-1,1,1\r\n");
}

// 首を止めた今の写真を、1回だけ見分けてもらう。結果が来たら true
// 命令への返事（type 0）のあとに来た結果だけ使う（それより前の結果は、首を動かす前の写真）
bool look(Box *crow, bool *found, bool *person) {
    static char m[2048];
    while (ai_message(m, sizeof(m)) == 1) {
    }                                             // たまっている知らせは捨てる
    ai_write("AT+INVOKE=1,0,1\r\n");
    bool replied = false;
    absolute_time_t t0 = get_absolute_time();
    while (absolute_time_diff_us(t0, get_absolute_time()) < 2000 * 1000LL) {
        watchdog_update();
        int got = ai_message(m, sizeof(m));
        if (got < 0) return false;                // AI カメラが返事をしない
        if (got == 0) {
            sleep_ms(20);
            continue;
        }
        int type = read_int(m, "\"type\"");
        if (type == 0) replied = true;
        if (type == 1 && replied) {
            if (read_int(m, "\"code\"") > 0) return false;   // 写真が撮れなかった
            *found = pick(m, crow, person);
            return true;
        }
    }
    return false;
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
            printf("水を出す 左右 %d 上下 %d\n", pan, tilt);
            shoot(pan, tilt, SHOT_MS, SWEEP);
            rest(REST_MS);
            return;
        }
        if (absolute_time_diff_us(t0, get_absolute_time()) > CHASE_MS * 1000LL) {
            printf("合わなかった（首の範囲の外か、カラスが動き続けた）\n");
            return;
        }
        pan = limit(pan - deg_for(dx), PAN_MIN, PAN_MAX);       // カラスが右（x が大きい）なら、右（角度が小さいほう）へ
        tilt = limit(tilt - deg_for(dy), TILT_MIN, TILT_MAX);   // カラスが下（y が大きい）なら、下へ
        servo_set(PAN, pan);
        servo_set(TILT, tilt);
        printf("追う 左右 %d 上下 %d（ずれ x %d y %d）\n", pan, tilt, dx, dy);
        rest(SETTLE_MS);
        bool found = false, person = false;
        if (!look(&crow, &found, &person) || !found) {
            printf("見失った\n");
            return;
        }
        if (person) {
            printf("人がいるので止める\n");
            return;
        }
    }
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
    if (watchdog_enable_caused_reboot()) printf("固まったので、やり直した\n");
    while (ai_available() < 0) {
        printf("AI カメラが見つからない\n");
        sleep_ms(1000);
    }
    check_camera();                               // まず映っているかを確かめる（映っていたら見張りの形にする）
    watchdog_enable(3000, true);                  // 3秒 watchdog_update() がなければ、やり直す
    printf("合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る\n");

    static char msg[2048];
    bool guard = false, touched = false;
    absolute_time_t start = get_absolute_time();
    absolute_time_t shown = start;                // 合わせるときに、最後に枠を出した時刻
    absolute_time_t looked = start;               // 見張りで、首を今の所へ向けた時刻
    int spot = 0;                                 // 見回しの何か所めか
    bool lost = false;                            // AI カメラが返事をしない（電源が切れた）
    bool blind = false;                           // 映らない（帯の線が抜けた）
    absolute_time_t heard = start;                // AI カメラから、最後に知らせが来た時刻
    while (true) {
        watchdog_update();
        int c = getchar_timeout_us(0);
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
                printf(guard ? "見張りを始める\n" : "合わせる\n");
            } else {
                printf("ねらい 左右 %d 上下 %d\n", pan, tilt);
            }
        }
        // PC に USB でつながっている間（tud_mounted）は、ひとりでに見張らない
        if (!guard && !touched && !tud_mounted() && absolute_time_diff_us(start, get_absolute_time()) > WAIT_MS * 1000LL) {
            guard = true;
            printf("見張りを始める\n");
        }
        // 見張りの間は、首を左・真ん中・右・真ん中と向けて見回す（カメラは首といっしょに動く）
        if (guard && absolute_time_diff_us(looked, get_absolute_time()) > LOOK_MS * 1000LL) {
            const int spots[4] = {PAN_MIN, (PAN_MIN + PAN_MAX) / 2, PAN_MAX, (PAN_MIN + PAN_MAX) / 2};
            spot = (spot + 1) % 4;
            pan = spots[spot];
            tilt = (TILT_MIN + TILT_MAX) / 2;
            servo_set(PAN, pan);
            servo_set(TILT, tilt);
            looked = get_absolute_time();
        }

        int got = ai_message(msg, sizeof(msg));
        if (got < 0) {                                // I2C の返事がない（電源が切れた）
            if (!lost) printf("AI カメラにつながらない\n");
            lost = true;
            sleep_ms(20);
            continue;
        }
        if (lost) {                                   // 電源が戻った。命令を忘れているので、確かめから始める
            printf("AI カメラが戻った\n");
            rest(3000);                               // 立ち上がるのを待つ
            lost = false;
            check_camera();
            continue;
        }
        if (got == 0) {                               // 知らせはまだない
            if (checking && absolute_time_diff_us(asked, get_absolute_time()) > 3000 * 1000LL) {   // 3秒たっても結果が来ない
                if (!blind) printf("AI カメラが映らない。帯の線を確かめる\n");
                blind = true;
                checking = false;
                heard = get_absolute_time();
            }
            if (!checking && absolute_time_diff_us(heard, get_absolute_time()) > (blind ? RETRY_MS : CHECK_MS) * 1000LL) check_camera();
            sleep_ms(20);
            continue;
        }
        heard = get_absolute_time();
        if (read_int(msg, "\"code\"") > 0) {          // AI カメラが写真を撮れなかった
            if (!blind) printf("AI カメラが映らない。帯の線を確かめる\n");
            blind = true;
            checking = false;
            continue;
        }
        if (read_int(msg, "\"type\"") != 1) continue; // 命令への返事。見分けた結果ではない
        if (blind) printf("AI カメラが映った\n");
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
        printf("カラス x %d y %d 確かさ %d%s\n", crow.x, crow.y, crow.score, person ? "（人もいる）" : "");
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
- 見張りの間は、`LOOK_MS`（3秒）ごとに、首を左・真ん中・右・真ん中と向けて見回します。カメラが首といっしょに動くので、カメラ1つで広く見られます
- `watch()` の `AT+INVOKE=-1,1,1` で、AI カメラはずっと見分け続け、結果が変わったときだけ `{"type": 1, "name": "INVOKE", … "boxes": [[95, 80, 30, 24, 87, 0]]}` のような知らせを送ってきます。`-1` は「ずっと」、真ん中の `1` は「変わったときだけ」、最後の `1` は「写真は送らず、結果だけ」です
- 枠の6つの数は、真ん中の x・y、幅、高さ、確かさ（0〜100）、クラスの番号（0 がカラス、1 が人）です
- 人の枠があるときは、カラスがいても水を出しません（`（人もいる）` と出ます）。人は、確かさが `PERSON_SCORE`（30）と低くても止めます。カラスを逃すより、人に水をかけるほうが困るからです
- 何もいない間は、知らせは来ません。24時間見張るので、むだなやりとりをしないためです
- そのかわり、知らせが `CHECK_MS`（1分）来なければ、`check_camera()` で映っているかを確かめます。`AT+INVOKE=1,0,1`（1回だけ・変わらなくても送る）なら、何もいなくても結果が1つ返ってきます。返ってきたら見張りの形に戻します。3秒たっても来ないときや、`"code"` が 0 でない（写真が撮れない）ときは、`AI カメラが映らない。帯の線を確かめる` と出して、10秒ごとに確かめ直します
- AI カメラは、電源が切れると命令を忘れます。ピコは I2C の返事がなくなったら `AI カメラにつながらない` と出し、返事が戻ったら確かめから始めます
- ウォッチドッグと、PC につないでいる間は見張らないのは、第1段と同じです

書き込んだら、まずつながったかを確かめます。Serial Monitor を開き、印刷したカラスの写真をカメラに見せます。`カラス x 52 y 47 確かさ 82` のように出れば、AI カメラからピコまでつながっています。

#### 水が当たる所を測る

水がカラスに当たるときに、カラスが写真のどこに写っているか（`TX`・`TY`）を測ります。写真は 192×192 の点で、真ん中は (96, 96) です。水は遠くへ飛ぶほど下に落ちるので、ノズルはカラスより少し上を向きます。カメラもいっしょに上を向くので、カラスは写真の真ん中より少し下に写ります。

1. **カラスの写真を印刷して**、カラスがよくとまる所（手すりなど）に置く
2. AC アダプターをコンセントに差し、USB で PC につなぐ。Serial Monitor を開く
3. `a` `d`（左右）と `w` `s`（上下）で、ノズルを印刷したカラスに向ける。`f` を押すと 0.3秒だけ水が出るので、カラスに当たるまで直す
4. 当たったら、そのとき出ている `カラス x 98 y 121` の x と y を書き留める
5. 書き留めた数を、プログラムの `TX` と `TY` に書き、もう一度書き込む
6. `g` で見張りを始め、印刷したカラスを少しずらして置く。首がカラスのほうへ動いて水が当たれば、合わせ終わり

```cpp
const int TX = 98, TY = 121;        // 書き留めた数の例
```

#### Serial Monitor の読み方

```text
合わせる: a d で左右、w s で上下（大文字は5度）、f で水、g で見張る
カラス x 52 y 47 確かさ 82        ← 印刷したカラスを置いた
ねらい 左右 96 上下 84
カラス x 98 y 121 確かさ 85       ← f で水が当たった。この x と y を TX・TY に
見張りを始める
カラス x 150 y 90 確かさ 74
追う 左右 83 上下 94（ずれ x 52 y -31）
追う 左右 80 上下 95（ずれ x 21 y -12）
水を出す 左右 80 上下 95
カラス x 101 y 70 確かさ 71（人もいる）
```

| 出たもの | 原因と直し方 |
| --- | --- |
| `AI カメラが見つからない` がくり返し出る | SDA（16番）と SCL（17番）の入れ違い、GND、AI カメラの USB-C の電源を確かめる。Grove の口ではなく XIAO 用の穴につないでいるか |
| 何も出ない（カラスを見せても） | AI カメラにモデルが入っていない。SenseCraft AI のページで、カラスに枠が付くか確かめる |
| `AI カメラにつながらない` | AI カメラの USB-C の電源が切れた。差し直すと `AI カメラが戻った` と出て、ひとりでに見張りに戻る |
| `AI カメラが映らない。帯の線を確かめる` | カメラの帯の線が抜けたか、裏返し。AI カメラの USB-C を抜いてから帯の線を差し直し、USB-C を差す（AI カメラは、電源を入れたときにカメラを探す）。直ると `AI カメラが映った` と出る |
| `カラス …` は出るのに、確かさがいつも低い | 学習の写真が足りない。ベランダで撮った写真を足して、学習し直す |
| 人にも `カラス` と出る | `crow` と `person` のクラスの番号が逆。`classes.txt` の順を見て、`CROW`・`PERSON` を直す |
| `追う …` が何回も出て、首が行ったり来たりする | 1回に動かしすぎている。`GAIN` を小さく（0.4 など）する |
| 首が、カラスから離れるほうへ動く | カメラが上下さかさまに付いている。SenseCraft AI の画面で、写真が正しい向きになるように付け直す |
| `合わなかった` がよく出る | カラスが首の範囲（`PAN_MIN` など）の外にいる。とまる所が範囲に入るように、雲台で箱の向きを直す |
| `見失った` がよく出る | 首を動かしたあとの写真がぶれている。`SETTLE_MS` を大きく（500 など）する |
| 水がカラスの上や下を通る | カラスまでの遠さが、合わせたときと違う（遠いほど水は下に落ちる）。カラスがよくとまる所で合わせ直す |
| 首を振ると、線が引っぱられる | 首振りの台のうしろの輪を大きくする |

## ベランダの手すりに付ける

[role:hw]

![手すりへの付け方（横から見た図）](images/mount.svg)

1. 箱の底の真ん中に、ドリルで 6.5mm の穴をあける
2. 雲台のネジを穴に下から通し、箱の中からワッシャーとナットで締める
3. 首振りの台を、箱のふたの上の真ん中にねじか両面テープで止める。サーボの線は、ふたの小さな穴から中へ通す
4. 第1段のカメラが外を見られるように、箱の前の面の真ん中（首振りの軸の真下）に窓をあけ、中から両面テープでカメラを止める。カメラと首振りが縦の1本の線に並ぶので、カメラから見たカラスの左右の向きが、そのまま首を回す向きになる（第2段の AI カメラは、首振りの頭のケースに入れる）
5. クランプを手すりに挟んでねじを締め、雲台を付ける。カメラとノズルが**自分のベランダの中**（カラスの来る所）を向くように箱の向きを合わせ、雲台のつまみを締める
6. 落下防止ワイヤーを、手すりと箱の穴に通して止める
7. ポンプ・電磁弁・ペットボトルは床に置く。電磁弁から出るチューブを手すりに結束バンドで止めて、ノズルまで通す
8. AC アダプターは部屋の中のコンセントに差し、線は雨のかからない所を通す

- 水は、自分のベランダの中だけに出します。下の階・となり・道に出ないように、`PAN_MIN` などで首の範囲をしぼってください
- 雨の日・夜・留守のときは、コンセントを抜いて止めます。箱の窓や穴は、雨が入らないように下や横に向けます
- マンションなどでは、手すりに物を付けてよいかを、管理の決まりで確かめてください
- カラスを傷つけたり捕まえたりしてはいけません（鳥獣保護管理法）。この装置は、水で驚かせて寄せつけないためのものです

## 売る物にするとき

この付録の形は、家のベランダで仕組みを確かめるためのものです。牛舎で売る物にするときは、次の所を変えます。

| 所 | 担当 | この付録 | 売る物 |
| --- | --- | --- | --- |
| 取り付け | [role:hw] | 手すりにクランプと雲台 | 牛舎の柱・梁・単管パイプに金具（U ボルトなど）。脚立の上で1人で付けられる |
| 見た目 | [role:hw] | サーボ・チューブ・線が外に出ている | 首振りもまとめて1つのカバーに入れる。外に出るのは電源とホースの2本だけ |
| カメラ | [role:both] | 第2段は、首振りの頭のカメラ1つ（首を振っている間、ほかの所は見えない） | 動かない広角のカメラで全体を見張り、頭のカメラでねらう。ラズパイ 5 ならカメラの口が2つある。頭のカメラの線は首を振るたびに曲がるので、回る範囲を決めて、ゆるい輪にする |
| 首振り | [role:hw] | MG90S | ステッピングモーターと静かなドライバー。すり減る所が少なく、牛が驚きにくい（防水のサーボは、中のギアがすり減る） |
| 水 | [role:hw] | ペットボトル・ポンプ・電磁弁（水道でも試せる） | 水道でもタンクでも使える形。本体はいつも電磁弁で水を出し、水道ならそのままつなぐ（ポンプがいらず長持ち）。水道がない所は、タンクとポンプのセットを水道の代わりにつなぐ（ポンプは撃つときだけ回る）。プログラムはどちらも同じ。撃ったあと水を抜いて凍らせない。首振りの回る所に回転継手を入れ、ホースが曲げ疲れで割れないようにする |
| 電源 | [role:hw] | AC アダプター（部屋の中） | 牛舎の 100V から、PSE の付いた防水の電源 |
| 回路 | [role:hw] | ブレッドボード | 1枚の基板（KiCad で描く）。ヒューズ、逆につないでも壊れない保護、防水のコネクタ。箱に通気ベント（結露を防ぐ）、基板にコーティング（さびを防ぐ） |
| ねらいの合わせ方 | [role:sw] | PC の Serial Monitor | スマホの画面かボタン |
| 見てわかる所 | [role:both] | Serial Monitor | 動いているかのランプ（緑・赤）と、近くで作業するときに押す「1時間止める」ボタン |
| AI | [role:sw] | 第2段の Grove Vision AI V2 | 同じ NPU 付きのボード。売る物には録画がいらないので、ラズパイ 5 を使うより1台約2万円安い。何年手に入るかもくらべる。ラズパイを使うなら、停電で SD カードが壊れないように読み取り専用にする |
| ラズパイ 5 とつなぐとき | [role:both] | つながない（AI カメラが I2C でカラスの x,y をピコに送り、ピコが首を動かして合わせる） | ラズパイが角度を決め、UART（115200bps）で1行の文字にしてピコに送る（例 `SHOT 96 84 1500`）。ピコは角度だけ受け取り、首の範囲と水の長さで止める |

牛舎では、ほこりやクモの巣でカメラの窓が汚れる、アンモニアでさびる、高圧洗浄の水がかかる、牛がなめたりかじったりする、ということも起きます。窓は外して拭ける形にして、ねじはステンレスにし、牛の届かない高さに付けます。

安く作るときも、ヒューズ、PSE の付いた電源、防水、ピコの安全の止め（首の範囲・水を出す長さ）は削りません。牛や人、火事にかかわる所だからです。結露の通気ベントやホースの回転継手のように、数百円で何年ももつようになる所も削りません。

## まとめ

- 第1段は OV7670 とピコだけで作る。16×16 のます目の明るさを前の写真とくらべて、変わったます目の真ん中を「動いた所」にする
- 第2段は、ケースに入れて首振りの頭に載せた Grove Vision AI V2 が、学習したカラスと人の枠を I2C でピコに送る。カラスがいて人がいないときだけ水を出す
- 首振りはサーボ2つ（GP6・GP7）。20ms ごとの 0.5〜2.5ms のパルスで角度が決まる
- 第1段は、2つの的で「写真のこの場所ならこの角度で当たる」を測り、その間をまっすぐの線で角度を決める。カメラは首振りの軸の真下に置く。第2段はカメラが首といっしょに動くので、カラスが写真の水の当たる所（`TX`・`TY`）に来るまで首を動かす
- ポンプと電磁弁は 12V。MOSFET モジュール（GP22・GP26）で入れたり切ったりし、それぞれにダイオード 1N4007 を付ける。ポンプを先に回し、0.3秒たってから電磁弁を開ける。サーボとピコの 5V は、降圧モジュールで 12V から作る
- AI カメラは、Grove の口（5V）ではなく、XIAO 用の穴の SDA・SCL（3.3V）でピコにつなぐ
- 水は自分のベランダの中だけに出し、首の範囲をプログラムでしぼる
- 売る物にするときは、牛舎の柱に付ける金具・1つのカバー・長持ちする首振り（ステッピングモーター）・水道でもタンクでも使える電磁弁・結露しない箱・基板・スマホで合わせる形に変える。AI は第2段の NPU 付きのボードのままにして、原価を下げる

## 練習問題

```quiz
Q: 第1段で、カメラの D0 をつなぐピコのピンは GP 何番ですか。
A: 14 | GP14
E: D0〜D7 を GP14〜GP21 の続いた8本につなぎます。続いていないと、ライブラリが読めません。

Q: サーボの3本の線のうち、ピコの GP につなぐのは何色ですか。
A: オレンジ | 橙 | オレンジ色
E: オレンジが信号です。赤は 5V（＋）、茶は GND（−）で、5V は降圧モジュールから取ります。

Q: サーボの角度を決めるパルスは、何ミリ秒ごとに送りますか。
A: 20 | 20ms | 20ミリ秒
E: 20ms ごとに 0.5〜2.5ms のパルスを送り、その長さで 0〜180度が決まります。`pwm_set_wrap(slice, 19999)` が 20ms です。

Q: 第1段で、写真を何×何の点のます目に分けて、明るさをくらべますか。
A: 16×16 | 16x16 | 16
E: 1つ1つの点でくらべると、小さなちらつきでいつも「動いた」になるためです。320×240 の写真は、横20×縦15 のます目になります。

Q: 降圧モジュールの出口は、サーボをつなぐ前に何 V に合わせますか。
A: 5 | 5V | 5.0V | 5.0
E: 合わせる前は 12V 近くが出ていることがあり、サーボやピコが壊れます。テスターで測りながら、小さなねじを回して合わせます。

Q: 水を出すとき、ポンプと電磁弁のどちらを先に動かしますか。
A: ポンプ | ポンプを先に | ぽんぷ
E: ポンプを回して 0.3秒たち、水の圧が上がってから電磁弁を開けます。止めるときは、電磁弁を先に閉じると水がすぱっと止まります。水道につなぐときはポンプがなく、電磁弁だけで同じように動きます。

Q: AI カメラ（Grove Vision AI V2）の I2C のアドレスは、16進数でいくつですか。
A: 0x62 | 62
E: ピコは 0x62 に、AT+… の命令を送り、枠の知らせを受け取ります。

Q: 第1段で、カメラの窓を首振りの軸の真下にあけると、左右と上下のどちらがずれなくなりますか。
A: 左右 | 横 | よこ
E: カメラと首振りが縦の1本の線に並ぶので、カメラから見たカラスの左右の向きが、近くても遠くても、そのまま首を回す向きになります。上下は、カメラとノズルの高さの差と水が落ちる分だけずれるので、2つの的で合わせます。

Q: 第2段で、水がカラスに当たるとき、カラスは写真の真ん中より上と下の、どちらに写りますか。
A: 下 | した | 下に写る
E: 水は遠くへ飛ぶほど下に落ちるので、ノズルはカラスより少し上を向きます。カメラもノズルといっしょに上を向くので、カラスは写真の真ん中より少し下に写ります。だから `TY` は 96 より大きくなります。

Q: AI カメラの Grove の4本の線の口の SDA・SCL は、何 V で動きますか。
A: 5V | 5 | 5ボルト
E: Grove の口の SDA・SCL は 5V で動きます。ピコのピンは 3.3V までなので、XIAO 用の穴の SDA・SCL（3.3V）につなぎます。
```
