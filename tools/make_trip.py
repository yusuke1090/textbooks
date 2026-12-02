#!/usr/bin/env python3
"""本棚の「今日の勉強」の旅（教科書をめぐる世界一周）のデータを作る。

  python3 tools/make_trip.py <Natural Earth の geojson のフォルダ>
  （フォルダを付けないと、地図の陸と湖は今の trip.json のまま。町や写真の説明だけ直すとき）

- trip/trip.json: 町（名前・経度緯度・前の町から車で走った時間・写真・もらえる写真）と、地図の陸と湖（メルカトルの SVG パス）
- trip/<slug>.jpg: 町の写真の小さい版（240×160px の横長に切る。旅の下の行き先のカード）
  町の写真は STOPS に「教科書/画像」か Commons のファイル名で書く。Commons の写真は trip/towns/<slug>.jpg（幅 960px）に取り込み、
  撮影者・ライセンスを trip/towns.json に書く
- trip/gifts/: 1日の目標に届いた日にもらう、その土地ゆかりの写真（幅 960px）と、t/ に 240px の正方形
  写真は trip/gifts.json に町ごとに並べる: {"kyoto": [{"src": "Commons のファイル名", "ja": "名前", "en": "name", "desc": "写真を見るときの説明"}, ...]}
  まだ取り込んでいない写真だけ Commons から取り、撮影者・ライセンスを gifts.json に書き戻す（fetch_photos.py と同じやり方）
地図は Natural Earth の 1:50m（パブリックドメイン）の ne_50m_land.geojson と ne_50m_lakes.geojson、
国境と国の名前は ne_50m_admin_0_boundary_lines_land.geojson と ne_50m_admin_0_countries.geojson を使う（ないものは今の trip.json のまま）。
https://github.com/nvkelso/natural-earth-vector/tree/master/geojson からダウンロードしておく。
"""
import hashlib
import json
import math
import re
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "trip"

