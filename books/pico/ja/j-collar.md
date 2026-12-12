# 付録I. 牛の行動モニタリングセンサーを作る

![首輪を付けた牛（ニュージーランド）](images/h-collar.jpg)

牛の首に付けた加速度センサー（IMU）で、休息・採食・反すう・歩行を見分ける首輪を作ります。5分ごとの結果を、牛舎の基地局へ LoRa の電波で送ります。基地局はフリーストール牛舎1棟に1つで、その牛舎の数百頭を受け、牛舎の Wi-Fi で1台の PC にまとめます。雨・ふん尿・柵へのぶつかり・牛のいたずらから、中のセンサーを守る作り方も書きます。

2つの段に分けて作ります。

| 段 | 首輪がすること | 基地局 |
| --- | --- | --- |
| 第1段 | 加速度と角速度の生データを microSD に記録する。動画と合わせて正解を付け、判定のモデルを作る | いらない |
| 第2段 | 2秒ごとに行動を判定し、5分の合計を LoRa（RAK3172）で送る | Pico 2 W と RAK3172。受けたものを Wi-Fi で PC に渡す |

> 実際にあった例: 第1段と同じ形（IMU の生データを SD に記録）の試作を人の首に付けて、ガムを噛んでいる・噛んでいない・寝転がっている・座っている・歩き回っている を、記録から見分けられました（2026年11月）。噛む動きは首の加速度に出ます。

## 全体の形

![出来上がりの 3D（部品を押すと名前と寸法・🧩 分解 で中を広げる）](3d/collar.html)

```text
首輪（牛の首の上）                       基地局（牛舎の柱、高さ 3m）         家・事務所
 MPU-6050 → ピコ → RAK3172  ── LoRa 920MHz ──→ RAK3172 → Pico 2 W  ── Wi-Fi ──→ PC（receiver.py）
 （第1段は microSD に記録）
```

| 場所 | すること | 電源 |
| --- | --- | --- |
| 首輪 | 25Hz で加速度を測る。2秒ごとに判定し、5分の合計（20バイト）を送る | 単3 リチウム乾電池 3本 |
| 基地局 | 牛舎1棟に1つ。その牛舎の全部の首輪の電波を受けて、1行の文字にして Wi-Fi で送る。保存と画面は PC | USB の AC アダプター |
| PC | `receiver.py`（下）で、牛ごと・日ごとの CSV に残し、スマホで見る | — |

首輪の中で判定して結果だけを送るのは、加速度をそのまま送ると電波を出す時間が長くなり、電池がもたないためです（18章）。

## 用意するもの

