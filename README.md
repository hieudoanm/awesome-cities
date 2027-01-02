# Awesome Cities [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

![cities](https://img.shields.io/badge/cities-512-2dd4bf)
![countries](https://img.shields.io/badge/countries-195-7c6cf0)
[![Contributors](https://img.shields.io/github/contributors/hieudoanm/awesome-cities)](https://github.com/hieudoanm/awesome-cities/graphs/contributors)
[![Stars](https://img.shields.io/github/stars/hieudoanm/awesome-cities?style=flat)](https://github.com/hieudoanm/awesome-cities)

![Awesome Cities — pixel-art skylines and a machine-readable city corpus](assets/branding/svg/og.svg)

A curated, machine-readable corpus of the world's significant cities — every
national capital plus the major non-capitals — paired with deterministic
pixel-art skylines and a native macOS explorer app.

## Contents

- [Overview](#overview)
- [At a glance](#at-a-glance)
- [Pixel-art skylines](#pixel-art-skylines)
- [Download the app](#download-the-app)
- [Explore regions](#explore-regions)
- [City directory](#city-directory)
  - [Africa](#africa)
  - [Asia](#asia)
  - [Europe](#europe)
  - [North America](#north-america)
  - [Oceania](#oceania)
  - [South America](#south-america)
- [Inclusion criteria](#inclusion-criteria)
- [Data & attribution](#data--attribution)
- [About](#about)

## Overview

Awesome Cities combines three complementary artifacts. **The corpus** in
`packages/data/csv/` is structured CSV data: 195 countries with UN-style regions
and 512 cities keyed to them. **The art collection** in `packages/assets/arts/`
holds a pixel-art skyline for every city in the corpus, generated
deterministically in code — never drawn in an editor — at exactly 180×60 pixels
— transparent-background silhouettes, grouped by continent, region, and country.
**The app** in `packages/apps/` is a native macOS explorer: a Touch Bar strip of
skylines, pickers, and a detail pane, fully offline.

The corpus is reusable as a dataset, not only readable as a list: slugs are
stable identifiers, every city joins to its country by ISO code, and the art
collection keys off the same slugs.

## At a glance

|                |                   |                |                       |
| -------------- | ----------------- | -------------- | --------------------- |
| **512** cities | **195** countries | **22** regions | **512** city skylines |

## Pixel-art skylines

[![Fifteen skylines from the corpus — london, new york, chicago, paris, tokyo, cairo, sydney, rio de janeiro, new delhi, toronto, ho chi minh city, hanoi, hue, can tho, hai phong](packages/assets/arts/sprites/showcase.png)](https://hieudoanm.github.io/awesome-cities/)

Every one of the **512** cities carries a deterministic 180×60 transparent
skyline — generated in code, never drawn in an editor — compositing bespoke
landmark sprites over span-aware urban fabric. The
[landing page](https://hieudoanm.github.io/awesome-cities/) streams the scenes
live from this repository; regenerate the composite above with
`python3 packages/assets/arts/scripts/export_showcase.py`.

**Browse all 512 interactively** on the
[explore page](https://hieudoanm.github.io/awesome-cities/explore) — search and
continent filters, every scene streamed live. Or scroll the whole corpus in one
image (`python3 packages/assets/arts/scripts/export_contact_sheet.py`
regenerates it):

<details>
<summary>Full contact sheet — all 512 skylines</summary>

![All 512 city skylines grouped by continent](packages/assets/arts/sprites/cities-contact-sheet.png)

</details>

## Download the app

The macOS explorer is distributed as a DMG installer (with a zipped `.app` also
available) on
[GitHub Releases](https://github.com/hieudoanm/awesome-cities/releases) — early
builds are unsigned, so right-click → Open on first launch. The landing site at
[hieudoanm.github.io/awesome-cities](https://hieudoanm.github.io/awesome-cities/)
is the download page.

```sh
curl -fsSL https://raw.githubusercontent.com/hieudoanm/awesome-cities/master/scripts/install.sh | bash
```

## Explore regions

| Continent     | Regions | Countries | Cities |
| ------------- | ------: | --------: | -----: |
| Africa        |       5 |        54 |     79 |
| Asia          |       5 |        48 |    281 |
| Europe        |       4 |        44 |     52 |
| North America |       3 |        23 |     48 |
| Oceania       |       4 |        14 |     20 |
| South America |       1 |        12 |     32 |

## City directory

The full directory below is generated from `packages/data/csv/cities.csv` and
`packages/data/csv/countries.csv` — do not edit it by hand. Capitals are tagged
`· capital`.

## Africa

### Eastern Africa

#### Burundi

- [Gitega](https://en.wikipedia.org/wiki/Gitega) — capital.

#### Comoros

- [Moroni](https://en.wikipedia.org/wiki/Moroni) — capital.

#### Djibouti

- [Djibouti City](https://en.wikipedia.org/wiki/Djibouti_City) — capital.

#### Eritrea

- [Asmara](https://en.wikipedia.org/wiki/Asmara) — capital.

#### Ethiopia

- [Addis Ababa](https://en.wikipedia.org/wiki/Addis_Ababa) — capital.

#### Kenya

- [Kakamega](https://en.wikipedia.org/wiki/Kakamega)
- [Nairobi](https://en.wikipedia.org/wiki/Nairobi) — capital.

#### Madagascar

- [Antananarivo](https://en.wikipedia.org/wiki/Antananarivo) — capital.

#### Malawi

- [Lilongwe](https://en.wikipedia.org/wiki/Lilongwe) — capital.

#### Mauritius

- [Port Louis](https://en.wikipedia.org/wiki/Port_Louis) — capital.

#### Mozambique

- [Maputo](https://en.wikipedia.org/wiki/Maputo) — capital.

#### Rwanda

- [Kigali](https://en.wikipedia.org/wiki/Kigali) — capital.

#### Seychelles

- [Victoria](https://en.wikipedia.org/wiki/Victoria) — capital.

#### Somalia

- [Mogadishu](https://en.wikipedia.org/wiki/Mogadishu) — capital.

#### South Sudan

- [Juba](https://en.wikipedia.org/wiki/Juba) — capital.

#### Tanzania

- [Dar es Salaam](https://en.wikipedia.org/wiki/Dar_es_Salaam)
- [Dodoma](https://en.wikipedia.org/wiki/Dodoma) — capital.

#### Uganda

- [Kampala](https://en.wikipedia.org/wiki/Kampala) — capital.

#### Zambia

- [Lusaka](https://en.wikipedia.org/wiki/Lusaka) — capital.

#### Zimbabwe

- [Harare](https://en.wikipedia.org/wiki/Harare) — capital.

### Middle Africa

#### Angola

- [Luanda](https://en.wikipedia.org/wiki/Luanda) — capital.

#### Cameroon

- [Douala](https://en.wikipedia.org/wiki/Douala) — Littoral.
- [Yaoundé](https://en.wikipedia.org/wiki/Yaoundé) — capital.

#### Central African Republic

- [Bangui](https://en.wikipedia.org/wiki/Bangui) — capital.

#### Chad

- [N'Djamena](https://en.wikipedia.org/wiki/N'Djamena) — capital.

#### Congo

- [Brazzaville](https://en.wikipedia.org/wiki/Brazzaville) — capital.

#### Democratic Republic of the Congo

- [Kinshasa](https://en.wikipedia.org/wiki/Kinshasa) — capital.
- [Kisangani](https://en.wikipedia.org/wiki/Kisangani)
- [Lubumbashi](https://en.wikipedia.org/wiki/Lubumbashi)
- [Mbuji-Mayi](https://en.wikipedia.org/wiki/Mbuji-Mayi)

#### Equatorial Guinea

- [Malabo](https://en.wikipedia.org/wiki/Malabo) — capital.

#### Gabon

- [Libreville](https://en.wikipedia.org/wiki/Libreville) — capital.

#### Sao Tome and Principe

- [São Tomé](https://en.wikipedia.org/wiki/São_Tomé) — capital.

### Northern Africa

#### Algeria

- [Algiers](https://en.wikipedia.org/wiki/Algiers) — capital.

#### Egypt

- [Alexandria](https://en.wikipedia.org/wiki/Alexandria)
- [Cairo](https://en.wikipedia.org/wiki/Cairo) — capital.
- [Giza](https://en.wikipedia.org/wiki/Giza)

#### Libya

- [Tripoli](https://en.wikipedia.org/wiki/Tripoli) — capital.

#### Morocco

- [Casablanca](https://en.wikipedia.org/wiki/Casablanca)
- [Rabat](https://en.wikipedia.org/wiki/Rabat) — capital.

#### Sudan

- [Khartoum](https://en.wikipedia.org/wiki/Khartoum) — capital.
- [Omdurman](https://en.wikipedia.org/wiki/Omdurman)

#### Tunisia

- [Tunis](https://en.wikipedia.org/wiki/Tunis) — capital.

### Southern Africa

#### Botswana

- [Gaborone](https://en.wikipedia.org/wiki/Gaborone) — capital.

#### Eswatini

- [Mbabane](https://en.wikipedia.org/wiki/Mbabane) — capital.

#### Lesotho

- [Maseru](https://en.wikipedia.org/wiki/Maseru) — capital.

#### Namibia

- [Windhoek](https://en.wikipedia.org/wiki/Windhoek) — capital.

#### South Africa

- [Cape Town](https://en.wikipedia.org/wiki/Cape_Town) — Western Cape.
- [Durban](https://en.wikipedia.org/wiki/Durban) — KwaZulu-Natal.
- [Johannesburg](https://en.wikipedia.org/wiki/Johannesburg) — Gauteng.
- [Pretoria](https://en.wikipedia.org/wiki/Pretoria) — capital.
- [Soweto](https://en.wikipedia.org/wiki/Soweto)

### Western Africa

#### Benin

- [Porto-Novo](https://en.wikipedia.org/wiki/Porto-Novo) — capital.

#### Burkina Faso

- [Ouagadougou](https://en.wikipedia.org/wiki/Ouagadougou) — capital.

#### Cabo Verde

- [Praia](https://en.wikipedia.org/wiki/Praia) — capital.

#### Côte d'Ivoire

- [Abidjan](https://en.wikipedia.org/wiki/Abidjan)
- [Abobo](https://en.wikipedia.org/wiki/Abobo)
- [Yamoussoukro](https://en.wikipedia.org/wiki/Yamoussoukro) — capital.

#### Gambia

- [Banjul](https://en.wikipedia.org/wiki/Banjul) — capital.

#### Ghana

- [Accra](https://en.wikipedia.org/wiki/Accra) — capital.
- [Kumasi](https://en.wikipedia.org/wiki/Kumasi)

#### Guinea

- [Camayenne](https://en.wikipedia.org/wiki/Camayenne)
- [Conakry](https://en.wikipedia.org/wiki/Conakry) — capital.

#### Guinea-Bissau

- [Bissau](https://en.wikipedia.org/wiki/Bissau) — capital.

#### Liberia

- [Monrovia](https://en.wikipedia.org/wiki/Monrovia) — capital.

#### Mali

- [Bamako](https://en.wikipedia.org/wiki/Bamako) — capital.

#### Mauritania

- [Nouakchott](https://en.wikipedia.org/wiki/Nouakchott) — capital.

#### Niger

- [Niamey](https://en.wikipedia.org/wiki/Niamey) — capital.

#### Nigeria

- [Abuja](https://en.wikipedia.org/wiki/Abuja) — capital.
- [Benin City](https://en.wikipedia.org/wiki/Benin_City)
- [Ibadan](https://en.wikipedia.org/wiki/Ibadan)
- [Kaduna](https://en.wikipedia.org/wiki/Kaduna)
- [Kano](https://en.wikipedia.org/wiki/Kano)
- [Lagos](https://en.wikipedia.org/wiki/Lagos) — Lagos.
- [Onitsha](https://en.wikipedia.org/wiki/Onitsha)
- [Port Harcourt](https://en.wikipedia.org/wiki/Port_Harcourt)

#### Senegal

- [Dakar](https://en.wikipedia.org/wiki/Dakar) — capital.

#### Sierra Leone

- [Freetown](https://en.wikipedia.org/wiki/Freetown) — capital.

#### Togo

- [Lomé](https://en.wikipedia.org/wiki/Lomé) — capital.

## Asia

### Central Asia

#### Kazakhstan

- [Almaty](https://en.wikipedia.org/wiki/Almaty)
- [Astana](https://en.wikipedia.org/wiki/Astana) — capital.

#### Kyrgyzstan

- [Bishkek](https://en.wikipedia.org/wiki/Bishkek) — capital.

#### Tajikistan

- [Dushanbe](https://en.wikipedia.org/wiki/Dushanbe) — capital.

#### Turkmenistan

- [Ashgabat](https://en.wikipedia.org/wiki/Ashgabat) — capital.

#### Uzbekistan

- [Tashkent](https://en.wikipedia.org/wiki/Tashkent) — capital.

### East Asia

#### China

- [Anshan](https://en.wikipedia.org/wiki/Anshan)
- [Bao'an](https://en.wikipedia.org/wiki/Bao'an)
- [Baoding](https://en.wikipedia.org/wiki/Baoding)
- [Baoji](https://en.wikipedia.org/wiki/Baoji)
- [Baoshan](https://en.wikipedia.org/wiki/Baoshan)
- [Baotou](https://en.wikipedia.org/wiki/Baotou)
- [Bayan Nur](https://en.wikipedia.org/wiki/Bayan_Nur)
- [Bazhong](https://en.wikipedia.org/wiki/Bazhong)
- [Beijing](https://en.wikipedia.org/wiki/Beijing) — capital.
- [Bozhou](https://en.wikipedia.org/wiki/Bozhou)
- [Changchun](https://en.wikipedia.org/wiki/Changchun)
- [Changde](https://en.wikipedia.org/wiki/Changde)
- [Changsha](https://en.wikipedia.org/wiki/Changsha)
- [Changshu](https://en.wikipedia.org/wiki/Changshu)
- [Changzhou](https://en.wikipedia.org/wiki/Changzhou)
- [Chaozhou](https://en.wikipedia.org/wiki/Chaozhou)
- [Chengdu](https://en.wikipedia.org/wiki/Chengdu) — Sichuan.
- [Chengtangcun](https://en.wikipedia.org/wiki/Chengtangcun)
- [Chongqing](https://en.wikipedia.org/wiki/Chongqing)
- [Cixi](https://en.wikipedia.org/wiki/Cixi)
- [Dalian](https://en.wikipedia.org/wiki/Dalian)
- [Daqing](https://en.wikipedia.org/wiki/Daqing)
- [Datong](https://en.wikipedia.org/wiki/Datong)
- [Dazhou](https://en.wikipedia.org/wiki/Dazhou)
- [Dongguan](https://en.wikipedia.org/wiki/Dongguan)
- [Foshan](https://en.wikipedia.org/wiki/Foshan)
- [Fushun](https://en.wikipedia.org/wiki/Fushun)
- [Fuyang](https://en.wikipedia.org/wiki/Fuyang)
- [Fuzhou](https://en.wikipedia.org/wiki/Fuzhou)
- [Ganzhou](https://en.wikipedia.org/wiki/Ganzhou)
- [Guangzhou](https://en.wikipedia.org/wiki/Guangzhou) — Guangdong.
- [Guankou](https://en.wikipedia.org/wiki/Guankou)
- [Guilin](https://en.wikipedia.org/wiki/Guilin)
- [Guiyang](https://en.wikipedia.org/wiki/Guiyang)
- [Haikou](https://en.wikipedia.org/wiki/Haikou)
- [Handan](https://en.wikipedia.org/wiki/Handan)
- [Hangzhou](https://en.wikipedia.org/wiki/Hangzhou)
- [Harbin](https://en.wikipedia.org/wiki/Harbin)
- [Hefei](https://en.wikipedia.org/wiki/Hefei)
- [Heze](https://en.wikipedia.org/wiki/Heze)
- [Hohhot](https://en.wikipedia.org/wiki/Hohhot)
- [Huai'an](https://en.wikipedia.org/wiki/Huai'an)
- [Huainan](https://en.wikipedia.org/wiki/Huainan)
- [Huizhou](https://en.wikipedia.org/wiki/Huizhou)
- [Jiading](https://en.wikipedia.org/wiki/Jiading)
- [Jiangmen](https://en.wikipedia.org/wiki/Jiangmen)
- [Jiangyin](https://en.wikipedia.org/wiki/Jiangyin)
- [Jieyang](https://en.wikipedia.org/wiki/Jieyang)
- [Jilin](https://en.wikipedia.org/wiki/Jilin)
- [Jinan](https://en.wikipedia.org/wiki/Jinan)
- [Jinhua](https://en.wikipedia.org/wiki/Jinhua)
- [Jinjiang](https://en.wikipedia.org/wiki/Jinjiang)
- [Jinzhou](https://en.wikipedia.org/wiki/Jinzhou)
- [Kaifeng](https://en.wikipedia.org/wiki/Kaifeng)
- [Kunming](https://en.wikipedia.org/wiki/Kunming)
- [Kunshan](https://en.wikipedia.org/wiki/Kunshan)
- [Lanzhou](https://en.wikipedia.org/wiki/Lanzhou)
- [Lianjiang](https://en.wikipedia.org/wiki/Lianjiang)
- [Lianyungang](https://en.wikipedia.org/wiki/Lianyungang)
- [Linyi](https://en.wikipedia.org/wiki/Linyi)
- [Liupanshui](https://en.wikipedia.org/wiki/Liupanshui)
- [Liuzhou](https://en.wikipedia.org/wiki/Liuzhou)
- [Luoyang](https://en.wikipedia.org/wiki/Luoyang)
- [Lu’an](https://en.wikipedia.org/wiki/Lu’an)
- [Lüliang](https://en.wikipedia.org/wiki/Lüliang)
- [Mianyang](https://en.wikipedia.org/wiki/Mianyang)
- [Minhang](https://en.wikipedia.org/wiki/Minhang)
- [Nanchang](https://en.wikipedia.org/wiki/Nanchang)
- [Nanchong](https://en.wikipedia.org/wiki/Nanchong)
- [Nanhai](https://en.wikipedia.org/wiki/Nanhai)
- [Nanjing](https://en.wikipedia.org/wiki/Nanjing)
- [Nanning](https://en.wikipedia.org/wiki/Nanning)
- [Nantong](https://en.wikipedia.org/wiki/Nantong)
- [Nanyang](https://en.wikipedia.org/wiki/Nanyang)
- [Ningbo](https://en.wikipedia.org/wiki/Ningbo)
- [Ordos](https://en.wikipedia.org/wiki/Ordos)
- [Pudong](https://en.wikipedia.org/wiki/Pudong)
- [Puning](https://en.wikipedia.org/wiki/Puning)
- [Putian](https://en.wikipedia.org/wiki/Putian)
- [Puxi](https://en.wikipedia.org/wiki/Puxi)
- [Puyang](https://en.wikipedia.org/wiki/Puyang)
- [Qingdao](https://en.wikipedia.org/wiki/Qingdao)
- [Qingyang](https://en.wikipedia.org/wiki/Qingyang)
- [Qingyuan](https://en.wikipedia.org/wiki/Qingyuan)
- [Quanzhou](https://en.wikipedia.org/wiki/Quanzhou)
- [Qujing](https://en.wikipedia.org/wiki/Qujing)
- [Shanghai](https://en.wikipedia.org/wiki/Shanghai)
- [Shangqiu](https://en.wikipedia.org/wiki/Shangqiu)
- [Shantou](https://en.wikipedia.org/wiki/Shantou)
- [Shaoxing](https://en.wikipedia.org/wiki/Shaoxing)
- [Shenyang](https://en.wikipedia.org/wiki/Shenyang)
- [Shenzhen](https://en.wikipedia.org/wiki/Shenzhen) — Guangdong.
- [Shijiazhuang](https://en.wikipedia.org/wiki/Shijiazhuang)
- [Shiyan](https://en.wikipedia.org/wiki/Shiyan)
- [Songjiang](https://en.wikipedia.org/wiki/Songjiang)
- [Suqian](https://en.wikipedia.org/wiki/Suqian)
- [Suzhou](https://en.wikipedia.org/wiki/Suzhou)
- [Taiyuan](https://en.wikipedia.org/wiki/Taiyuan)
- [Taizhou](https://en.wikipedia.org/wiki/Taizhou)
- [Tai’an](https://en.wikipedia.org/wiki/Tai’an)
- [Tangshan](https://en.wikipedia.org/wiki/Tangshan)
- [Tianjin](https://en.wikipedia.org/wiki/Tianjin)
- [Urumqi](https://en.wikipedia.org/wiki/Urumqi)
- [Wanzhou](https://en.wikipedia.org/wiki/Wanzhou)
- [Weifang](https://en.wikipedia.org/wiki/Weifang)
- [Wenzhou](https://en.wikipedia.org/wiki/Wenzhou)
- [Wuhan](https://en.wikipedia.org/wiki/Wuhan)
- [Wuhu](https://en.wikipedia.org/wiki/Wuhu)
- [Wuxi](https://en.wikipedia.org/wiki/Wuxi)
- [Wuzhong](https://en.wikipedia.org/wiki/Wuzhong)
- [Xi'an](https://en.wikipedia.org/wiki/Xi'an)
- [Xiamen](https://en.wikipedia.org/wiki/Xiamen)
- [Xining](https://en.wikipedia.org/wiki/Xining)
- [Xinyang](https://en.wikipedia.org/wiki/Xinyang)
- [Xi’an](https://en.wikipedia.org/wiki/Xi’an)
- [Yancheng](https://en.wikipedia.org/wiki/Yancheng)
- [Yangzhou](https://en.wikipedia.org/wiki/Yangzhou)
- [Yantai](https://en.wikipedia.org/wiki/Yantai)
- [Yichang](https://en.wikipedia.org/wiki/Yichang)
- [Yinchuan](https://en.wikipedia.org/wiki/Yinchuan)
- [Yiwu](https://en.wikipedia.org/wiki/Yiwu)
- [Yunfu](https://en.wikipedia.org/wiki/Yunfu)
- [Zaozhuang](https://en.wikipedia.org/wiki/Zaozhuang)
- [Zhangjiagang](https://en.wikipedia.org/wiki/Zhangjiagang)
- [Zhanjiang](https://en.wikipedia.org/wiki/Zhanjiang)
- [Zhaoqing](https://en.wikipedia.org/wiki/Zhaoqing)
- [Zhengzhou](https://en.wikipedia.org/wiki/Zhengzhou)
- [Zhongshan](https://en.wikipedia.org/wiki/Zhongshan)
- [Zhuhai](https://en.wikipedia.org/wiki/Zhuhai)
- [Zibo](https://en.wikipedia.org/wiki/Zibo)
- [Zunyi](https://en.wikipedia.org/wiki/Zunyi)

#### Japan

- [Fukuoka](https://en.wikipedia.org/wiki/Fukuoka)
- [Kawasaki](https://en.wikipedia.org/wiki/Kawasaki)
- [Kobe](https://en.wikipedia.org/wiki/Kobe)
- [Kyoto](https://en.wikipedia.org/wiki/Kyoto)
- [Nagoya](https://en.wikipedia.org/wiki/Nagoya)
- [Osaka](https://en.wikipedia.org/wiki/Osaka)
- [Saitama](https://en.wikipedia.org/wiki/Saitama)
- [Sapporo](https://en.wikipedia.org/wiki/Sapporo)
- [Tokyo](https://en.wikipedia.org/wiki/Tokyo) — capital.
- [Yokohama](https://en.wikipedia.org/wiki/Yokohama) — Kanagawa.

#### Mongolia

- [Ulaanbaatar](https://en.wikipedia.org/wiki/Ulaanbaatar) — capital.

#### North Korea

- [Pyongyang](https://en.wikipedia.org/wiki/Pyongyang) — capital.

#### South Korea

- [Busan](https://en.wikipedia.org/wiki/Busan)
- [Daegu](https://en.wikipedia.org/wiki/Daegu)
- [Daejeon](https://en.wikipedia.org/wiki/Daejeon)
- [Gwangju](https://en.wikipedia.org/wiki/Gwangju)
- [Incheon](https://en.wikipedia.org/wiki/Incheon)
- [Seoul](https://en.wikipedia.org/wiki/Seoul) — capital.

### Southeast Asia

#### Brunei

- [Bandar Seri Begawan](https://en.wikipedia.org/wiki/Bandar_Seri_Begawan) —
  capital.

#### Cambodia

- [Phnom Penh](https://en.wikipedia.org/wiki/Phnom_Penh) — capital.

#### Indonesia

- [Bandung](https://en.wikipedia.org/wiki/Bandung)
- [Bekasi](https://en.wikipedia.org/wiki/Bekasi)
- [Depok](https://en.wikipedia.org/wiki/Depok)
- [Jakarta](https://en.wikipedia.org/wiki/Jakarta) — capital.
- [Makassar](https://en.wikipedia.org/wiki/Makassar)
- [Medan](https://en.wikipedia.org/wiki/Medan)
- [Palembang](https://en.wikipedia.org/wiki/Palembang)
- [Semarang](https://en.wikipedia.org/wiki/Semarang)
- [South Tangerang](https://en.wikipedia.org/wiki/South_Tangerang)
- [Surabaya](https://en.wikipedia.org/wiki/Surabaya)
- [Tangerang](https://en.wikipedia.org/wiki/Tangerang)

#### Laos

- [Vientiane](https://en.wikipedia.org/wiki/Vientiane) — capital.

#### Malaysia

- [Kuala Lumpur](https://en.wikipedia.org/wiki/Kuala_Lumpur) — capital.

#### Myanmar

- [Naypyidaw](https://en.wikipedia.org/wiki/Naypyidaw) — capital.
- [Yangon](https://en.wikipedia.org/wiki/Yangon)

#### Philippines

- [Caloocan](https://en.wikipedia.org/wiki/Caloocan)
- [Davao](https://en.wikipedia.org/wiki/Davao)
- [Manila](https://en.wikipedia.org/wiki/Manila) — capital.
- [Quezon City](https://en.wikipedia.org/wiki/Quezon_City)

#### Singapore

- [Singapore](https://en.wikipedia.org/wiki/Singapore) — capital.

#### Thailand

- [Bangkok](https://en.wikipedia.org/wiki/Bangkok) — capital.

#### Timor-Leste

- [Dili](https://en.wikipedia.org/wiki/Dili) — capital.

#### Vietnam

- [Can Tho](https://en.wikipedia.org/wiki/Can_Tho)
- [Hai Phong](https://en.wikipedia.org/wiki/Hai_Phong)
- [Haiphong](https://en.wikipedia.org/wiki/Haiphong)
- [Hanoi](https://en.wikipedia.org/wiki/Hanoi) — capital.
- [Ho Chi Minh City](https://en.wikipedia.org/wiki/Ho_Chi_Minh_City)
- [Hue](https://en.wikipedia.org/wiki/Hue)

### Southern Asia

#### Afghanistan

- [Kabul](https://en.wikipedia.org/wiki/Kabul) — capital.

#### Bangladesh

- [Chattogram](https://en.wikipedia.org/wiki/Chattogram)
- [Chittagong](https://en.wikipedia.org/wiki/Chittagong)
- [Dhaka](https://en.wikipedia.org/wiki/Dhaka) — capital.
- [Gazipur](https://en.wikipedia.org/wiki/Gazipur)
- [Khulna](https://en.wikipedia.org/wiki/Khulna)

#### Bhutan

- [Thimphu](https://en.wikipedia.org/wiki/Thimphu) — capital.

#### India

- [Agra](https://en.wikipedia.org/wiki/Agra) — Uttar Pradesh.
- [Ahmedabad](https://en.wikipedia.org/wiki/Ahmedabad) — Gujarat.
- [Bengaluru](https://en.wikipedia.org/wiki/Bengaluru) — Karnataka.
- [Bhopal](https://en.wikipedia.org/wiki/Bhopal) — Madhya Pradesh.
- [Chennai](https://en.wikipedia.org/wiki/Chennai) — Tamil Nadu.
- [Coimbatore](https://en.wikipedia.org/wiki/Coimbatore) — Tamil Nadu.
- [Delhi](https://en.wikipedia.org/wiki/Delhi)
- [Faridabad](https://en.wikipedia.org/wiki/Faridabad)
- [Hyderabad](https://en.wikipedia.org/wiki/Hyderabad) — Telangana.
- [Indore](https://en.wikipedia.org/wiki/Indore) — Madhya Pradesh.
- [Jaipur](https://en.wikipedia.org/wiki/Jaipur) — Rajasthan.
- [Jamshedpur](https://en.wikipedia.org/wiki/Jamshedpur)
- [Kallakurichi](https://en.wikipedia.org/wiki/Kallakurichi)
- [Kanpur](https://en.wikipedia.org/wiki/Kanpur) — Uttar Pradesh.
- [Kolkata](https://en.wikipedia.org/wiki/Kolkata) — West Bengal.
- [Lucknow](https://en.wikipedia.org/wiki/Lucknow) — Uttar Pradesh.
- [Ludhiana](https://en.wikipedia.org/wiki/Ludhiana) — Punjab.
- [Madurai](https://en.wikipedia.org/wiki/Madurai) — Tamil Nadu.
- [Mumbai](https://en.wikipedia.org/wiki/Mumbai) — Maharashtra.
- [Nagpur](https://en.wikipedia.org/wiki/Nagpur) — Maharashtra.
- [Najafgarh](https://en.wikipedia.org/wiki/Najafgarh)
- [Nashik](https://en.wikipedia.org/wiki/Nashik) — Maharashtra.
- [Navi Mumbai](https://en.wikipedia.org/wiki/Navi_Mumbai)
- [New Delhi](https://en.wikipedia.org/wiki/New_Delhi) — capital.
- [Patna](https://en.wikipedia.org/wiki/Patna) — Bihar.
- [Pimpri-Chinchwad](https://en.wikipedia.org/wiki/Pimpri-Chinchwad)
- [Pune](https://en.wikipedia.org/wiki/Pune) — Maharashtra.
- [Rajkot](https://en.wikipedia.org/wiki/Rajkot) — Gujarat.
- [Rasapūdipalem](https://en.wikipedia.org/wiki/Rasapūdipalem)
- [Surat](https://en.wikipedia.org/wiki/Surat) — Gujarat.
- [Thāne](https://en.wikipedia.org/wiki/Thāne)
- [Tirunelveli](https://en.wikipedia.org/wiki/Tirunelveli)
- [Vadodara](https://en.wikipedia.org/wiki/Vadodara) — Gujarat.

#### Iran

- [Isfahan](https://en.wikipedia.org/wiki/Isfahan)
- [Karaj](https://en.wikipedia.org/wiki/Karaj)
- [Mashhad](https://en.wikipedia.org/wiki/Mashhad) — Razavi Khorasan.
- [Tabriz](https://en.wikipedia.org/wiki/Tabriz)
- [Tehran](https://en.wikipedia.org/wiki/Tehran) — capital.

#### Maldives

- [Malé](https://en.wikipedia.org/wiki/Malé) — capital.

#### Nepal

- [Kathmandu](https://en.wikipedia.org/wiki/Kathmandu) — capital.

#### Pakistan

- [Bannu](https://en.wikipedia.org/wiki/Bannu)
- [Faisalabad](https://en.wikipedia.org/wiki/Faisalabad)
- [Gujranwala](https://en.wikipedia.org/wiki/Gujranwala)
- [Islamabad](https://en.wikipedia.org/wiki/Islamabad) — capital.
- [Karachi](https://en.wikipedia.org/wiki/Karachi) — Sindh.
- [Lahore](https://en.wikipedia.org/wiki/Lahore)
- [Multan](https://en.wikipedia.org/wiki/Multan)
- [Peshawar](https://en.wikipedia.org/wiki/Peshawar)
- [Quetta](https://en.wikipedia.org/wiki/Quetta)
- [Rawalpindi](https://en.wikipedia.org/wiki/Rawalpindi)

#### Sri Lanka

- [Sri Jayawardenepura Kotte](https://en.wikipedia.org/wiki/Sri_Jayawardenepura_Kotte)
  — capital.

### Western Asia

#### Armenia

- [Yerevan](https://en.wikipedia.org/wiki/Yerevan) — capital.

#### Azerbaijan

- [Baku](https://en.wikipedia.org/wiki/Baku) — capital.

#### Bahrain

- [Manama](https://en.wikipedia.org/wiki/Manama) — capital.

#### Cyprus

- [Nicosia](https://en.wikipedia.org/wiki/Nicosia) — capital.

#### Georgia

- [Tbilisi](https://en.wikipedia.org/wiki/Tbilisi) — capital.

#### Iraq

- [Al Mawşil al Jadīdah](https://en.wikipedia.org/wiki/Al_Mawşil_al_Jadīdah)
- [Baghdad](https://en.wikipedia.org/wiki/Baghdad) — capital.
- [Basra](https://en.wikipedia.org/wiki/Basra)
- [Basrah](https://en.wikipedia.org/wiki/Basrah)
- [Erbil](https://en.wikipedia.org/wiki/Erbil)
- [Mosul](https://en.wikipedia.org/wiki/Mosul)

#### Israel

- [Jerusalem](https://en.wikipedia.org/wiki/Jerusalem) — capital.

#### Jordan

- [Amman](https://en.wikipedia.org/wiki/Amman) — capital.

#### Kuwait

- [Kuwait City](https://en.wikipedia.org/wiki/Kuwait_City) — capital.

#### Lebanon

- [Beirut](https://en.wikipedia.org/wiki/Beirut) — capital.

#### Oman

- [Muscat](https://en.wikipedia.org/wiki/Muscat) — capital.

#### Palestine

- [Ramallah](https://en.wikipedia.org/wiki/Ramallah) — capital.

#### Qatar

- [Doha](https://en.wikipedia.org/wiki/Doha) — capital.

#### Saudi Arabia

- [Jeddah](https://en.wikipedia.org/wiki/Jeddah) — Makkah.
- [Makkah](https://en.wikipedia.org/wiki/Makkah)
- [Riyadh](https://en.wikipedia.org/wiki/Riyadh) — capital.

#### Syria

- [Aleppo](https://en.wikipedia.org/wiki/Aleppo)
- [Damascus](https://en.wikipedia.org/wiki/Damascus) — capital.

#### Turkey

- [Adana](https://en.wikipedia.org/wiki/Adana)
- [Ankara](https://en.wikipedia.org/wiki/Ankara) — capital.
- [Antalya](https://en.wikipedia.org/wiki/Antalya)
- [Bursa](https://en.wikipedia.org/wiki/Bursa)
- [Diyarbakır](https://en.wikipedia.org/wiki/Diyarbakır)
- [Gaziantep](https://en.wikipedia.org/wiki/Gaziantep)
- [Istanbul](https://en.wikipedia.org/wiki/Istanbul)
- [Izmir](https://en.wikipedia.org/wiki/Izmir)
- [Kayseri](https://en.wikipedia.org/wiki/Kayseri)
- [Konya](https://en.wikipedia.org/wiki/Konya)

#### United Arab Emirates

- [Abu Dhabi](https://en.wikipedia.org/wiki/Abu_Dhabi) — capital.
- [Dubai](https://en.wikipedia.org/wiki/Dubai)
- [Sharjah](https://en.wikipedia.org/wiki/Sharjah)

#### Yemen

- [Sana'a](https://en.wikipedia.org/wiki/Sana'a) — capital.
- [Sanaa](https://en.wikipedia.org/wiki/Sanaa)

## Europe

### Eastern Europe

#### Belarus

- [Minsk](https://en.wikipedia.org/wiki/Minsk) — capital.

#### Bulgaria

- [Sofia](https://en.wikipedia.org/wiki/Sofia) — capital.

#### Czechia

- [Prague](https://en.wikipedia.org/wiki/Prague) — capital.

#### Hungary

- [Budapest](https://en.wikipedia.org/wiki/Budapest) — capital.

#### Moldova

- [Chisinau](https://en.wikipedia.org/wiki/Chisinau) — capital.

#### Poland

- [Warsaw](https://en.wikipedia.org/wiki/Warsaw) — capital.

#### Romania

- [Bucharest](https://en.wikipedia.org/wiki/Bucharest) — capital.

#### Russia

- [Moscow](https://en.wikipedia.org/wiki/Moscow) — capital.
- [Novosibirsk](https://en.wikipedia.org/wiki/Novosibirsk)
- [Saint Petersburg](https://en.wikipedia.org/wiki/Saint_Petersburg)
- [Yekaterinburg](https://en.wikipedia.org/wiki/Yekaterinburg)

#### Slovakia

- [Bratislava](https://en.wikipedia.org/wiki/Bratislava) — capital.

#### Ukraine

- [Kharkiv](https://en.wikipedia.org/wiki/Kharkiv)
- [Kyiv](https://en.wikipedia.org/wiki/Kyiv) — capital.

### Northern Europe

#### Denmark

- [Copenhagen](https://en.wikipedia.org/wiki/Copenhagen) — capital.

#### Estonia

- [Tallinn](https://en.wikipedia.org/wiki/Tallinn) — capital.

#### Finland

- [Helsinki](https://en.wikipedia.org/wiki/Helsinki) — capital.

#### Iceland

- [Reykjavik](https://en.wikipedia.org/wiki/Reykjavik) — capital.

#### Ireland

- [Dublin](https://en.wikipedia.org/wiki/Dublin) — capital.

#### Latvia

- [Riga](https://en.wikipedia.org/wiki/Riga) — capital.

#### Lithuania

- [Vilnius](https://en.wikipedia.org/wiki/Vilnius) — capital.

#### Norway

- [Oslo](https://en.wikipedia.org/wiki/Oslo) — capital.

#### Sweden

- [Stockholm](https://en.wikipedia.org/wiki/Stockholm) — capital.

#### United Kingdom

- [London](https://en.wikipedia.org/wiki/London) — capital.

### Southern Europe

#### Albania

- [Tirana](https://en.wikipedia.org/wiki/Tirana) — capital.

#### Andorra

- [Andorra la Vella](https://en.wikipedia.org/wiki/Andorra_la_Vella) — capital.

#### Bosnia and Herzegovina

- [Sarajevo](https://en.wikipedia.org/wiki/Sarajevo) — capital.

#### Croatia

- [Zagreb](https://en.wikipedia.org/wiki/Zagreb) — capital.

#### Greece

- [Athens](https://en.wikipedia.org/wiki/Athens) — capital.

#### Italy

- [Milan](https://en.wikipedia.org/wiki/Milan) — Lombardy.
- [Rome](https://en.wikipedia.org/wiki/Rome) — capital.

#### Malta

- [Valletta](https://en.wikipedia.org/wiki/Valletta) — capital.

#### Montenegro

- [Podgorica](https://en.wikipedia.org/wiki/Podgorica) — capital.

#### North Macedonia

- [Skopje](https://en.wikipedia.org/wiki/Skopje) — capital.

#### Portugal

- [Lisbon](https://en.wikipedia.org/wiki/Lisbon) — capital.

#### San Marino

- [San Marino](https://en.wikipedia.org/wiki/San_Marino) — capital.

#### Serbia

- [Belgrade](https://en.wikipedia.org/wiki/Belgrade) — capital.

#### Slovenia

- [Ljubljana](https://en.wikipedia.org/wiki/Ljubljana) — capital.

#### Spain

- [Barcelona](https://en.wikipedia.org/wiki/Barcelona) — Catalonia.
- [Madrid](https://en.wikipedia.org/wiki/Madrid) — capital.

#### Vatican City

- [Vatican City](https://en.wikipedia.org/wiki/Vatican_City) — capital.

### Western Europe

#### Austria

- [Vienna](https://en.wikipedia.org/wiki/Vienna) — capital.

#### Belgium

- [Brussels](https://en.wikipedia.org/wiki/Brussels) — capital.

#### France

- [Paris](https://en.wikipedia.org/wiki/Paris) — capital.

#### Germany

- [Berlin](https://en.wikipedia.org/wiki/Berlin) — capital.
- [Hamburg](https://en.wikipedia.org/wiki/Hamburg)
- [Munich](https://en.wikipedia.org/wiki/Munich) — Bavaria.

#### Liechtenstein

- [Vaduz](https://en.wikipedia.org/wiki/Vaduz) — capital.

#### Luxembourg

- [Luxembourg](https://en.wikipedia.org/wiki/Luxembourg) — capital.

#### Monaco

- [Monaco](https://en.wikipedia.org/wiki/Monaco) — capital.

#### Netherlands

- [Amsterdam](https://en.wikipedia.org/wiki/Amsterdam) — capital.

#### Switzerland

- [Bern](https://en.wikipedia.org/wiki/Bern) — capital.

## North America

### Caribbean

#### Antigua and Barbuda

- [Saint John's](https://en.wikipedia.org/wiki/Saint_John's) — capital.

#### Bahamas

- [Nassau](https://en.wikipedia.org/wiki/Nassau) — capital.

#### Barbados

- [Bridgetown](https://en.wikipedia.org/wiki/Bridgetown) — capital.

#### Cuba

- [Havana](https://en.wikipedia.org/wiki/Havana) — capital.

#### Dominica

- [Roseau](https://en.wikipedia.org/wiki/Roseau) — capital.

#### Dominican Republic

- [Santo Domingo](https://en.wikipedia.org/wiki/Santo_Domingo) — capital.

#### Grenada

- [Saint George's](https://en.wikipedia.org/wiki/Saint_George's) — capital.

#### Haiti

- [Port-au-Prince](https://en.wikipedia.org/wiki/Port-au-Prince) — capital.

#### Jamaica

- [Kingston](https://en.wikipedia.org/wiki/Kingston) — capital.

#### Saint Kitts and Nevis

- [Basseterre](https://en.wikipedia.org/wiki/Basseterre) — capital.

#### Saint Lucia

- [Castries](https://en.wikipedia.org/wiki/Castries) — capital.

#### Saint Vincent and the Grenadines

- [Kingstown](https://en.wikipedia.org/wiki/Kingstown) — capital.

#### Trinidad and Tobago

- [Port of Spain](https://en.wikipedia.org/wiki/Port_of_Spain) — capital.

### Central America

#### Belize

- [Belmopan](https://en.wikipedia.org/wiki/Belmopan) — capital.

#### Costa Rica

- [San José](https://en.wikipedia.org/wiki/San_José) — capital.

#### El Salvador

- [San Salvador](https://en.wikipedia.org/wiki/San_Salvador) — capital.

#### Guatemala

- [Guatemala City](https://en.wikipedia.org/wiki/Guatemala_City) — capital.

#### Honduras

- [Tegucigalpa](https://en.wikipedia.org/wiki/Tegucigalpa) — capital.

#### Mexico

- [Ciudad Juárez](https://en.wikipedia.org/wiki/Ciudad_Juárez)
- [Ecatepec de Morelos](https://en.wikipedia.org/wiki/Ecatepec_de_Morelos)
- [Guadalajara](https://en.wikipedia.org/wiki/Guadalajara) — Jalisco.
- [Iztapalapa](https://en.wikipedia.org/wiki/Iztapalapa)
- [León](https://en.wikipedia.org/wiki/León) — Guanajuato.
- [León de los Aldama](https://en.wikipedia.org/wiki/León_de_los_Aldama)
- [Mexico City](https://en.wikipedia.org/wiki/Mexico_City) — capital.
- [Puebla](https://en.wikipedia.org/wiki/Puebla) — Puebla.
- [Santiago de Querétaro](https://en.wikipedia.org/wiki/Santiago_de_Querétaro)
- [Tijuana](https://en.wikipedia.org/wiki/Tijuana) — Baja California.
- [Zapopan](https://en.wikipedia.org/wiki/Zapopan)

#### Nicaragua

- [Managua](https://en.wikipedia.org/wiki/Managua) — capital.

#### Panama

- [Panama City](https://en.wikipedia.org/wiki/Panama_City) — capital.

### Northern America

#### Canada

- [Montreal](https://en.wikipedia.org/wiki/Montreal) — Quebec.
- [Ottawa](https://en.wikipedia.org/wiki/Ottawa) — capital.
- [Toronto](https://en.wikipedia.org/wiki/Toronto) — Ontario.

#### United States

- [Brooklyn](https://en.wikipedia.org/wiki/Brooklyn) — New York.
- [Chicago](https://en.wikipedia.org/wiki/Chicago) — Illinois.
- [Dallas](https://en.wikipedia.org/wiki/Dallas) — Texas.
- [Houston](https://en.wikipedia.org/wiki/Houston) — Texas.
- [Los Angeles](https://en.wikipedia.org/wiki/Los_Angeles) — California.
- [Manhattan](https://en.wikipedia.org/wiki/Manhattan) — New York.
- [New York City](https://en.wikipedia.org/wiki/New_York_City) — New York.
- [Philadelphia](https://en.wikipedia.org/wiki/Philadelphia) — Pennsylvania.
- [Phoenix](https://en.wikipedia.org/wiki/Phoenix) — Arizona.
- [Queens](https://en.wikipedia.org/wiki/Queens) — New York.
- [San Antonio](https://en.wikipedia.org/wiki/San_Antonio) — Texas.
- [San Diego](https://en.wikipedia.org/wiki/San_Diego) — California.
- [The Bronx](https://en.wikipedia.org/wiki/The_Bronx) — New York.
- [Washington, D.C.](https://en.wikipedia.org/wiki/Washington,_D.C.) — capital.

## Oceania

### Australia and New Zealand

#### Australia

- [Adelaide](https://en.wikipedia.org/wiki/Adelaide) — South Australia.
- [Brisbane](https://en.wikipedia.org/wiki/Brisbane) — Queensland.
- [Canberra](https://en.wikipedia.org/wiki/Canberra) — capital.
- [Melbourne](https://en.wikipedia.org/wiki/Melbourne) — Victoria.
- [Perth](https://en.wikipedia.org/wiki/Perth) — Western Australia.
- [Sydney](https://en.wikipedia.org/wiki/Sydney) — New South Wales.

#### New Zealand

- [Auckland](https://en.wikipedia.org/wiki/Auckland)
- [Wellington](https://en.wikipedia.org/wiki/Wellington) — capital.

### Melanesia

#### Fiji

- [Suva](https://en.wikipedia.org/wiki/Suva) — capital.

#### Papua New Guinea

- [Port Moresby](https://en.wikipedia.org/wiki/Port_Moresby) — capital.

#### Solomon Islands

- [Honiara](https://en.wikipedia.org/wiki/Honiara) — capital.

#### Vanuatu

- [Port Vila](https://en.wikipedia.org/wiki/Port_Vila) — capital.

### Micronesia

#### Kiribati

- [South Tarawa](https://en.wikipedia.org/wiki/South_Tarawa) — capital.

#### Marshall Islands

- [Majuro](https://en.wikipedia.org/wiki/Majuro) — capital.

#### Micronesia

- [Palikir](https://en.wikipedia.org/wiki/Palikir) — capital.

#### Nauru

- [Yaren](https://en.wikipedia.org/wiki/Yaren) — capital.

#### Palau

- [Ngerulmud](https://en.wikipedia.org/wiki/Ngerulmud) — capital.

### Polynesia

#### Samoa

- [Apia](https://en.wikipedia.org/wiki/Apia) — capital.

#### Tonga

- [Nukuʻalofa](https://en.wikipedia.org/wiki/Nukuʻalofa) — capital.

#### Tuvalu

- [Funafuti](https://en.wikipedia.org/wiki/Funafuti) — capital.

## South America

### South America

#### Argentina

- [Buenos Aires](https://en.wikipedia.org/wiki/Buenos_Aires) — capital.
- [Córdoba](https://en.wikipedia.org/wiki/Córdoba) — Córdoba.

#### Bolivia

- [La Paz](https://en.wikipedia.org/wiki/La_Paz)
- [Santa Cruz de la Sierra](https://en.wikipedia.org/wiki/Santa_Cruz_de_la_Sierra)
  — Santa Cruz.
- [Sucre](https://en.wikipedia.org/wiki/Sucre) — capital.

#### Brazil

- [Belo Horizonte](https://en.wikipedia.org/wiki/Belo_Horizonte) — Minas Gerais.
- [Belém](https://en.wikipedia.org/wiki/Belém)
- [Brasília](https://en.wikipedia.org/wiki/Brasília) — capital.
- [Curitiba](https://en.wikipedia.org/wiki/Curitiba) — Paraná.
- [Fortaleza](https://en.wikipedia.org/wiki/Fortaleza) — Ceará.
- [Goiânia](https://en.wikipedia.org/wiki/Goiânia)
- [Guarulhos](https://en.wikipedia.org/wiki/Guarulhos)
- [Manaus](https://en.wikipedia.org/wiki/Manaus) — Amazonas.
- [Porto Alegre](https://en.wikipedia.org/wiki/Porto_Alegre) — Rio Grande do
  Sul.
- [Recife](https://en.wikipedia.org/wiki/Recife) — Pernambuco.
- [Rio de Janeiro](https://en.wikipedia.org/wiki/Rio_de_Janeiro) — Rio de
  Janeiro.
- [Salvador](https://en.wikipedia.org/wiki/Salvador) — Bahia.
- [São Paulo](https://en.wikipedia.org/wiki/São_Paulo) — São Paulo.

#### Chile

- [Santiago](https://en.wikipedia.org/wiki/Santiago) — capital.

#### Colombia

- [Bogotá](https://en.wikipedia.org/wiki/Bogotá) — capital.
- [Cali](https://en.wikipedia.org/wiki/Cali) — Valle del Cauca.
- [Medellín](https://en.wikipedia.org/wiki/Medellín) — Antioquia.

#### Ecuador

- [Guayaquil](https://en.wikipedia.org/wiki/Guayaquil) — Guayas.
- [Quito](https://en.wikipedia.org/wiki/Quito) — capital.

#### Guyana

- [Georgetown](https://en.wikipedia.org/wiki/Georgetown) — capital.

#### Paraguay

- [Asunción](https://en.wikipedia.org/wiki/Asunción) — capital.

#### Peru

- [Lima](https://en.wikipedia.org/wiki/Lima) — capital.

#### Suriname

- [Paramaribo](https://en.wikipedia.org/wiki/Paramaribo) — capital.

#### Uruguay

- [Montevideo](https://en.wikipedia.org/wiki/Montevideo) — capital.

#### Venezuela

- [Caracas](https://en.wikipedia.org/wiki/Caracas) — capital.
- [Maracaibo](https://en.wikipedia.org/wiki/Maracaibo) — Zulia.
- [Valencia](https://en.wikipedia.org/wiki/Valencia) — Carabobo.

## Inclusion criteria

A city belongs in the corpus when it:

- Is a national capital of one of the 195 countries (193 UN member states plus
  the Holy See and Palestine), or
- Is a globally significant non-capital — typically a metropolitan area of
  roughly 700,000 people or more, or a city of outsized economic or cultural
  weight (Hong Kong, Geneva, Zurich, …), and
- Has a unique lowercase-hyphen slug and a valid ISO country code joining it to
  `countries.csv`.

## Data & attribution

- `packages/data/csv/countries.csv` — country, capital, continent, region
- `packages/data/csv/cities.csv` — the city corpus; slugs are stable identifiers
- `packages/data/csv/provinces_states.csv` — first-level administrative
  divisions; incorporates data from the
  [Countries States Cities Database](https://github.com/dr5hn/countries-states-cities-database),
  used under the
  [ODC Open Database License (ODbL-1.0)](https://github.com/dr5hn/countries-states-cities-database/blob/master/LICENSE)
  at upstream commit `67ca9cb2f4fbf6d78f632bc3f2a11e3847d3133c`
- City population ranking beyond the curated capitals and majors uses the
  [GeoNames](https://www.geonames.org/) geographical database, licensed
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- `packages/data/csv/landmarks.csv` — up to five notable places per city,
  fetched from the [English Wikipedia](https://en.wikipedia.org/) API (geosearch
  candidates merged with human-curated landmark categories and, for dense
  cities, links from the city article itself), filtered to places and ranked by
  Wikipedia sitelink count. Cities with thin Wikipedia coverage are topped up
  with named tourism/historic features from
  [OpenStreetMap](https://www.openstreetmap.org/) via the Overpass API.
  Wikipedia content is licensed
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); OpenStreetMap
  data is available under the
  [Open Database License (ODbL)](https://www.openstreetmap.org/copyright) — ©
  OpenStreetMap contributors. Regenerate with
  `uv run --project packages/data python packages/data/scripts/fetch_landmarks.py`
  and
  `uv run --project packages/data python packages/data/scripts/topup_landmarks_osm.py`
- Pixel-art scenes are original works generated by the pipeline in
  `packages/assets/arts/` — no third-party artwork

## About

Awesome Cities is maintained by [@hieudoanm](https://github.com/hieudoanm). The
README is a generated artifact — edit the CSVs or
`packages/data/scripts/export_readme.py` and regenerate with
`uv run --project packages/data python packages/data/scripts/export_readme.py`.
MIT licensed.