# (slug, 日本語, English, 経度, 緯度, 写真 = 教科書/画像 か Commons のファイル名)。前の町からの時間は、車で走った時間に直す（drive_h）
# 町はだいたい車で5時間（1日20分で2週間）ごと。とちゅうに町を足すときは、本人が今いる所より先だけにする
# （通り過ぎた所に足すと、着いた町が変わり、これまでにもらった写真も変わってしまう）
STOPS = [
    ("tokyo", "東京", "Tokyo", 139.69, 35.69, "religion/hatsumode"),
    ("kyoto", "京都", "Kyoto", 135.77, 34.97, "religion/fushimi-inari"),
    ("hiroshima", "広島", "Hiroshima", 132.45, 34.39, "Hiroshima Peace Memorial (Genbaku Dome), 20240817 1036 4219.jpg"),
    ("nagasaki", "長崎", "Nagasaki", 129.87, 32.75, "Oura Cathedral 20180623.jpg"),
    ("busan", "釜山", "Busan", 129.04, 35.18, "Gamcheon Culture Village 1.jpg"),
    ("gyeongju", "慶州", "Gyeongju", 129.22, 35.84, "Leaning trees over the grassy hillock of Nodong-ri tombs clouds and blue sky in Gyeongju South Korea.jpg"),
    ("seoul", "ソウル", "Seoul", 126.98, 37.57, "Changdeokgung Seoul 3.jpg"),
    ("dalian", "大連", "Dalian", 121.61, 38.91, "Xigang, Dalian, Liaoning, China - panoramio (18).jpg"),
    ("shanhaiguan", "山海関", "Shanhaiguan", 119.80, 40.01, "Old Dragon's Head of Great Wall.jpg"),
    ("beijing", "北京", "Beijing", 116.41, 39.88, "religion/temple-of-heaven"),
    ("datong", "大同", "Datong", 113.30, 40.09, "Yungang11 2010.JPG"),
    ("pingyao", "平遥", "Pingyao", 112.18, 37.20, "Pingyao Shilou 2013.08.25 07-01-33.jpg"),
    ("hukou", "壺口瀑布", "Hukou Waterfall", 110.45, 36.15, "Hukou Waterfall.jpg"),
    ("xian", "西安", "Xi'an", 108.94, 34.34, "Qin Shihuang Terracotta Army, Pit 1.jpg"),
    ("hanzhong", "漢中", "Hanzhong", 107.02, 33.07, "Flying Crested Ibis (Nipponia nippon), Nanzheng, Shaanxi, China, 2026.jpg"),
    ("jiuzhaigou", "九寨溝", "Jiuzhaigou", 103.92, 33.26, "Jiuzhaigou Sichuan China Panda-Lake-01.jpg"),
    ("chengdu", "成都", "Chengdu", 104.07, 30.67, "Chengdu Jinli-Straße bei Nacht 48.jpg"),
    ("kangding", "康定", "Kangding", 101.96, 30.05, "Kangding from above.jpg"),
    ("litang", "理塘", "Litang", 100.27, 29.99, "318国道 甘孜藏族自治州理塘县 - panoramio (1).jpg"),
    ("chamdo", "チャムド", "Chamdo", 97.17, 31.14, "Chamdo Mekong.png"),
    ("nyingchi", "ニンティ", "Nyingchi", 94.36, 29.65, "远眺林芝镇 - panoramio.jpg"),
    ("lhasa", "ラサ", "Lhasa", 91.12, 29.66, "religion/potala"),
    ("shigatse", "シガツェ", "Shigatse", 88.88, 29.27, "Tashilhunpo Monastery, Shigatse.JPG"),
    ("everest", "エベレスト", "Everest", 86.85, 28.14, "Rongbuk Monastery L1080321.jpg"),
    ("kathmandu", "カトマンズ", "Kathmandu", 85.32, 27.71, "Boudhanath stupa , Kathmandu, Nepal.jpg"),
    ("lumbini", "ルンビニ", "Lumbini", 83.28, 27.47, "religion/lumbini"),
    ("varanasi", "バラナシ", "Varanasi", 83.01, 25.32, "religion/varanasi"),
    ("khajuraho", "カジュラホ", "Khajuraho", 79.92, 24.85, "1 Khajuraho.jpg"),
    ("agra", "アーグラ", "Agra", 78.04, 27.18, "20191204 Moat and walls of Agra Fort 0925 6582.jpg"),
    ("delhi", "デリー", "Delhi", 77.21, 28.61, "A Potrait view of Qutub Minar.jpg"),
    ("rishikesh", "リシケシ", "Rishikesh", 78.27, 30.09, "Sunset - Lakshman Jhula.jpg"),
    ("amritsar", "アムリトサル", "Amritsar", 74.88, 31.62, "religion/golden-temple"),
    ("lahore", "ラホール", "Lahore", 74.34, 31.55, "Badshahi Mosque July 1 2005 pic32 by Ali Imran (1).jpg"),
    ("multan", "ムルターン", "Multan", 71.47, 30.20, "Shah Rukn-e-Alam Shrine.jpg"),
    ("quetta", "クエッタ", "Quetta", 66.98, 30.18, "Hanna Lake Quetta.jpg"),
    ("taftan", "タフターン山", "Mount Taftan", 61.60, 28.60, "Taftan Volcano.jpg"),
    ("bam", "バム", "Bam", 58.36, 29.10, "010213-Kerman-IMG 0371-2.jpg"),
    ("kerman", "ケルマーン", "Kerman", 57.08, 30.28, "Jardín del Príncipe, Mahan, Irán, 2016-09-22, DD 22.jpg"),
    ("yazd", "ヤズド", "Yazd", 54.37, 31.90, "religion/yazd"),
    ("isfahan", "イスファハーン", "Isfahan", 51.67, 32.65, "Naqsh-i Jahan Square, Jan. 2018.jpg"),
    ("kashan", "カーシャーン", "Kashan", 51.44, 33.98, "Jardín de Fin, Kashan, Irán, 2016-09-19, DD 22.jpg"),
    ("tehran", "テヘラン", "Tehran", 51.39, 35.69, "Azadi Tower (29358497718).jpg"),
    ("soltaniyeh", "ソルターニーエ", "Soltaniyeh", 48.80, 36.43, "Dome of Soltaniyeh jb1.jpg"),
    ("tabriz", "タブリーズ", "Tabriz", 46.29, 38.08, "Mozaffariyeh, Grand Bazzar of Tabriz, IRAN.jpg"),
    ("ararat", "アララト山", "Mount Ararat", 44.08, 39.55, "00 2399 Mount Ararat, Turkey.jpg"),
    ("van", "ヴァン湖", "Lake Van", 43.03, 38.34, "00 0390 Lake Van, church on Akdamar Island.jpg"),
    ("nemrut", "ネムルト山", "Mount Nemrut", 38.74, 37.98, "Kommagene Kingdom Mount Nemrut Ruins.jpg"),
    ("cappadocia", "カッパドキア", "Cappadocia", 34.83, 38.64, "Göreme town and valley 2015.JPG"),
    ("hattusa", "ハットゥシャ", "Hattusa", 34.62, 40.02, "Lion Gate, Hattusa 13 (cropped).jpg"),
    ("safranbolu", "サフランボル", "Safranbolu", 32.69, 41.25, "Safranbolu traditional houses.jpg"),
    ("istanbul", "イスタンブール", "Istanbul", 28.98, 41.01, "religion/hagia-sophia"),
    ("troy", "トロイ", "Troy", 26.24, 39.96, "Troy1.jpg"),
    ("ephesus", "エフェソス", "Ephesus", 27.34, 37.94, "Ephesus Celsus Library Façade.jpg"),
    ("pamukkale", "パムッカレ", "Pamukkale", 29.12, 37.92, "The Roman theatre, built in the 2nd century AD under Hadrian on the ruins of an earlier theatre, later renovated under Septimius Severus, Hierapolis, Turkey - 17033619498.jpg"),
    ("antalya", "アンタルヤ", "Antalya", 30.71, 36.90, "Falezlerden Antalya Konyaaltı Plajına doğru bir görünüm.jpg"),
    ("cyprus", "キプロス", "Cyprus", 33.36, 35.17, "Harbour, Kyrenia, Northern Cyprus 07.jpg"),
    ("byblos", "ビブロス", "Byblos", 35.65, 34.12, "Railings view of oily water in Byblos harbour.jpg"),
    ("nazareth", "ナザレ", "Nazareth", 35.30, 32.70, "Nazareth Verkündigungbasilika Church of Annunciation (34257296024).jpg"),
    ("jerusalem", "エルサレム", "Jerusalem", 35.23, 31.78, "religion/dome-of-the-rock"),
    ("petra", "ペトラ", "Petra", 35.44, 30.33, "Al Khazneh Petra edit 2.jpg"),
    ("sinai", "シナイ山", "Mount Sinai", 33.97, 28.54, "Mount Sinai from the southwest.jpg"),
    ("cairo", "カイロ", "Cairo", 31.26, 30.05, "religion/al-azhar"),
    ("amarna", "アマルナ", "Amarna", 30.90, 27.65, "Nofretete Neues Museum.jpg"),
    ("luxor", "ルクソール", "Luxor", 32.64, 25.69, "Temple de Louxor 68.jpg"),
    ("aswan", "アスワン", "Aswan", 32.90, 24.09, "1977 bis 1980 wurde die Tempel auf der Insel Philae auf die höher gelegene Insel Agilka versetzt. 01.jpg"),
    ("abusimbel", "アブ・シンベル", "Abu Simbel", 31.63, 22.34, "Großer Tempel (Abu Simbel) 31.jpg"),
    ("barkal", "ジェベル・バルカル", "Jebel Barkal", 31.82, 18.53, "Gebel Barkal.jpg"),
    ("meroe", "メロエ", "Meroë", 33.75, 16.94, "NubianMeroePyramids30sep2005(2).jpg"),
    ("khartoum", "ハルツーム", "Khartoum", 32.53, 15.59, "©Nile-Project -Sari Omer 0025.jpg"),
    ("gedaref", "ガダーリフ", "Gedaref", 35.38, 14.03, "Vegetable-market.jpg"),
    ("gondar", "ゴンダール", "Gondar", 37.47, 12.61, "Fasilides Palace 01.jpg"),
    ("lalibela", "ラリベラ", "Lalibela", 39.04, 12.03, "religion/lalibela"),
    ("addis", "アディスアベバ", "Addis Ababa", 38.75, 9.03, "AddisView.jpg"),
    ("yirgacheffe", "イルガチェフェ", "Yirgacheffe", 38.20, 6.16, "Coffee ceremony of Ethiopia and Eritrea 3.jpg"),
    ("turkana", "トゥルカナ湖", "Lake Turkana", 36.72, 2.76, "LakeTurkanaSouthIsland.jpg"),
    ("samburu", "サンブル", "Samburu", 37.53, 0.60, "Reserve samburu faune 2.jpg"),
    ("nairobi", "ナイロビ", "Nairobi", 36.82, -1.29, "africa/nairobi"),
    ("serengeti", "セレンゲティ", "Serengeti", 34.83, -2.33, "africa/serengeti"),
    ("arusha", "アルーシャ", "Arusha", 36.68, -3.37, "swahili/arusha-clock"),
    ("kilimanjaro", "キリマンジャロ", "Kilimanjaro", 37.36, -3.07, "africa/kilimanjaro"),
    ("usambara", "ウサンバラ山地", "Usambara Mountains", 38.29, -4.80, "Usambara Mountains, Tanzania.jpg"),
    ("zanzibar", "ザンジバル", "Zanzibar", 39.19, -6.16, "africa/dhow"),
    ("dar", "ダルエスサラーム", "Dar es Salaam", 39.28, -6.82, "swahili/dar-waterfront"),
    ("kilwa", "キルワ", "Kilwa", 39.51, -8.96, "GreatMosque.jpg"),
    ("niassa", "ニアサ", "Niassa", 37.80, -12.00, "Aldeia de Nahavara do bloco L7 da Reserva Nacional do Niassa.jpg"),
    ("malawi", "マラウイ湖", "Lake Malawi", 34.84, -14.02, "africa/lake-malawi"),
    ("nkhatabay", "ンカタベイ", "Nkhata Bay", 34.30, -11.61, "Nkatha Bay from above.jpg"),
    ("mbeya", "ムベヤ", "Mbeya", 33.46, -8.90, "Mbeya.jpg"),
    ("kalambo", "カランボ滝", "Kalambo Falls", 31.24, -8.60, "Kalambo Falls.jpg"),
    ("katavi", "カタヴィ", "Katavi", 31.20, -6.80, "Katavi sunset.jpg"),
    ("gombe", "ゴンベ", "Gombe", 29.63, -4.67, "Lake Tanganyika at Gombe Stream National Park.jpg"),
    ("volcanoes", "ヴィルンガ火山群", "Virunga Volcanoes", 29.55, -1.47, "Mountain gorilla (Gorilla beringei beringei) female 2.jpg"),
    ("rwenzori", "ルウェンゾリ山地", "Rwenzori Mountains", 29.90, 0.38, "1172 ruwenzori.jpg"),
    ("murchison", "マーチソン滝", "Murchison Falls", 31.70, 2.28, "Murchison Falls 573x430.jpg"),
    ("juba", "ジュバ", "Juba", 31.58, 4.85, "Juba City.jpg"),
    ("sudd", "スッド", "Sudd", 30.60, 7.00, "Fishing in Sudd wetland - by CPWF Basin Focal Project.jpg"),
    ("nuba", "ヌバ山地", "Nuba Mountains", 29.72, 11.00, "Nuba-berge.jpg"),
    ("marra", "マッラ山", "Jebel Marra", 24.30, 12.90, "Sudan Jebel Marra Deriba Lakes edited.jpg"),
    ("ennedi", "エネディ", "Ennedi", 21.90, 17.10, "24 Kamele ziehen zur Wasserstelle im Ennedi-Gebirge im Tschad.jpg"),
    ("ounianga", "ウニアンガ湖群", "Lakes of Ounianga", 20.49, 19.06, "Ounianga Serir.jpg"),
    ("kufra", "クフラ", "Kufra", 23.30, 24.20, "ISS-50 Al-Jawf Oasis in Eastern Libya.jpg"),
    ("awjila", "アウジラ", "Awjila", 21.29, 29.11, "A farm in Awjilah.JPG"),
    ("cyrene", "キュレネ", "Cyrene", 21.86, 32.82, "CireneTermeTraiano.jpg"),
    ("crete", "クレタ島", "Crete", 25.16, 35.30, "Knossos - North Portico 02.jpg"),
    ("santorini", "サントリーニ島", "Santorini", 25.43, 36.40, "1000 Three domes of Oia in Santorini Photo by Giles Laurent.jpg"),
    ("athens", "アテネ", "Athens", 23.73, 37.98, "The Parthenon in Athens.jpg"),
    ("delphi", "デルフォイ", "Delphi", 22.50, 38.48, "Delphi Temple of Apollo.jpg"),
    ("corfu", "ケルキラ島", "Corfu", 19.92, 39.62, "The Old Fortress and the Old Town of Corfu - September 2017.jpg"),
    ("alberobello", "アルベロベッロ", "Alberobello", 17.24, 40.78, "Alberobello BW 2016-10-16 13-10-43.jpg"),
    ("pompeii", "ポンペイ", "Pompeii", 14.49, 40.75, "Pompeii (4873744179).jpg"),
    ("rome", "ローマ", "Rome", 12.45, 41.90, "religion/st-peters"),
    ("florence", "フィレンツェ", "Florence", 11.26, 43.77, "Cattedrale di Santa Maria del Fiore – Il Duomo di Firenze.jpg"),
    ("venice", "ヴェネツィア", "Venice", 12.33, 45.44, "Panorama of Canal Grande and Ponte di Rialto, Venice - September 2017.jpg"),
    ("salzburg", "ザルツブルク", "Salzburg", 13.04, 47.80, "Salzburg Altstadt vom Mönchsberg.jpg"),
    ("prague", "プラハ", "Prague", 14.42, 50.09, "Prague Old Town 2021 13.jpg"),
    ("wittenberg", "ヴィッテンベルク", "Wittenberg", 12.64, 51.87, "religion/wittenberg"),
    ("hamelin", "ハーメルン", "Hamelin", 9.36, 52.10, "Hameln vor Anker.jpg"),
    ("amsterdam", "アムステルダム", "Amsterdam", 4.90, 52.37, "Colorful canal houses at golden hour in Damrak avenue Amsterdam the Netherlands.jpg"),
    ("bruges", "ブルージュ", "Bruges", 3.22, 51.21, "Brugge-CanalRozenhoedkaai.JPG"),
    ("london", "ロンドン", "London", -0.12, 51.50, "uk/westminster"),
    ("stonehenge", "ストーンヘンジ", "Stonehenge", -1.83, 51.18, "uk/stonehenge"),
    ("cotswolds", "コッツウォルズ", "Cotswolds", -1.76, 51.88, "uk/cotswolds"),
    ("lakedistrict", "湖水地方", "Lake District", -3.08, 54.46, "uk/herdwick"),
    ("edinburgh", "エディンバラ", "Edinburgh", -3.20, 55.95, "uk/edinburgh-castle"),
    ("orkney", "オークニー諸島", "Orkney", -3.34, 59.05, "Orkney Skara Brae.jpg"),
    ("shetland", "シェトランド諸島", "Shetland", -1.27, 60.15, "Aerial view of North Haven, Fair Isle - geograph.org.uk - 17893.jpg"),
    ("bergen", "ベルゲン", "Bergen", 5.32, 60.39, "Bryggen, Bergen, Noruega, 2019-09-08, DD 115-117 PAN.jpg"),
    ("oslo", "オスロ", "Oslo", 10.75, 59.91, "Oslo Opera house (2015)(2).jpg"),
    ("stockholm", "ストックホルム", "Stockholm", 18.07, 59.33, "Gamla stan February 2013 01.jpg"),
    ("aland", "オーランド諸島", "Åland", 19.94, 60.10, "Alands skargard. Utsikt fran Notvikstornet.jpg"),
    ("helsinki", "ヘルシンキ", "Helsinki", 24.94, 60.17, "Kirkko3.png"),
    ("petersburg", "サンクトペテルブルク", "Saint Petersburg", 30.32, 59.94, "Winter Palace Panorama 3.jpg"),
    ("novgorod", "ノヴゴロド", "Veliky Novgorod", 31.27, 58.52, "Новгородский Кремль (Детинец).jpg"),
    ("tver", "トヴェリ", "Tver", 35.90, 56.86, "Площадь Михаила Тверского.jpg"),
    ("moscow", "モスクワ", "Moscow", 37.62, 55.75, "Saint Basil's Cathedral in Moscow.jpg"),
    ("suzdal", "スーズダリ", "Suzdal", 40.45, 56.42, "SuzdalPanoramaC 9345.jpg"),
    ("nizhny", "ニジニ・ノヴゴロド", "Nizhny Novgorod", 44.00, 56.33, "Вид на Нижегородский кремль с высоты cropped.jpg"),
    ("kazan", "カザン", "Kazan", 49.11, 55.80, "Казанский кремль. Панорама с колеса обозрения.jpg"),
    ("izhevsk", "イジェフスク", "Izhevsk", 53.20, 56.85, "Saint Michael the Archangel Church (Izhevsk)-52.jpg"),
    ("kungur", "クングール", "Kungur", 57.00, 57.44, "По гротам пещеры 1.jpg"),
    ("yekaterinburg", "エカテリンブルク", "Yekaterinburg", 60.60, 56.84, "Church on the Blood, Yekaterinburg-121.jpg"),
    ("tyumen", "チュメニ", "Tyumen", 65.53, 57.15, "Крестовоздвиженкая церковь (Тюмень)-1.jpg"),
    ("tobolsk", "トボリスク", "Tobolsk", 68.25, 58.20, "Гостиный двор, Тобольск.jpg"),
    ("omsk", "オムスク", "Omsk", 73.37, 54.99, "Irtysh Gate.JPG"),
    ("vasyugan", "ヴァシュガン湿原", "Vasyugan Swamp", 78.50, 56.80, "Vasyugan.jpg"),
    ("novosibirsk", "ノヴォシビルスク", "Novosibirsk", 82.92, 55.03, "Opera-and-Ballet-theatre-Novosibirsk.jpg"),
    ("altai", "アルタイ", "Altai", 85.96, 51.96, "Катунь в нижнем течении.jpg"),
    ("teletskoye", "テレツコエ湖", "Lake Teletskoye", 87.60, 51.60, "Телецкое озеро с севера.jpg"),
    ("kyzyl", "クズル", "Kyzyl", 94.45, 51.72, "Город Кызыл с Хем-Белдири.jpg"),
    ("khovsgol", "フブスグル湖", "Lake Khövsgöl", 100.50, 51.00, "Lake Khövsgöl, Mongolia.jpg"),
    ("baikal", "バイカル湖", "Lake Baikal", 104.87, 51.85, "Baikal, Cape Burhan, Olkhon Island, Lake Baikal, Russia.jpg"),
    ("ulanude", "ウラン・ウデ", "Ulan-Ude", 107.60, 51.83, "Ivolginsky datsan 2007-06-08 (1).jpg"),
    ("chita", "チタ", "Chita", 113.50, 52.03, "Views of Chita from Titovskaya Hill (2026-06-10) - 0.jpg"),
    ("nerchinsk", "ネルチンスク", "Nerchinsk", 116.52, 51.98, "Воскресенский собор (Нерчинск).jpg"),
    ("mohe", "漠河", "Mohe", 122.36, 53.48, "漠河景色 Northernmost China--Mohe (1798575320).jpg"),
    ("blagoveshchensk", "ブラゴヴェシチェンスク", "Blagoveshchensk", 127.53, 50.27, "Набережная реки Амур, Благовещенск 03.01.2026.jpg"),
    ("birobidzhan", "ビロビジャン", "Birobidzhan", 132.93, 48.79, "Биробиджан, вокзальная площадь.JPG"),
    ("khabarovsk", "ハバロフスク", "Khabarovsk", 135.07, 48.48, "Aerial photographs of Khabarovsk 2.jpg"),
    ("sikhotealin", "シホテ・アリン山脈", "Sikhote-Alin", 137.80, 48.60, "Вид с Криничной.jpg"),
    ("sakhalin", "サハリン", "Sakhalin", 142.74, 46.96, "Cape Tihii. Sakhalin coast of Sea of Okhotsk.JPG"),
    ("wakkanai", "稚内", "Wakkanai", 141.67, 45.42, "Sunset of Cape Soya.jpg"),
    ("sapporo", "札幌", "Sapporo", 141.35, 43.06, "Odori Park (15982613668).jpg"),
    ("hakodate", "函館", "Hakodate", 140.73, 41.77, "View from Mt.Hakodate (Hakodateyama),Hakodate Hokkaido, Japan 27 April 2016 - panoramio.jpg"),
    ("hiraizumi", "平泉", "Hiraizumi", 141.13, 38.99, "230728 Chusonji Hiraizumi Iwate pref Japan01s3.jpg"),
    ("nikko", "日光", "Nikko", 139.60, 36.75, "Nikko Toshogu Yomeimon Gate 2024.jpg"),
    ("home", "東京", "Tokyo", 139.69, 35.69, "religion/hatsumode"),
]