### 首輪（2つの段で使う）

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:cow-pico] | ピコ | 1枚 | [Amazon](https://www.amazon.co.jp/s?k=Raspberry+Pi+Pico) · [AliExpress](https://ja.aliexpress.com/w/wholesale-raspberry-pi-pico-rp2040.html) | 付録H とは別に1枚。無線はいらない |
| [buy:cow-gy521] | MPU-6050 のモジュール（GY-521） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=GY-521+MPU-6050) · [AliExpress](https://ja.aliexpress.com/w/wholesale-gy-521-mpu6050.html) | 11章と同じ物。加速度と角速度を測る |
| [buy:cow-sdmod] | microSD のモジュール（3.3V 用・SPI） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=microSD+%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB+SPI+3.3V) · [AliExpress](https://ja.aliexpress.com/w/wholesale-micro-sd-card-module-spi-3.3v.html) | 6本足の小さい物。5V 用の大きい物（レギュレーターと 74LVC125 が載っている）は、待っている間も数 mA 使うので選ばない |
| [buy:cow-sdcard] | microSD カード（8〜32GB・高耐久） | 2枚 | [Amazon](https://www.amazon.co.jp/s?k=microSD+32GB+%E9%AB%98%E8%80%90%E4%B9%85) · [AliExpress](https://ja.aliexpress.com/w/wholesale-high-endurance-microsd-32gb.html) | 1日で約 100MB。2枚を入れかえて使う |
| [buy:cow-lithium] | 単3 リチウム乾電池 | 6本 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%AA%E3%83%81%E3%82%A6%E3%83%A0%E4%B9%BE%E9%9B%BB%E6%B1%A0+%E5%8D%983) · [AliExpress](https://ja.aliexpress.com/w/wholesale-lithium-aa-battery.html) | 寒くても電圧が落ちにくく、軽い。充電式は使わない |
| [buy:cow-batbox] | 単3×3本の電池ボックス（スイッチ付き） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E9%9B%BB%E6%B1%A0%E3%83%9C%E3%83%83%E3%82%AF%E3%82%B9+%E5%8D%983+3%E6%9C%AC+%E3%82%B9%E3%82%A4%E3%83%83%E3%83%81) · [AliExpress](https://ja.aliexpress.com/w/wholesale-3-aa-battery-holder-switch.html) | 付録G と同じ物 |
| [buy:cow-1n5819] | ショットキーダイオード 1N5819 | 1本 | [Amazon](https://www.amazon.co.jp/s?k=1N5819+%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%82%AD%E3%83%BC%E3%83%80%E3%82%A4%E3%82%AA%E3%83%BC%E3%83%89) · [AliExpress](https://ja.aliexpress.com/w/wholesale-1n5819-schottky-diode.html) | 電池から VSYS へ。USB とつないだままでも、電気がぶつからない |
| [buy:cow-100k] | 抵抗 100kΩ | 2本 | [Amazon](https://www.amazon.co.jp/s?k=%E6%8A%B5%E6%8A%97+100k%CE%A9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-100k-ohm-resistor.html) | 電池の電圧を半分にして GP26 で測る |
| [buy:cow-cap104] | セラミックコンデンサ 0.1µF | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E7%A9%8D%E5%B1%A4%E3%82%BB%E3%83%A9%E3%83%9F%E3%83%83%E3%82%AF%E3%82%B3%E3%83%B3%E3%83%87%E3%83%B3%E3%82%B5+0.1uF) · [AliExpress](https://ja.aliexpress.com/w/wholesale-0.1uf-ceramic-capacitor.html) | GP26 の電圧をならす |
| [buy:cow-breadboard] | ブレッドボードとジャンパーワイヤー | 1組 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%96%E3%83%AC%E3%83%83%E3%83%89%E3%83%9C%E3%83%BC%E3%83%89+%E3%83%8F%E3%83%BC%E3%83%95+%E3%82%B8%E3%83%A3%E3%83%B3%E3%83%91%E3%83%BC%E3%83%AF%E3%82%A4%E3%83%A4%E3%83%BC) · [AliExpress](https://ja.aliexpress.com/w/wholesale-half-breadboard-jumper-wire.html) | 机の上で確かめる |
| [buy:cow-uboard] | ユニバーサル基板（C タイプ・72×47.5mm） | 1枚 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%A6%E3%83%8B%E3%83%90%E3%83%BC%E3%82%B5%E3%83%AB%E5%9F%BA%E6%9D%BF+C%E3%82%BF%E3%82%A4%E3%83%97) · [AliExpress](https://ja.aliexpress.com/w/wholesale-prototype-pcb-70x50.html) | 牛に付ける物は、はんだ付けする（ブレッドボードは揺れで線が抜ける） |
| [buy:cow-socket] | ピンソケット（1列20ピン） | 2本 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%94%E3%83%B3%E3%82%BD%E3%82%B1%E3%83%83%E3%83%88+1x20) · [AliExpress](https://ja.aliexpress.com/w/wholesale-pin-socket-1x20-2.54.html) | ピコを差して外せるようにする |
| [buy:cow-spacer] | M3 のスペーサー（20mm）とねじ（ステンレス） | 4組 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B5%E3%83%BC+M3+20mm+%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9) · [AliExpress](https://ja.aliexpress.com/w/wholesale-m3-standoff-20mm-stainless.html) | 電池ボックスの上で、基板を底に止める |

![MPU-6050 のモジュール（GY-521）](images/mpu6050.jpg)

### ケースと守る物

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:cow-case] | 防水ケース（IP67・100×68×50mm・透明のふた） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%82%B1%E3%83%BC%E3%82%B9+IP67+100x68x50) · [AliExpress](https://ja.aliexpress.com/w/wholesale-ip67-junction-box-100x68x50-transparent.html) | ふたにパッキン（ゴムの輪）が入っている物。透明なら、中の LED が見える |
| [buy:cow-vent] | 防水の通気ベント（M12・IP68） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4+%E9%80%9A%E6%B0%97%E3%83%99%E3%83%B3%E3%83%88+M12) · [AliExpress](https://ja.aliexpress.com/w/wholesale-m12-waterproof-breathable-vent.html) | 水を通さず、空気だけ通す膜の付いたねじ |
| [buy:cow-silica] | 乾燥剤（シリカゲル 5g の小袋） | 10個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%AA%E3%82%AB%E3%82%B2%E3%83%AB+5g) · [AliExpress](https://ja.aliexpress.com/w/wholesale-silica-gel-5g.html) | ふたを開けるたびに新しくする |
| [buy:cow-coat] | 基板の防湿コーティング剤 | 1本 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B9%BF+%E3%82%B3%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E5%89%A4+%E5%9F%BA%E6%9D%BF) · [AliExpress](https://ja.aliexpress.com/w/wholesale-conformal-coating-pcb.html) | 結露とアンモニアから、足とはんだを守る |
| [buy:cow-foam] | スポンジテープと屋外用の両面テープ | 少し | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B8%E3%83%86%E3%83%BC%E3%83%97+%E4%B8%A1%E9%9D%A2%E3%83%86%E3%83%BC%E3%83%97+%E5%B1%8B%E5%A4%96) · [AliExpress](https://ja.aliexpress.com/w/wholesale-foam-tape-outdoor.html) | 電池ボックスが中で動かないように |
| [buy:cow-collar] | 牛の首輪（ナイロン 50mm 幅・バックル付き） | 1本 | [Amazon](https://www.amazon.co.jp/s?k=%E7%89%9B+%E9%A6%96%E8%BC%AA+%E3%83%8A%E3%82%A4%E3%83%AD%E3%83%B3+%E3%83%90%E3%83%83%E3%82%AF%E3%83%AB) · [AliExpress](https://ja.aliexpress.com/w/wholesale-cow-collar-nylon-buckle.html) | 畜産用品の店でも買える。長さを合わせられる物 |
| [buy:cow-weight] | おもり（鉄かステンレスの板・0.5kg くらい） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88+%E7%A9%B4%E3%81%82%E3%81%8D+500g) · [AliExpress](https://ja.aliexpress.com/w/wholesale-stainless-steel-plate-holes.html) | 首輪の真下に止める。鉛は使わない（牛がなめると中毒になる） |
| [buy:cow-bolt] | ステンレスのボルト M4×20・ナイロンナット・大きいワッシャー | 4組 | [Amazon](https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%86%E3%83%B3%E3%83%AC%E3%82%B9+%E3%83%9C%E3%83%AB%E3%83%88+M4+20mm+%E3%83%8A%E3%82%A4%E3%83%AD%E3%83%B3%E3%83%8A%E3%83%83%E3%83%88) · [AliExpress](https://ja.aliexpress.com/w/wholesale-m4-stainless-bolt-nylon-nut.html) | 箱とおもりを首輪に止める。ナイロンナットは揺れでゆるまない |

### 第2段で足す物（首輪と基地局）

| 購入済 | もの | 数 | 買う所 | メモ |
| --- | --- | --- | --- | --- |
| [buy:cow-rak] | RAK3172（AS923・日本向け。-T がよい） | 2個 | [Amazon](https://www.amazon.co.jp/s?k=RAK3172) · [AliExpress](https://ja.aliexpress.com/w/wholesale-rak3172.html) | 首輪と基地局に1つずつ。ブレッドボードで試すなら、2.54mm のピンが出たブレイクアウト（RAK3272S）が楽 |
| [buy:cow-ant-fpc] | 920MHz のアンテナ（IPEX・貼るタイプ） | 1本 | [Amazon](https://www.amazon.co.jp/s?k=920MHz+%E3%82%A2%E3%83%B3%E3%83%86%E3%83%8A+IPEX) · [AliExpress](https://ja.aliexpress.com/w/wholesale-915mhz-fpc-antenna-ipex.html) | 首輪の箱の中、ふたの裏に貼る（穴をあけない） |
| [buy:cow-picow] | Pico 2 W（Pico W でもよい） | 1枚 | [Amazon](https://www.amazon.co.jp/s?k=Raspberry+Pi+Pico+2+W) · [AliExpress](https://ja.aliexpress.com/w/wholesale-raspberry-pi-pico-2w.html) | 基地局。受けたものを Wi-Fi で PC に送る |
| [buy:cow-ant-sma] | 920MHz のアンテナ（SMA）と、IPEX→SMA の変換ケーブル（箱に付けるナット付き） | 1組 | [Amazon](https://www.amazon.co.jp/s?k=920MHz+%E3%82%A2%E3%83%B3%E3%83%86%E3%83%8A+SMA) · [AliExpress](https://ja.aliexpress.com/w/wholesale-915mhz-antenna-sma.html) | 基地局の箱の上に立てる |
| [buy:cow-basecase] | 防水ケース（150×100×70mm くらい）とケーブルグランド PG7 | 1組 | [Amazon](https://www.amazon.co.jp/s?k=%E9%98%B2%E6%B0%B4%E3%82%B1%E3%83%BC%E3%82%B9+150x100x70+%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%E3%82%B0%E3%83%A9%E3%83%B3%E3%83%89+PG7) · [AliExpress](https://ja.aliexpress.com/w/wholesale-waterproof-junction-box-150x100x70.html) | 基地局を入れる。USB の線はケーブルグランドで通す |
| [buy:cow-usbpsu] | USB の AC アダプター（5V 1A・PSE）と長い USB ケーブル | 1組 | [Amazon](https://www.amazon.co.jp/s?k=USB+AC+%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC+5V+1A+PSE) · [AliExpress](https://ja.aliexpress.com/w/wholesale-usb-charger-5v-1a.html) | 基地局の電源。下の分岐ソケットのコンセントに差す |
| [buy:cow-bulbtap] | コンセント付きの分岐ソケット（E26・プルスイッチ付き・PSE） | 1個 | [Amazon](https://www.amazon.co.jp/s?k=E26+%E5%88%86%E5%B2%90%E3%82%BD%E3%82%B1%E3%83%83%E3%83%88+%E3%82%B3%E3%83%B3%E3%82%BB%E3%83%B3%E3%83%88%E4%BB%98%E3%81%8D+%E3%83%97%E3%83%AB%E3%82%B9%E3%82%A4%E3%83%83%E3%83%81) · ホームセンター | 天井の電球のソケットにねじ込み、電球とコンセントに分ける。プルスイッチで明かりだけ消せる物。日本の 100V 用を国内の店で買う |
| [buy:cow-tester] | テスター（電流を測れる物） | 1台 | [Amazon](https://www.amazon.co.jp/s?k=%E3%83%87%E3%82%B8%E3%82%BF%E3%83%AB+%E3%83%86%E3%82%B9%E3%82%BF%E3%83%BC) · [AliExpress](https://ja.aliexpress.com/w/wholesale-digital-multimeter.html) | 首輪の電流を測る（2章） |

- RAK3172 は、日本向け（AS923-1 Japan）のものを選びます。名前の `-T` は、寒さで周波数がずれにくい部品（TCXO）が付いた物です。`-SM-I` はアンテナの口（IPEX）が付いた物です
- RAK3172 は小さな部品で、足はふちの半分の穴です。ブレッドボードで試すときは、2.54mm のピンに出したブレイクアウト（RAK3272S）が楽です。部品だけのときは、使う5か所に細い線をはんだ付けします（下の表）

## IMU のデータを取る

首輪を作る前に、IMU の板とピコだけをつなぎ、加速度と角速度の数が出ることを確かめます。下の写真の7本足の小さい板（3V3・GND・INT1・CS・SCL・SDA・SDO）でも、11章の GY-521（MPU-6050）でも、同じ手順です。板の字だけでは中のチップがわからないので、プログラムがチップの名前を読んで見分けます。

![IMU の板（7本足・字の面）。チップは裏にある](images/imu-board.jpg)

使う物は、ピコ・IMU の板・メス-メスのジャンパーワイヤー6本（両方が穴のもの）・USB ケーブル・テスターです。板にピンが付いていなければ、先にピンヘッダーをはんだ付けします（2章）。

### IMU の板をつなぐ

![IMU の板（7本足）のつなぎ方](images/imu-wiring.svg)

![動画: IMU の板を、裏返したピコに1本ずつつなぎ、つなぐたびに確かめる](videos/imu-wiring.mp4)

ピコはブレッドボードに差さず、裏返して足を上にして置きます。裏には足の名前（GP4・GND など）が書いてあります。板の足とピコの足を、メス-メスの線で直接つなぎます。線でつなぐと、板を手に持って傾けたり回したりして試せます。

| IMU の板 | GY-521 のとき | ピコの足 |
| --- | --- | --- |
| 3V3 | VCC | 3V3(OUT)（36番） |
| GND | GND | GND（38番） |
| SDA | SDA | GP4（6番） |
| SCL | SCL | GP5（7番） |
| SDO | （ない） | GND（8番） |
| CS | （ない） | GP6（9番） |
| INT1 | INT | つながない |

1. ピコを裏返して、足を上にして置く
2. USB を外す。板の 3V3 を 36番に、GND を 38番につなぐ
3. USB をつなぎ、テスターを直流電圧（V⎓）にして、板の 3V3 と GND の足の間を測る。**3.3V くらい**なら成功
4. USB を外す。板の SDA を 6番に、SCL を 7番につなぐ
5. 板の SDO を 8番に、CS を 9番につなぐ

| 手順3で出た電圧 | 原因と直し方 |
| --- | --- |
| 0V | 線が抜けているか、違う足に差している。図と、ピコの裏の名前を見比べる |
| 5V くらい | 36番でなく 39番（VSYS）か 40番（VBUS）に差している。すぐ USB を外して直す |

| つなぎ方 | 意味 |
| --- | --- |
| CS → GP6 | この板のチップは、I2C と SPI の2つの話し方ができる。CS が 3.3V だと I2C で話す。ピコの 3.3V の足（36番）は板の 3V3 に使うので、プログラムで GP6 から 3.3V を出す |
| SDO → GND | I2C のアドレス（住所）の最後の1けたを決める。GND なら 0x6A か 0x68（チップによる）。つながないと、住所が決まらない |

### 書き込んでデータを見る

1. VS Code の左のピコのアイコンを押し、Quick Access の **New C/C++ Project** を押す（4章）
2. 開いた画面を、写真の番号のとおりに設定する

![New C/C++ Project の画面（番号は下の表。写真は付録H のときのもので、① が crow になっている。④⑤ に ☑ する前）](images/crow-new-project.png)

| 番号 | 項目 | 設定 |
| --- | --- | --- |
| ① | Name | `imucheck` と打つ。`imucheck.cpp` や `imucheck.uf2` の名前になる |
| ② | Board type | 手元のピコに合わせる（ピコは **Pico**、Pico 2 は **Pico 2**） |
| ③ | Location | **Change** を押し、ホームの中の `dev` フォルダを選ぶ（`~/dev/imucheck` ができる） |
| ④ | Console over USB | ☑ する。`printf` が PC（Serial Monitor）に届く |
| ⑤ | Generate C++ code | ☑ する。☐ のままだと `imucheck.c`（C 言語）ができる |

番号のないところは、そのままにします。I2C は手順4で足します。

3. いちばん下の **Create** を押す。左に `imucheck.cpp` と `CMakeLists.txt` が出れば成功
4. 左の一覧で `CMakeLists.txt` を開く。下のほうの `# Add the standard library to the build` のすぐ下の2行を、次のように変えて、Ctrl+S で保存する（`pico_stdlib` の後ろの `)` を消し、`hardware_i2c)` の行を足す）

変える前:

```cmake
target_link_libraries(imucheck
        pico_stdlib)
```

変えた後:

```cmake
target_link_libraries(imucheck
        pico_stdlib
        hardware_i2c)
```

5. 左の一覧で `imucheck.cpp` を開き、Ctrl+A で全部選んで Delete で消す。次のプログラムを、右上の **コピー** でコピーして貼り、Ctrl+S で保存する

```cpp
// IMU の板のチップを見分けて、加速度と角速度を出す
//
// つなぎ方（板 → ピコ）
//   3V3 → 3V3(OUT)（36番）      GND → GND（38番）
//   SDA → GP4（6番）            SCL → GP5（7番）
//   SDO → GND（8番。アドレスを決める）
//   CS  → GP6（9番。3.3V を出して I2C で話させる）
//   INT1 はつながない
#include <cstdio>
#include "pico/stdlib.h"
#include "pico/stdio_usb.h"
#include "hardware/i2c.h"

constexpr uint SDA_PIN = 4;
constexpr uint SCL_PIN = 5;
constexpr uint CS_PIN = 6;    // CS に 3.3V を出す（ピコの 3.3V の足は 36番の1本だけなので）

enum class Kind { St, Icm42, Bmi160, Mpu, NoData };

struct Imu {
    uint8_t addr = 0;
    Kind kind = Kind::NoData;
    const char* name = nullptr;
};

static bool read_regs(uint8_t addr, uint8_t reg, uint8_t* buf, size_t n) {
    if (i2c_write_timeout_us(i2c0, addr, &reg, 1, true, 10000) != 1) return false;
    return i2c_read_timeout_us(i2c0, addr, buf, n, false, 10000) == static_cast<int>(n);
}

static bool write_reg(uint8_t addr, uint8_t reg, uint8_t value) {
    uint8_t d[2] = {reg, value};
    return i2c_write_timeout_us(i2c0, addr, d, 2, false, 10000) == 2;
}

static uint8_t read1(uint8_t addr, uint8_t reg) {
    uint8_t v = 0;
    read_regs(addr, reg, &v, 1);
    return v;
}

static int16_t le16(const uint8_t* p) { return static_cast<int16_t>(p[0] | (p[1] << 8)); }
static int16_t be16(const uint8_t* p) { return static_cast<int16_t>((p[0] << 8) | p[1]); }

// そのアドレスに返事があるか（1バイト読んでみる）
static bool answers(uint8_t addr) {
    uint8_t v;
    return i2c_read_timeout_us(i2c0, addr, &v, 1, false, 10000) == 1;
}

// 名前のレジスタ（WHO_AM_I）を読んで、チップを見分ける
static Imu identify(uint8_t addr) {
    Imu imu;
    imu.addr = addr;
    uint8_t st = read1(addr, 0x0F);    // ST の LSM6 の仲間
    uint8_t tdk = read1(addr, 0x75);   // TDK（InvenSense）の仲間
    uint8_t bosch = read1(addr, 0x00); // Bosch の仲間

    if (addr == 0x6A || addr == 0x6B) {
        switch (st) {
            case 0x69: imu = {addr, Kind::St, "LSM6DS3"}; break;
            case 0x6A: imu = {addr, Kind::St, "LSM6DS3TR-C か LSM6DSL"}; break;
            case 0x6B: imu = {addr, Kind::St, "LSM6DSR か ISM330DHCX"}; break;
            case 0x6C: imu = {addr, Kind::St, "LSM6DSO の仲間"}; break;
            case 0x70: imu.name = "LSM6DSV の仲間（読み方がちがうので、まだ読めない）"; break;
            default: break;
        }
    }
    if (imu.name == nullptr && (addr == 0x68 || addr == 0x69)) {
        switch (tdk) {
            case 0x68: imu = {addr, Kind::Mpu, "MPU-6050"}; break;
            case 0x70: imu = {addr, Kind::Mpu, "MPU-6500"}; break;
            case 0x71: imu = {addr, Kind::Mpu, "MPU-9250"}; break;
            case 0x73: imu = {addr, Kind::Mpu, "MPU-9255"}; break;
            case 0x11: imu = {addr, Kind::Mpu, "ICM-20600"}; break;
            case 0x12: imu = {addr, Kind::Mpu, "ICM-20602"}; break;
            case 0x47: imu = {addr, Kind::Icm42, "ICM-42688-P"}; break;
            case 0x42: imu = {addr, Kind::Icm42, "ICM-42605"}; break;
            default: break;
        }
        if (imu.name == nullptr) {
            switch (bosch) {
                case 0xD1: imu = {addr, Kind::Bmi160, "BMI160"}; break;
                case 0x24: imu.name = "BMI270（はじめに設定のファイルを送る必要があるので、まだ読めない）"; break;
                case 0xEA: imu.name = "ICM-20948（読み方がちがうので、まだ読めない）"; break;
                default: break;
            }
        }
    }
    if (imu.name == nullptr) {
        printf("  0x%02X: 知らないチップ（0x0F=0x%02X  0x75=0x%02X  0x00=0x%02X）\n",
               addr, st, tdk, bosch);
    }
    return imu;
}

// 測り始める設定
static bool start(const Imu& imu) {
    uint8_t a = imu.addr;
    switch (imu.kind) {
        case Kind::St:      // 104Hz、±2g、±250°/s
            return write_reg(a, 0x12, 0x44) && write_reg(a, 0x10, 0x40) && write_reg(a, 0x11, 0x40);
        case Kind::Icm42: { // 加速度とジャイロを動かす（±16g、±2000°/s のまま）
            bool ok = write_reg(a, 0x4E, 0x0F);
            sleep_ms(50);
            return ok;
        }
        case Kind::Bmi160: { // 加速度とジャイロを動かす（±2g、±2000°/s のまま）
            bool ok = write_reg(a, 0x7E, 0x11);
            sleep_ms(5);
            ok = ok && write_reg(a, 0x7E, 0x15);
            sleep_ms(100);
            return ok;
        }
        case Kind::Mpu: {   // スリープ解除、±2g、±250°/s
            bool ok = write_reg(a, 0x6B, 0x00) && write_reg(a, 0x1C, 0x00) && write_reg(a, 0x1B, 0x00);
            sleep_ms(100);
            return ok;
        }
        default:
            return false;
    }
}

// 加速度 [g] と角速度 [°/s] を読む
static bool read_imu(const Imu& imu, float acc[3], float gyro[3]) {
    uint8_t d[14];
    switch (imu.kind) {
        case Kind::St:
            if (!read_regs(imu.addr, 0x22, d, 12)) return false;
            for (int i = 0; i < 3; i++) {
                gyro[i] = le16(&d[i * 2]) * 0.00875f;
                acc[i] = le16(&d[6 + i * 2]) * 0.000061f;
            }
            return true;
        case Kind::Icm42:
            if (!read_regs(imu.addr, 0x1F, d, 12)) return false;
            for (int i = 0; i < 3; i++) {
                acc[i] = be16(&d[i * 2]) / 2048.0f;
                gyro[i] = be16(&d[6 + i * 2]) / 16.4f;
            }
            return true;
        case Kind::Bmi160:
            if (!read_regs(imu.addr, 0x0C, d, 12)) return false;
            for (int i = 0; i < 3; i++) {
                gyro[i] = le16(&d[i * 2]) / 16.4f;
                acc[i] = le16(&d[6 + i * 2]) / 16384.0f;
            }
            return true;
        case Kind::Mpu:
            if (!read_regs(imu.addr, 0x3B, d, 14)) return false;
            for (int i = 0; i < 3; i++) {
                acc[i] = be16(&d[i * 2]) / 16384.0f;
                gyro[i] = be16(&d[8 + i * 2]) / 131.0f;
            }
            return true;
        default:
            return false;
    }
}

int main() {
    gpio_init(CS_PIN);              // はじめに CS を 3.3V にして、I2C で話させる
    gpio_set_dir(CS_PIN, GPIO_OUT);
    gpio_put(CS_PIN, 1);

    stdio_init_all();
    while (!stdio_usb_connected()) sleep_ms(100);   // PC の画面がつながるまで待つ
    sleep_ms(500);

    i2c_init(i2c0, 100 * 1000);
    gpio_set_function(SDA_PIN, GPIO_FUNC_I2C);
    gpio_set_function(SCL_PIN, GPIO_FUNC_I2C);
    gpio_pull_up(SDA_PIN);
    gpio_pull_up(SCL_PIN);

    // 1. 見分ける（見つかるまで1秒ごとにくり返す）
    Imu imu;
    while (true) {
        printf("I2C をさがしています…\n");
        for (uint8_t addr = 0x08; addr < 0x78; addr++) {
            if (!answers(addr)) continue;
            printf("  0x%02X に返事あり\n", addr);
            Imu found = identify(addr);
            if (found.name != nullptr) {
                printf("  → %s\n", found.name);
                if (found.kind != Kind::NoData && imu.name == nullptr) imu = found;
            }
        }
        if (imu.name != nullptr) break;
        printf("読める IMU が見つかりません。線を確かめてください\n\n");
        sleep_ms(1000);
    }

    // 2. 測る
    if (!start(imu)) {
        printf("設定を書きこめませんでした\n");
        return 0;
    }
    printf("\n%s（0x%02X）を読みます。板を傾けたり回したりしてください\n", imu.name, imu.addr);
    printf("止めて平らに置くと、加速度の z がだいたい 1.00 か -1.00 になります\n\n");

    while (true) {
        float acc[3], gyro[3];
        if (read_imu(imu, acc, gyro)) {
            printf("加速度 x=%+5.2f y=%+5.2f z=%+5.2f g   角速度 x=%+7.1f y=%+7.1f z=%+7.1f °/s\n",
                   acc[0], acc[1], acc[2], gyro[0], gyro[1], gyro[2]);
        } else {
            printf("読めませんでした\n");
        }
        sleep_ms(200);
    }
}
```

6. USB をつなぎ、**Compile → Run (USB)** で書き込む
7. 下の欄の **Serial Monitor** で Port に `/dev/ttyACM0` を選び、**Start Monitoring** を押す（4章）

```text
I2C をさがしています…
  0x6A に返事あり
  → LSM6DS3TR-C か LSM6DSL

LSM6DS3TR-C か LSM6DSL（0x6A）を読みます。板を傾けたり回したりしてください
止めて平らに置くと、加速度の z がだいたい 1.00 か -1.00 になります

加速度 x=+0.01 y=-0.02 z=+1.00 g   角速度 x=   +0.4 y=   -0.3 z=   +0.1 °/s
加速度 x=+0.02 y=-0.01 z=+1.00 g   角速度 x=   +0.5 y=   -0.2 z=   +0.1 °/s
```

`→` の行にチップの名前が出て、板を平らに置いたとき z が 1.00 か -1.00 くらいなら成功です（チップの名前と数は例です。板によって違います）。

- 板を立てると、x か y が ±1.00 くらいに変わる。下を向いた軸に、重力（1g）がかかるため
- 板を回している間だけ、角速度が大きくなる。止めると 0 の近くに戻る（少しずれているのはふつう）
- 板を振ると、加速度が 1 より大きくなる

| 出たもの | 原因と直し方 |
| --- | --- |
| 何も出ない | プログラムは、Serial Monitor がつながるまで待っている。Port を選び直して **Start Monitoring** を押す |
| `返事あり` が1つもなく、`読める IMU が見つかりません` がくり返し出る | SDA（6番）と SCL（7番）の入れ違い、3V3・GND・SDO（8番）・CS（9番）を確かめる。板のピンのはんだ付けも見る（2章） |
| `知らないチップ（0x0F=… 0x75=… 0x00=…）` | このプログラムが知らないチップ。3つの値をメモして、チップの名前をデータシートで調べる |
| `（…まだ読めない）` の付いた名前 | 名前はわかったが、このプログラムには読み方がないチップ。そのチップの読み方を足す |
| `0x68 に返事あり` で `→ MPU-6050` | GY-521 のとき。11章と同じチップ |

| プログラムの所 | すること |
| --- | --- |
| `answers()` | 0x08〜0x77 の住所に1バイト読みにいき、返事がある住所を探す |
| `identify()` | 住所ごとに、ST・TDK・Bosch の3つの会社の WHO_AM_I（名前の番号が入ったレジスタ。0x0F・0x75・0x00）を読み、値からチップを見分ける |
| `start()` | チップに合わせて、測り始める設定を書く。ST の LSM6 の仲間は、1秒に104回・±2g・±250°/s |
| `read_imu()` | 加速度と角速度をまとめて読み、g と °/s にする。会社によって、加速度と角速度のどちらが先か、2バイトのどちらが先かが違う |

第1段の `imu.h`（次の節）は MPU-6050 用です。GY-521 でない板を首輪に使うときは、ここで出たチップの名前に合わせて、`imu.h` の設定と読み方を書き直します。

## 第1段: 生データを microSD に記録する

### プロジェクトを作る

1. VS Code の左のピコのアイコンを押し、**New C/C++ Project** を押す（4章）
2. 付録H の「プロジェクトを作る」と同じに設定する。ただし Name は `cowlog` にする（`~/dev/cowlog` ができる）
3. **Create** を押し、左に `cowlog.cpp` と `CMakeLists.txt` が出れば成功
4. VS Code のターミナルで、SD カードのライブラリ [no-OS-FatFS](https://github.com/carlk3/no-OS-FatFS-SD-SDIO-SPI-RPi-Pico) をプロジェクトの中にダウンロードする

```bash
cd ~/dev/cowlog
git clone --depth 1 --branch v3.6.2 https://github.com/carlk3/no-OS-FatFS-SD-SDIO-SPI-RPi-Pico.git sdcard
```

`ls sdcard/src` で `CMakeLists.txt` が見えれば成功です。

5. `CMakeLists.txt` を3か所変える（`add_executable` に `hw_config.c`、その上に1行、`target_link_libraries` に3つ）

```cmake
add_subdirectory(sdcard/src)

add_executable(cowlog cowlog.cpp hw_config.c)

target_link_libraries(cowlog
        pico_stdlib
        hardware_i2c
        hardware_adc
        no-OS-FatFS-SD-SDIO-SPI-RPi-Pico)
```

| 変えたところ | 意味 |
| --- | --- |
| `add_subdirectory(sdcard/src)` | ライブラリの `CMakeLists.txt` を読んで、いっしょにビルドする |
| `hw_config.c` | microSD をどのピンにつないだかを、ライブラリに教えるファイル（このあと作る） |
| `hardware_i2c` | MPU-6050 と話す I2C（10章） |
| `hardware_adc` | 電池の電圧を測る（8章） |
| `no-OS-FatFS-SD-SDIO-SPI-RPi-Pico` | SD カードに、PC で読めるファイルを書く |

6. 同じフォルダに `imu.h` と `hw_config.c` を作る（中身は次の節）

| できるファイル | いつ・何 |
| --- | --- |
| `cowlog.cpp` | Create のとき。この段のプログラムを書く所 |
| `imu.h` | 自分で作る。MPU-6050 を 25Hz で測らせ、まとめて読む |
| `hw_config.c` | 自分で作る。microSD のつなぎ方 |
| `sdcard/` | git clone のとき。SD カードのライブラリ |
| `build/cowlog.uf2` | Compile のとき。ピコに書き込むファイル |

### IMU をつなぐ

![首輪の配線（第1段）](images/collar-wiring.svg)

![首輪の回路図（第1段）](images/collar-sch.svg)

![動画: 首輪の部品を1つずつつなぎ、つなぐたびに確かめる](videos/collar-wiring.mp4)

| GY-521 | ピコ | ピンの番号 |
| --- | --- | --- |
| VCC | ＋ の列（3V3(OUT)） | 36番から |
| GND | − の列（GND） | 38番から |
| SCL | GP5 | 7番 |
| SDA | GP4 | 6番 |

3.3V と GND は3つの部品（GY-521・microSD・電池）で使うので、先に 36番（3V3）からブレッドボードの ＋ の列へ、38番（GND）から − の列へ1本ずつ引き、部品の VCC・GND はその列に差します。SCL・SDA は11章と同じです。XDA・XCL・AD0・INT はつなぎません。

`imu.h` は、11章の `mpu6050.h` と違い、MPU-6050 の中の **FIFO**（1024 バイトの入れ物）に 25Hz で測った値をためさせて、ピコがあとでまとめて読みます。ピコが SD カードに書いている間（長いと 0.1秒以上かかる）も、測る間隔がずれません。

```cpp
#pragma once
// MPU-6050 を 25Hz で測らせ、センサーの中の FIFO（1024 バイトの入れ物）にためて、まとめて読む
#include <cstdint>
#include "pico/stdlib.h"
#include "hardware/i2c.h"

constexpr uint IMU_SDA = 4;          // GP4（6番）
constexpr uint IMU_SCL = 5;          // GP5（7番）
constexpr uint8_t IMU_ADDR = 0x68;   // AD0 をつながないときのアドレス
constexpr int IMU_HZ = 25;           // 1秒に25回
constexpr float ACC_LSB = 8192.0f;   // ±4g のとき、8192 が 1g
constexpr float GYRO_LSB = 65.5f;    // ±500°/s のとき、65.5 が 1°/s

struct Sample {
    int16_t a[3];   // 加速度 x y z（生の数）
    int16_t g[3];   // 角速度 x y z（生の数。gyro を使わないときは 0）
};

inline bool imu_gyro = true;         // 角速度も FIFO に入れるか

inline bool imu_write(uint8_t reg, uint8_t v) {
    uint8_t b[2] = {reg, v};
    return i2c_write_blocking(i2c0, IMU_ADDR, b, 2, false) == 2;
}

inline bool imu_read(uint8_t reg, uint8_t* d, size_t n) {
    if (i2c_write_blocking(i2c0, IMU_ADDR, &reg, 1, true) != 1) return false;
    return i2c_read_blocking(i2c0, IMU_ADDR, d, n, false) == (int)n;
}

// 1つ分のバイト数（加速度だけなら6、角速度も入れると12）
inline int imu_bytes() { return imu_gyro ? 12 : 6; }

// FIFO を空にして、ため直す
inline void imu_fifo_reset() {
    imu_write(0x6A, 0x04);           // USER_CTRL: FIFO_RESET
    imu_write(0x6A, 0x40);           // USER_CTRL: FIFO_EN
}

// 始める。gyro = false なら角速度は止める（電池が長くもつ）
inline bool imu_begin(bool gyro) {
    imu_gyro = gyro;
    i2c_init(i2c0, 400 * 1000);
    gpio_set_function(IMU_SDA, GPIO_FUNC_I2C);
    gpio_set_function(IMU_SCL, GPIO_FUNC_I2C);
    gpio_pull_up(IMU_SDA);
    gpio_pull_up(IMU_SCL);
    uint8_t id = 0;
    if (!imu_read(0x75, &id, 1) || id != 0x68) return false;   // WHO_AM_I
    imu_write(0x6B, 0x80);           // PWR_MGMT_1: やり直し
    sleep_ms(100);
    imu_write(0x6B, gyro ? 0x01 : 0x00);   // 起こす。時計は、角速度を使うならジャイロ X、使わないなら中の時計
    imu_write(0x6C, gyro ? 0x00 : 0x07);   // PWR_MGMT_2: 角速度を使わないなら、3軸とも止める
    imu_write(0x1A, 0x05);           // CONFIG: 10Hz より速い揺れを落とす（25Hz で測るため）
    imu_write(0x19, 39);             // SMPLRT_DIV: 1000 ÷ (1 + 39) = 25Hz
    imu_write(0x1C, 0x08);           // ACCEL_CONFIG: ±4g（頭を振ったときにふり切れない）
    imu_write(0x1B, 0x08);           // GYRO_CONFIG: ±500°/s
    imu_write(0x23, gyro ? 0x78 : 0x08);   // FIFO_EN: 加速度（と角速度）を FIFO に入れる
    imu_fifo_reset();
    return true;
}

// FIFO にたまった分を読む。読めた数を返す。あふれていたら overflow = true にして、ため直す
inline int imu_read_fifo(Sample* out, int max, bool& overflow) {
    overflow = false;
    uint8_t st = 0, c[2];
    imu_read(0x3A, &st, 1);          // INT_STATUS（読むと消える）
    if (!imu_read(0x72, c, 2)) return 0;   // FIFO_COUNT
    int count = (c[0] << 8) | c[1];
    if ((st & 0x10) || count >= 1024) {    // あふれた: 古い分が消えている
        overflow = true;
        imu_fifo_reset();
        return 0;
    }
    int n = count / imu_bytes();
    if (n > max) n = max;
    for (int k = 0; k < n; k++) {
        uint8_t d[12];
        if (!imu_read(0x74, d, imu_bytes())) return k;   // FIFO_R_W: 同じ番地から続けて読むと、次々に出てくる
        for (int i = 0; i < 3; i++) {
            out[k].a[i] = (int16_t)((d[i * 2] << 8) | d[i * 2 + 1]);
            out[k].g[i] = imu_gyro ? (int16_t)((d[6 + i * 2] << 8) | d[7 + i * 2]) : 0;
        }
    }
    return n;
}
```

| 設定 | 意味 |
| --- | --- |
| `0x19` に 39 | 1秒に 1000 ÷ 40 = 25回測る |
| `0x1A` に 5 | 10Hz より速い揺れを落とす。25Hz で測るとき、速い揺れが遅い揺れに化けないように |
| `0x1C` に 0x08 | ±4g。牛が頭を振ったり柵に当たったりしても、ふり切れにくい（11章の ±2g より広い） |
| `0x23` に 0x78 | 加速度と角速度を FIFO に入れる。1回分は 12バイトで、約 3.4秒分ためられる |
| `imu_read_fifo()` | たまった分を古い順に読む。読むのが遅れてあふれたら、ため直して `overflow` を true にする |

`cowlog.cpp` の中身を次のプログラムにして、**Compile → Run (USB)** で書き込みます。初めての Compile は、SD カードのライブラリもビルドするので少し長くかかります。

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "imu.h"

Sample s[100];

int main() {
    stdio_init_all();
    sleep_ms(3000);                    // Serial Monitor がつながるのを待つ
    while (!imu_begin(true)) {
        printf("MPU-6050 が見つからない\n");
        sleep_ms(1000);
    }
    printf("MPU-6050 が見つかった\n");
    while (true) {
        sleep_ms(1000);
        bool over;
        int n = imu_read_fifo(s, 100, over);
        if (n == 0) {
            printf("FIFO が空%s\n", over ? "（あふれた）" : "");
            continue;
        }
        const Sample& v = s[n - 1];    // いちばん新しい1つ
        printf("1秒で %d 回  加速度[g] x=%+.2f y=%+.2f z=%+.2f  角速度[°/s] x=%+6.1f y=%+6.1f z=%+6.1f\n", n,
               v.a[0] / ACC_LSB, v.a[1] / ACC_LSB, v.a[2] / ACC_LSB,
               v.g[0] / GYRO_LSB, v.g[1] / GYRO_LSB, v.g[2] / GYRO_LSB);
    }
}
```

```text
MPU-6050 が見つかった
1秒で 25 回  加速度[g] x=+0.02 y=-0.01 z=+1.00  角速度[°/s] x=  -1.4 y=  +0.7 z=  +0.2
1秒で 25 回  加速度[g] x=+0.02 y=-0.02 z=+1.01  角速度[°/s] x=  -1.3 y=  +0.8 z=  +0.2
```

`1秒で 25 回` と出て、机に置いたとき z が 1.00 くらいなら成功です（数は例です）。傾けると x・y・z が変わります。

| 出たもの | 原因と直し方 |
| --- | --- |
| `MPU-6050 が見つからない` がくり返し出る | SDA（6番）と SCL（7番）の入れ違い、VCC・GND を確かめる。ピコの足がブレッドボードの奥まで入っているかも見る（実際にあった例） |
| `1秒で 24 回` や `26 回` がときどき出る | 正常。読む時刻と測る時刻が少しずれるため |
| `FIFO が空` | MPU-6050 が測っていない。USB を抜いて差し直す |

### microSD をつなぐ

| microSD のモジュール | ピコ | ピンの番号 |
| --- | --- | --- |
| 3V3（VCC） | ＋ の列（3V3(OUT)） | 36番から |
| GND | − の列（GND） | 38番から |
| MISO（DO） | GP16 | 21番 |
| CS | GP17 | 22番 |
| SCK（CLK） | GP18 | 24番 |
| MOSI（DI） | GP19 | 25番 |

- モジュールの印字は、物によって `DO`・`DI`・`CLK` のように書いてあります。表の（ ）の名前です
- 3V3 と GND は、IMU と同じく ＋ と − の列に差します
- microSD カードは、PC で **FAT32**（32GB 以下）か **exFAT** にしておきます。買ったままなら、たいていそうなっています

`hw_config.c` を次の中身で作ります。

```c
// microSD のつなぎ方（SD カードのライブラリが読む）
#include "hw_config.h"

static spi_t spi = {
    .hw_inst = spi0,                 // GP16〜GP19 は SPI0
    .miso_gpio = 16,                 // GP16（21番）← モジュールの MISO
    .mosi_gpio = 19,                 // GP19（25番）→ モジュールの MOSI
    .sck_gpio = 18,                  // GP18（24番）→ モジュールの SCK
    .baud_rate = 12 * 1000 * 1000,   // 12MHz（線が長いと、速くすると失敗しやすい）
};

static sd_spi_if_t spi_if = {
    .spi = &spi,
    .ss_gpio = 17,                   // GP17（22番）→ モジュールの CS
};

static sd_card_t sd_card = {
    .type = SD_IF_SPI,
    .spi_if_p = &spi_if,
};

size_t sd_get_num() { return 1; }

sd_card_t *sd_get_by_num(size_t num) {
    return num == 0 ? &sd_card : NULL;
}
```

`cowlog.cpp` の中身を次のプログラムにして書き込みます。

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "ff.h"
#include "f_util.h"

int main() {
    stdio_init_all();
    sleep_ms(3000);
    FATFS fs;
    FRESULT fr = f_mount(&fs, "", 1);              // カードを読めるようにする
    printf("f_mount: %s\n", FRESULT_str(fr));
    if (fr == FR_OK) {
        FIL f;
        f_open(&f, "TEST.TXT", FA_WRITE | FA_CREATE_ALWAYS);
        f_printf(&f, "moo %u\n", (unsigned)to_ms_since_boot(get_absolute_time()));
        f_close(&f);                               // 書いて閉じる
        char line[40] = "";
        f_open(&f, "TEST.TXT", FA_READ);
        f_gets(line, sizeof line, &f);             // 読み戻す
        f_close(&f);
        printf("TEST.TXT: %s", line);
        DWORD clusters;
        FATFS* p;
        f_getfree("", &clusters, &p);
        printf("空き: %lu MB\n", (unsigned long)(clusters * p->csize / 2048));
    }
    while (true) sleep_ms(1000);
}
```

```text
f_mount: Succeeded
TEST.TXT: moo 3012
空き: 30436 MB
```

`Succeeded` と、書いた `moo` が読み戻せれば成功です。

| 出たもの | 原因と直し方 |
| --- | --- |
| `f_mount: The physical drive cannot work` | カードが奥まで入っていないか、MISO・MOSI・SCK・CS の線。MISO と MOSI の入れ違いが多い |
| `f_mount: There is no valid FAT volume` | カードが FAT32 か exFAT になっていない。PC で初期化する |
| 何も出ず、止まって見える | 線が長すぎる。`hw_config.c` の `baud_rate` を `4 * 1000 * 1000` にして試す |

### 電池をつなぐ

| 部品 | つなぐ所 |
| --- | --- |
| 電池ボックスの ＋（赤） | ダイオード 1N5819 の帯のない側 |
| 1N5819 の帯の側 | VSYS（39番） |
| 電池ボックスの −（黒） | − の列（38番の GND） |
| 100kΩ（1本目） | 電池の ＋ と GP26（31番）の間 |
| 100kΩ（2本目）と 0.1µF | GP26（31番）と GND の間 |

- 1N5819 は、USB をつないだままでも、USB の 5V と電池がぶつからないようにします（付録H と同じ）
- 電池の電圧（新しい単3 リチウム 3本で約 5.4V）は、ピコの ADC の上限 3.3V より高いので、100kΩ 2本で半分にして GP26 で測ります。プログラムで2倍に戻します
- ピコ互換のボードでは、17章の GP29（VSYS の 3分の1）がないことがあるので、GP26 を使います

### 記録するプログラム

`cowlog.cpp` の中身を次のプログラムにして書き込みます。

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "hardware/adc.h"
#include "ff.h"
#include "f_util.h"
#include "imu.h"

const int COW = 1;                     // 牛の番号（ファイルの1行目に書く）
constexpr uint LED = 25;               // ボードの LED
constexpr uint BAT = 26;               // GP26（31番）: 電池の電圧の半分

FATFS fs;
FIL file;
Sample s[200];
char buf[4096 + 512];                  // SD に書く前にためる所
int used = 0;

float battery_v() {
    adc_select_input(0);               // GP26 = ADC0
    uint32_t sum = 0;
    for (int i = 0; i < 16; i++) sum += adc_read();
    return sum / 16.0f * 3.3f / 4095 * 2;   // 100kΩ 2本で半分にしてあるので、2倍に戻す
}

// 続けられないとき: LED を速く点滅させ続ける
void fail(const char* why) {
    while (true) {
        printf("止まった: %s\n", why);
        for (int i = 0; i < 10; i++) {
            gpio_put(LED, 1);
            sleep_ms(100);
            gpio_put(LED, 0);
            sleep_ms(100);
        }
    }
}

// まだない名前（LOG001.CSV、LOG002.CSV …）で新しいファイルを作る
bool open_new_file(char* name) {
    for (int i = 1; i <= 999; i++) {
        snprintf(name, 16, "LOG%03d.CSV", i);
        FILINFO info;
        if (f_stat(name, &info) == FR_NO_FILE) return f_open(&file, name, FA_WRITE | FA_CREATE_NEW) == FR_OK;
    }
    return false;
}

void write_buf() {
    UINT done;
    f_write(&file, buf, used, &done);
    used = 0;
}

int main() {
    stdio_init_all();
    gpio_init(LED);
    gpio_set_dir(LED, GPIO_OUT);
    adc_init();
    adc_gpio_init(BAT);
    sleep_ms(3000);
    if (!imu_begin(true)) fail("MPU-6050 が見つからない");
    if (f_mount(&fs, "", 1) != FR_OK) fail("microSD が読めない");
    char name[16];
    if (!open_new_file(name)) fail("ファイルを作れない");
    f_printf(&file, "# cow=%d hz=%d acc=4g gyro=500dps\n", COW, IMU_HZ);
    f_printf(&file, "ms,ax,ay,az,gx,gy,gz\n");
    f_sync(&file);
    printf("記録を始めた: %s\n", name);

    uint32_t rows = 0, lost = 0, last_sync = 0, last_status = 0;
    while (true) {
        sleep_ms(200);
        uint32_t now = to_ms_since_boot(get_absolute_time());
        bool over;
        int n = imu_read_fifo(s, 200, over);
        if (over) lost++;
        for (int k = 0; k < n; k++) {
            uint32_t t = now - (n - 1 - k) * (1000 / IMU_HZ);   // 古い順に、40ms ずつさかのぼった時刻
            used += snprintf(buf + used, sizeof buf - used, "%lu,%.3f,%.3f,%.3f,%.1f,%.1f,%.1f\n", (unsigned long)t,
                             s[k].a[0] / ACC_LSB, s[k].a[1] / ACC_LSB, s[k].a[2] / ACC_LSB,
                             s[k].g[0] / GYRO_LSB, s[k].g[1] / GYRO_LSB, s[k].g[2] / GYRO_LSB);
            rows++;
            if (used > 4096) write_buf();
        }
        if (now - last_sync >= 30000) {     // 30秒ごとに、カードに書き切る
            write_buf();
            f_sync(&file);
            last_sync = now;
        }
        if (now - last_status >= 10000) {   // 10秒ごとに、ようすを出して LED を1回光らせる
            printf("%s  %lu 行  電池 %.2fV  あふれ %lu 回\n", name, (unsigned long)rows, battery_v(), (unsigned long)lost);
            gpio_put(LED, 1);
            sleep_ms(20);
            gpio_put(LED, 0);
            last_status = now;
        }
    }
}
```

| 所 | 意味 |
| --- | --- |
| `COW` | 牛の番号。ファイルの1行目に書かれる。首輪ごとに変える |
| `open_new_file()` | 電源を入れるたびに、まだない名前で新しいファイルを作る（`LOG001.CSV`、`LOG002.CSV` …） |
| `now - (n - 1 - k) * (1000 / IMU_HZ)` | FIFO の中の古い値ほど、40ms ずつ前の時刻にする。時刻は電源を入れてからのミリ秒 |
| `buf` と `write_buf()` | 4KB たまるまで SD に書かない。小さく何回も書くより速く、電気も少ない |
| `f_sync()` | 30秒ごとに、カードに書き切る。電池が切れても、失うのは最後の30秒まで |
| `fail()` | IMU か SD がだめなら、LED を速く点滅させ続ける。牛舎で PC がなくてもわかる |

```text
記録を始めた: LOG001.CSV
LOG001.CSV  250 行  電池 5.21V  あふれ 0 回
LOG001.CSV  500 行  電池 5.21V  あふれ 0 回
```

`250 行` が10秒ごとに 250 ずつ増え、`あふれ 0 回` のままなら成功です。電池の電圧は、1N5819 の手前（電池の側）で測るので、USB をつないでいても電池の電圧が出ます。電池ボックスのスイッチが切れていると、0V 近くが出ます。

| ボードの LED | 意味 |
| --- | --- |
| 10秒に1回、短く光る | 記録している |
| 速く点滅し続ける | IMU か microSD が読めない。USB をつないで Serial Monitor の `止まった: …` を見る |
| 光らない | 電池が切れた・スイッチが切れている |

できるファイルは、カードの一番上に `LOG001.CSV` のような名前で入ります。中身は次の形です。1日で約 100MB になります。

```text
# cow=1 hz=25 acc=4g gyro=500dps
ms,ax,ay,az,gx,gy,gz
3240,0.021,-0.012,1.004,-1.4,0.7,0.2
3280,0.020,-0.014,1.003,-1.3,0.8,0.2
```

| 列 | 中身 |
| --- | --- |
| `ms` | 電源を入れてからのミリ秒 |
| `ax` `ay` `az` | 加速度（g）。止まっていても、下向きに 1g（重力）が出る |
| `gx` `gy` `gz` | 角速度（°/s）。回る速さ |

### PC で記録を見る

電池で記録したら、スイッチを切って microSD を PC に差し、ファイルをコピーします。グラフを出すために、matplotlib（グラフを描く Python のライブラリ）を入れます。

```bash
sudo apt install python3-matplotlib
```

```python
# view_log.py  ― 使い方: python3 view_log.py LOG001.CSV
# 首輪の記録をグラフにして、箱を裏返した時刻（動画と合わせる印）を出す
import csv
import sys

import matplotlib.pyplot as plt


def load(path):
    t, a = [], [[], [], []]
    with open(path) as f:
        rows = csv.reader(line for line in f if not line.startswith("#"))
        next(rows)                                  # ms,ax,ay,az,gx,gy,gz の行
        for r in rows:
            t.append(int(r[0]) / 1000)              # ms → 秒
            for i in range(3):
                a[i].append(float(r[1 + i]))
    return t, a


def flips(t, a):
    """どれかの軸が +0.7g より上と −0.7g より下を、2秒以内に行き来した時刻（裏返した・戻した）"""
    found = []
    for i, ax in enumerate(a):
        last = {1: -99.0, -1: -99.0}
        prev = 0
        for k in range(len(ax)):
            near = ax[max(0, k - 2):k + 3]          # 前後0.1秒の平均で、小さな揺れを消す
            v = sum(near) / len(near)
            s = 1 if v > 0.7 else -1 if v < -0.7 else 0
            if s == 0:
                continue
            if prev and s != prev and t[k] - last[prev] < 2:
                found.append((t[k], "xyz"[i]))
            last[s] = t[k]
            prev = s
    return sorted(found)


t, a = load(sys.argv[1])
print(f"{len(t)} 行  {t[0]:.1f}〜{t[-1]:.1f} 秒（{(t[-1] - t[0]) / 60:.1f} 分）")
print("箱を裏返した・戻した時刻:", "  ".join(f"{s:.2f} 秒（{ax}）" for s, ax in flips(t, a)[:6]) or "見つからない")

fig, axes = plt.subplots(2, 1, sharex=True, figsize=(12, 6))
for i, name in enumerate("xyz"):
    axes[0].plot(t, a[i], lw=0.7, label=f"a{name}")
mag = [(x * x + y * y + z * z) ** 0.5 for x, y, z in zip(*a)]
axes[1].plot(t, mag, lw=0.7, color="k", label="|a|")
axes[0].set_ylabel("g")
axes[1].set_ylabel("g")
axes[1].set_xlabel("s")
axes[0].legend(loc="upper right")
axes[1].legend(loc="upper right")
plt.tight_layout()
plt.show()
```

```bash
python3 view_log.py LOG001.CSV
```

```text
8250 行  3.0〜333.0 秒（5.5 分）
箱を裏返した・戻した時刻: 10.12 秒（z）  13.12 秒（z）  16.12 秒（z）  19.12 秒（z）  22.12 秒（z）  25.12 秒（z）
```

窓が開き、上に x・y・z の加速度、下に加速度の大きさのグラフが出ます。箱を裏返した時刻は、次の「動画と合わせる」で使います。

## 首輪を外のものから守る

牛の首は、ベランダより厳しい所です。部品を守る作り方と、IMU が牛の動きを正しく測れるようにする作り方を、まとめて書きます。

### 外からのものと守り方

| 外からのもの | 首輪で起きること | 守り方 |
| --- | --- | --- |
| 雨・高圧洗浄の水・水槽に首を入れる | 中に水が入り、ショートやさび | IP67 のケース。穴は通気ベントの1つだけ（線もスイッチも外に出さない） |
| 朝晩の温度の差 | 中で水滴になり（結露）、基板がぬれる | 通気ベントで中と外の気圧をそろえる。乾燥剤。基板に防湿コーティング |
| アンモニア（ふん尿）・汗 | 足やはんだがさびる、端子が黒くなる | ねじはステンレス。基板に防湿コーティング |
| 柵・スタンチョン・ほかの牛にぶつかる | 箱が割れる、部品が外れる | 箱は首の上（柵が当たりにくい所）。基板はねじで止め、部品ははんだ付け |
| 牛がなめる・かむ | 線やアンテナをかみ切る、小さな部品を飲み込む | 外に何も出さない（アンテナも中）。丸い頭のねじ |
| 夏の直射日光 | 中が 60℃をこえ、電池・microSD がいたむ | 白か透明の箱。PLA の3D プリントは使わない（55℃くらいで柔らかくなる） |
| 冬の寒さ | アルカリ電池は電圧が落ちて止まる | リチウム乾電池 |
| ガタつき | 牛の動きでない揺れが記録に入る | 箱を首輪にボルトで固く止め、中の物も動かないようにする（下の「IMU を正しく測らせる」） |

- **通気ベント**は、水を通さず空気だけを通す膜の付いたねじです。ケースを密閉すると、日なたで温まって中の空気がふくらみ、冷えるとちぢんで、パッキンのすき間から水を吸い込みます。ベントがあると気圧がそろうので、吸い込みません
- **防湿コーティング**は、基板の表に塗る、うすい透明の膜です。microSD の口・ピンソケット・電池の端子・RAK3172 のアンテナの口には塗りません（電気が通らなくなる）。マスキングテープでふさいでから塗ります

### ケースの中の並び

![ケースの中の並び（上から見た図と横から見た図）](images/collar-case.svg)

| 段 | 入れる物 | 止め方 |
| --- | --- | --- |
| 底 | 単3×3本の電池ボックス | 両面テープと、すき間にスポンジ。手で振ってもカタカタ鳴らないこと |
| 中 | ユニバーサル基板（ピコ・GY-521・microSD・第2段の RAK3172） | M3 のスペーサー4本で箱の底のねじ穴に止める |
| ふたの裏 | 920MHz のアンテナ（第2段） | 両面テープ。電池と金属から 1cm 以上はなす |
| 電池と基板の間 | 乾燥剤 5g（60×50mm の小袋） | 平らに差し込む。はしが基板の外に出るので、つまんで出せる。ふたを開けるたびに新しくする |
| 横（下向きの面） | 通気ベント | 箱に 12mm の穴をあけて、ナットで締める。雨が当たらない下向きの面に |

### IMU を正しく測らせる

- **GY-521 は基板にじかにはんだ付けし、基板はスペーサーで箱に固く止めます**。スポンジの上に置くと、スポンジが揺れをやわらげたり、勝手に揺れたりして、噛む動きのような小さな揺れが正しく測れません
- **向きをそろえます**。どの首輪でも、GY-521 の x の矢印が牛の前（頭の方）、z が上になるように付けます。箱の外に「前」の矢印を書いておきます。向きが首輪ごとに違うと、同じモデルが使えません
- **首輪は、首と首輪の間に手のひらが平らに入るくらいに締めます**。ゆるいと箱が回って揺れが入り、きついと牛が痛がります
- **おもり（0.5kg くらい）を首輪の真下に付けます**。首を振っても、箱が首の上から横に回りません。鉛は使いません（牛がなめると中毒になる）

### 組み立て

1. 机の上のブレッドボードで、第1段の記録が動くことを確かめる（上の「記録するプログラム」）
2. ユニバーサル基板に、ピコ用のピンソケット2本・GY-521・microSD のモジュール・1N5819・100kΩ 2本・0.1µF をはんだ付けし、ブレッドボードと同じにつなぐ（7章）
3. ピコを差して、もう一度記録が動くことを確かめる
4. microSD の口・ピンソケット・電池の端子をマスキングテープでふさぎ、基板に防湿コーティングを塗る。1日乾かす
5. 箱の下向きの面に 12mm の穴をあけ、通気ベントを付ける。首輪に止める 4mm の穴を2つあける（底の真ん中の線の上）
6. 箱の底に電池ボックスを両面テープで貼り、基板をスペーサーで止める。乾燥剤を電池と基板の間に平らに差し込む
7. 電池を入れてスイッチを入れ、LED が10秒に1回光るのを見てから、ふたをする。ふたのねじは、対角に少しずつ締める（パッキンが均等につぶれる）
8. 箱とおもりを、ステンレスのボルト・大きいワッシャー・ナイロンナットで首輪に止める

### 水と衝撃を確かめる

牛に付ける前に、次の2つを確かめます。

| 試すこと | やり方 | 成功 |
| --- | --- | --- |
| 水 | 電池を抜き、ティッシュを1枚入れてふたをする。バケツの水に 30分沈める（重しをのせる） | 外をふいてから開けて、ティッシュがぬれていない |
| 衝撃 | 記録しながら、1m の高さから土の上に3回落とす | LED が10秒に1回光り続ける。あとで PC で見て、記録が止まっていない |

## 牛に付けて動画と合わせる

### 牛に付ける

牛に付ける前に、牧場の人（牛を管理している人）の了解をとります。人に慣れた、おとなしい牛から始めます。

1. 動画を撮り始めてから、首輪の電源を入れる（LED が10秒に1回光る）
2. カメラの前で、**箱を裏返して3秒、戻して3秒** を3回する（動画と記録を合わせる印）
3. 首輪を、**耳のすぐうしろ**（首の頭に近い所）に付ける。箱は首の上で少し左、おもりは真下
4. 首と首輪の間に、手のひらが平らに入るか確かめる
5. 最初の日は、1〜2時間ごとに見る。箱が横に回っていないか、首の毛や皮がすれていないか、ほかの牛がいじっていないか

| 見回りで見つけたこと | 直し方 |
| --- | --- |
| 箱が横に回っている | おもりが軽いか、首輪がゆるい。おもりを重くするか、穴1つ分締める |
| 首の毛がすれている | 首輪がきつい。穴1つ分ゆるめる |

### 動画を撮る

- スマホを三脚に立て、首輪を付けた牛の頭が見える所に置く。充電しながら、1本の動画で続けて撮る（2〜3時間）。途中で止めると、合わせる印がなくなります
- 画質は 720p でよい（ファイルが小さくなる）
- 牛が見えなくなる時間は、正解を付けずに飛ばします

### 正解を付ける

動画を、時刻が出るプレーヤー（VLC など）で見ながら、`labels.csv` に「始め,終わり,行動」を1行ずつ書きます。時刻は動画の時刻（分:秒）です。どれかはっきりしない所は書きません。

```text
# 始め,終わり,行動（動画の時刻）
0:30,2:00,rest
2:00,4:00,eat
4:00,5:00,walk
```

| 行動 | 名前 | 見分け方 |
| --- | --- | --- |
| 休息 | `rest` | 立つか横になって、頭も口もほとんど動かない |
| 採食 | `eat` | 頭を飼槽に入れて、えさを口に入れる・かむ |
| 反すう | `rum` | えさを食べていないのに、1秒に1回くらいの同じ速さで口を動かす。1分くらいごとに、のどを食い戻しが上がる |
| 歩行 | `walk` | 歩いている |

第2段の首輪は、この4つの名前のどれかを数えて送ります。名前は、このとおりに書きます。

### 特徴量にする

記録を2秒ずつに切って、16章と同じ8個の特徴量にします。次の `make_features.py` は、Python だけで動きます。

```python
# make_features.py  ― 使い方: python3 make_features.py LOG001.CSV labels.csv 記録の印(秒) 動画の印(分:秒) >> features.csv
# 正解（labels.csv の動画の時刻と行動）の間の記録を2秒ずつに切り、16章と同じ8個の特徴量と行動を1行ずつ出す
import csv
import math
import sys

WIN = 50                                            # 25Hz × 2秒


def seconds(s):
    """'1:02:03'・'2:03'・'123.5' を秒にする"""
    v = 0.0
    for p in s.strip().split(":"):
        v = v * 60 + float(p)
    return v


def load(path):
    rows = []
    with open(path) as f:
        r = csv.reader(line for line in f if not line.startswith("#"))
        next(r)
        for x in r:
            rows.append((int(x[0]) / 1000, float(x[1]), float(x[2]), float(x[3])))
    return rows


def features(w):
    """首輪の features.h と同じ計算: mean_x, mean_y, mean_z, std_x, std_y, std_z, std_mag, diff_mag"""
    xs, ys, zs = [r[1] for r in w], [r[2] for r in w], [r[3] for r in w]
    mag = [math.sqrt(x * x + y * y + z * z) for x, y, z in zip(xs, ys, zs)]

    def mean(a):
        return sum(a) / len(a)

    def std(a, m):
        return math.sqrt(sum((v - m) ** 2 for v in a) / len(a))

    mx, my, mz, mm = mean(xs), mean(ys), mean(zs), mean(mag)
    diff = sum(abs(mag[i] - mag[i - 1]) for i in range(1, len(mag))) / (len(mag) - 1)
    return [mx, my, mz, std(xs, mx), std(ys, my), std(zs, mz), std(mag, mm), diff]


log = load(sys.argv[1])
shift = float(sys.argv[3]) - seconds(sys.argv[4])  # 動画の時刻 + shift = 記録の時刻
count = {}
with open(sys.argv[2]) as f:
    for row in csv.reader(line for line in f if line.strip() and not line.startswith("#")):
        start, end, label = seconds(row[0]) + shift, seconds(row[1]) + shift, row[2].strip()
        part = [r for r in log if start <= r[0] < end]
        for k in range(0, len(part) - WIN + 1, WIN):
            w = part[k:k + WIN]
            if w[-1][0] - w[0][0] > 2.5:            # 途中が抜けている（FIFO があふれた）窓は使わない
                continue
            print(",".join(f"{v:.4f}" for v in features(w)) + "," + label)
            count[label] = count.get(label, 0) + 1
for label, n in sorted(count.items()):
    print(f"{label}: {n} 窓（{n * 2 / 60:.1f} 分）", file=sys.stderr)
```

| 引数 | 中身 |
| --- | --- |
| 1つ目 | 記録のファイル（`LOG001.CSV`） |
| 2つ目 | 正解のファイル（`labels.csv`） |
| 3つ目 | 記録で、最初に箱を裏返した時刻（秒）。`view_log.py` が出した一番前の数 |
| 4つ目 | 動画で、最初に箱を裏返した時刻（分:秒） |

```bash
python3 make_features.py LOG001.CSV labels.csv 10.12 0:07 > features.csv
```

```text
eat: 60 窓（2.0 分）
rest: 44 窓（1.5 分）
walk: 29 窓（1.0 分）
```

`features.csv` には、2秒ごとに「8個の特徴量,行動」の行ができます。16章の `features.csv` と同じ形です。牛や日が変わるときは、`features-cow1-1202.csv` のように別のファイルにしておきます（あとで「学習に使っていない牛」で確かめるため）。

| 出たもの | 原因と直し方 |
| --- | --- |
| 何も出ない | 3つ目と4つ目の時刻がずれていて、正解の時間に記録がない。`view_log.py` の時刻と、動画の時刻を見直す |
| ある行動だけ極端に少ない | その行動の正解が少ない。動画を足して、正解を増やす |

### モデルを作る

ここからは、自分の牛のデータを見て決めます。

1. `view_log.py` のグラフで、行動ごとの違いを見る（例: 反すうは、1秒に1回くらいの小さな波が続く）
2. 16章の `train.py` で、`features.csv` から決定木を作る。`model.h` ができる
3. **学習に使っていない牛・日のデータ**で確かめる（18章）。同じ牛だけで確かめると、ほかの牛で当たらないことに気づけません
4. 8個の特徴量で見分けにくいとき（反すうと採食など）は、特徴量を足す。足すときは、PC の `make_features.py` の `features()` と、首輪の `features.h` を必ず同じ計算にする

できた `model.h` を、第2段の首輪のフォルダに入れます。

## 第2段: 判定して LoRa で基地局へ送る

### 日本の電波の決まり

920MHz 帯の電波は、決まりを守れば免許なしで出せます（特定小電力）。

| 決まり | この付録 |
| --- | --- |
| 技適の付いたモジュールを使う | RAK3172 の日本向け（AS923-1 Japan） |
| 出力は 20mW（13dBm）まで | `LORA_POWER` を `13` |
| 決まったチャンネルの周波数を使う | 924.6MHz（44チャンネル） |
| 1回に送る時間と、1時間の合計に上限がある | 20バイトを拡散率 7 で送ると約 0.06秒。5分に1回なので、1時間で約 0.7秒 |
| 送る前に、ほかの電波がないかを聞く（キャリアセンス） | 下の注意 |

> **注意**: RAK3172 の日本の認証は、LoRaWAN の形（送る前に聞く LBT 付き）で取られています。この付録の P2P（基地局と直接やりとりする形）で送るときに、送る前に聞く働きがあるかは、公式の説明にありません（2026年12月時点。RAK の掲示板では「LBT は LoRaWAN だけ」と書かれています）。牛舎で長く使う前に、販売元に「P2P で日本の決まりを満たすか」を確かめてください。満たさないときは、基地局を LoRaWAN のゲートウェイにして LoRaWAN で送るか、送る前に聞く働きを中に持つ E220-900T22S(JP)R2 に替えます。送るデータの形（20バイト）は、そのまま使えます。

- 技適は、決まったアンテナと組み合わせて取られています。認証の書類にあるアンテナか、同じ利得（dBi）以下のものを使います

### 1つの基地局で数百頭を受ける

基地局は、フリーストール牛舎1棟に1つ置き、その牛舎の数百頭の首輪を全部受けます。全部の首輪が同じ周波数を使うので、2頭が同時に送ると電波がぶつかって、どちらも届きません。そこで、首輪は次のように送ります。

| 工夫 | なぜ |
| --- | --- |
| 1分ごとではなく、5分ごとの合計を送る | 送る回数が5分の1になり、ぶつかりにくい。電池も長くもつ |
| 毎回、直近3回分（今回・5分前・10分前）を入れる | 1回ぶつかっても、次の回で補える。なくすのは3回続けてぶつかったときだけ |
| 送る時刻を、毎回でたらめに 0〜60秒ずらす | たまたま同じ時刻に送る2頭が、毎回ぶつかり続けない |

PC で試算した、なくすデータの割合です（1回 0.06秒。首輪の時計のずれ ±2%。少しでも重なれば両方届かないとして、24時間分）。

| 1つの基地局の頭数 | 工夫なし（1分ごと・ずらさない） | この付録の送り方 |
| --- | --- | --- |
| 100頭 | 13% | 0.03% |
| 200頭 | 24% | 0.05% |
| 300頭 | 34% | 0.2% |
| 500頭 | 50% | 0.5% |

発情や病気の候補は1時間ごとの合計で見るので（18章）、5分ごとで足ります。1棟で 500頭をこえるときや、何棟もまとめるときは、基地局を増やすか、何千台も受けられる LoRaWAN のゲートウェイにします（「売る物にするとき」）。

### RAK3172 をつなぐ

![RAK3172 の配線（首輪のピコと、基地局の Pico 2 W で同じ）](images/rak-wiring.svg)

![RAK3172 の回路図](images/rak-sch.svg)

![動画: RAK3172 をつなぎ、rak_check で確かめるまで](videos/rak-wiring.mp4)

| RAK3172 | RAK3272S のピン | 部品だけのときの足 | ピコ | ピンの番号 |
| --- | --- | --- | --- | --- |
| VDD（3.3V） | J4 の 9（3V3） | 24 | 3V3(OUT) | 36番 |
| GND | J4 の 4 | 23 | GND | 38番 |
| UART2_RX | J4 の 8 | 1 | GP8（UART1 の TX） | 11番 |
| UART2_TX | J4 の 7 | 2 | GP9（UART1 の RX） | 12番 |
| RST | J4 の 3 | 22 | GP10 | 14番 |

- **RAK3172 は 3.6V までです**。5V（VBUS・VSYS）につなぐと壊れます
- TX と RX は、たすきにつなぎます（ピコが送る線を、RAK3172 が受ける線へ）
- 首輪では、VDD と GND を第1段の ＋ と − の列に差してもかまいません
- RAK3272S の古い版（VerB）は、J4 の 9 が 3V3 ではありません。そのときは J5 の 9 から 3.3V を入れます
- アンテナをつながずに送ると、RAK3172 を傷めることがあります。電源を入れる前にアンテナを付けます

### RAK3172 を確かめる

第2段は、首輪のプロジェクト `cowcollar` と、基地局のプロジェクト `cowbase` の2つを作ります。先に基地局を作ると、首輪から送ったものをすぐ確かめられます。

1. **New C/C++ Project** で、Name を `cowbase`、Board type を **Pico 2 W**、**Pico wireless options** を **Background lwIP** にして作る
2. 同じフォルダに `rak3172.h` を作る（中身は下）
3. `CMakeLists.txt` の `target_link_libraries` に `hardware_uart` を足す
4. RAK3172 を、上の表のとおりに Pico 2 W につなぐ

```cpp
#pragma once
// RAK3172 を、ピコの UART1 から AT 命令で動かす（首輪と基地局で同じファイル）
#include <cstdio>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/irq.h"
#include "hardware/uart.h"

constexpr uint RAK_TX = 8;             // GP8（11番）→ RAK3172 の UART2_RX
constexpr uint RAK_RX = 9;             // GP9（12番）← RAK3172 の UART2_TX
constexpr uint RAK_RST = 10;           // GP10（14番）→ RAK3172 の RST
#define RAK_UART uart1

// LoRa の設定。首輪と基地局で、必ず同じにする
#define LORA_FREQ "924600000"          // 924.6MHz（920MHz 帯の 44 チャンネル）
#define LORA_SF "7"                    // 拡散率。大きいほど遠くまで届くが、送る時間が長くなる
#define LORA_CR "0"                    // 誤り訂正 4/5
#define LORA_PRE "8"                   // プリアンブルの長さ
#define LORA_POWER "13"                // 13dBm = 20mW（日本の特定小電力の上限）

// RAK3172 から来た文字を、割り込みでためておく
inline char rak_ring[1024];
inline volatile uint16_t rak_head = 0, rak_tail = 0;

inline void rak_irq() {
    while (uart_is_readable(RAK_UART)) {
        char c = uart_getc(RAK_UART);
        uint16_t next = (rak_head + 1) % sizeof rak_ring;
        if (next != rak_tail) {
            rak_ring[rak_head] = c;
            rak_head = next;
        }
    }
}

inline int rak_getc() {                // 1文字。来ていなければ -1
    if (rak_tail == rak_head) return -1;
    char c = rak_ring[rak_tail];
    rak_tail = (rak_tail + 1) % sizeof rak_ring;
    return (unsigned char)c;
}

// 1行（改行まで）を line に入れる。timeout_ms 待ってもそろわなければ false（途中の文字は次に続ける）
inline bool rak_line(char* line, size_t size, uint32_t timeout_ms) {
    static char part[600];
    static size_t n = 0;
    absolute_time_t end = make_timeout_time_ms(timeout_ms);
    while (true) {
        int c = rak_getc();
        if (c < 0) {
            if (time_reached(end)) return false;
            sleep_us(200);
            continue;
        }
        if (c == '\r') continue;
        if (c != '\n') {
            if (n < sizeof part - 1) part[n++] = (char)c;
            continue;
        }
        if (n == 0) continue;          // 空の行は飛ばす
        part[n] = 0;
        snprintf(line, size, "%s", part);
        n = 0;
        return true;
    }
}

// 命令を送り、OK が返れば true。AT_ で始まる行（AT_ERROR など）か、時間切れなら false
inline bool rak_cmd(const char* cmd, uint32_t timeout_ms = 1000, bool quiet = false) {
    uart_puts(RAK_UART, cmd);
    uart_puts(RAK_UART, "\r\n");
    char line[600];
    absolute_time_t end = make_timeout_time_ms(timeout_ms);
    while (!time_reached(end)) {
        if (!rak_line(line, sizeof line, 20)) continue;
        if (strcmp(line, "OK") == 0) return true;
        if (strncmp(line, "AT_", 3) == 0) {
            if (!quiet) printf("RAK3172: %s → %s\n", cmd, line);
            return false;
        }
    }
    if (!quiet) printf("RAK3172: %s → 返事がない\n", cmd);
    return false;
}

// UART をつなぎ、RAK3172 をやり直させる
inline void rak_uart_begin() {
    uart_init(RAK_UART, 115200);
    gpio_set_function(RAK_TX, GPIO_FUNC_UART);
    gpio_set_function(RAK_RX, GPIO_FUNC_UART);
    irq_set_exclusive_handler(UART1_IRQ, rak_irq);
    irq_set_enabled(UART1_IRQ, true);
    uart_set_irq_enables(RAK_UART, true, false);
    gpio_init(RAK_RST);
    gpio_set_dir(RAK_RST, GPIO_OUT);
    gpio_put(RAK_RST, 0);              // RST を 10ms だけ 0 にする
    sleep_ms(10);
    gpio_set_dir(RAK_RST, GPIO_IN);    // 放す（RAK3172 の中で 1 に引かれている）
    sleep_ms(1500);                    // 起き上がるのを待つ
}

// P2P（LoRaWAN を使わず、相手と直接やりとりする形）にして、上の LoRa の設定を入れる
inline bool rak_p2p_begin() {
    rak_uart_begin();
    if (!rak_cmd("AT", 1000, true) && !rak_cmd("AT")) return false;   // 1回目は起きるだけのことがある
    rak_cmd("AT+NWM=0", 3000);                             // P2P にする（変わったときは、やり直して起き上がる）
    sleep_ms(2000);
    char line[600];
    while (rak_line(line, sizeof line, 100)) {}            // 起き上がりのあいさつを読み捨てる
    if (!rak_cmd("AT")) return false;
    // 帯域 125kHz。古い版は 125 ではなく番号（0）で書くので、だめならそちらで
    if (rak_cmd("AT+P2P=" LORA_FREQ ":" LORA_SF ":125:" LORA_CR ":" LORA_PRE ":" LORA_POWER)) return true;
    return rak_cmd("AT+P2P=" LORA_FREQ ":" LORA_SF ":0:" LORA_CR ":" LORA_PRE ":" LORA_POWER);
}

// バイトの並びを16進の文字にして送る。送り終わった（TXP2P DONE）ら true
inline bool rak_send(const uint8_t* data, int n) {
    if (!rak_cmd("AT", 300, true)) rak_cmd("AT", 300, true);   // 眠っていたら起こす
    char cmd[16 + 2 * 64];
    int k = snprintf(cmd, sizeof cmd, "AT+PSEND=");
    for (int i = 0; i < n && i < 64; i++) k += snprintf(cmd + k, sizeof cmd - k, "%02X", data[i]);
    if (!rak_cmd(cmd)) return false;
    char line[600];
    absolute_time_t end = make_timeout_time_ms(3000);
    while (!time_reached(end)) {
        if (rak_line(line, sizeof line, 20) && strstr(line, "TXP2P DONE")) return true;
    }
    return false;
}

// ---------- 首輪 → 基地局 のデータ（20バイト、版2）----------
// 5分ごとの合計を、直近3回分（今回・5分前・10分前）入れて送る。1回届かなくても、次の回で補える
// 0〜1 "CW"、2 版(2)、3〜4 牛の番号、5〜6 通し番号（5分ごとに1つ増える）、7 電池(%)、
// 8〜19 3回分 × 休息・採食・歩行・反すうの窓の数（1つの窓が2秒。5分で150）
constexpr int PACKET_LEN = 20;

struct CowPacket {
    uint16_t cow, seq;
    uint8_t battery;
    uint8_t win[3][4];                 // [0] が今回、[1] が5分前、[2] が10分前。rest, eat, walk, rum
};

inline void packet_encode(const CowPacket& p, uint8_t d[PACKET_LEN]) {
    d[0] = 'C';
    d[1] = 'W';
    d[2] = 2;
    d[3] = p.cow & 0xFF;
    d[4] = p.cow >> 8;
    d[5] = p.seq & 0xFF;
    d[6] = p.seq >> 8;
    d[7] = p.battery;
    for (int b = 0; b < 3; b++) {
        for (int i = 0; i < 4; i++) d[8 + b * 4 + i] = p.win[b][i];
    }
}

inline bool packet_decode(const uint8_t* d, int n, CowPacket& p) {
    if (n != PACKET_LEN || d[0] != 'C' || d[1] != 'W' || d[2] != 2) return false;   // ほかの機械の電波は捨てる
    p.cow = d[3] | (d[4] << 8);
    p.seq = d[5] | (d[6] << 8);
    p.battery = d[7];
    for (int b = 0; b < 3; b++) {
        for (int i = 0; i < 4; i++) p.win[b][i] = d[8 + b * 4 + i];
    }
    return true;
}
```

| 所 | 意味 |
| --- | --- |
| `LORA_FREQ` など | 首輪と基地局で、必ず同じにする。違うと届かない |
| `rak_irq()` | RAK3172 から来た文字を、割り込みで `rak_ring` にためる。ピコが Wi-Fi で忙しくても、取りこぼさない |
| `rak_cmd()` | `AT…` を送って、`OK` を待つ。`AT_ERROR`・`AT_PARAM_ERROR` などなら false |
| `AT+NWM=0` | LoRaWAN ではなく P2P にする。変わったときは、RAK3172 がやり直して起き上がる |
| `AT+P2P=…` | 周波数:拡散率:帯域:誤り訂正:プリアンブル:出力 |
| `AT+PSEND=…` | 16進の文字で送る。送り終わると `+EVT:TXP2P DONE` が来る |
| `CowPacket` | 首輪が送る 20バイト。5分ごとの合計を、直近3回分入れる（cow-monitor の 1分・12バイトの形を広げた版2） |

`cowbase.cpp` の中身を次のプログラムにして書き込みます。決まった AT 命令を順に送り、返事を全部出します。

```cpp
#include <cstdio>
#include "pico/stdlib.h"
#include "rak3172.h"

// 命令を送り、1秒の間に返ってきた行を全部出す
void show(const char* cmd) {
    printf("> %s\n", cmd);
    uart_puts(RAK_UART, cmd);
    uart_puts(RAK_UART, "\r\n");
    char line[600];
    absolute_time_t end = make_timeout_time_ms(1000);
    while (!time_reached(end)) {
        if (rak_line(line, sizeof line, 20)) printf("%s\n", line);
    }
}

int main() {
    stdio_init_all();
    sleep_ms(3000);
    rak_uart_begin();
    show("AT");
    show("AT+VER=?");                  // ファームウェアの版
    show("AT+HWMODEL=?");              // モジュールの名前
    printf("P2P にする: %s\n", rak_p2p_begin() ? "OK" : "だめ");
    show("AT+NWM=?");                  // 0 なら P2P
    show("AT+P2P=?");                  // 周波数:拡散率:帯域:誤り訂正:プリアンブル:出力
    while (true) sleep_ms(1000);
}
```

```text
> AT
OK
> AT+VER=?
AT+VER=RUI_4.0.6_RAK3172-T
OK
> AT+HWMODEL=?
AT+HWMODEL=rak3172-t
OK
P2P にする: OK
> AT+NWM=?
AT+NWM=0
OK
> AT+P2P=?
AT+P2P=924600000:7:125:0:8:13
OK
```

`P2P にする: OK` と、`AT+P2P=` の数が `LORA_…` と同じなら成功です（版の数字は例です）。

| 出たもの | 原因と直し方 |
| --- | --- |
| `> AT` のあとに何も出ない | TX と RX の入れ違いが多い。11番と12番を入れかえる。3.3V・GND も確かめる |
| `RAK3172: AT+P2P=… → AT_PARAM_ERROR` が2回 | ファームウェアの版で、`AT+P2P` の書き方が違う。`AT+VER=?` の版を見て、RAK の AT 命令の説明と見くらべるか、RAK のページの手順で新しい版にする |
| 文字化けした行が出る | 速さが合っていない。RAK3172 が 115200 以外になっている。`AT+BAUD=115200` を送るか、RAK のページの手順で初期化する |

首輪のピコと RAK3172 も、同じプログラムで確かめます（`cowcollar` を作ってから。下）。

### 基地局のプログラム

基地局は、首輪の電波を受けて1行（`cow,牛の番号,名前=値,…`）にし、Wi-Fi で PC に送ります。

`cowbase` のフォルダに `wifi_udp.h` を作り、次の中身にします。Wi-Fi の名前・パスワード・PC の IP アドレスを書きかえます。

```cpp
#pragma once
// 基地局（Pico 2 W）から、PC の receiver.py へ1行ずつ送る
#include "pico/cyw43_arch.h"
#include "lwip/pbuf.h"
#include "lwip/udp.h"

#define WIFI_SSID     "牛舎の Wi-Fi の名前"
#define WIFI_PASSWORD "Wi-Fi のパスワード"
#define RECEIVER_IP   "192.168.1.10"      // PC の IP アドレス（PC で hostname -I）
constexpr uint16_t RECEIVER_PORT = 5005;

inline udp_pcb* udp_out = nullptr;
inline ip_addr_t receiver;

// main() の最初に1回呼ぶ。Wi-Fi につながれば true（30秒待つ）
inline bool wifi_begin() {
    if (cyw43_arch_init()) return false;
    cyw43_arch_enable_sta_mode();
    ipaddr_aton(RECEIVER_IP, &receiver);
    udp_out = udp_new();
    return cyw43_arch_wifi_connect_timeout_ms(WIFI_SSID, WIFI_PASSWORD, CYW43_AUTH_WPA2_AES_PSK, 30000) == 0;
}
```

- 送り方は **UDP** です。届いたかを確かめない、かんたんな送り方です
- パスワードを書いたこのファイルは、GitHub に上げないでください

`cowbase.cpp` の中身を次のプログラムにして書き込みます。

```cpp
#include <cstdio>
#include <cstring>
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
#include "wifi_udp.h"
#include "rak3172.h"

// 16進の文字（"4357…"）をバイトにもどす
int hex_to_bytes(const char* hex, uint8_t* out, int max) {
    int n = 0;
    for (; hex[0] && hex[1] && n < max; hex += 2) {
        unsigned v;
        if (sscanf(hex, "%2x", &v) != 1) break;
        out[n++] = (uint8_t)v;
    }
    return n;
}

// 牛ごとに、PC へ送り終わった通し番号を覚える（1024頭まで）
struct Seen { uint16_t cow, seq; bool used; };
Seen seen[1024];

Seen* find(uint16_t cow) {
    for (Seen& s : seen) {
        if (s.used && s.cow == cow) return &s;
    }
    for (Seen& s : seen) {
        if (!s.used) {
            s = {cow, 0, false};
            return &s;
        }
    }
    return nullptr;
}

// Wi-Fi が切れていたら、待たずにつなぎ直しを始める（30秒に1回まで）
bool wifi_ok() {
    static uint32_t last_try = 0;
    if (cyw43_wifi_link_status(&cyw43_state, CYW43_ITF_STA) == CYW43_LINK_JOIN) return true;
    uint32_t now = to_ms_since_boot(get_absolute_time());
    if (now - last_try > 30000) {
        last_try = now;
        cyw43_arch_wifi_connect_async(WIFI_SSID, WIFI_PASSWORD, CYW43_AUTH_WPA2_AES_PSK);
        printf("Wi-Fi: つなぎ直している\n");
    }
    return false;
}

void udp_line(const char* s) {
    cyw43_arch_lwip_begin();
    pbuf* p = pbuf_alloc(PBUF_TRANSPORT, strlen(s), PBUF_RAM);
    if (p) {
        memcpy(p->payload, s, strlen(s));
        udp_sendto(udp_out, p, &receiver, RECEIVER_PORT);
        pbuf_free(p);
    }
    cyw43_arch_lwip_end();
}

// 3回分のうち b 番目（0 が今回、1 が5分前、2 が10分前）を、1行にして PC へ送る
void forward(const CowPacket& p, int b, int rssi, int snr) {
    char out[200];
    snprintf(out, sizeof out, "cow,%u,seq=%u,ago=%d,rest=%u,eat=%u,walk=%u,rum=%u,bat=%u,rssi=%d,snr=%d\n",
             p.cow, (uint16_t)(p.seq - b), b * 5, p.win[b][0] * 2, p.win[b][1] * 2, p.win[b][2] * 2, p.win[b][3] * 2,
             p.battery, rssi, snr);
    if (wifi_ok()) udp_line(out);
}

int main() {
    stdio_init_all();
    sleep_ms(3000);
    printf("Wi-Fi: %s\n", wifi_begin() ? "つながった" : "つながらない（名前とパスワードを確かめる）");
    while (!rak_p2p_begin()) {
        printf("RAK3172 が答えない（配線を確かめる）\n");
        sleep_ms(2000);
    }
    rak_cmd("AT+PRECV=65534");         // ずっと受ける
    printf("受け始めた\n");
    watchdog_enable(8000, true);       // 8秒止まったら、やり直す（17章）
    char line[600], hex[600];
    uint8_t data[300];
    while (true) {
        watchdog_update();
        if (!rak_line(line, sizeof line, 500)) continue;
        int rssi, snr;
        if (sscanf(line, "+EVT:RXP2P:%d:%d:%599s", &rssi, &snr, hex) != 3) {
            printf("%s\n", line);      // 受けた知らせ以外は、そのまま出す
            continue;
        }
        CowPacket p;
        int n = hex_to_bytes(hex, data, sizeof data);
        if (!packet_decode(data, n, p)) {
            printf("ほかの電波 %d バイト  RSSI %d\n", n, rssi);
            continue;
        }
        Seen* s = find(p.cow);
        uint16_t gap = s && s->used ? (uint16_t)(p.seq - s->seq) : 0;   // 前に送り終わった回から、いくつ進んだか
        if (s && s->used && gap == 0) continue;                          // 同じものが2回届いた
        bool restart = gap >= 1000;                                      // 首輪がやり直して、通し番号が 0 にもどった
        int oldest = (s && s->used && !restart) ? (gap < 3 ? gap - 1 : 2) : 0;   // まだ送っていない、一番古い分
        for (int b = oldest; b >= 0; b--) forward(p, b, rssi, snr);
        if (s) *s = {p.cow, p.seq, true};
        printf("牛 %u  通し番号 %u  休 %u 食 %u 歩 %u 反 %u 秒  電池 %u%%  RSSI %d  SNR %d", p.cow, p.seq,
               p.win[0][0] * 2, p.win[0][1] * 2, p.win[0][2] * 2, p.win[0][3] * 2, p.battery, rssi, snr);
        if (gap >= 2 && gap <= 3) printf("  ← 前の %u 回が届かなかった（この回で補った）", gap - 1);
        if (gap > 3 && !restart) printf("  ← %u 回分（%u 分）なくした", gap - 3, (gap - 3) * 5);
        if (restart) printf("  ← 首輪がやり直した");
        printf("\n");
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, 1);   // 受けるたびに LED を光らせる
        sleep_ms(30);
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, 0);
    }
}
```

| 所 | 意味 |
| --- | --- |
| `AT+PRECV=65534` | ずっと受け続ける |
| `sscanf(line, "+EVT:RXP2P:%d:%d:%599s", …)` | 受けた知らせ `+EVT:RXP2P:電波の強さ:SNR:16進の中身` を分ける |
| `packet_decode()` | 頭が `CW`・版2 の20バイトだけを首輪のものとする。ほかの機械の電波は捨てる |
| `find()` | 牛ごとに、PC へ送り終わった通し番号を覚える（1024頭まで） |
| `oldest` と `forward()` | まだ PC に送っていない回だけを、古い順に送る。前の回が届かなかったときは、この回に入っている5分前・10分前の分で補う（`ago=5`・`ago=10`） |
| `wifi_ok()` | Wi-Fi が切れていたら、待たずにつなぎ直しを始める。つながるまでの分は PC に届かない（USB には出る） |
| `watchdog_enable(8000, true)` | 8秒止まったら、ひとりでにやり直す（17章） |

```text
Wi-Fi: つながった
受け始めた
```

まだ首輪がないので、ここまで出れば成功です。

### PC で受ける

PC で次の `receiver.py` を動かします。届いた行を牛ごと・日ごとの CSV に残し、スマホのブラウザで最新の値を見られるようにします。

```python
# receiver.py  ― 使い方: python3 receiver.py（PC で動かし、スマホで http://PC の IP アドレス:8000 を開く）
# 基地局から届く行の形: cow,牛の番号,名前=値,…（例: cow,1,seq=0,ago=0,rest=252,eat=48,walk=0,rum=0,bat=92,rssi=-41,snr=9）
import datetime
import html
import socket
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DATA = Path.home() / "barn-data"      # CSV を置くフォルダ（cow-牛の番号-日付.csv）
latest = {}                            # "cow,1" → (届いた時刻, ["seq=0", ...])


def listen():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("", 5005))
    while True:
        msg, _ = sock.recvfrom(1024)
        parts = msg.decode(errors="replace").strip().split(",")
        if len(parts) < 3:
            continue
        now = datetime.datetime.now()
        latest[",".join(parts[:2])] = (now, parts[2:])
        DATA.mkdir(exist_ok=True)
        with open(DATA / f"{parts[0]}-{parts[1]}-{now:%Y-%m-%d}.csv", "a") as f:
            f.write(f"{now:%H:%M:%S}," + ",".join(parts[2:]) + "\n")


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        rows = ""
        for key, (t, values) in sorted(latest.items()):
            rows += f"<tr><td>{html.escape(key)}</td><td>{t:%H:%M}</td><td>{html.escape(' '.join(values))}</td></tr>"
        body = ("<meta charset='utf-8'><meta name='viewport' content='width=device-width'>"
                "<meta http-equiv='refresh' content='60'><h3>牛舎</h3>"
                f"<table border='1' cellpadding='4'>{rows}</table>").encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):      # 画面を開くたびのログは出さない
        pass


threading.Thread(target=listen, daemon=True).start()
print("受けている（UDP の 5005 番）。画面は http://この PC の IP アドレス:8000", flush=True)
ThreadingHTTPServer(("", 8000), Page).serve_forever()
```

```text
受けている（UDP の 5005 番）。画面は http://この PC の IP アドレス:8000
```

これが出て、スマホで開いた画面に「牛舎」と出れば成功です。表は、首輪の行が届いてから出ます。CSV は、行が届いたときに `~/barn-data/cow-牛の番号-日付.csv` にできます。

- スマホで開けないときは、PC のファイアウォールで TCP の 8000 番を開ける
- 止めるときは Ctrl+C。ずっと動かすには systemd のサービスにする

### 首輪のプログラム

1. **New C/C++ Project** で、Name を `cowcollar`、Board type を **Pico** にして作る
2. 第1段の `imu.h` と、上の `rak3172.h` をコピーする
3. `features.h` と `model.h` を作る（中身は下）。`model.h` は、自分のデータで作った物があればそれを入れる
4. `CMakeLists.txt` の `target_link_libraries` に `pico_rand`・`hardware_i2c`・`hardware_adc`・`hardware_uart` を足す
5. RAK3172 を首輪のピコにつなぐ（上の表。IMU と電池は第1段のまま。microSD のカードは抜いておく）
6. 先に、基地局と同じ `rak_check.cpp` の中身を `cowcollar.cpp` にして書き込み、`P2P にする: OK` が出るのを確かめる

```cpp
#pragma once
// 2秒分（50個）の加速度から、16章と同じ8個の特徴量を作る
// mean_x, mean_y, mean_z, std_x, std_y, std_z, std_mag, diff_mag
#include <cmath>

constexpr int WIN = 50;                // 25Hz × 2秒

inline float mean_of(const float* a) {
    float s = 0;
    for (int i = 0; i < WIN; i++) s += a[i];
    return s / WIN;
}

inline float std_of(const float* a, float m) {
    float s = 0;
    for (int i = 0; i < WIN; i++) s += (a[i] - m) * (a[i] - m);
    return sqrtf(s / WIN);
}

inline void make_features(const float* x, const float* y, const float* z, float fe[8]) {
    float mag[WIN];
    for (int i = 0; i < WIN; i++) mag[i] = sqrtf(x[i] * x[i] + y[i] * y[i] + z[i] * z[i]);
    float mx = mean_of(x), my = mean_of(y), mz = mean_of(z), mm = mean_of(mag);
    float diff = 0;
    for (int i = 1; i < WIN; i++) diff += fabsf(mag[i] - mag[i - 1]);
    fe[0] = mx;
    fe[1] = my;
    fe[2] = mz;
    fe[3] = std_of(x, mx);
    fe[4] = std_of(y, my);
    fe[5] = std_of(z, mz);
    fe[6] = std_of(mag, mm);
    fe[7] = diff / (WIN - 1);
}
```

```cpp
#pragma once
// 仮のモデル（動きを確かめるためのもの。数に意味はない）
// 自分の牛のデータから 16章の train.py で作った model.h に、ファイルごと置きかえる
inline const char* predict(const float* f) {
    if (f[6] > 0.15f) return "walk";   // std_mag が大きい: 大きく動いている
    if (f[7] > 0.02f) return "eat";    // diff_mag が大きい: 細かく速く動いている
    return "rest";
}
```

`model.h` が仮のままでも、首輪から基地局へ届くかを確かめられます。`cowcollar.cpp` の中身を次のプログラムにして書き込みます。

```cpp
#include <cstdio>
#include <cstring>
#include "pico/stdlib.h"
#include "pico/rand.h"
#include "hardware/adc.h"
#include "hardware/clocks.h"
#include "hardware/watchdog.h"
#include "imu.h"
#include "features.h"
#include "model.h"
#include "rak3172.h"

const uint16_t COW = 1;                // 牛の番号。首輪ごとに変えて書き込む
const int WINDOWS_PER_BLOCK = 150;     // 2秒 × 150 = 5分ごとに送る（届くかを試すときは 3 = 6秒ごと）
constexpr uint LED = 25;
constexpr uint BAT = 26;               // GP26: 電池の電圧の半分
const char* LABELS[4] = {"rest", "eat", "walk", "rum"};   // 送る順（休息・採食・歩行・反すう）

Sample s[200];
float xs[WIN], ys[WIN], zs[WIN];

// 電池の残り（%）。単3 リチウム 3本で、4.8V 以上を 100%、3.3V 以下を 0% とした目安
uint8_t battery_percent() {
    adc_select_input(0);
    uint32_t sum = 0;
    for (int i = 0; i < 16; i++) sum += adc_read();
    float v = sum / 16.0f * 3.3f / 4095 * 2;
    float p = (v - 3.3f) / (4.8f - 3.3f) * 100;
    return p < 0 ? 0 : p > 100 ? 100 : (uint8_t)p;
}

int main() {
    set_sys_clock_khz(48000, true);    // CPU を遅くして、電気を減らす（17章）
    stdio_init_all();
    gpio_init(LED);
    gpio_set_dir(LED, GPIO_OUT);
    adc_init();
    adc_gpio_init(BAT);
    sleep_ms(3000);
    while (!imu_begin(false)) {        // 角速度は使わない（加速度だけ）
        printf("MPU-6050 が見つからない\n");
        sleep_ms(1000);
    }
    while (!rak_p2p_begin()) {
        printf("RAK3172 が答えない\n");
        sleep_ms(2000);
    }
    rak_cmd("AT+LPM=1");               // 命令が終わるたびに、RAK3172 がひとりでに眠る
    watchdog_enable(8000, true);
    printf("牛 %u の首輪: 動き始めた\n", COW);

    CowPacket p = {COW, 0, 0, {}};
    uint8_t now_win[4] = {};           // 今の5分の、行動ごとの窓の数
    int filled = 0, windows = 0;
    bool waiting = false;              // 送るのを待っている
    absolute_time_t send_at = nil_time;
    while (true) {
        sleep_ms(1000);                // FIFO は約7秒分ためられるので、1秒ごとに読めば足りる
        watchdog_update();
        bool over;
        int n = imu_read_fifo(s, 200, over);
        if (over) {
            filled = 0;
            printf("FIFO があふれた\n");
        }
        for (int k = 0; k < n; k++) {
            xs[filled] = s[k].a[0] / ACC_LSB;
            ys[filled] = s[k].a[1] / ACC_LSB;
            zs[filled] = s[k].a[2] / ACC_LSB;
            if (++filled < WIN) continue;
            filled = 0;                // 2秒分そろった
            float fe[8];
            make_features(xs, ys, zs, fe);
            const char* label = predict(fe);
            for (int i = 0; i < 4; i++) {
                if (strcmp(label, LABELS[i]) == 0) now_win[i]++;
            }
            if (++windows < WINDOWS_PER_BLOCK) continue;
            windows = 0;               // 5分たった: 3回分を1つずつずらして、今回を [0] に入れる
            memmove(p.win[1], p.win[0], sizeof p.win[0] * 2);
            memcpy(p.win[0], now_win, sizeof now_win);
            memset(now_win, 0, sizeof now_win);
            // ほかの首輪とぶつかり続けないように、送る時刻をでたらめにずらす（5分の首輪なら 0〜60秒）
            uint32_t jitter = get_rand_32() % (WINDOWS_PER_BLOCK * 2000 / 5 + 1);
            send_at = make_timeout_time_ms(jitter);
            waiting = true;
        }
        if (waiting && time_reached(send_at)) {
            waiting = false;
            p.battery = battery_percent();
            uint8_t d[PACKET_LEN];
            packet_encode(p, d);
            bool ok = rak_send(d, PACKET_LEN);
            printf("%s 通し番号 %u  休 %u 食 %u 歩 %u 反 %u 秒  電池 %u%%\n", ok ? "送った" : "送れなかった", p.seq,
                   p.win[0][0] * 2, p.win[0][1] * 2, p.win[0][2] * 2, p.win[0][3] * 2, p.battery);
            p.seq++;
            gpio_put(LED, 1);
            sleep_ms(20);
            gpio_put(LED, 0);
            watchdog_update();
        }
    }
}
```

| 所 | 意味 |
| --- | --- |
| `set_sys_clock_khz(48000, true)` | CPU を 125MHz から 48MHz に下げる。判定には十分な速さ（17章） |
| `imu_begin(false)` | 角速度を止めて、加速度だけを FIFO にためる（1回 6バイト、約 6.8秒分） |
| `AT+LPM=1` | 命令が終わるたびに、RAK3172 が眠る（約 2µA）。次の `AT` で起きる |
| `predict(fe)` | `model.h` の判定。`rest`・`eat`・`walk`・`rum` のどれかを返す |
| `now_win[i]++` | 2秒の窓ごとに、その行動の窓の数を足す（送るときに2倍して秒にする） |
| `WINDOWS_PER_BLOCK` | 150 で5分ごと。届くかを試すときだけ 3（6秒ごと）にする |
| `p.win` | 直近3回分。5分たつと1つずつずらし、今回を `[0]` に入れる |
| `get_rand_32()` | 送る時刻をでたらめにずらす（`pico_rand`）。5分ごとなら 0〜60秒 |
| `watchdog_enable(8000, true)` | 止まったら、ひとりでにやり直す |

首輪の Serial Monitor:

```text
牛 1 の首輪: 動き始めた
送った 通し番号 0  休 252 食 48 歩 0 反 0 秒  電池 92%
送った 通し番号 1  休 300 食 0 歩 0 反 0 秒  電池 92%
送った 通し番号 2  休 280 食 0 歩 0 反 20 秒  電池 92%
```

基地局の Serial Monitor:

```text
牛 1  通し番号 0  休 252 食 48 歩 0 反 0 秒  電池 92%  RSSI -41  SNR 9
牛 1  通し番号 2  休 280 食 0 歩 0 反 20 秒  電池 92%  RSSI -43  SNR 8  ← 前の 1 回が届かなかった（この回で補った）
```

この例では、通し番号 1 がぶつかって届きませんでしたが、2 の中に入っていた 1 の分（5分前）で補われています。PC の `receiver.py` の画面には `cow,1` の行が出て、`~/barn-data/cow-1-日付.csv` に5分ごとの行が増えます。`ago=5` の行は、次の回で補った5分前の分です。首輪の秒数の合計は、いつも 300 です（4つのどれにも当てはまらない判定が出たときは、それより少なくなります）。

| 出たもの | 原因と直し方 |
| --- | --- |
| 首輪で `送れなかった` | 首輪の RAK3172 の配線か、アンテナ。`rak_check.cpp` で確かめ直す |
| 首輪は `送った` なのに、基地局に何も出ない | 首輪と基地局の `LORA_…` が違う。2つの `rak3172.h` を見くらべる |
| 基地局で `ほかの電波 …` | ほかの機械が同じ周波数を使っている。気にしなくてよい。多いときは `LORA_FREQ` を両方とも変える |
| 基地局で `← 前の 1 回が届かなかった` | ぶつかったか、電波が弱い。ときどきなら気にしなくてよい（次の回で補っている） |
| 基地局で `← … 回分（… 分）なくした` | 3回続けて届かなかった。同じ牛で多いときは、下の「届くかを確かめる」 |
| PC に届かない（基地局の USB には出る） | `wifi_udp.h` の PC の IP アドレスか、PC のファイアウォール（UDP の 5005 番） |

### 届くかを確かめる

基地局の予定の場所で、首輪の電波が牛舎の全部の場所から届くかを測ります。金属の柵や牛の体で、電波は弱くなります。

1. 首輪の `WINDOWS_PER_BLOCK` を `3` にして書き込む（6秒ごとに送る。試す間だけにする）
2. 基地局を予定の場所に置き、ノート PC の Serial Monitor で見る
3. 首輪を牛の首の高さ（1.2〜1.5m）に持って、牛舎の一番遠い所・柵の向こう・牛の群れの中を歩く。場所ごとに RSSI と SNR を書き留める

| SNR | 意味 |
| --- | --- |
| 0 以上 | 余裕がある |
| −5〜0 | 届くが、牛の体や扉で落ちることがある |
| −5 より下 | 落ちやすい。基地局を高く・真ん中に寄せる。それでもだめなら、`LORA_SF` を両方とも `9` にする（送る時間は約 3.5倍） |

終わったら `WINDOWS_PER_BLOCK` を `150` に戻して書き込みます。

### 基地局を牛舎に付ける

![牛舎（フリーストール）](images/h-barn.jpg)

基地局の電源は、天井の電球のソケットから取ります。電球はもともと高い所にあって電気も来ているので、コンセントの工事も長い延長コードもいりません。

| 決めること | こうする | 理由 |
| --- | --- | --- |
| 高さ | 天井の電球の高さ（床から 3m くらい） | 牛の舌・人・トラクターが届かない。電波が牛の体の上を通る |
| 場所 | 牛舎の真ん中あたりの電球。箱はその近くの梁か柱に止める | 一番遠い首輪までの距離が短くなる |
| 照明の形 | 電球がむき出しか、笠だけの照明を選ぶ | ガラスのカバーで閉じた器具には分岐ソケットが入らず、熱もこもる |
| 電源 | 分岐ソケットのコンセントに USB の AC アダプターを差す。線は梁に結束バンドで止め、箱の手前でいったん下に垂らす | 線を伝う水が箱に入らない |
| 壁のスイッチ | 入れっぱなしにする。明かりは分岐ソケットのプルスイッチで消す。スイッチに「切らない」と書いた紙をはる | 切ると基地局も止まる |
| アンテナ | 縦に立てる。金属の屋根・梁・電球の笠から 30cm 以上はなす | 920MHz の電波の波の長さは約 33cm。近い金属は電波をさえぎる |
| 箱 | 防水ケース。ケーブルグランドを下に向ける | 高圧洗浄の水が入らない |
| 線 | 牛やネズミが届く所は、保護チューブに通す | かじられる |
| Wi-Fi | 基地局の場所で、スマホの Wi-Fi が届くか見る | 届かなければ、中継器を置く |

1つずつ確かめながら付けます。脚立に乗るときは、もう1人に支えてもらいます。

1. 壁のスイッチを切り、電球が冷えてから外す
2. 分岐ソケットをねじ込み、電球を分岐ソケットに付け直す
3. 壁のスイッチを入れる。電球がつき、プルスイッチを引くと消え、もう一度引くとつけば成功
4. 箱を梁か柱に止め、コンセントに USB の AC アダプターを差して、基地局の USB をつなぐ
5. PC で `receiver.py` を動かす。スマホの画面で、首輪の行の時刻が5分ごとに新しくなれば成功
6. プルスイッチで明かりを消して、10分待つ。時刻が新しくなり続ければ、明かりを消しても基地局は動いている

- 分岐ソケットと AC アダプターは、買ったまま使います。分解したり、100V の線をつなぎ替えたりしません
- 分岐ソケットの定格（W）は、電球と AC アダプターの合計より大きい物にします。LED 電球（10W くらい）と 5V 1A の AC アダプター（5W まで）なら、余裕があります
- 停電や、だれかが壁のスイッチを切ったときは、基地局も止まります。15分までなら、首輪が直近3回分を送るので欠けません
- アンテナを牛舎の外（屋根の上など）に出すときは、雷のための避雷器とアースが要ります。この付録のように中に置けば要りません

### 電池の持ちを測る

17章と同じに、電池とダイオードの間にテスターをはさんで、電流（mA）を測ります。

1. 電池ボックスのスイッチを切る
2. テスターの赤い線を **mA** の穴に差しかえ、ダイヤルを直流の mA にする
3. 電池の ＋ と 1N5819 の間を外し、テスターの赤を電池の ＋、黒を 1N5819 につなぐ
4. スイッチを入れ、6分ほど見て、一番多く出る数（ふだん）と、送るとき（5分に1回）の数を書き留める

```text
電池の持ち（時間） ＝ 電池の容量（mAh） ÷ ふだんの電流（mA）
例: 3000mAh ÷ 12mA ＝ 250時間（約10日）
```

ピコは眠っても数 mA 使うので、電池は数日〜十数日です。データを集める間は、これで十分です。何か月ももたせるには、下の「売る物にするとき」のように、ピコを使わない形にします。

## 売る物にするとき

この付録の形は、データを集めて、判定と電波を確かめるためのものです。売る物にするときは、次の所を変えます。

| 所 | この付録 | 売る物 |
| --- | --- | --- |
| マイコン | ピコ（眠っても数 mA） | RAK3172 の中のマイコン（STM32WLE5）で、判定も送信もする。眠ると約 2µA。ピコはいらない |
| IMU | MPU-6050（もう作られていない） | FIFO がたまったら合図を出せる省電力のもの（LSM6DSO・BMI270 など）。合図が来るまでマイコンは眠る |
| 電池 | 単3 リチウム 3本で数日〜十数日 | 塩化チオニルリチウム電池（ER34615、単1 の大きさ）で数年 |
| 記録 | microSD に生データ | なし。判定の結果だけを送る。調べたいときだけ、少しの生データを送る |
| 無線 | LoRa の P2P | LoRaWAN。日本の認証（LBT）のまま使え、基地局を何台でも置ける |
| 基地局 | Pico 2 W と RAK3172。電源は分岐ソケットと USB の AC アダプター | 電球の形にして、中に LED・100V の電源と、LoRaWAN のゲートウェイか同じ形の基板を入れる。天井の電球と替えるだけで、工事がいらない |
| ケース | 市販の防水ケースにねじ止め | 型で作るケース。中を樹脂で埋める（ポッティング）か、ふたを溶かしてくっつける |
| 首輪 | 市販の首輪と、ボルトで止めたおもり | 箱とおもりが一つになった首輪。牛の番号の札 |
| 確かめること | — | 技適、PSE（電球の基地局は 100V につなぐため）、病気や発情を知らせるとうたうときの法律の扱い（18章） |

安く作るときも、防水、ステンレスのねじ、鉛を使わないおもり、牛が飲み込める小さな部品を付けないことは削りません。牛のけがや病気にかかわる所だからです。

## まとめ

- 首輪の前に、IMU の板だけをつないで `imucheck` を書き込み、チップの名前と加速度・角速度が出ることを確かめる。7本足の板は CS を GP6（プログラムで 3.3V）、SDO を GND にする
- 第1段は、MPU-6050 の FIFO に 25Hz でためた加速度と角速度を、ピコが microSD に CSV で書く。30秒ごとに書き切る
- 動画の最初に箱を3回裏返して、動画と記録の時刻を合わせる。`labels.csv` に行動の時間を書き、`make_features.py` で16章と同じ形の `features.csv` にする
- モデルは自分のデータで作り、学習に使っていない牛で確かめる。PC と首輪の特徴量は、必ず同じ計算にする
- 首輪は IP67 のケースに入れ、穴は通気ベントだけ。乾燥剤・防湿コーティング・ステンレスのねじ。IMU は固く止め、向きをそろえる。おもりで箱を首の上に保つ
- 第2段は、2秒ごとに判定し、5分の合計を直近3回分入れた 20バイトにして、0〜60秒でたらめにずらして RAK3172 の P2P で送る。出力は 13dBm（20mW）
- 基地局は牛舎1棟に1つで、数百頭を受ける。500頭でも、なくすデータは約 0.5%
- 基地局は Pico 2 W と RAK3172。受けたものを1行にして、Wi-Fi で PC の `receiver.py` に送る。電源は真ん中の電球のソケットから分岐ソケットで取り、壁のスイッチは入れっぱなしにする
- P2P で日本の決まり（送る前に聞く）を満たすかは、販売元に確かめる

## 練習問題

```quiz
Q: 7本足の IMU の板を I2C で話させるには、CS をピコの何番の足につなぎますか。
A: 9 | 9番 | GP6
E: 9番は GP6 で、プログラムで 3.3V を出します。CS が 3.3V だと I2C で話します。3.3V の足（36番）は板の 3V3 に使います。SDO は 8番（GND）につなぎ、I2C の住所を決めます。

Q: IMU のチップが、自分の名前の番号を入れているレジスタを何と呼びますか。
A: WHO_AM_I | whoami | who am i
E: ST の LSM6 の仲間は 0x0F、MPU-6050 は 0x75、Bosch の BMI160 は 0x00 にあります。`imucheck` はこの値でチップを見分けます。

Q: 第1段で、MPU-6050 は1秒に何回測りますか。
A: 25 | 25回 | 25Hz
E: `SMPLRT_DIV`（0x19）に 39 を書くと、1000 ÷ (1 + 39) = 25回になります。16章と同じ速さです。

Q: MPU-6050 の SDA をつなぐピコのピンは GP 何番ですか。
A: 4 | GP4
E: SDA は GP4（6番）、SCL は GP5（7番）です。11章と同じです。

Q: microSD のモジュールの CS をつなぐピコのピンは GP 何番ですか。
A: 17 | GP17
E: MISO が GP16、CS が GP17、SCK が GP18、MOSI が GP19 です。`hw_config.c` の `ss_gpio` が CS です。

Q: 動画と記録の時刻を合わせるために、動画の最初に首輪の箱をどうしますか。
A: 裏返す | 裏返す3回 | 裏返して戻す
E: 箱を裏返すと、下向きの軸の加速度が +1g から −1g に変わります。`view_log.py` がその時刻を出し、動画の時刻とくらべて合わせます。

Q: 日本の特定小電力で、920MHz 帯の出力の上限は何 mW ですか。
A: 20 | 20mW
E: 20mW は 13dBm です。`LORA_POWER` を 13 にしています。

Q: 首輪が5分ごとに基地局へ送るデータは何バイトですか。
A: 20 | 20バイト
E: `CW`・版・牛の番号・通し番号・電池と、直近3回分の4つの行動の窓の数で 20バイトです。拡散率 7 なら約 0.06秒で送れます。

Q: 基地局の電源は、牛舎のどこから取りますか。
A: 電球のソケット | 電球 | 天井の電球 | ソケット | 電球のソケットから
E: 天井の電球のソケットに、コンセント付きの分岐ソケットをねじ込みます。高い所にあって電気も来ているので、工事がいりません。壁のスイッチは入れっぱなしにします。

Q: 首輪のおもりに使ってはいけない金属は何ですか。
A: 鉛 | なまり
E: 牛はなめたりかじったりするので、鉛は中毒になります。鉄かステンレスを使います。
```