# 町の写真を見るときの説明（国・町のこと）。最後の東京（home）は、はじめの東京と同じ
NOTES = {
    "tokyo": ("日本", "旅の出発地で、ゴールでもある日本の首都。写真は明治神宮の初詣で、お正月の三が日には毎年300万人ほどがお参りに来ます。"),
    "kyoto": ("日本", "1,000年以上、日本の都だった町。写真の伏見稲荷大社では、お礼に納められた朱色の鳥居が、山の上まで1万基ほども続きます。"),
    "hiroshima": ("日本", "瀬戸内海に面した、中国地方でいちばん大きな町。写真の原爆ドームは、1945年8月6日の原子爆弾で焼け残った建物で、平和を願う世界遺産になっています。"),
    "nagasaki": ("日本", "江戸時代、外国との窓口だった港町。写真の大浦天主堂は1864年に建てられた、日本に今ある中でいちばん古い教会のひとつで、国宝です。"),
    "busan": ("韓国", "韓国でいちばん大きな港町で、日本から船で来ると最初に着く町です。写真の甘川文化村は、山の斜面に色とりどりの家が段々に並び、「韓国のマチュピチュ」とも呼ばれます。"),
    "gyeongju": ("韓国", "1,000年近く続いた新羅の都。町のあちこちに、王さまたちのお墓が小さな丘のように並びます。写真は路東里の古墳群です。"),
    "seoul": ("韓国", "韓国の首都で、漢江が町の真ん中を流れます。写真の昌徳宮は朝鮮王朝の宮殿のひとつで、山や木を生かした庭の美しさから世界遺産になりました。"),
    "dalian": ("中国", "遼東半島の先にある港町で、韓国の仁川から船で渡ってきました。坂と海の町で、100年ほど前に建てられた洋風の建物が今も残ります。写真は高いビルが並ぶ町の中心です。"),
    "shanhaiguan": ("中国", "万里の長城の東のはしにある関所。写真の「老龍頭」は長城が海に入るところで、龍が海の水を飲む頭のように見えることから名付けられました。"),
    "beijing": ("中国", "明と清の時代から続く中国の首都。写真の天壇・祈年殿は、皇帝が豊作を祈った建物で、くぎを使わずに木を組んで建てられています。"),
    "datong": ("中国", "1,500年ほど前、北魏の都だった町。写真の雲崗石窟には、岩山をほって作られた5万体をこえる仏像があり、世界遺産です。"),
    "pingyao": ("中国", "明と清の時代の町並みが、城壁に囲まれたまま残る古い町。中国で最初の銀行（票号）が生まれた町でもあり、世界遺産です。写真は町の真ん中の市楼です。"),
    "hukou": ("中国", "黄河でいちばん大きな滝。黄土をふくんだ茶色い水が、せまい谷に流れこみます。名前の「壺口」は、水が急須の口のように細くなるところから付けられました。"),
    "xian": ("中国", "昔は長安と呼ばれ、遣唐使も目ざしたシルクロードの出発点。写真の兵馬俑は、2,200年ほど前の秦の始皇帝のお墓を守る等身大の土の兵士で、8,000体ほどあると言われます。"),
    "hanzhong": ("中国", "山に囲まれた盆地の町。野生のトキは一度ほとんどいなくなりましたが、1981年に漢中の山で7羽が見つかり、そこから増やされました。日本の佐渡のトキも、中国から来たトキの子孫です。写真は漢中で飛ぶトキです。"),
    "jiuzhaigou": ("中国", "四川省の山奥にある、100をこえる湖と滝が続く谷。石灰をふくんだ水が、青や緑にすき通ります。写真はパンダ海（熊猫海）です。世界遺産です。"),
    "chengdu": ("中国", "四川料理と、ジャイアントパンダのふるさとの町。写真の錦里は、三国志の蜀の時代の雰囲気を残した通りで、夜はちょうちんの明かりでにぎわいます。"),
    "kangding": ("中国", "チベットへの入り口の、山あいの町。昔から、中国のお茶とチベットの馬などを取りかえる「茶馬古道」の町としてにぎわいました。写真は谷にそって細長く広がる町です。"),
    "litang": ("中国", "標高4,000mをこえる草原の町で、世界でもっとも高いところにある町のひとつ。夏には大きな馬のお祭りが開かれます。写真は町の近くを通る国道318号線の草原です。"),
    "chamdo": ("中国・チベット", "チベットの東の町。ここで2つの川が合わさってメコン川（中国の名前は瀾滄江）になり、写真の川は東南アジアの6つの国を流れて、ベトナムで海に出ます。"),
    "nyingchi": ("中国・チベット", "標高3,000mほどの、チベットではめずらしく森の多い地域。「チベットの江南」とも呼ばれ、春には桃の花が咲きます。写真は遠くから見たニンティの町です。"),
    "lhasa": ("中国・チベット", "標高約3,650mにある、チベットの祈りの町。写真のポタラ宮はダライ・ラマの宮殿だった建物で、部屋は1,000をこえます。"),
    "shigatse": ("中国・チベット", "チベットで2番目に大きな町。写真のタシルンポ寺は1447年に建てられ、パンチェン・ラマという大切なお坊さんがいたお寺です。"),
    "everest": ("中国・チベット", "世界でいちばん高い山、エベレスト（チベットの名前はチョモランマ、8,849m）の北側。写真のロンブク寺は標高約5,000mの、世界でもっとも高いところにあるお寺のひとつで、うしろにエベレストが見えます。"),
    "kathmandu": ("ネパール", "ネパールの首都で、ヒマラヤのふもとの盆地にある町。写真のボダナートはネパールでいちばん大きな仏塔のひとつで、塔の上から四方を見つめる目がえがかれています。"),
    "lumbini": ("ネパール", "お釈迦さまが生まれたと伝わる場所。写真のマーヤーデーヴィー寺院は、お母さんのマーヤー夫人の名前から付けられ、世界遺産になっています。"),
    "varanasi": ("インド", "ガンジス川のほとりの、ヒンドゥー教でいちばん大切な聖地のひとつ。川へ下りる石段（ガート）が80以上並び、朝は沐浴する人で、夜は祈りの火でにぎわいます。"),
    "khajuraho": ("インド", "1,000年ほど前のチャンデーラ朝が建てた、ヒンドゥー教とジャイナ教の寺院が集まる村。壁いっぱいの細かい彫刻で知られ、世界遺産です。"),
    "agra": ("インド", "ムガル帝国の都だった町で、タージ・マハルと、写真の赤い砂岩のアーグラ城があります。タージ・マハルを建てた皇帝シャー・ジャハーンは、晩年この城に閉じこめられ、窓からタージ・マハルを眺めてすごしたと伝わります。"),
    "delhi": ("インド", "インドの首都。写真のクトゥブ・ミナールは、800年ほど前に建て始められた高さ約73mの赤い砂岩の塔で、世界遺産です。"),
    "rishikesh": ("インド", "ガンジス川がヒマラヤの山から平地に出てくるところの町。ヨガの聖地として世界じゅうから人が集まり、1968年にはビートルズもここで瞑想を学びました。写真は川にかかるつり橋、ラクシュマン・ジューラーの夕暮れです。"),
    "amritsar": ("インド", "シク教の中心の町。写真の黄金寺院の無料の食堂では、宗教や身分に関係なく、毎日何万人もの人が並んで食事をします。"),
    "lahore": ("パキスタン", "パキスタン第2の都市で、ムガル帝国の時代の建物が多く残る町。写真のバードシャーヒー・モスクは1673年に建てられ、10万人が一度にお祈りできる広い中庭があります。"),
    "multan": ("パキスタン", "「聖者の町」と呼ばれる古くからの町。写真のルクネ・アーラム廟は14世紀の聖者のお墓で、青いタイルとれんがの大きなドームが町のしるしになっています。"),
    "quetta": ("パキスタン", "標高1,700mほどの高原の町で、リンゴやブドウなどの果物がよくとれ、「パキスタンの果物かご」とも呼ばれます。写真は町の近くのハンナ湖です。"),
    "taftan": ("イラン", "イランとパキスタンの国境近くにある、標高約3,900mの火山。今も山頂の近くから硫黄のけむりを出しています。まわりは乾いた砂漠で、長いドライブのあとに見えてきます。"),
    "bam": ("イラン", "砂漠のオアシスの町。写真のアルゲ・バムは日干しれんがで作られた世界最大級の城で、2003年の地震で大きくこわれましたが、今も直す作業が続いています。"),
    "kerman": ("イラン", "砂漠の入り口の町で、ピスタチオの名産地。写真のシャーザデ庭園は、砂漠の中に山からの水を引いて作られた庭で、階段のように水が流れ落ちます。"),
    "yazd": ("イラン", "砂漠のオアシスの古い町。日干しれんがの家と、風を取りこむ塔（バードギール）が並びます。写真はゾロアスター教の寺院で、1,500年以上燃え続けていると伝わる火が守られています。"),
    "isfahan": ("イラン", "「イスファハーンは世界の半分」と言われるほど栄えた、サファヴィー朝の都。写真のイマーム広場は長さ500mをこえ、まわりを青いタイルのモスクや宮殿が囲みます。"),
    "kashan": ("イラン", "砂漠のふちの町で、バラの水（ローズウォーター）づくりで有名です。写真のフィン庭園は、わき水を水路に流したペルシア式庭園で、世界遺産です。"),
    "tehran": ("イラン", "イランの首都で、北にアルボルズ山脈がそびえます。写真のアーザーディー・タワーは1971年に建てられた町のしるしで、名前は「自由」という意味です。"),
    "soltaniyeh": ("イラン", "モンゴルの国、イル・ハン国の都だった町。写真のオルジェイトゥ廟は700年ほど前に建てられた、れんがのドームとしては世界最大級のもので、世界遺産です。"),
    "tabriz": ("イラン", "イラン北西部の大きな町で、ペルシャじゅうたんの名産地。写真のバザールは、れんがの丸天井が続く世界最大級の屋根つき市場で、世界遺産です。"),
    "ararat": ("トルコ", "トルコの東、アルメニアとイランの国境近くにそびえる標高5,137mの火山。旧約聖書で、大洪水のあとにノアの方舟がたどり着いた山だと伝えられています。"),
    "van": ("トルコ", "トルコでいちばん大きな湖で、ソーダをふくんだ水は飲めません。写真のアクダマル島の聖十字架教会は、10世紀にアルメニアの王が建てた教会です。目の色が左右でちがう「ヴァン猫」のふるさとでもあります。"),
    "nemrut": ("トルコ", "標高2,134mの山。山頂には、2,000年あまり前のコンマゲネ王国の王が自分のお墓として作った石の像が並び、写真のような大きな頭が地面に置かれています。世界遺産です。"),
    "cappadocia": ("トルコ", "火山灰が固まった岩が、雨と風でけずられてできた不思議な景色の地方。写真のギョレメの町では、岩をほって作った家や教会に、昔から人がくらしてきました。"),
    "hattusa": ("トルコ", "3,000年以上前、早くから鉄を使ったと言われるヒッタイトの都の跡。写真の獅子の門は、町を囲んだ城壁の門のひとつで、世界遺産です。"),
    "safranbolu": ("トルコ", "昔、香辛料のサフランを育てていたことから名付けられた町。写真のような木と白いしっくいの家が200年ほど前の姿のまま残り、世界遺産です。"),
    "istanbul": ("トルコ", "ヨーロッパとアジアのあいだのボスポラス海峡にまたがる町。写真のアヤソフィアは537年に教会として建てられ、のちにモスクになりました。"),
    "troy": ("トルコ", "ギリシャ神話の「トロイの木馬」で知られる町の遺跡。ただの物語だと思われていましたが、1870年代にシュリーマンがほり出しました。写真は城壁のあとです。"),
    "ephesus": ("トルコ", "古代ローマの時代、地中海でも指折りの大きな町だった遺跡。写真のケルスス図書館は2世紀に建てられ、1万2,000巻の本があったと言われます。"),
    "pamukkale": ("トルコ", "石灰をふくんだ温泉が流れて、白い棚田のような岩ができた場所で、名前は「綿の城」という意味です。上には古代ローマの温泉の町ヒエラポリスがあり、写真はそこの劇場です。"),
    "antalya": ("トルコ", "地中海に面した、トルコでいちばんのリゾート地。写真のコンヤアルトゥの浜は、うしろに山がせまる長い海岸です。"),
    "cyprus": ("キプロス", "地中海で3番目に大きな島で、ギリシャ神話の愛の女神アフロディーテが生まれたと伝わります。写真は島の北のキレニアの港です。"),
    "byblos": ("レバノン", "7,000年ほど前から人がくらしてきた、世界でもっとも古い町のひとつ。ここから紙の材料のパピルスがギリシャに運ばれたので、ギリシャ語で本を「ビブリオン」と呼ぶようになりました（英語のバイブルのもと）。写真は古い港です。"),
    "nazareth": ("イスラエル", "イエス・キリストが子どものころをすごした町。写真の受胎告知教会は、天使ガブリエルがマリアに、イエスが生まれることを告げた場所に建つと伝わります。"),
    "jerusalem": ("", "ユダヤ教・キリスト教・イスラム教の聖地が、城壁に囲まれた旧市街に集まる町。写真の岩のドームは7世紀の終わりに建てられ、金色の屋根が町のあちこちから見えます。"),
    "petra": ("ヨルダン", "2,000年ほど前、ナバテア人が岩山をほって作った隊商の町。写真のエル・ハズネ（宝物殿）は、細い谷をぬけた先に、とつぜん現れます。世界遺産です。"),
    "sinai": ("エジプト", "モーセが神から十戒を授かったと伝わる、標高2,285mの山。ふもとには、6世紀に建てられた聖カタリナ修道院があります。"),
    "cairo": ("エジプト", "ナイル川のほとりの、アフリカでいちばん大きな町のひとつ。写真のアズハル・モスクは970年ごろに建てられ、世界でもっとも古い大学のひとつ、アズハル大学のもとになりました。"),
    "amarna": ("エジプト", "3,300年ほど前、アクエンアテン王が太陽の神アテンだけをまつるために、砂漠に新しく作った都。写真のネフェルティティの胸像は王妃の像で、この町の彫刻家の工房の跡から見つかりました（今はベルリンの博物館にあります）。"),
    "luxor": ("エジプト", "古代エジプトの都テーベがあった町。ナイル川の東にカルナック神殿と写真のルクソール神殿、西に王家の谷があります。"),
    "aswan": ("エジプト", "ナイル川の上流の町。写真のフィラエ神殿は、アスワン・ハイ・ダムで水に沈みそうになったため、1970年代に、となりの島へ石をひとつずつ運んで移されました。"),
    "abusimbel": ("エジプト", "3,200年ほど前にラムセス2世が、岩山をほって作った神殿。ダムの湖に沈まないよう、1960年代に世界じゅうの協力で切り分けて高い所へ移され、これが世界遺産のはじまりになりました。"),
    "barkal": ("スーダン", "砂漠にぽつんと立つ、高さ約100mの平らな岩山。古代エジプトやクシュの人々は、ここに神アメンが住むと考え、ふもとに神殿を建てました。世界遺産です。"),
    "meroe": ("スーダン", "2,300年ほど前から栄えたクシュ王国の都。写真のような先のとがったピラミッドが200ほど並び、スーダンのピラミッドはエジプトより数が多いと言われます。"),
    "khartoum": ("スーダン", "スーダンの首都。白ナイルと青ナイルの2つの川がここで出会い、1本のナイル川になってエジプトへ流れていきます。写真はナイル川と町です。"),
    "gedaref": ("スーダン", "スーダンの東の、モロコシ（ソルガム）やゴマの大きな畑が広がる町で、「スーダンの穀物倉」と呼ばれます。写真は町の野菜の市場です。"),
    "gondar": ("エチオピア", "17世紀から200年あまり、エチオピアの都だった町。写真のファシリデス王の城は、ヨーロッパやインドの建て方もまじった石の城で、世界遺産です。"),
    "lalibela": ("エチオピア", "標高約2,500mの高原にある、キリスト教の巡礼の町。写真の聖ギオルギス教会は、800年ほど前に、地面の岩を上から十字の形にほり抜いて作られました。"),
    "addis": ("エチオピア", "エチオピアの首都で、標高約2,400mの高原にあります。名前は「新しい花」という意味で、アフリカ連合（AU）の本部もあります。"),
    "yirgacheffe": ("エチオピア", "コーヒーが生まれた国エチオピアの、花のような香りの豆で知られる産地。写真は、生の豆を炒るところから始める、エチオピアのコーヒーセレモニーです。"),
    "turkana": ("ケニア", "砂漠の中にある、世界最大の砂漠の湖。緑がかった水の色から「ヒスイの海」と呼ばれ、湖のまわりでは人類の祖先の化石がたくさん見つかっています。写真は湖の南の島です。"),
    "samburu": ("ケニア", "乾いた草原を川が流れる国立保護区。アミメキリンやグレビーシマウマなど、この辺りにしかいない動物が多くいます。写真はアカシアの木の下のゾウです。"),
    "nairobi": ("ケニア", "ケニアの首都で、名前はマサイの言葉で「冷たい水」。町のすぐ横に国立公園があり、高いビルのそばでキリンやライオンがくらしています。"),
    "serengeti": ("タンザニア", "タンザニアに広がる、果てしない草原の国立公園。写真のヌーは100万頭をこえる大群で、雨と草を追って、一年じゅう草原をめぐって旅をしています。"),
    "arusha": ("タンザニア", "サファリの出発点の町。真ん中の時計台は、カイロとケープタウンのちょうど中間にあると言われます。まわりを走るのは、バイクタクシーの「ボダボダ」です。"),
    "kilimanjaro": ("タンザニア", "アフリカでいちばん高い山（5,895m）。赤道の近くなのに、山頂には氷河があります。写真は、国境の向こうのケニアのアンボセリから見た姿です。"),
    "usambara": ("タンザニア", "キリマンジャロの南東にある、雨が多くすずしい山地。野菜や果物の畑が広がり、花のアフリカスミレ（セントポーリア）のふるさととしても知られます。"),
    "zanzibar": ("タンザニア", "インド洋にうかぶ島。香辛料と交易で栄えた古い町ストーンタウンは世界遺産です。写真のダウ船は、季節風に乗って昔からアラビアやインドと行き来してきた帆船です。"),
    "dar": ("タンザニア", "タンザニアでいちばん大きな港町で、名前はアラビア語で「平和の家」。写真の海辺から、ザンジバル行きの船が出ています。"),
    "kilwa": ("タンザニア", "13〜15世紀、インド洋の金の取り引きで栄えたスワヒリの港町の跡。写真のキルワ・キシワニの大モスクは、サンゴの石で作られています。世界遺産です。"),
    "niassa": ("モザンビーク", "モザンビークの北にある、スイスほどの広さの自然保護区。ゾウやリカオンがすみ、写真のように、村の人たちも保護区の中でくらしています。"),
    "malawi": ("マラウイ", "アフリカで3番目に大きな湖で、マラウイの国の5分の1ほどをしめます。魚の種類が世界のどの湖よりも多く、写真のケープ・マクレアの浜は、すんだ水で泳げます。"),
    "nkhatabay": ("マラウイ", "マラウイ湖の北の、入り江に面した港町。湖は熱帯魚のシクリッドの宝庫で、すんだ水でダイビングもできます。"),
    "mbeya": ("タンザニア", "タンザニアの南の高原の町。まわりにはコーヒーやお茶、トウモロコシの畑が広がり、国の大切な食料の産地です。写真は町のうしろの山です。"),
    "kalambo": ("ザンビア・タンザニア", "ザンビアとタンザニアの国境を流れ落ちる、高さ約220mの滝。2023年には、ここで47万年ほど前の、世界でいちばん古い木の組み物が見つかりました。"),
    "katavi": ("タンザニア", "タンザニアの西の、訪れる人の少ない国立公園。乾季には、残った水たまりに何百頭ものカバが集まります。写真は公園の夕暮れです。"),
    "gombe": ("タンザニア", "タンガニーカ湖のほとりの国立公園。1960年からジェーン・グドールさんが野生のチンパンジーを観察し、チンパンジーが道具を使うことを見つけました。写真は公園の前の湖です。"),
    "volcanoes": ("ルワンダ", "ルワンダ・ウガンダ・コンゴの国境に並ぶ火山の山々。世界に1,000頭ほどしかいないマウンテンゴリラが、写真のように山の森でくらしています。"),
    "rwenzori": ("ウガンダ", "赤道のすぐそばなのに、雪と氷河をかぶる山々。「月の山」とも呼ばれ、ナイル川の水源のひとつです。"),
    "murchison": ("ウガンダ", "ナイル川が幅7mほどの岩のすき間に押しこまれ、43m下へ落ちる滝。まわりはウガンダでいちばん大きな国立公園です。"),
    "juba": ("南スーダン", "2011年に独立した、世界でいちばん新しい国、南スーダンの首都。白ナイル川のほとりにあります。"),
    "sudd": ("南スーダン", "白ナイル川が広がってできた、世界最大級の湿地。雨季には本州の半分ほどの広さになり、人々は写真のような小舟で漁をし、牛を連れて移り住みます。"),
    "nuba": ("スーダン", "スーダンの真ん中にある山々。50をこえる民族がくらし、伝統のすもう（レスリング）がさかんなことで知られます。"),
    "marra": ("スーダン", "サハラ砂漠の南のはしにそびえる、標高約3,000mの火山。写真のデリバ火口には、色のちがう2つの湖があります。"),
    "ennedi": ("チャド", "サハラ砂漠の中の砂岩の台地で、風がけずった石のアーチや岩の柱が並びます。写真のような水場（ゲルタ）にはラクダが水を飲みに集まり、砂漠なのにワニが生き残っています。世界遺産です。"),
    "ounianga": ("チャド", "サハラ砂漠の真ん中に、18もの湖が並ぶ場所。雨はほとんど降りませんが、地下の古い水がわき出しています。世界遺産です。"),
    "kufra": ("リビア", "サハラ砂漠のオアシス。地下からくみ上げた水を、回る長いスプリンクラーでまく丸い畑が並び、宇宙からも見えます。写真は国際宇宙ステーションから撮ったものです。"),
    "awjila": ("リビア", "2,000年以上前の歴史家ヘロドトスも書き残した、砂漠の古いオアシス。ナツメヤシが育ち、泥れんがの古いモスクが残ります。写真はオアシスの畑です。"),
    "cyrene": ("リビア", "2,600年ほど前にギリシャ人が開いた、北アフリカでいちばん大きなギリシャの町の跡。写真はローマ時代の浴場の柱で、世界遺産です。"),
    "crete": ("ギリシャ", "ギリシャでいちばん大きな島。写真のクノッソス宮殿は4,000年ほど前のミノア文明の宮殿で、牛の頭をもつ怪物ミノタウロスの迷宮の物語のもとになったと言われます。"),
    "santorini": ("ギリシャ", "3,600年ほど前の大きな噴火でできた、三日月の形の島。がけの上に、白い家と青い屋根の教会が並びます。写真はイアの町です。"),
    "athens": ("ギリシャ", "民主政治が生まれた、ギリシャの首都。写真のパルテノン神殿は、2,400年あまり前に、町の守り神アテナのために建てられました。"),
    "delphi": ("ギリシャ", "古代ギリシャで「世界のへそ」と考えられた聖地。写真のアポロン神殿では、巫女が神のお告げ（神託）を伝え、王たちも相談に来ました。世界遺産です。"),
    "corfu": ("ギリシャ", "ギリシャの西、イオニア海にうかぶ島。長くヴェネツィアに治められたため、写真の旧市街にはイタリア風の建物が並び、世界遺産になっています。"),
    "alberobello": ("イタリア", "とんがり屋根の白い石の家「トゥルッリ」が1,000軒以上並ぶ町。しっくいを使わずに石を積んで作られ、世界遺産です。"),
    "pompeii": ("イタリア", "西暦79年、ヴェスヴィオ火山の噴火で灰にうまった古代ローマの町。写真の広場のうしろにそびえるのが、その火山です。"),
    "rome": ("イタリア", "2,000年以上の歴史があるイタリアの首都。写真のサン・ピエトロ大聖堂は、町の中にある世界でいちばん小さな国、バチカン市国にあります。"),
    "florence": ("イタリア", "ルネサンスが花開いた、メディチ家の町。写真のドゥオーモ（大聖堂）の赤いドームは、15世紀にブルネレスキが、下から支える木の枠を使わずに組み上げました。"),
    "venice": ("イタリア", "海の上の118の小さな島を、400ほどの橋でつないだ水の都。車は走れず、写真の大運河を船が行き来します。奥の橋はリアルト橋です。"),
    "salzburg": ("オーストリア", "モーツァルトが生まれた町。名前は「塩の城」という意味で、近くの山でとれる塩で栄えました。写真は丘の上のホーエンザルツブルク城と旧市街です。"),
    "prague": ("チェコ", "「百塔の町」と呼ばれる、チェコの首都。写真の旧市街広場のティーン教会は、2本の黒いとがった塔が目じるしです。"),
    "wittenberg": ("ドイツ", "1517年、マルティン・ルターがこの町で95か条の論題を出し、宗教改革が始まりました。写真の城教会の扉に、それを貼り出したと伝わっています。"),
    "hamelin": ("ドイツ", "「ハーメルンの笛吹き男」の話で知られる、ヴェーザー川のほとりの町。1284年に130人の子どもがいなくなったという記録が、話のもとになっています。"),
    "amsterdam": ("オランダ", "海より低い土地に、運河を網の目のようにめぐらせたオランダの首都。写真のように、間口のせまい背の高い家が運河ぞいに並びます。"),
    "bruges": ("ベルギー", "中世に毛織物の取り引きで栄えた運河の町。町並みがそのまま残り、「北のヴェネツィア」と呼ばれます。写真はローゼンフート河岸です。"),
    "london": ("イギリス", "テムズ川が流れるイギリスの首都。写真のウェストミンスター宮殿は国会議事堂で、時計塔の大きな鐘の名前がビッグ・ベンです。"),
    "stonehenge": ("イギリス", "5,000年ほど前から作られた、平原に大きな石が輪に並ぶ遺跡。夏至の日には、日の出の方向と石の並びがそろいます。"),
    "cotswolds": ("イギリス", "なだらかな丘に、はちみつ色の石の家が並ぶ田舎。中世にはヒツジの毛（羊毛）の取引で栄えました。"),
    "lakedistrict": ("イギリス", "イングランドでいちばん高い山々と、たくさんの湖がある国立公園。ピーターラビットの作者ビアトリクス・ポターが暮らし、写真のハードウィック種のヒツジを守る活動もしていました。"),
    "edinburgh": ("イギリス", "スコットランドの首都。写真のエディンバラ城は、大昔の火山の岩の上に建っています。夏は町じゅうが芸術祭でにぎわいます。"),
    "orkney": ("イギリス", "スコットランドの北の島々。写真のスカラ・ブレイは5,000年ほど前の石の家の村で、ストーンヘンジやピラミッドより古く、石のベッドや棚も残っています。"),
    "shetland": ("イギリス", "イギリスのいちばん北の島々で、小さなシェトランドポニーや、セーターのフェアアイル柄のふるさと。写真はフェア島の港です。"),
    "bergen": ("ノルウェー", "フィヨルドの入り口にある港町。写真のブリッゲンは、中世にハンザ同盟の商人たちが干しダラを取り引きした木の倉庫街で、世界遺産です。"),
    "oslo": ("ノルウェー", "ノルウェーの首都。写真のオペラハウスは氷山のような白い大理石の建物で、ななめの屋根の上を歩いて登れます。"),
    "stockholm": ("スウェーデン", "14の島の上に広がる、スウェーデンの首都。写真のガムラ・スタンは13世紀からの旧市街で、ノーベル賞の博物館もあります。"),
    "aland": ("フィンランド", "スウェーデンとフィンランドのあいだの海にうかぶ、6,000をこえる島々。フィンランドの一部ですが、スウェーデン語を話し、自分たちの旗や切手を持っています。"),
    "helsinki": ("フィンランド", "「バルト海の乙女」と呼ばれる、フィンランドの首都。写真の白いヘルシンキ大聖堂は、元老院広場の上に立つ町のしるしです。"),
    "petersburg": ("ロシア", "1703年にピョートル大帝が海辺の湿地に作った、ロシアの昔の首都。写真の冬宮殿は今はエルミタージュ美術館になっていて、300万点をこえる作品があります。"),
    "novgorod": ("ロシア", "9世紀からの記録が残る、ロシアでもっとも古い町のひとつ。写真のクレムリン（城塞）の中には、ロシアで最も古い教会のひとつ、聖ソフィア大聖堂があります。"),
    "tver": ("ロシア", "ヴォルガ川のほとりの古い町。15世紀、この町の商人アファナーシー・ニキーチンはインドまで旅をして、旅行記を書き残しました。"),
    "moscow": ("ロシア", "ロシアの首都。写真の聖ワシリイ大聖堂は、16世紀にイヴァン雷帝が建てさせた、色とりどりのたまねぎ形の屋根の教会で、赤の広場に立っています。"),
    "suzdal": ("ロシア", "モスクワの北東の「黄金の環」と呼ばれる古い町々のひとつ。小さな町にたくさんの教会や修道院が並び、まわりにはのどかな畑と川が広がります。"),
    "nizhny": ("ロシア", "ヴォルガ川とオカ川が合わさるところの大きな町。写真のクレムリンの赤いれんがの城壁は、丘の上を2kmほど囲んでいます。"),
    "kazan": ("ロシア", "タタールスタン共和国の首都。写真のカザン・クレムリンの中には、イスラム教のモスクとロシア正教の大聖堂が並んで建っています。世界遺産です。"),
    "izhevsk": ("ロシア", "ウドムルト共和国の首都で、昔から鉄の工場の町。写真は町の大天使ミハイル教会です。2012年の歌の大会ユーロビジョンで2位になった、おばあちゃんたちのグループもこの共和国の村の人たちです。"),
    "kungur": ("ロシア", "ウラル山脈の西のふもとの町。写真のクングール氷の洞窟は長さ5kmをこえる石こうの洞窟で、中は一年じゅう氷がとけません。"),
    "yekaterinburg": ("ロシア", "ウラル山脈の東の大きな町で、近くにヨーロッパとアジアの境目の碑があります。写真の「血の上の教会」は、ロシア最後の皇帝の一家が1918年に命をうばわれた場所に建てられました。"),
    "tyumen": ("ロシア", "1586年にできた、シベリアで最初のロシアの町。今は石油や天然ガスの仕事で大きくなりました。写真は町の十字架挙栄教会です。"),
    "tobolsk": ("ロシア", "長くシベリアの中心だった古い町で、丘の上にシベリアでただひとつの石のクレムリンがあります。写真はクレムリンの中の商館です。"),
    "omsk": ("ロシア", "イルティシ川のほとりの大きな町。作家ドストエフスキーは、若いころこの町の監獄で4年をすごしました。写真は、昔のとりでの門をもとにした「イルティシ門」です。"),
    "vasyugan": ("ロシア", "九州よりも広い、世界最大級の湿原。写真のように森と沼のあいだを川がくねくねと流れ、道はほとんどありません。"),
    "novosibirsk": ("ロシア", "シベリアでいちばん大きな町で、オビ川にシベリア鉄道の橋がかかったことから生まれました。写真のオペラ・バレエ劇場は、ロシアでいちばん大きな劇場です。"),
    "altai": ("ロシア", "ロシア・カザフスタン・中国・モンゴルの4つの国が出会う山々。写真のカトゥニ川は、エメラルド色の水が流れる、アルタイの大きな川です。"),
    "teletskoye": ("ロシア", "アルタイの山奥にある、長さ約78kmの深い湖。「小さなバイカル」とも呼ばれ、まわりはタイガの森です。世界遺産「アルタイの黄金山地」の一部です。"),
    "kyzyl": ("ロシア・トゥバ", "トゥバ共和国の首都で、「アジアの中心」の記念碑が立つ町。遊牧のくらしと、のどの奥で2つの音を同時に出す歌「ホーメイ」で知られます。写真は町とエニセイ川です。"),
    "khovsgol": ("モンゴル", "モンゴルの北のはしにある、すんだ水の大きな湖で、「モンゴルの青い真珠」と呼ばれます。まわりの森では、トナカイを飼ってくらす人たちもいます。"),
    "baikal": ("ロシア", "世界でいちばん深く（1,642m）、いちばん古い湖。世界の湖と川の淡水の約20%がここにあります。写真はオリホン島のシャーマン岩です。"),
    "ulanude": ("ロシア", "ブリヤート共和国の首都で、ロシアの仏教の中心地。写真のイヴォルギンスキー・ダツァンはチベット仏教のお寺で、ブリヤートの人たちがお参りに来ます。"),
    "chita": ("ロシア", "シベリア鉄道ぞいの町。19世紀には、ロシア皇帝に反乱を起こした「デカブリスト」の人たちがこの地に流されてきました。写真は丘から見た町です。"),
    "nerchinsk": ("ロシア", "1689年に、ロシアと清（中国）が初めて国境を決めた「ネルチンスク条約」の町。写真は町の復活大聖堂です。"),
    "mohe": ("中国", "中国でいちばん北にある町で、冬はマイナス40℃をこえる寒さになります。夏至のころは夜も空が明るく、オーロラが見えることもあります。写真は冬の漠河の景色です。"),
    "blagoveshchensk": ("ロシア", "アムール川をはさんで、向かいの岸が中国の黒河という国境の町。写真の川ぞいの道からは、中国の町並みが見えます。"),
    "birobidzhan": ("ロシア", "1934年にできたユダヤ自治州の中心の町。駅の名前の看板には、ロシア語といっしょにユダヤの言葉（イディッシュ語）が書かれています。写真は駅前の広場です。"),
    "khabarovsk": ("ロシア", "アムール川のほとりの、極東ロシアの大きな町。冬は川が凍り、その上を人が歩けます。写真は空から見た町と川です。"),
    "sikhotealin": ("ロシア", "日本海にそってのびる山脈。アムールトラやヒグマがすむ森が広がり、一部は世界遺産になっています。"),
    "sakhalin": ("ロシア", "北海道の北にある細長い島で、日本では樺太とも呼ばれます。写真はオホーツク海に面したチーヒー岬の海岸です。"),
    "wakkanai": ("日本", "日本のいちばん北の町。写真の宗谷岬は日本の最北端で、晴れた日には海の向こうにサハリンが見えます。"),
    "sapporo": ("日本", "北海道の中心の町。写真の大通公園では、毎年2月に、大きな雪や氷の像が並ぶ「さっぽろ雪まつり」が開かれます。"),
    "hakodate": ("日本", "北海道の南の港町で、1859年に日本で最初に外国に開かれた港のひとつ。写真のように、函館山から見る、海にはさまれた町の景色が有名です。"),
    "hiraizumi": ("日本", "900年ほど前、奥州藤原氏が栄えた町。写真は中尊寺の金色堂を守る建物（覆堂）で、中の金色堂は金ぱくでおおわれた、全体が金色のお堂です。世界遺産です。"),
    "nikko": ("日本", "徳川家康をまつる日光東照宮の町。写真の陽明門は500をこえる彫刻でかざられ、一日じゅう見ていても飽きないことから「日暮門」とも呼ばれます。旅のゴールの東京まで、あと少しです。"),
}

# 地図に出す地域の名前（日本語, English, 経度, 緯度）。旅の全体を見るときだけ出す
REGIONS = [
    ("アジア", "Asia", 95, 40),
    ("ロシア", "Russia", 80, 61),
    ("中東", "Middle East", 46, 23),
    ("アフリカ", "Africa", 19, 3),
    ("ヨーロッパ", "Europe", 32, 50),
]

BOX = (-30, 165, -40, 68)   # 経度・緯度の範囲（この中にかかる陸だけを入れる）
TOL = 0.04                  # 間引き（度）
MIN_AREA = 0.02             # これより小さい島は入れない（度²）


ROAD = 1.3    # 道のり ÷ まっすぐの距離（道は曲がっているので）
SPEED = 70    # 車の平均の速さ（km/時）


def drive_h(a, b):   # 町 a から町 b まで、車で走ったときの時間（地球の上のまっすぐの距離 × ROAD ÷ SPEED。海の上も走ったことにする）
    la1, lo1, la2, lo2 = map(math.radians, (a[4], a[3], b[4], b[3]))
    d = 2 * 6371 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
    return round(d * ROAD / SPEED, 2)


def merc(lon, lat):
    lat = max(-80, min(80, lat))
    return lon, -math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))


def simplify(pts, tol):
    """Douglas–Peucker（両はしは残す）"""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1
        n = math.hypot(dx, dy) or 1e-12
        best, idx = 0, -1
        for i in range(a + 1, b):
            x, y = pts[i]
            d = abs(dy * (x - x1) - dx * (y - y1)) / n if (dx or dy) else math.hypot(x - x1, y - y1)
            if d > best:
                best, idx = d, i
        if best > tol and idx > 0:
            keep[idx] = True
            stack += [(a, idx), (idx, b)]
    return [p for p, k in zip(pts, keep) if k]


def area(pts):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2


def rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        yield from poly


def path_of(geojson, min_area):
    out = []
    for f in json.loads(Path(geojson).read_text())["features"]:
        for ring in rings(f["geometry"]):
            lons = [p[0] for p in ring]
            lats = [p[1] for p in ring]
            if max(lons) < BOX[0] or min(lons) > BOX[1] or max(lats) < BOX[2] or min(lats) > BOX[3]:
                continue
            pts = simplify([merc(*p[:2]) for p in ring], TOL)
            if len(pts) < 4 or area(pts) < min_area:
                continue
            if pts[0] == pts[-1]:
                pts = pts[:-1]
            out.append("M" + "L".join(f"{x:.2f} {y:.2f}".replace(".00", "").replace("-0 ", "0 ") for x, y in pts) + "Z")
    return "".join(out)


def borders_of(geojson):
    """国境の線（ne_50m_admin_0_boundary_lines_land）。もめている境（Disputed）は入れない"""
    out = []
    for f in json.loads(Path(geojson).read_text())["features"]:
        if f["properties"]["FEATURECLA"].startswith("Disputed"):
            continue
        g = f["geometry"]
        for line in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            lons, lats = [p[0] for p in line], [p[1] for p in line]
            if max(lons) < BOX[0] or min(lons) > BOX[1] or max(lats) < BOX[2] or min(lats) > BOX[3]:
                continue
            pts = simplify([merc(*p[:2]) for p in line], TOL)
            out.append("M" + "L".join(f"{x:.2f} {y:.2f}".replace(".00", "").replace("-0 ", "0 ") for x, y in pts))
    return "".join(out)


# 国の名前（Natural Earth の NAME_JA）を短くする。None は出さない（町の名前と重なる・国の一部として扱う所）
COUNTRY_JA = {"中華人民共和国": "中国", "大韓民国": "韓国", "朝鮮民主主義人民共和国": "北朝鮮", "中華民国": "台湾", "モンゴル国": "モンゴル",
              "マリ共和国": "マリ", "タイ王国": "タイ", "コソボ共和国": "コソボ", "南アフリカ共和国": "南アフリカ", "中央アフリカ共和国": "中央アフリカ",
              "北キプロス・トルコ共和国": None, "ソマリランド": None, "シアチェン氷河": None, "オーランド諸島": None}


def inside(pt, ring):   # 点が多角形の中か（横に線をのばして、辺を何回横切るか）
    x, y, n = pt[0], pt[1], False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            n = not n
    return n


def countries_of(geojson):
    """国の名前と置く所（LABEL_X・LABEL_Y）と、いちばん大きな陸の幅（地図で寄ったとき、国が名前より広く見える国だけ名前を出す）。
    a は国の中のほかの置き場所（寄って見て、LABEL の点が画面の外のときに使う。国の幅に合わせた間かくの格子で、まわりも国の中の点）"""
    out = []
    for f in json.loads(Path(geojson).read_text())["features"]:
        p = f["properties"]
        if p["TYPE"] == "Dependency" or not (BOX[0] <= p["LABEL_X"] <= BOX[1] and BOX[2] <= p["LABEL_Y"] <= BOX[3]):
            continue
        ja = COUNTRY_JA.get(p["NAME_JA"], p["NAME_JA"])
        if not ja:
            continue
        main = max(([merc(*q[:2]) for q in r] for r in rings(f["geometry"])), key=area)
        xs, ys = [q[0] for q in main], [q[1] for q in main]
        w = max(xs) - min(xs)
        s = min(3, max(0.6, w / 8))
        a = []
        for i in range(1, int((max(xs) - min(xs)) / s) + 1):
            for j in range(1, int((max(ys) - min(ys)) / s) + 1):
                q = (min(xs) + i * s, min(ys) + j * s)
                if all(inside((q[0] + dx, q[1] + dy), main) for dx, dy in ((0, 0), (s * .6, 0), (-s * .6, 0), (0, s * .3), (0, -s * .3))):
                    a.append([round(q[0], 1), round(q[1], 1)])
        x, y = merc(p["LABEL_X"], p["LABEL_Y"])
        a.sort(key=lambda q: math.hypot(q[0] - x, q[1] - y))   # 真ん中に近い順（地図では、収まるいちばん近い所に名前を置く）
        out.append({"ja": ja, "en": p["NAME"], "x": round(x, 2), "y": round(y, 2), "w": round(w, 2), "a": a})
    return sorted(out, key=lambda c: -c["w"])


def fetch_gifts():
    """trip/gifts.json の写真を取り込む。町ごとに、trip.json に入れる形で返す"""
    path = OUT / "gifts.json"
    if not path.exists():
        return {}
    sys.path.insert(0, str(ROOT / "tools"))
    from fetch_photos import get, info, save
    g = json.loads(path.read_text())
    (OUT / "gifts" / "t").mkdir(parents=True, exist_ok=True)
    out, keys = {}, {}
    for slug, items in g.items():
        for it in items:
            key = re.sub(r"[^a-z0-9]+", "-", Path(it["src"]).stem.lower()).strip("-")[:70]
            if len(key) < 8 or keys.get(key, it["src"]) != it["src"]:   # ヘブライ語などの名前は英数字が残らないので、名前から作った符号にする。
                key = (key + "-" if key else "") + hashlib.md5(it["src"].encode()).hexdigest()[:10]   # 70文字で切ると同じになる別の写真も
            keys[key] = it["src"]
            img, th = OUT / "gifts" / f"{key}.jpg", OUT / "gifts" / "t" / f"{key}.jpg"
            if not img.exists() or "author" not in it:
                url, meta = info(it["src"])
                it.update(meta)
                save(get(url), img)
                path.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n")   # 途中で止まっても、取り込んだ分は残す
            if not th.exists():
                with Image.open(img) as im:
                    ImageOps.fit(im.convert("RGB"), (240, 240), Image.LANCZOS).save(th, quality=80, optimize=True)
            out.setdefault(slug, []).append({"ja": it["ja"], "en": it["en"], "img": f"trip/gifts/{key}.jpg", "thumb": f"trip/gifts/t/{key}.jpg",
                                             "src": it["src"], "author": it["author"], "license": it["license"], "desc": it.get("desc", "")})
    path.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n")
    print(f"もらえる写真 {sum(len(v) for v in out.values())} 枚")
    return out


def town_photo(slug, photo, towns):
    """町の写真: 「教科書/画像」なら教科書の写真、ほかは Commons のファイル名で trip/towns/<slug>.jpg に取り込む（撮影者などは trip/towns.json）"""
    if not photo.lower().endswith((".jpg", ".jpeg", ".png")):
        book, name = photo.split("/")
        img = ROOT / "books" / book / "images" / f"{name}.jpg"
        p = next((p for p in json.loads((ROOT / "books" / book / "photos.json").read_text()) if p["file"] == f"{name}.jpg"), None)
        if not img.exists() or not p:
            sys.exit(f"写真がありません: {photo}")
        return img, p
    img, t = OUT / "towns" / f"{slug}.jpg", towns.get(slug)
    if not img.exists() or not t or t["src"] != photo:
        sys.path.insert(0, str(ROOT / "tools"))
        from fetch_photos import get, info, save
        url, meta = info(photo)
        (OUT / "towns").mkdir(exist_ok=True)
        save(get(url), img)
        towns[slug] = t = {"src": photo, **meta}
        (OUT / "towns.json").write_text(json.dumps(towns, ensure_ascii=False, indent=1) + "\n")   # 途中で止まっても、取り込んだ分は残す
    return img, t


def main():
    src_dir = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    OUT.mkdir(exist_ok=True)
    stops = []
    gifts = fetch_gifts()
    tpath = OUT / "towns.json"
    towns = json.loads(tpath.read_text()) if tpath.exists() else {}
    for i, (slug, ja, en, lon, lat, photo) in enumerate(STOPS):
        h = drive_h(STOPS[i - 1], STOPS[i]) if i else 0
        img, p = town_photo(slug, photo, towns)
        thumb = OUT / f"{slug}.jpg"
        if slug != "home" and (not thumb.exists() or thumb.stat().st_mtime < img.stat().st_mtime):
            with Image.open(img) as im:
                ImageOps.fit(im.convert("RGB"), (240, 160), Image.LANCZOS).save(thumb, quality=82, optimize=True)
        x, y = merc(lon, lat)
        country, desc = NOTES["tokyo" if slug == "home" else slug]
        stops.append({"ja": ja, "en": en, "x": round(x, 2), "y": round(y, 2), "h": h, "country": country, "desc": desc,
                      "gifts": gifts.get(slug, []), "img": img.relative_to(ROOT).as_posix(), "thumb": f"trip/{'tokyo' if slug == 'home' else slug}.jpg",
                      "src": p["src"], "author": p.get("author", ""), "license": p.get("license", "")})
    used = {s[0] for s in STOPS}
    if any(k not in used for k in towns):   # 道すじから外した町の写真は消す
        for k in [k for k in towns if k not in used]:
            towns.pop(k)
            (OUT / "towns" / f"{k}.jpg").unlink(missing_ok=True)
        tpath.write_text(json.dumps(towns, ensure_ascii=False, indent=1) + "\n")
    regions = [{"ja": ja, "en": en, "x": round(merc(lon, lat)[0], 2), "y": round(merc(lon, lat)[1], 2)} for ja, en, lon, lat in REGIONS]
    old = json.loads((OUT / "trip.json").read_text()) if (OUT / "trip.json").exists() else {}
    if (src_dir / "ne_50m_land.geojson").exists():
        land, lakes = path_of(src_dir / "ne_50m_land.geojson", MIN_AREA), path_of(src_dir / "ne_50m_lakes.geojson", 0.15)
    else:   # geojson がなければ、今の trip.json の地図をそのまま使う（町や写真だけ直すとき）
        land, lakes = old["land"], old["lakes"]
        print("地図は今の trip.json のまま")
    if (src_dir / "ne_50m_admin_0_countries.geojson").exists():   # 国境と国の名前（寄って見るときに出す）
        borders, countries = borders_of(src_dir / "ne_50m_admin_0_boundary_lines_land.geojson"), countries_of(src_dir / "ne_50m_admin_0_countries.geojson")
    else:
        borders, countries = old.get("borders", ""), old.get("countries", [])
    data = {"stops": stops, "regions": regions, "land": land, "lakes": lakes, "borders": borders, "countries": countries}
    (OUT / "trip.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    total = round(sum(s["h"] for s in stops), 1)
    print(f"{len(stops)} 町、全部で {total} 時間、trip.json {len((OUT / 'trip.json').read_bytes()) // 1024} KB")


if __name__ == "__main__":
    main()
