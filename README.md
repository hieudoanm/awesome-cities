# Awesome Cities [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

![cities](https://img.shields.io/badge/cities-1024-2dd4bf)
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
and 1024 cities keyed to them. **The art collection** in `packages/assets/arts/`
holds a pixel-art skyline for every city in the corpus, generated
deterministically in code — never drawn in an editor — at exactly 180×60 pixels
— transparent-background silhouettes, grouped by continent, region, and country.
**The app** in `packages/apps/` is a native macOS explorer: a Touch Bar strip of
skylines, pickers, and a detail pane, fully offline.

The corpus is reusable as a dataset, not only readable as a list: slugs are
stable identifiers, every city joins to its country by ISO code, and the art
collection keys off the same slugs.

## At a glance

|                 |                   |                |                        |
| --------------- | ----------------- | -------------- | ---------------------- |
| **1024** cities | **195** countries | **22** regions | **1024** city skylines |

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
| Africa        |       5 |        54 |    129 |
| Asia          |       5 |        48 |    561 |
| Europe        |       4 |        44 |    135 |
| North America |       3 |        23 |    113 |
| Oceania       |       4 |        14 |     22 |
| South America |       1 |        12 |     64 |

## City directory

The full directory below is generated from `packages/data/csv/cities.csv` and
`packages/data/csv/countries.csv` — do not edit it by hand. Capitals are tagged
`· capital`.

## Africa

### Eastern Africa

#### Burundi

- [Bujumbura](https://en.wikipedia.org/wiki/Bujumbura)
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
- [Mombasa](https://en.wikipedia.org/wiki/Mombasa)
- [Nairobi](https://en.wikipedia.org/wiki/Nairobi) — capital.

#### Madagascar

- [Antananarivo](https://en.wikipedia.org/wiki/Antananarivo) — capital.

#### Malawi

- [Blantyre](https://en.wikipedia.org/wiki/Blantyre)
- [Lilongwe](https://en.wikipedia.org/wiki/Lilongwe) — capital.

#### Mauritius

- [Port Louis](https://en.wikipedia.org/wiki/Port_Louis) — capital.

#### Mozambique

- [Maputo](https://en.wikipedia.org/wiki/Maputo) — capital.
- [Matola](https://en.wikipedia.org/wiki/Matola)
- [Nampula](https://en.wikipedia.org/wiki/Nampula)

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
- [Mwanza](https://en.wikipedia.org/wiki/Mwanza)
- [Zanzibar](https://en.wikipedia.org/wiki/Zanzibar)

#### Uganda

- [Kampala](https://en.wikipedia.org/wiki/Kampala) — capital.

#### Zambia

- [Lusaka](https://en.wikipedia.org/wiki/Lusaka) — capital.

#### Zimbabwe

- [Bulawayo](https://en.wikipedia.org/wiki/Bulawayo)
- [Harare](https://en.wikipedia.org/wiki/Harare) — capital.

### Middle Africa

#### Angola

- [Kikolo](https://en.wikipedia.org/wiki/Kikolo)
- [Luanda](https://en.wikipedia.org/wiki/Luanda) — capital.
- [Maianga](https://en.wikipedia.org/wiki/Maianga)
- [Mulenvos](https://en.wikipedia.org/wiki/Mulenvos)
- [Viana](https://en.wikipedia.org/wiki/Viana)

#### Cameroon

- [Douala](https://en.wikipedia.org/wiki/Douala) — Littoral.
- [Yaoundé](https://en.wikipedia.org/wiki/Yaoundé) — capital.

#### Central African Republic

- [Bangui](https://en.wikipedia.org/wiki/Bangui) — capital.

#### Chad

- [N'Djamena](https://en.wikipedia.org/wiki/N'Djamena) — capital.

#### Congo

- [Brazzaville](https://en.wikipedia.org/wiki/Brazzaville) — capital.
- [Pointe-Noire](https://en.wikipedia.org/wiki/Pointe-Noire)

#### Democratic Republic of the Congo

- [Bukavu](https://en.wikipedia.org/wiki/Bukavu)
- [Kananga](https://en.wikipedia.org/wiki/Kananga)
- [Kinshasa](https://en.wikipedia.org/wiki/Kinshasa) — capital.
- [Kisangani](https://en.wikipedia.org/wiki/Kisangani)
- [Kolwezi](https://en.wikipedia.org/wiki/Kolwezi)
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
- [Constantine](https://en.wikipedia.org/wiki/Constantine)
- [Oran](https://en.wikipedia.org/wiki/Oran)

#### Egypt

- [Alexandria](https://en.wikipedia.org/wiki/Alexandria)
- [Cairo](https://en.wikipedia.org/wiki/Cairo) — capital.
- [Giza](https://en.wikipedia.org/wiki/Giza)
- [Port Said](https://en.wikipedia.org/wiki/Port_Said)
- [Shubrā al Khaymah](https://en.wikipedia.org/wiki/Shubrā_al_Khaymah)
- [Suez](https://en.wikipedia.org/wiki/Suez)

#### Libya

- [Benghazi](https://en.wikipedia.org/wiki/Benghazi)
- [Tripoli](https://en.wikipedia.org/wiki/Tripoli) — capital.

#### Morocco

- [Agadir](https://en.wikipedia.org/wiki/Agadir)
- [Casablanca](https://en.wikipedia.org/wiki/Casablanca)
- [Fes](https://en.wikipedia.org/wiki/Fes)
- [Marrakech](https://en.wikipedia.org/wiki/Marrakech)
- [Marrakesh](https://en.wikipedia.org/wiki/Marrakesh)
- [Meknes](https://en.wikipedia.org/wiki/Meknes)
- [Rabat](https://en.wikipedia.org/wiki/Rabat) — capital.
- [Salé](https://en.wikipedia.org/wiki/Salé)
- [Tangier](https://en.wikipedia.org/wiki/Tangier)

#### Sudan

- [Khartoum](https://en.wikipedia.org/wiki/Khartoum) — capital.
- [Khartoum North](https://en.wikipedia.org/wiki/Khartoum_North)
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
- [Evaton](https://en.wikipedia.org/wiki/Evaton)
- [Gqeberha](https://en.wikipedia.org/wiki/Gqeberha)
- [Johannesburg](https://en.wikipedia.org/wiki/Johannesburg) — Gauteng.
- [Pietermaritzburg](https://en.wikipedia.org/wiki/Pietermaritzburg)
- [Pretoria](https://en.wikipedia.org/wiki/Pretoria) — capital.
- [Soshanguve](https://en.wikipedia.org/wiki/Soshanguve)
- [Soweto](https://en.wikipedia.org/wiki/Soweto)

### Western Africa

#### Benin

- [Porto-Novo](https://en.wikipedia.org/wiki/Porto-Novo) — capital.

#### Burkina Faso

- [Bobo-Dioulasso](https://en.wikipedia.org/wiki/Bobo-Dioulasso)
- [Ouagadougou](https://en.wikipedia.org/wiki/Ouagadougou) — capital.

#### Cabo Verde

- [Praia](https://en.wikipedia.org/wiki/Praia) — capital.

#### Côte d'Ivoire

- [Abidjan](https://en.wikipedia.org/wiki/Abidjan)
- [Abobo](https://en.wikipedia.org/wiki/Abobo)
- [Bouaké](https://en.wikipedia.org/wiki/Bouaké)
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

- [Aba](https://en.wikipedia.org/wiki/Aba)
- [Abeokuta](https://en.wikipedia.org/wiki/Abeokuta)
- [Abuja](https://en.wikipedia.org/wiki/Abuja) — capital.
- [Akure](https://en.wikipedia.org/wiki/Akure)
- [Bauchi](https://en.wikipedia.org/wiki/Bauchi)
- [Benin City](https://en.wikipedia.org/wiki/Benin_City)
- [Enugu](https://en.wikipedia.org/wiki/Enugu)
- [Ibadan](https://en.wikipedia.org/wiki/Ibadan)
- [Ilorin](https://en.wikipedia.org/wiki/Ilorin)
- [Jos](https://en.wikipedia.org/wiki/Jos)
- [Kaduna](https://en.wikipedia.org/wiki/Kaduna)
- [Kano](https://en.wikipedia.org/wiki/Kano)
- [Lagos](https://en.wikipedia.org/wiki/Lagos) — Lagos.
- [Maiduguri](https://en.wikipedia.org/wiki/Maiduguri)
- [Onitsha](https://en.wikipedia.org/wiki/Onitsha)
- [Oyo](https://en.wikipedia.org/wiki/Oyo)
- [Port Harcourt](https://en.wikipedia.org/wiki/Port_Harcourt)
- [Sokoto](https://en.wikipedia.org/wiki/Sokoto)
- [Warri](https://en.wikipedia.org/wiki/Warri)
- [Zaria](https://en.wikipedia.org/wiki/Zaria)

#### Senegal

- [Dakar](https://en.wikipedia.org/wiki/Dakar) — capital.
- [Pikine](https://en.wikipedia.org/wiki/Pikine)
- [Touba](https://en.wikipedia.org/wiki/Touba)

#### Sierra Leone

- [Freetown](https://en.wikipedia.org/wiki/Freetown) — capital.

#### Togo

- [Lomé](https://en.wikipedia.org/wiki/Lomé) — capital.

## Asia

### Central Asia

#### Kazakhstan

- [Almaty](https://en.wikipedia.org/wiki/Almaty)
- [Astana](https://en.wikipedia.org/wiki/Astana) — capital.
- [Shymkent](https://en.wikipedia.org/wiki/Shymkent)

#### Kyrgyzstan

- [Bishkek](https://en.wikipedia.org/wiki/Bishkek) — capital.
- [Osh](https://en.wikipedia.org/wiki/Osh)

#### Tajikistan

- [Dushanbe](https://en.wikipedia.org/wiki/Dushanbe) — capital.

#### Turkmenistan

- [Ashgabat](https://en.wikipedia.org/wiki/Ashgabat) — capital.

#### Uzbekistan

- [Andijon](https://en.wikipedia.org/wiki/Andijon)
- [Bukhara](https://en.wikipedia.org/wiki/Bukhara)
- [Namangan](https://en.wikipedia.org/wiki/Namangan)
- [Samarkand](https://en.wikipedia.org/wiki/Samarkand)
- [Tashkent](https://en.wikipedia.org/wiki/Tashkent) — capital.

### East Asia

#### China

- [Ankang](https://en.wikipedia.org/wiki/Ankang)
- [Anqing](https://en.wikipedia.org/wiki/Anqing)
- [Anshan](https://en.wikipedia.org/wiki/Anshan)
- [Anshun](https://en.wikipedia.org/wiki/Anshun)
- [Anyang](https://en.wikipedia.org/wiki/Anyang)
- [Bao'an](https://en.wikipedia.org/wiki/Bao'an)
- [Baoding](https://en.wikipedia.org/wiki/Baoding)
- [Baoji](https://en.wikipedia.org/wiki/Baoji)
- [Baoshan](https://en.wikipedia.org/wiki/Baoshan)
- [Baotou](https://en.wikipedia.org/wiki/Baotou)
- [Bayan Nur](https://en.wikipedia.org/wiki/Bayan_Nur)
- [Bazhong](https://en.wikipedia.org/wiki/Bazhong)
- [Beijing](https://en.wikipedia.org/wiki/Beijing) — capital.
- [Bengbu](https://en.wikipedia.org/wiki/Bengbu)
- [Benxi](https://en.wikipedia.org/wiki/Benxi)
- [Bijie](https://en.wikipedia.org/wiki/Bijie)
- [Bozhou](https://en.wikipedia.org/wiki/Bozhou)
- [Changchun](https://en.wikipedia.org/wiki/Changchun)
- [Changde](https://en.wikipedia.org/wiki/Changde)
- [Changning](https://en.wikipedia.org/wiki/Changning)
- [Changsha](https://en.wikipedia.org/wiki/Changsha)
- [Changshu](https://en.wikipedia.org/wiki/Changshu)
- [Changzhi](https://en.wikipedia.org/wiki/Changzhi)
- [Changzhou](https://en.wikipedia.org/wiki/Changzhou)
- [Chaozhou](https://en.wikipedia.org/wiki/Chaozhou)
- [Chengde](https://en.wikipedia.org/wiki/Chengde)
- [Chengdu](https://en.wikipedia.org/wiki/Chengdu) — Sichuan.
- [Chengtangcun](https://en.wikipedia.org/wiki/Chengtangcun)
- [Chenzhou](https://en.wikipedia.org/wiki/Chenzhou)
- [Chongqing](https://en.wikipedia.org/wiki/Chongqing)
- [Chuzhou](https://en.wikipedia.org/wiki/Chuzhou)
- [Cixi](https://en.wikipedia.org/wiki/Cixi)
- [Dalian](https://en.wikipedia.org/wiki/Dalian)
- [Dandong](https://en.wikipedia.org/wiki/Dandong)
- [Daqing](https://en.wikipedia.org/wiki/Daqing)
- [Datong](https://en.wikipedia.org/wiki/Datong)
- [Daye](https://en.wikipedia.org/wiki/Daye)
- [Dazhou](https://en.wikipedia.org/wiki/Dazhou)
- [Deyang](https://en.wikipedia.org/wiki/Deyang)
- [Dongguan](https://en.wikipedia.org/wiki/Dongguan)
- [Dongying](https://en.wikipedia.org/wiki/Dongying)
- [Feicheng](https://en.wikipedia.org/wiki/Feicheng)
- [Fengxiang](https://en.wikipedia.org/wiki/Fengxiang)
- [Foshan](https://en.wikipedia.org/wiki/Foshan)
- [Fushun](https://en.wikipedia.org/wiki/Fushun)
- [Fuyang](https://en.wikipedia.org/wiki/Fuyang)
- [Fuzhou](https://en.wikipedia.org/wiki/Fuzhou)
- [Ganzhou](https://en.wikipedia.org/wiki/Ganzhou)
- [Guangzhou](https://en.wikipedia.org/wiki/Guangzhou) — Guangdong.
- [Guang’an](https://en.wikipedia.org/wiki/Guang’an)
- [Guankou](https://en.wikipedia.org/wiki/Guankou)
- [Guigang](https://en.wikipedia.org/wiki/Guigang)
- [Guilin](https://en.wikipedia.org/wiki/Guilin)
- [Guiyang](https://en.wikipedia.org/wiki/Guiyang)
- [Guli](https://en.wikipedia.org/wiki/Guli)
- [Haikou](https://en.wikipedia.org/wiki/Haikou)
- [Handan](https://en.wikipedia.org/wiki/Handan)
- [Hangzhou](https://en.wikipedia.org/wiki/Hangzhou)
- [Hanzhong](https://en.wikipedia.org/wiki/Hanzhong)
- [Harbin](https://en.wikipedia.org/wiki/Harbin)
- [Hefei](https://en.wikipedia.org/wiki/Hefei)
- [Hegang](https://en.wikipedia.org/wiki/Hegang)
- [Hengyang](https://en.wikipedia.org/wiki/Hengyang)
- [Heshan](https://en.wikipedia.org/wiki/Heshan)
- [Heze](https://en.wikipedia.org/wiki/Heze)
- [Hezhou](https://en.wikipedia.org/wiki/Hezhou)
- [Hohhot](https://en.wikipedia.org/wiki/Hohhot)
- [Hondlon](https://en.wikipedia.org/wiki/Hondlon)
- [Hong Kong](https://en.wikipedia.org/wiki/Hong_Kong)
- [Huai'an](https://en.wikipedia.org/wiki/Huai'an)
- [Huaibei](https://en.wikipedia.org/wiki/Huaibei)
- [Huainan](https://en.wikipedia.org/wiki/Huainan)
- [Huizhou](https://en.wikipedia.org/wiki/Huizhou)
- [Huludao](https://en.wikipedia.org/wiki/Huludao)
- [Huzhou](https://en.wikipedia.org/wiki/Huzhou)
- [Jiading](https://en.wikipedia.org/wiki/Jiading)
- [Jiangmen](https://en.wikipedia.org/wiki/Jiangmen)
- [Jiangyin](https://en.wikipedia.org/wiki/Jiangyin)
- [Jiaojiang](https://en.wikipedia.org/wiki/Jiaojiang)
- [Jiaozuo](https://en.wikipedia.org/wiki/Jiaozuo)
- [Jiaxing](https://en.wikipedia.org/wiki/Jiaxing)
- [Jieyang](https://en.wikipedia.org/wiki/Jieyang)
- [Jilin](https://en.wikipedia.org/wiki/Jilin)
- [Jinan](https://en.wikipedia.org/wiki/Jinan)
- [Jingzhou](https://en.wikipedia.org/wiki/Jingzhou)
- [Jing’an](https://en.wikipedia.org/wiki/Jing’an)
- [Jinhua](https://en.wikipedia.org/wiki/Jinhua)
- [Jining](https://en.wikipedia.org/wiki/Jining)
- [Jinjiang](https://en.wikipedia.org/wiki/Jinjiang)
- [Jinshan](https://en.wikipedia.org/wiki/Jinshan)
- [Jinzhong](https://en.wikipedia.org/wiki/Jinzhong)
- [Jinzhou](https://en.wikipedia.org/wiki/Jinzhou)
- [Jiujiang](https://en.wikipedia.org/wiki/Jiujiang)
- [Kaifeng](https://en.wikipedia.org/wiki/Kaifeng)
- [Kunming](https://en.wikipedia.org/wiki/Kunming)
- [Kunshan](https://en.wikipedia.org/wiki/Kunshan)
- [Laibin](https://en.wikipedia.org/wiki/Laibin)
- [Laiwu](https://en.wikipedia.org/wiki/Laiwu)
- [Laiyang](https://en.wikipedia.org/wiki/Laiyang)
- [Langfang](https://en.wikipedia.org/wiki/Langfang)
- [Lanzhou](https://en.wikipedia.org/wiki/Lanzhou)
- [Lhasa](https://en.wikipedia.org/wiki/Lhasa)
- [Lianjiang](https://en.wikipedia.org/wiki/Lianjiang)
- [Lianyungang](https://en.wikipedia.org/wiki/Lianyungang)
- [Liaocheng](https://en.wikipedia.org/wiki/Liaocheng)
- [Linfen](https://en.wikipedia.org/wiki/Linfen)
- [Linyi](https://en.wikipedia.org/wiki/Linyi)
- [Liupanshui](https://en.wikipedia.org/wiki/Liupanshui)
- [Liuzhou](https://en.wikipedia.org/wiki/Liuzhou)
- [Longyan](https://en.wikipedia.org/wiki/Longyan)
- [Luohe](https://en.wikipedia.org/wiki/Luohe)
- [Luohu District](https://en.wikipedia.org/wiki/Luohu_District)
- [Luoyang](https://en.wikipedia.org/wiki/Luoyang)
- [Luzhou](https://en.wikipedia.org/wiki/Luzhou)
- [Lu’an](https://en.wikipedia.org/wiki/Lu’an)
- [Lüliang](https://en.wikipedia.org/wiki/Lüliang)
- [Macau](https://en.wikipedia.org/wiki/Macau)
- [Maoming](https://en.wikipedia.org/wiki/Maoming)
- [Ma’anshan](https://en.wikipedia.org/wiki/Ma’anshan)
- [Meishan](https://en.wikipedia.org/wiki/Meishan)
- [Meizhou](https://en.wikipedia.org/wiki/Meizhou)
- [Mianyang](https://en.wikipedia.org/wiki/Mianyang)
- [Minhang](https://en.wikipedia.org/wiki/Minhang)
- [Nanchang](https://en.wikipedia.org/wiki/Nanchang)
- [Nanchong](https://en.wikipedia.org/wiki/Nanchong)
- [Nanhai](https://en.wikipedia.org/wiki/Nanhai)
- [Nanjing](https://en.wikipedia.org/wiki/Nanjing)
- [Nanning](https://en.wikipedia.org/wiki/Nanning)
- [Nantong](https://en.wikipedia.org/wiki/Nantong)
- [Nanyang](https://en.wikipedia.org/wiki/Nanyang)
- [Neijiang](https://en.wikipedia.org/wiki/Neijiang)
- [Ningbo](https://en.wikipedia.org/wiki/Ningbo)
- [Ordos](https://en.wikipedia.org/wiki/Ordos)
- [Panjin](https://en.wikipedia.org/wiki/Panjin)
- [Panzhihua](https://en.wikipedia.org/wiki/Panzhihua)
- [Pingdingshan](https://en.wikipedia.org/wiki/Pingdingshan)
- [Pingxiang](https://en.wikipedia.org/wiki/Pingxiang)
- [Pudong](https://en.wikipedia.org/wiki/Pudong)
- [Puning](https://en.wikipedia.org/wiki/Puning)
- [Putian](https://en.wikipedia.org/wiki/Putian)
- [Putuo](https://en.wikipedia.org/wiki/Putuo)
- [Puxi](https://en.wikipedia.org/wiki/Puxi)
- [Puyang](https://en.wikipedia.org/wiki/Puyang)
- [Qingdao](https://en.wikipedia.org/wiki/Qingdao)
- [Qingpu](https://en.wikipedia.org/wiki/Qingpu)
- [Qingshan](https://en.wikipedia.org/wiki/Qingshan)
- [Qingyang](https://en.wikipedia.org/wiki/Qingyang)
- [Qingyuan](https://en.wikipedia.org/wiki/Qingyuan)
- [Qinhuangdao](https://en.wikipedia.org/wiki/Qinhuangdao)
- [Qinzhou](https://en.wikipedia.org/wiki/Qinzhou)
- [Qiqihar](https://en.wikipedia.org/wiki/Qiqihar)
- [Quanzhou](https://en.wikipedia.org/wiki/Quanzhou)
- [Qujing](https://en.wikipedia.org/wiki/Qujing)
- [Quzhou](https://en.wikipedia.org/wiki/Quzhou)
- [Rui’an](https://en.wikipedia.org/wiki/Rui’an)
- [Sanhe](https://en.wikipedia.org/wiki/Sanhe)
- [Sanya](https://en.wikipedia.org/wiki/Sanya)
- [Shanghai](https://en.wikipedia.org/wiki/Shanghai)
- [Shangqiu](https://en.wikipedia.org/wiki/Shangqiu)
- [Shangrao](https://en.wikipedia.org/wiki/Shangrao)
- [Shangyu](https://en.wikipedia.org/wiki/Shangyu)
- [Shantou](https://en.wikipedia.org/wiki/Shantou)
- [Shaoguan](https://en.wikipedia.org/wiki/Shaoguan)
- [Shaoxing](https://en.wikipedia.org/wiki/Shaoxing)
- [Shaoyang](https://en.wikipedia.org/wiki/Shaoyang)
- [Shenyang](https://en.wikipedia.org/wiki/Shenyang)
- [Shenzhen](https://en.wikipedia.org/wiki/Shenzhen) — Guangdong.
- [Shijiazhuang](https://en.wikipedia.org/wiki/Shijiazhuang)
- [Shiyan](https://en.wikipedia.org/wiki/Shiyan)
- [Shizuishan](https://en.wikipedia.org/wiki/Shizuishan)
- [Songjiang](https://en.wikipedia.org/wiki/Songjiang)
- [Suqian](https://en.wikipedia.org/wiki/Suqian)
- [Suzhou](https://en.wikipedia.org/wiki/Suzhou)
- [Taicang](https://en.wikipedia.org/wiki/Taicang)
- [Taiyuan](https://en.wikipedia.org/wiki/Taiyuan)
- [Taizhou](https://en.wikipedia.org/wiki/Taizhou)
- [Tai’an](https://en.wikipedia.org/wiki/Tai’an)
- [Tangshan](https://en.wikipedia.org/wiki/Tangshan)
- [Tianjin](https://en.wikipedia.org/wiki/Tianjin)
- [Tianshui](https://en.wikipedia.org/wiki/Tianshui)
- [Urumqi](https://en.wikipedia.org/wiki/Urumqi)
- [Wanxian](https://en.wikipedia.org/wiki/Wanxian)
- [Wanzhou](https://en.wikipedia.org/wiki/Wanzhou)
- [Weifang](https://en.wikipedia.org/wiki/Weifang)
- [Weihai](https://en.wikipedia.org/wiki/Weihai)
- [Weinan](https://en.wikipedia.org/wiki/Weinan)
- [Wenzhou](https://en.wikipedia.org/wiki/Wenzhou)
- [Wuchang](https://en.wikipedia.org/wiki/Wuchang)
- [Wuchuan](https://en.wikipedia.org/wiki/Wuchuan)
- [Wuhan](https://en.wikipedia.org/wiki/Wuhan)
- [Wuhu](https://en.wikipedia.org/wiki/Wuhu)
- [Wuwei](https://en.wikipedia.org/wiki/Wuwei)
- [Wuxi](https://en.wikipedia.org/wiki/Wuxi)
- [Wuzhong](https://en.wikipedia.org/wiki/Wuzhong)
- [Wuzhou](https://en.wikipedia.org/wiki/Wuzhou)
- [Xi'an](https://en.wikipedia.org/wiki/Xi'an)
- [Xiamen](https://en.wikipedia.org/wiki/Xiamen)
- [Xiangtan](https://en.wikipedia.org/wiki/Xiangtan)
- [Xiangyang](https://en.wikipedia.org/wiki/Xiangyang)
- [Xianyang](https://en.wikipedia.org/wiki/Xianyang)
- [Xiaogan](https://en.wikipedia.org/wiki/Xiaogan)
- [Xingtai](https://en.wikipedia.org/wiki/Xingtai)
- [Xining](https://en.wikipedia.org/wiki/Xining)
- [Xinxiang](https://en.wikipedia.org/wiki/Xinxiang)
- [Xinyang](https://en.wikipedia.org/wiki/Xinyang)
- [Xinyi](https://en.wikipedia.org/wiki/Xinyi)
- [Xinyu](https://en.wikipedia.org/wiki/Xinyu)
- [Xi’an](https://en.wikipedia.org/wiki/Xi’an)
- [Xuancheng](https://en.wikipedia.org/wiki/Xuancheng)
- [Xuchang](https://en.wikipedia.org/wiki/Xuchang)
- [Xuhui](https://en.wikipedia.org/wiki/Xuhui)
- [Xuzhou](https://en.wikipedia.org/wiki/Xuzhou)
- [Yancheng](https://en.wikipedia.org/wiki/Yancheng)
- [Yangjiang](https://en.wikipedia.org/wiki/Yangjiang)
- [Yangpu](https://en.wikipedia.org/wiki/Yangpu)
- [Yangquan](https://en.wikipedia.org/wiki/Yangquan)
- [Yangzhou](https://en.wikipedia.org/wiki/Yangzhou)
- [Yantai](https://en.wikipedia.org/wiki/Yantai)
- [Yibin](https://en.wikipedia.org/wiki/Yibin)
- [Yichang](https://en.wikipedia.org/wiki/Yichang)
- [Yichun](https://en.wikipedia.org/wiki/Yichun)
- [Yinchuan](https://en.wikipedia.org/wiki/Yinchuan)
- [Yishui](https://en.wikipedia.org/wiki/Yishui)
- [Yiwu](https://en.wikipedia.org/wiki/Yiwu)
- [Yixing](https://en.wikipedia.org/wiki/Yixing)
- [Yongzhou](https://en.wikipedia.org/wiki/Yongzhou)
- [Yueyang](https://en.wikipedia.org/wiki/Yueyang)
- [Yulin](https://en.wikipedia.org/wiki/Yulin)
- [Yunfu](https://en.wikipedia.org/wiki/Yunfu)
- [Zaozhuang](https://en.wikipedia.org/wiki/Zaozhuang)
- [Zhabei](https://en.wikipedia.org/wiki/Zhabei)
- [Zhangjiagang](https://en.wikipedia.org/wiki/Zhangjiagang)
- [Zhangjiakou](https://en.wikipedia.org/wiki/Zhangjiakou)
- [Zhanjiang](https://en.wikipedia.org/wiki/Zhanjiang)
- [Zhaoqing](https://en.wikipedia.org/wiki/Zhaoqing)
- [Zhaotong](https://en.wikipedia.org/wiki/Zhaotong)
- [Zhengzhou](https://en.wikipedia.org/wiki/Zhengzhou)
- [Zhenjiang](https://en.wikipedia.org/wiki/Zhenjiang)
- [Zhongshan](https://en.wikipedia.org/wiki/Zhongshan)
- [Zhongwei](https://en.wikipedia.org/wiki/Zhongwei)
- [Zhoushan](https://en.wikipedia.org/wiki/Zhoushan)
- [Zhu Cheng City](https://en.wikipedia.org/wiki/Zhu_Cheng_City)
- [Zhuanghe](https://en.wikipedia.org/wiki/Zhuanghe)
- [Zhuhai](https://en.wikipedia.org/wiki/Zhuhai)
- [Zhumadian](https://en.wikipedia.org/wiki/Zhumadian)
- [Zhuzhou](https://en.wikipedia.org/wiki/Zhuzhou)
- [Zibo](https://en.wikipedia.org/wiki/Zibo)
- [Zigong](https://en.wikipedia.org/wiki/Zigong)
- [Ziyang](https://en.wikipedia.org/wiki/Ziyang)
- [Zoucheng](https://en.wikipedia.org/wiki/Zoucheng)
- [Zunyi](https://en.wikipedia.org/wiki/Zunyi)

#### Japan

- [Adachi](https://en.wikipedia.org/wiki/Adachi)
- [Aihara](https://en.wikipedia.org/wiki/Aihara)
- [Chiba](https://en.wikipedia.org/wiki/Chiba)
- [Edogawe](https://en.wikipedia.org/wiki/Edogawe)
- [Fukuoka](https://en.wikipedia.org/wiki/Fukuoka)
- [Hamamatsu](https://en.wikipedia.org/wiki/Hamamatsu)
- [Hiroshima](https://en.wikipedia.org/wiki/Hiroshima)
- [Kawasaki](https://en.wikipedia.org/wiki/Kawasaki)
- [Kitakyushu](https://en.wikipedia.org/wiki/Kitakyushu)
- [Kobe](https://en.wikipedia.org/wiki/Kobe)
- [Kumamoto](https://en.wikipedia.org/wiki/Kumamoto)
- [Kyoto](https://en.wikipedia.org/wiki/Kyoto)
- [Nagoya](https://en.wikipedia.org/wiki/Nagoya)
- [Niigata](https://en.wikipedia.org/wiki/Niigata)
- [Okayama](https://en.wikipedia.org/wiki/Okayama)
- [Osaka](https://en.wikipedia.org/wiki/Osaka)
- [Sagamihara](https://en.wikipedia.org/wiki/Sagamihara)
- [Saitama](https://en.wikipedia.org/wiki/Saitama)
- [Sakai](https://en.wikipedia.org/wiki/Sakai)
- [Sapporo](https://en.wikipedia.org/wiki/Sapporo)
- [Sendai](https://en.wikipedia.org/wiki/Sendai)
- [Setagaya](https://en.wikipedia.org/wiki/Setagaya)
- [Shizuoka](https://en.wikipedia.org/wiki/Shizuoka)
- [Tokyo](https://en.wikipedia.org/wiki/Tokyo) — capital.
- [Yokohama](https://en.wikipedia.org/wiki/Yokohama) — Kanagawa.
- [Ōta](https://en.wikipedia.org/wiki/Ōta)

#### Mongolia

- [Ulaanbaatar](https://en.wikipedia.org/wiki/Ulaanbaatar) — capital.
- [Ulan Bator](https://en.wikipedia.org/wiki/Ulan_Bator)

#### North Korea

- [Pyongyang](https://en.wikipedia.org/wiki/Pyongyang) — capital.

#### South Korea

- [Bucheon-si](https://en.wikipedia.org/wiki/Bucheon-si)
- [Busan](https://en.wikipedia.org/wiki/Busan)
- [Changwon](https://en.wikipedia.org/wiki/Changwon)
- [Cheongju-si](https://en.wikipedia.org/wiki/Cheongju-si)
- [Daegu](https://en.wikipedia.org/wiki/Daegu)
- [Daejeon](https://en.wikipedia.org/wiki/Daejeon)
- [Goyang-si](https://en.wikipedia.org/wiki/Goyang-si)
- [Gwangju](https://en.wikipedia.org/wiki/Gwangju)
- [Incheon](https://en.wikipedia.org/wiki/Incheon)
- [Seongnam-si](https://en.wikipedia.org/wiki/Seongnam-si)
- [Seoul](https://en.wikipedia.org/wiki/Seoul) — capital.
- [Suwon](https://en.wikipedia.org/wiki/Suwon)
- [Ulsan](https://en.wikipedia.org/wiki/Ulsan)

### Southeast Asia

#### Brunei

- [Bandar Seri Begawan](https://en.wikipedia.org/wiki/Bandar_Seri_Begawan) —
  capital.

#### Cambodia

- [Phnom Penh](https://en.wikipedia.org/wiki/Phnom_Penh) — capital.
- [Siem Reap](https://en.wikipedia.org/wiki/Siem_Reap)
- [Takeo](https://en.wikipedia.org/wiki/Takeo)

#### Indonesia

- [Balikpapan](https://en.wikipedia.org/wiki/Balikpapan)
- [Bandar Lampung](https://en.wikipedia.org/wiki/Bandar_Lampung)
- [Bandung](https://en.wikipedia.org/wiki/Bandung)
- [Batam](https://en.wikipedia.org/wiki/Batam)
- [Bekasi](https://en.wikipedia.org/wiki/Bekasi)
- [Bogor](https://en.wikipedia.org/wiki/Bogor)
- [Denpasar](https://en.wikipedia.org/wiki/Denpasar)
- [Depok](https://en.wikipedia.org/wiki/Depok)
- [Jakarta](https://en.wikipedia.org/wiki/Jakarta) — capital.
- [Jepara](https://en.wikipedia.org/wiki/Jepara)
- [Makassar](https://en.wikipedia.org/wiki/Makassar)
- [Malang](https://en.wikipedia.org/wiki/Malang)
- [Medan](https://en.wikipedia.org/wiki/Medan)
- [Padang](https://en.wikipedia.org/wiki/Padang)
- [Palembang](https://en.wikipedia.org/wiki/Palembang)
- [Pekanbaru](https://en.wikipedia.org/wiki/Pekanbaru)
- [Samarinda](https://en.wikipedia.org/wiki/Samarinda)
- [Semarang](https://en.wikipedia.org/wiki/Semarang)
- [Serang](https://en.wikipedia.org/wiki/Serang)
- [South Tangerang](https://en.wikipedia.org/wiki/South_Tangerang)
- [Surabaya](https://en.wikipedia.org/wiki/Surabaya)
- [Tangerang](https://en.wikipedia.org/wiki/Tangerang)
- [Tasikmalaya](https://en.wikipedia.org/wiki/Tasikmalaya)

#### Laos

- [Luang Prabang](https://en.wikipedia.org/wiki/Luang_Prabang)
- [Vientiane](https://en.wikipedia.org/wiki/Vientiane) — capital.

#### Malaysia

- [George Town](https://en.wikipedia.org/wiki/George_Town) — Penang.
- [Ipoh](https://en.wikipedia.org/wiki/Ipoh)
- [Johor Bahru](https://en.wikipedia.org/wiki/Johor_Bahru)
- [Kampung Baru Subang](https://en.wikipedia.org/wiki/Kampung_Baru_Subang)
- [Kuala Lumpur](https://en.wikipedia.org/wiki/Kuala_Lumpur) — capital.
- [Petaling Jaya](https://en.wikipedia.org/wiki/Petaling_Jaya)
- [Shah Alam](https://en.wikipedia.org/wiki/Shah_Alam)
- [Subang Jaya](https://en.wikipedia.org/wiki/Subang_Jaya)

#### Myanmar

- [Mandalay](https://en.wikipedia.org/wiki/Mandalay)
- [Nay Pyi Taw](https://en.wikipedia.org/wiki/Nay_Pyi_Taw)
- [Naypyidaw](https://en.wikipedia.org/wiki/Naypyidaw) — capital.
- [Yangon](https://en.wikipedia.org/wiki/Yangon)

#### Philippines

- [Antipolo](https://en.wikipedia.org/wiki/Antipolo)
- [Budta](https://en.wikipedia.org/wiki/Budta)
- [Cagayan de Oro](https://en.wikipedia.org/wiki/Cagayan_de_Oro)
- [Caloocan](https://en.wikipedia.org/wiki/Caloocan)
- [Cebu City](https://en.wikipedia.org/wiki/Cebu_City)
- [Davao](https://en.wikipedia.org/wiki/Davao)
- [General Santos](https://en.wikipedia.org/wiki/General_Santos)
- [Malingao](https://en.wikipedia.org/wiki/Malingao)
- [Manila](https://en.wikipedia.org/wiki/Manila) — capital.
- [Paranaque City](https://en.wikipedia.org/wiki/Paranaque_City)
- [Pasig City](https://en.wikipedia.org/wiki/Pasig_City)
- [Quezon City](https://en.wikipedia.org/wiki/Quezon_City)
- [Taguig](https://en.wikipedia.org/wiki/Taguig)
- [Valenzuela](https://en.wikipedia.org/wiki/Valenzuela)
- [Zamboanga](https://en.wikipedia.org/wiki/Zamboanga)

#### Singapore

- [Singapore](https://en.wikipedia.org/wiki/Singapore) — capital.

#### Thailand

- [Bangkok](https://en.wikipedia.org/wiki/Bangkok) — capital.
- [Chiang Mai](https://en.wikipedia.org/wiki/Chiang_Mai)
- [Khon Kaen](https://en.wikipedia.org/wiki/Khon_Kaen)
- [Nakhon Ratchasima](https://en.wikipedia.org/wiki/Nakhon_Ratchasima)

#### Timor-Leste

- [Dili](https://en.wikipedia.org/wiki/Dili) — capital.

#### Vietnam

- [Biên Hòa](https://en.wikipedia.org/wiki/Biên_Hòa)
- [Can Tho](https://en.wikipedia.org/wiki/Can_Tho)
- [Da Nang](https://en.wikipedia.org/wiki/Da_Nang)
- [Hai Phong](https://en.wikipedia.org/wiki/Hai_Phong)
- [Haiphong](https://en.wikipedia.org/wiki/Haiphong)
- [Hanoi](https://en.wikipedia.org/wiki/Hanoi) — capital.
- [Ho Chi Minh City](https://en.wikipedia.org/wiki/Ho_Chi_Minh_City)
- [Hue](https://en.wikipedia.org/wiki/Hue)
- [Thanh Hóa](https://en.wikipedia.org/wiki/Thanh_Hóa)
- [Vinh](https://en.wikipedia.org/wiki/Vinh)

### Southern Asia

#### Afghanistan

- [Herat](https://en.wikipedia.org/wiki/Herat)
- [Kabul](https://en.wikipedia.org/wiki/Kabul) — capital.
- [Kandahar](https://en.wikipedia.org/wiki/Kandahar)

#### Bangladesh

- [Chattogram](https://en.wikipedia.org/wiki/Chattogram)
- [Chittagong](https://en.wikipedia.org/wiki/Chittagong)
- [Dhaka](https://en.wikipedia.org/wiki/Dhaka) — capital.
- [Gazipur](https://en.wikipedia.org/wiki/Gazipur)
- [Khulna](https://en.wikipedia.org/wiki/Khulna)
- [Rajshahi](https://en.wikipedia.org/wiki/Rajshahi)
- [Rangpur](https://en.wikipedia.org/wiki/Rangpur)

#### Bhutan

- [Thimphu](https://en.wikipedia.org/wiki/Thimphu) — capital.

#### India

- [Agra](https://en.wikipedia.org/wiki/Agra) — Uttar Pradesh.
- [Ahmedabad](https://en.wikipedia.org/wiki/Ahmedabad) — Gujarat.
- [Alīgarh](https://en.wikipedia.org/wiki/Alīgarh)
- [Amritsar](https://en.wikipedia.org/wiki/Amritsar) — Punjab.
- [Aurangabad](https://en.wikipedia.org/wiki/Aurangabad)
- [Bareilly](https://en.wikipedia.org/wiki/Bareilly)
- [Bengaluru](https://en.wikipedia.org/wiki/Bengaluru) — Karnataka.
- [Bhayandar](https://en.wikipedia.org/wiki/Bhayandar)
- [Bhiwandi](https://en.wikipedia.org/wiki/Bhiwandi)
- [Bhopal](https://en.wikipedia.org/wiki/Bhopal) — Madhya Pradesh.
- [Bhubaneswar](https://en.wikipedia.org/wiki/Bhubaneswar)
- [Chandigarh](https://en.wikipedia.org/wiki/Chandigarh) — Chandigarh.
- [Chennai](https://en.wikipedia.org/wiki/Chennai) — Tamil Nadu.
- [Coimbatore](https://en.wikipedia.org/wiki/Coimbatore) — Tamil Nadu.
- [Delhi](https://en.wikipedia.org/wiki/Delhi)
- [Dhanbad](https://en.wikipedia.org/wiki/Dhanbad)
- [Dhārāvi](https://en.wikipedia.org/wiki/Dhārāvi)
- [Dombivali](https://en.wikipedia.org/wiki/Dombivali)
- [Faridabad](https://en.wikipedia.org/wiki/Faridabad)
- [Ghāziābād](https://en.wikipedia.org/wiki/Ghāziābād)
- [Gurugram](https://en.wikipedia.org/wiki/Gurugram)
- [Guwahati](https://en.wikipedia.org/wiki/Guwahati) — Assam.
- [Gwalior](https://en.wikipedia.org/wiki/Gwalior)
- [Howrah](https://en.wikipedia.org/wiki/Howrah)
- [Hubballi](https://en.wikipedia.org/wiki/Hubballi)
- [Hyderabad](https://en.wikipedia.org/wiki/Hyderabad) — Telangana.
- [Indore](https://en.wikipedia.org/wiki/Indore) — Madhya Pradesh.
- [Jabalpur](https://en.wikipedia.org/wiki/Jabalpur)
- [Jaipur](https://en.wikipedia.org/wiki/Jaipur) — Rajasthan.
- [Jalandhar](https://en.wikipedia.org/wiki/Jalandhar)
- [Jamshedpur](https://en.wikipedia.org/wiki/Jamshedpur)
- [Jodhpur](https://en.wikipedia.org/wiki/Jodhpur)
- [Kallakurichi](https://en.wikipedia.org/wiki/Kallakurichi)
- [Kalyān](https://en.wikipedia.org/wiki/Kalyān)
- [Kanayannur](https://en.wikipedia.org/wiki/Kanayannur)
- [Kanpur](https://en.wikipedia.org/wiki/Kanpur) — Uttar Pradesh.
- [Kochi](https://en.wikipedia.org/wiki/Kochi) — Kerala.
- [Kolkata](https://en.wikipedia.org/wiki/Kolkata) — West Bengal.
- [Kota](https://en.wikipedia.org/wiki/Kota)
- [Lucknow](https://en.wikipedia.org/wiki/Lucknow) — Uttar Pradesh.
- [Ludhiana](https://en.wikipedia.org/wiki/Ludhiana) — Punjab.
- [Madurai](https://en.wikipedia.org/wiki/Madurai) — Tamil Nadu.
- [Meerut](https://en.wikipedia.org/wiki/Meerut)
- [Morādābād](https://en.wikipedia.org/wiki/Morādābād)
- [Mumbai](https://en.wikipedia.org/wiki/Mumbai) — Maharashtra.
- [Mysuru](https://en.wikipedia.org/wiki/Mysuru)
- [Nagpur](https://en.wikipedia.org/wiki/Nagpur) — Maharashtra.
- [Najafgarh](https://en.wikipedia.org/wiki/Najafgarh)
- [Narela](https://en.wikipedia.org/wiki/Narela)
- [Nashik](https://en.wikipedia.org/wiki/Nashik) — Maharashtra.
- [Navi Mumbai](https://en.wikipedia.org/wiki/Navi_Mumbai)
- [New Delhi](https://en.wikipedia.org/wiki/New_Delhi) — capital.
- [Nowrangapur](https://en.wikipedia.org/wiki/Nowrangapur)
- [Patna](https://en.wikipedia.org/wiki/Patna) — Bihar.
- [Pimpri](https://en.wikipedia.org/wiki/Pimpri)
- [Pimpri-Chinchwad](https://en.wikipedia.org/wiki/Pimpri-Chinchwad)
- [Prayagraj](https://en.wikipedia.org/wiki/Prayagraj)
- [Pune](https://en.wikipedia.org/wiki/Pune) — Maharashtra.
- [Raipur](https://en.wikipedia.org/wiki/Raipur)
- [Rajkot](https://en.wikipedia.org/wiki/Rajkot) — Gujarat.
- [Ranchi](https://en.wikipedia.org/wiki/Ranchi)
- [Rasapūdipalem](https://en.wikipedia.org/wiki/Rasapūdipalem)
- [Rohini](https://en.wikipedia.org/wiki/Rohini)
- [Salem](https://en.wikipedia.org/wiki/Salem)
- [Shivaji Nagar](https://en.wikipedia.org/wiki/Shivaji_Nagar)
- [Sholapur](https://en.wikipedia.org/wiki/Sholapur)
- [Srinagar](https://en.wikipedia.org/wiki/Srinagar)
- [Surat](https://en.wikipedia.org/wiki/Surat) — Gujarat.
- [Thiruvananthapuram](https://en.wikipedia.org/wiki/Thiruvananthapuram)
- [Thāne](https://en.wikipedia.org/wiki/Thāne)
- [Tiruchirappalli](https://en.wikipedia.org/wiki/Tiruchirappalli)
- [Tirunelveli](https://en.wikipedia.org/wiki/Tirunelveli)
- [Tiruppur](https://en.wikipedia.org/wiki/Tiruppur)
- [Vadodara](https://en.wikipedia.org/wiki/Vadodara) — Gujarat.
- [Varanasi](https://en.wikipedia.org/wiki/Varanasi) — Uttar Pradesh.
- [Vijayawada](https://en.wikipedia.org/wiki/Vijayawada)
- [Virār](https://en.wikipedia.org/wiki/Virār)
- [Visakhapatnam](https://en.wikipedia.org/wiki/Visakhapatnam) — Andhra Pradesh.
- [Warangal](https://en.wikipedia.org/wiki/Warangal)

#### Iran

- [Ahvaz](https://en.wikipedia.org/wiki/Ahvaz)
- [Isfahan](https://en.wikipedia.org/wiki/Isfahan)
- [Karaj](https://en.wikipedia.org/wiki/Karaj)
- [Mashhad](https://en.wikipedia.org/wiki/Mashhad) — Razavi Khorasan.
- [Qom](https://en.wikipedia.org/wiki/Qom)
- [Shiraz](https://en.wikipedia.org/wiki/Shiraz)
- [Tabriz](https://en.wikipedia.org/wiki/Tabriz)
- [Tehran](https://en.wikipedia.org/wiki/Tehran) — capital.

#### Maldives

- [Malé](https://en.wikipedia.org/wiki/Malé) — capital.

#### Nepal

- [Kathmandu](https://en.wikipedia.org/wiki/Kathmandu) — capital.
- [Pokhara](https://en.wikipedia.org/wiki/Pokhara)

#### Pakistan

- [Arifwala](https://en.wikipedia.org/wiki/Arifwala)
- [Bahawalpur](https://en.wikipedia.org/wiki/Bahawalpur)
- [Bannu](https://en.wikipedia.org/wiki/Bannu)
- [Battagram](https://en.wikipedia.org/wiki/Battagram)
- [Dera Ismail Khan](https://en.wikipedia.org/wiki/Dera_Ismail_Khan)
- [Faisalabad](https://en.wikipedia.org/wiki/Faisalabad)
- [Gujranwala](https://en.wikipedia.org/wiki/Gujranwala)
- [Islamabad](https://en.wikipedia.org/wiki/Islamabad) — capital.
- [Karachi](https://en.wikipedia.org/wiki/Karachi) — Sindh.
- [Lahore](https://en.wikipedia.org/wiki/Lahore)
- [Multan](https://en.wikipedia.org/wiki/Multan)
- [Muzaffarābād](https://en.wikipedia.org/wiki/Muzaffarābād)
- [Peshawar](https://en.wikipedia.org/wiki/Peshawar)
- [Quetta](https://en.wikipedia.org/wiki/Quetta)
- [Rawalpindi](https://en.wikipedia.org/wiki/Rawalpindi)
- [Sargodha](https://en.wikipedia.org/wiki/Sargodha)
- [Sialkot](https://en.wikipedia.org/wiki/Sialkot)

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

- [Abū Ghurayb](https://en.wikipedia.org/wiki/Abū_Ghurayb)
- [Al Mawşil al Jadīdah](https://en.wikipedia.org/wiki/Al_Mawşil_al_Jadīdah)
- [Baghdad](https://en.wikipedia.org/wiki/Baghdad) — capital.
- [Basra](https://en.wikipedia.org/wiki/Basra)
- [Basrah](https://en.wikipedia.org/wiki/Basrah)
- [Erbil](https://en.wikipedia.org/wiki/Erbil)
- [Karbala](https://en.wikipedia.org/wiki/Karbala)
- [Kirkuk](https://en.wikipedia.org/wiki/Kirkuk)
- [Mosul](https://en.wikipedia.org/wiki/Mosul)
- [Sadr City](https://en.wikipedia.org/wiki/Sadr_City)
- [Sulaymaniyah](https://en.wikipedia.org/wiki/Sulaymaniyah)

#### Israel

- [Haifa](https://en.wikipedia.org/wiki/Haifa)
- [Jerusalem](https://en.wikipedia.org/wiki/Jerusalem) — capital.
- [Tel Aviv](https://en.wikipedia.org/wiki/Tel_Aviv)

#### Jordan

- [Amman](https://en.wikipedia.org/wiki/Amman) — capital.
- [Zarqa](https://en.wikipedia.org/wiki/Zarqa)

#### Kuwait

- [Kuwait City](https://en.wikipedia.org/wiki/Kuwait_City) — capital.

#### Lebanon

- [Beirut](https://en.wikipedia.org/wiki/Beirut) — capital.
- [Ra’s Bayrūt](https://en.wikipedia.org/wiki/Ra’s_Bayrūt)

#### Oman

- [Muscat](https://en.wikipedia.org/wiki/Muscat) — capital.

#### Palestine

- [Ramallah](https://en.wikipedia.org/wiki/Ramallah) — capital.

#### Qatar

- [Doha](https://en.wikipedia.org/wiki/Doha) — capital.

#### Saudi Arabia

- [Buraydah](https://en.wikipedia.org/wiki/Buraydah)
- [Dammam](https://en.wikipedia.org/wiki/Dammam)
- [Jeddah](https://en.wikipedia.org/wiki/Jeddah) — Makkah.
- [Madinah](https://en.wikipedia.org/wiki/Madinah)
- [Makkah](https://en.wikipedia.org/wiki/Makkah)
- [Riyadh](https://en.wikipedia.org/wiki/Riyadh) — capital.
- [Sulţānah](https://en.wikipedia.org/wiki/Sulţānah)

#### Syria

- [Aleppo](https://en.wikipedia.org/wiki/Aleppo)
- [Damascus](https://en.wikipedia.org/wiki/Damascus) — capital.
- [Homs](https://en.wikipedia.org/wiki/Homs)
- [Latakia](https://en.wikipedia.org/wiki/Latakia)

#### Turkey

- [Adana](https://en.wikipedia.org/wiki/Adana)
- [Ankara](https://en.wikipedia.org/wiki/Ankara) — capital.
- [Antalya](https://en.wikipedia.org/wiki/Antalya)
- [Bağcılar](https://en.wikipedia.org/wiki/Bağcılar)
- [Bursa](https://en.wikipedia.org/wiki/Bursa)
- [Diyarbakır](https://en.wikipedia.org/wiki/Diyarbakır)
- [Erzurum](https://en.wikipedia.org/wiki/Erzurum)
- [Esenyurt](https://en.wikipedia.org/wiki/Esenyurt)
- [Eskişehir](https://en.wikipedia.org/wiki/Eskişehir)
- [Gaziantep](https://en.wikipedia.org/wiki/Gaziantep)
- [Istanbul](https://en.wikipedia.org/wiki/Istanbul)
- [Izmir](https://en.wikipedia.org/wiki/Izmir)
- [Kayseri](https://en.wikipedia.org/wiki/Kayseri)
- [Konya](https://en.wikipedia.org/wiki/Konya)
- [Küçükçekmece](https://en.wikipedia.org/wiki/Küçükçekmece)
- [Malatya](https://en.wikipedia.org/wiki/Malatya)
- [Çankaya](https://en.wikipedia.org/wiki/Çankaya)

#### United Arab Emirates

- [Abu Dhabi](https://en.wikipedia.org/wiki/Abu_Dhabi) — capital.
- [Al Ain City](https://en.wikipedia.org/wiki/Al_Ain_City)
- [Dubai](https://en.wikipedia.org/wiki/Dubai)
- [Sharjah](https://en.wikipedia.org/wiki/Sharjah)

#### Yemen

- [Aden](https://en.wikipedia.org/wiki/Aden)
- [Al Ḩudaydah](https://en.wikipedia.org/wiki/Al_Ḩudaydah)
- [Ibb](https://en.wikipedia.org/wiki/Ibb)
- [Sana'a](https://en.wikipedia.org/wiki/Sana'a) — capital.
- [Sanaa](https://en.wikipedia.org/wiki/Sanaa)
- [Taiz](https://en.wikipedia.org/wiki/Taiz)

## Europe

### Eastern Europe

#### Belarus

- [Minsk](https://en.wikipedia.org/wiki/Minsk) — capital.

#### Bulgaria

- [Plovdiv](https://en.wikipedia.org/wiki/Plovdiv)
- [Sofia](https://en.wikipedia.org/wiki/Sofia) — capital.

#### Czechia

- [Brno](https://en.wikipedia.org/wiki/Brno)
- [Prague](https://en.wikipedia.org/wiki/Prague) — capital.

#### Hungary

- [Budapest](https://en.wikipedia.org/wiki/Budapest) — capital.
- [Pest](https://en.wikipedia.org/wiki/Pest)

#### Moldova

- [Chisinau](https://en.wikipedia.org/wiki/Chisinau) — capital.

#### Poland

- [Gdańsk](https://en.wikipedia.org/wiki/Gdańsk) — Pomerania.
- [Kraków](https://en.wikipedia.org/wiki/Kraków) — Lesser Poland.
- [Warsaw](https://en.wikipedia.org/wiki/Warsaw) — capital.
- [Wrocław](https://en.wikipedia.org/wiki/Wrocław) — Lower Silesia.

#### Romania

- [Bucharest](https://en.wikipedia.org/wiki/Bucharest) — capital.
- [Cluj-Napoca](https://en.wikipedia.org/wiki/Cluj-Napoca)

#### Russia

- [Chelyabinsk](https://en.wikipedia.org/wiki/Chelyabinsk)
- [Kazan](https://en.wikipedia.org/wiki/Kazan)
- [Krasnodar](https://en.wikipedia.org/wiki/Krasnodar)
- [Krasnoyarsk](https://en.wikipedia.org/wiki/Krasnoyarsk)
- [Moscow](https://en.wikipedia.org/wiki/Moscow) — capital.
- [Nizhniy Novgorod](https://en.wikipedia.org/wiki/Nizhniy_Novgorod)
- [Nizhny Novgorod](https://en.wikipedia.org/wiki/Nizhny_Novgorod)
- [Novosibirsk](https://en.wikipedia.org/wiki/Novosibirsk)
- [Omsk](https://en.wikipedia.org/wiki/Omsk)
- [Perm](https://en.wikipedia.org/wiki/Perm)
- [Rostov-on-Don](https://en.wikipedia.org/wiki/Rostov-on-Don)
- [Saint Petersburg](https://en.wikipedia.org/wiki/Saint_Petersburg)
- [Samara](https://en.wikipedia.org/wiki/Samara)
- [Saratov](https://en.wikipedia.org/wiki/Saratov)
- [Tolyatti](https://en.wikipedia.org/wiki/Tolyatti)
- [Tyumen](https://en.wikipedia.org/wiki/Tyumen)
- [Ufa](https://en.wikipedia.org/wiki/Ufa)
- [Vladivostok](https://en.wikipedia.org/wiki/Vladivostok)
- [Volgograd](https://en.wikipedia.org/wiki/Volgograd)
- [Voronezh](https://en.wikipedia.org/wiki/Voronezh)
- [Yekaterinburg](https://en.wikipedia.org/wiki/Yekaterinburg)

#### Slovakia

- [Bratislava](https://en.wikipedia.org/wiki/Bratislava) — capital.

#### Ukraine

- [Dnipro](https://en.wikipedia.org/wiki/Dnipro)
- [Donetsk](https://en.wikipedia.org/wiki/Donetsk)
- [Kharkiv](https://en.wikipedia.org/wiki/Kharkiv)
- [Kyiv](https://en.wikipedia.org/wiki/Kyiv) — capital.
- [Lviv](https://en.wikipedia.org/wiki/Lviv)
- [Odesa](https://en.wikipedia.org/wiki/Odesa)
- [Zaporizhzhya](https://en.wikipedia.org/wiki/Zaporizhzhya)

### Northern Europe

#### Denmark

- [Aarhus](https://en.wikipedia.org/wiki/Aarhus)
- [Copenhagen](https://en.wikipedia.org/wiki/Copenhagen) — capital.

#### Estonia

- [Tallinn](https://en.wikipedia.org/wiki/Tallinn) — capital.

#### Finland

- [Helsinki](https://en.wikipedia.org/wiki/Helsinki) — capital.
- [Tampere](https://en.wikipedia.org/wiki/Tampere)

#### Iceland

- [Reykjavik](https://en.wikipedia.org/wiki/Reykjavik) — capital.

#### Ireland

- [Cork](https://en.wikipedia.org/wiki/Cork)
- [Dublin](https://en.wikipedia.org/wiki/Dublin) — capital.

#### Latvia

- [Riga](https://en.wikipedia.org/wiki/Riga) — capital.

#### Lithuania

- [Vilnius](https://en.wikipedia.org/wiki/Vilnius) — capital.

#### Norway

- [Bergen](https://en.wikipedia.org/wiki/Bergen)
- [Oslo](https://en.wikipedia.org/wiki/Oslo) — capital.

#### Sweden

- [Gothenburg](https://en.wikipedia.org/wiki/Gothenburg)
- [Stockholm](https://en.wikipedia.org/wiki/Stockholm) — capital.

#### United Kingdom

- [Belfast](https://en.wikipedia.org/wiki/Belfast) — Northern Ireland.
- [Birmingham](https://en.wikipedia.org/wiki/Birmingham) — England.
- [Bristol](https://en.wikipedia.org/wiki/Bristol) — England.
- [Edinburgh](https://en.wikipedia.org/wiki/Edinburgh) — Scotland.
- [Glasgow](https://en.wikipedia.org/wiki/Glasgow) — Scotland.
- [Leeds](https://en.wikipedia.org/wiki/Leeds) — England.
- [Liverpool](https://en.wikipedia.org/wiki/Liverpool) — England.
- [London](https://en.wikipedia.org/wiki/London) — capital.
- [Manchester](https://en.wikipedia.org/wiki/Manchester) — England.
- [Newcastle upon Tyne](https://en.wikipedia.org/wiki/Newcastle_upon_Tyne) —
  England.
- [Nottingham](https://en.wikipedia.org/wiki/Nottingham) — England.
- [Sheffield](https://en.wikipedia.org/wiki/Sheffield) — England.
- [Southampton](https://en.wikipedia.org/wiki/Southampton) — England.

### Southern Europe

#### Albania

- [Tirana](https://en.wikipedia.org/wiki/Tirana) — capital.

#### Andorra

- [Andorra la Vella](https://en.wikipedia.org/wiki/Andorra_la_Vella) — capital.

#### Bosnia and Herzegovina

- [Sarajevo](https://en.wikipedia.org/wiki/Sarajevo) — capital.

#### Croatia

- [Split](https://en.wikipedia.org/wiki/Split)
- [Zagreb](https://en.wikipedia.org/wiki/Zagreb) — capital.

#### Greece

- [Athens](https://en.wikipedia.org/wiki/Athens) — capital.
- [Thessaloniki](https://en.wikipedia.org/wiki/Thessaloniki)

#### Italy

- [Bologna](https://en.wikipedia.org/wiki/Bologna) — Emilia-Romagna.
- [Florence](https://en.wikipedia.org/wiki/Florence) — Tuscany.
- [Genoa](https://en.wikipedia.org/wiki/Genoa) — Liguria.
- [Milan](https://en.wikipedia.org/wiki/Milan) — Lombardy.
- [Naples](https://en.wikipedia.org/wiki/Naples) — Campania.
- [Rome](https://en.wikipedia.org/wiki/Rome) — capital.
- [Turin](https://en.wikipedia.org/wiki/Turin) — Piedmont.
- [Venice](https://en.wikipedia.org/wiki/Venice) — Veneto.

#### Malta

- [Valletta](https://en.wikipedia.org/wiki/Valletta) — capital.

#### Montenegro

- [Podgorica](https://en.wikipedia.org/wiki/Podgorica) — capital.

#### North Macedonia

- [Skopje](https://en.wikipedia.org/wiki/Skopje) — capital.

#### Portugal

- [Lisbon](https://en.wikipedia.org/wiki/Lisbon) — capital.
- [Porto](https://en.wikipedia.org/wiki/Porto)

#### San Marino

- [San Marino](https://en.wikipedia.org/wiki/San_Marino) — capital.

#### Serbia

- [Belgrade](https://en.wikipedia.org/wiki/Belgrade) — capital.
- [Novi Sad](https://en.wikipedia.org/wiki/Novi_Sad)

#### Slovenia

- [Ljubljana](https://en.wikipedia.org/wiki/Ljubljana) — capital.

#### Spain

- [Barcelona](https://en.wikipedia.org/wiki/Barcelona) — Catalonia.
- [Bilbao](https://en.wikipedia.org/wiki/Bilbao) — Basque Country.
- [Madrid](https://en.wikipedia.org/wiki/Madrid) — capital.
- [Seville](https://en.wikipedia.org/wiki/Seville) — Andalusia.
- [Valencia](https://en.wikipedia.org/wiki/Valencia) — Valencian Community.

#### Vatican City

- [Vatican City](https://en.wikipedia.org/wiki/Vatican_City) — capital.

### Western Europe

#### Austria

- [Graz](https://en.wikipedia.org/wiki/Graz)
- [Salzburg](https://en.wikipedia.org/wiki/Salzburg)
- [Vienna](https://en.wikipedia.org/wiki/Vienna) — capital.

#### Belgium

- [Antwerp](https://en.wikipedia.org/wiki/Antwerp)
- [Brussels](https://en.wikipedia.org/wiki/Brussels) — capital.
- [Ghent](https://en.wikipedia.org/wiki/Ghent)

#### France

- [Bordeaux](https://en.wikipedia.org/wiki/Bordeaux)
- [Lille](https://en.wikipedia.org/wiki/Lille)
- [Lyon](https://en.wikipedia.org/wiki/Lyon)
- [Marseille](https://en.wikipedia.org/wiki/Marseille)
- [Nantes](https://en.wikipedia.org/wiki/Nantes)
- [Nice](https://en.wikipedia.org/wiki/Nice)
- [Paris](https://en.wikipedia.org/wiki/Paris) — capital.
- [Strasbourg](https://en.wikipedia.org/wiki/Strasbourg)
- [Toulouse](https://en.wikipedia.org/wiki/Toulouse)

#### Germany

- [Berlin](https://en.wikipedia.org/wiki/Berlin) — capital.
- [Cologne](https://en.wikipedia.org/wiki/Cologne)
- [Dresden](https://en.wikipedia.org/wiki/Dresden)
- [Düsseldorf](https://en.wikipedia.org/wiki/Düsseldorf)
- [Frankfurt](https://en.wikipedia.org/wiki/Frankfurt) — Hessen.
- [Hamburg](https://en.wikipedia.org/wiki/Hamburg)
- [Köln](https://en.wikipedia.org/wiki/Köln)
- [Leipzig](https://en.wikipedia.org/wiki/Leipzig)
- [Munich](https://en.wikipedia.org/wiki/Munich) — Bavaria.
- [Nuremberg](https://en.wikipedia.org/wiki/Nuremberg) — Bavaria.
- [Stuttgart](https://en.wikipedia.org/wiki/Stuttgart)

#### Liechtenstein

- [Vaduz](https://en.wikipedia.org/wiki/Vaduz) — capital.

#### Luxembourg

- [Luxembourg](https://en.wikipedia.org/wiki/Luxembourg) — capital.

#### Monaco

- [Monaco](https://en.wikipedia.org/wiki/Monaco) — capital.

#### Netherlands

- [Amsterdam](https://en.wikipedia.org/wiki/Amsterdam) — capital.
- [Rotterdam](https://en.wikipedia.org/wiki/Rotterdam)
- [The Hague](https://en.wikipedia.org/wiki/The_Hague)

#### Switzerland

- [Bern](https://en.wikipedia.org/wiki/Bern) — capital.
- [Geneva](https://en.wikipedia.org/wiki/Geneva)
- [Zurich](https://en.wikipedia.org/wiki/Zurich)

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
- [Santiago de Cuba](https://en.wikipedia.org/wiki/Santiago_de_Cuba)

#### Dominica

- [Roseau](https://en.wikipedia.org/wiki/Roseau) — capital.

#### Dominican Republic

- [Santiago de los Caballeros](https://en.wikipedia.org/wiki/Santiago_de_los_Caballeros)
- [Santo Domingo](https://en.wikipedia.org/wiki/Santo_Domingo) — capital.
- [Santo Domingo Este](https://en.wikipedia.org/wiki/Santo_Domingo_Este)
- [Santo Domingo Oeste](https://en.wikipedia.org/wiki/Santo_Domingo_Oeste)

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

- [San Pedro Sula](https://en.wikipedia.org/wiki/San_Pedro_Sula)
- [Tegucigalpa](https://en.wikipedia.org/wiki/Tegucigalpa) — capital.

#### Mexico

- [Aguascalientes](https://en.wikipedia.org/wiki/Aguascalientes)
- [Cancún](https://en.wikipedia.org/wiki/Cancún) — Quintana Roo.
- [Chihuahua](https://en.wikipedia.org/wiki/Chihuahua)
- [Ciudad Juárez](https://en.wikipedia.org/wiki/Ciudad_Juárez)
- [Ciudad Nezahualcoyotl](https://en.wikipedia.org/wiki/Ciudad_Nezahualcoyotl)
- [Culiacán](https://en.wikipedia.org/wiki/Culiacán)
- [Ecatepec de Morelos](https://en.wikipedia.org/wiki/Ecatepec_de_Morelos)
- [Guadalajara](https://en.wikipedia.org/wiki/Guadalajara) — Jalisco.
- [Gustavo Adolfo Madero](https://en.wikipedia.org/wiki/Gustavo_Adolfo_Madero)
- [Hermosillo](https://en.wikipedia.org/wiki/Hermosillo)
- [Iztapalapa](https://en.wikipedia.org/wiki/Iztapalapa)
- [León](https://en.wikipedia.org/wiki/León) — Guanajuato.
- [León de los Aldama](https://en.wikipedia.org/wiki/León_de_los_Aldama)
- [Mexicali](https://en.wikipedia.org/wiki/Mexicali)
- [Mexico City](https://en.wikipedia.org/wiki/Mexico_City) — capital.
- [Monterrey](https://en.wikipedia.org/wiki/Monterrey) — Nuevo León.
- [Morelia](https://en.wikipedia.org/wiki/Morelia)
- [Mérida](https://en.wikipedia.org/wiki/Mérida)
- [Naucalpan de Juárez](https://en.wikipedia.org/wiki/Naucalpan_de_Juárez)
- [Puebla](https://en.wikipedia.org/wiki/Puebla) — Puebla.
- [Saltillo](https://en.wikipedia.org/wiki/Saltillo)
- [San Luis Potosí](https://en.wikipedia.org/wiki/San_Luis_Potosí)
- [Santiago de Querétaro](https://en.wikipedia.org/wiki/Santiago_de_Querétaro)
- [Tijuana](https://en.wikipedia.org/wiki/Tijuana) — Baja California.
- [Torreón](https://en.wikipedia.org/wiki/Torreón)
- [Zapopan](https://en.wikipedia.org/wiki/Zapopan)
- [Álvaro Obregón](https://en.wikipedia.org/wiki/Álvaro_Obregón)

#### Nicaragua

- [Managua](https://en.wikipedia.org/wiki/Managua) — capital.

#### Panama

- [Panama City](https://en.wikipedia.org/wiki/Panama_City) — capital.

### Northern America

#### Canada

- [Calgary](https://en.wikipedia.org/wiki/Calgary) — Alberta.
- [Edmonton](https://en.wikipedia.org/wiki/Edmonton) — Alberta.
- [Mississauga](https://en.wikipedia.org/wiki/Mississauga)
- [Montreal](https://en.wikipedia.org/wiki/Montreal) — Quebec.
- [Ottawa](https://en.wikipedia.org/wiki/Ottawa) — capital.
- [Quebec City](https://en.wikipedia.org/wiki/Quebec_City) — Quebec.
- [Toronto](https://en.wikipedia.org/wiki/Toronto) — Ontario.
- [Vancouver](https://en.wikipedia.org/wiki/Vancouver) — British Columbia.
- [Winnipeg](https://en.wikipedia.org/wiki/Winnipeg) — Manitoba.

#### United States

- [Anchorage](https://en.wikipedia.org/wiki/Anchorage) — Alaska.
- [Atlanta](https://en.wikipedia.org/wiki/Atlanta) — Georgia.
- [Austin](https://en.wikipedia.org/wiki/Austin) — Texas.
- [Baltimore](https://en.wikipedia.org/wiki/Baltimore) — Maryland.
- [Boston](https://en.wikipedia.org/wiki/Boston) — Massachusetts.
- [Brooklyn](https://en.wikipedia.org/wiki/Brooklyn) — New York.
- [Buffalo](https://en.wikipedia.org/wiki/Buffalo) — New York.
- [Charlotte](https://en.wikipedia.org/wiki/Charlotte) — North Carolina.
- [Chicago](https://en.wikipedia.org/wiki/Chicago) — Illinois.
- [Cincinnati](https://en.wikipedia.org/wiki/Cincinnati) — Ohio.
- [Cleveland](https://en.wikipedia.org/wiki/Cleveland) — Ohio.
- [Columbus](https://en.wikipedia.org/wiki/Columbus) — Ohio.
- [Dallas](https://en.wikipedia.org/wiki/Dallas) — Texas.
- [Denver](https://en.wikipedia.org/wiki/Denver) — Colorado.
- [Detroit](https://en.wikipedia.org/wiki/Detroit) — Michigan.
- [Fort Worth](https://en.wikipedia.org/wiki/Fort_Worth) — Texas.
- [Honolulu](https://en.wikipedia.org/wiki/Honolulu) — Hawaii.
- [Houston](https://en.wikipedia.org/wiki/Houston) — Texas.
- [Indianapolis](https://en.wikipedia.org/wiki/Indianapolis) — Indiana.
- [Jacksonville](https://en.wikipedia.org/wiki/Jacksonville) — Florida.
- [Kansas City](https://en.wikipedia.org/wiki/Kansas_City) — Missouri.
- [Las Vegas](https://en.wikipedia.org/wiki/Las_Vegas) — Nevada.
- [Los Angeles](https://en.wikipedia.org/wiki/Los_Angeles) — California.
- [Louisville](https://en.wikipedia.org/wiki/Louisville) — Kentucky.
- [Manhattan](https://en.wikipedia.org/wiki/Manhattan) — New York.
- [Memphis](https://en.wikipedia.org/wiki/Memphis) — Tennessee.
- [Miami](https://en.wikipedia.org/wiki/Miami) — Florida.
- [Milwaukee](https://en.wikipedia.org/wiki/Milwaukee) — Wisconsin.
- [Minneapolis](https://en.wikipedia.org/wiki/Minneapolis) — Minnesota.
- [Nashville](https://en.wikipedia.org/wiki/Nashville) — Tennessee.
- [New Orleans](https://en.wikipedia.org/wiki/New_Orleans) — Louisiana.
- [New York City](https://en.wikipedia.org/wiki/New_York_City) — New York.
- [Orlando](https://en.wikipedia.org/wiki/Orlando) — Florida.
- [Philadelphia](https://en.wikipedia.org/wiki/Philadelphia) — Pennsylvania.
- [Phoenix](https://en.wikipedia.org/wiki/Phoenix) — Arizona.
- [Pittsburgh](https://en.wikipedia.org/wiki/Pittsburgh) — Pennsylvania.
- [Portland](https://en.wikipedia.org/wiki/Portland) — Oregon.
- [Queens](https://en.wikipedia.org/wiki/Queens) — New York.
- [Raleigh](https://en.wikipedia.org/wiki/Raleigh) — North Carolina.
- [Sacramento](https://en.wikipedia.org/wiki/Sacramento) — California.
- [Salt Lake City](https://en.wikipedia.org/wiki/Salt_Lake_City) — Utah.
- [San Antonio](https://en.wikipedia.org/wiki/San_Antonio) — Texas.
- [San Diego](https://en.wikipedia.org/wiki/San_Diego) — California.
- [San Francisco](https://en.wikipedia.org/wiki/San_Francisco) — California.
- [San Jose](https://en.wikipedia.org/wiki/San_Jose) — California.
- [Seattle](https://en.wikipedia.org/wiki/Seattle) — Washington.
- [St. Louis](https://en.wikipedia.org/wiki/St._Louis) — Missouri.
- [Tampa](https://en.wikipedia.org/wiki/Tampa) — Florida.
- [The Bronx](https://en.wikipedia.org/wiki/The_Bronx) — New York.
- [Tucson](https://en.wikipedia.org/wiki/Tucson) — Arizona.
- [Washington](https://en.wikipedia.org/wiki/Washington)
- [Washington, D.C.](https://en.wikipedia.org/wiki/Washington,_D.C.) — capital.

## Oceania

### Australia and New Zealand

#### Australia

- [Adelaide](https://en.wikipedia.org/wiki/Adelaide) — South Australia.
- [Brisbane](https://en.wikipedia.org/wiki/Brisbane) — Queensland.
- [Canberra](https://en.wikipedia.org/wiki/Canberra) — capital.
- [Gold Coast](https://en.wikipedia.org/wiki/Gold_Coast) — Queensland.
- [Melbourne](https://en.wikipedia.org/wiki/Melbourne) — Victoria.
- [Perth](https://en.wikipedia.org/wiki/Perth) — Western Australia.
- [Sydney](https://en.wikipedia.org/wiki/Sydney) — New South Wales.

#### New Zealand

- [Auckland](https://en.wikipedia.org/wiki/Auckland)
- [Christchurch](https://en.wikipedia.org/wiki/Christchurch)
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
- [Mendoza](https://en.wikipedia.org/wiki/Mendoza) — Mendoza.
- [Rosario](https://en.wikipedia.org/wiki/Rosario) — Santa Fe.

#### Bolivia

- [Cochabamba](https://en.wikipedia.org/wiki/Cochabamba) — Cochabamba.
- [El Alto](https://en.wikipedia.org/wiki/El_Alto)
- [La Paz](https://en.wikipedia.org/wiki/La_Paz)
- [Santa Cruz de la Sierra](https://en.wikipedia.org/wiki/Santa_Cruz_de_la_Sierra)
  — Santa Cruz.
- [Sucre](https://en.wikipedia.org/wiki/Sucre) — capital.

#### Brazil

- [Belo Horizonte](https://en.wikipedia.org/wiki/Belo_Horizonte) — Minas Gerais.
- [Belém](https://en.wikipedia.org/wiki/Belém)
- [Brasília](https://en.wikipedia.org/wiki/Brasília) — capital.
- [Campinas](https://en.wikipedia.org/wiki/Campinas)
- [Campo Grande](https://en.wikipedia.org/wiki/Campo_Grande)
- [Curitiba](https://en.wikipedia.org/wiki/Curitiba) — Paraná.
- [Duque de Caxias](https://en.wikipedia.org/wiki/Duque_de_Caxias)
- [Fortaleza](https://en.wikipedia.org/wiki/Fortaleza) — Ceará.
- [Goiânia](https://en.wikipedia.org/wiki/Goiânia)
- [Guarulhos](https://en.wikipedia.org/wiki/Guarulhos)
- [João Pessoa](https://en.wikipedia.org/wiki/João_Pessoa)
- [Maceió](https://en.wikipedia.org/wiki/Maceió)
- [Manaus](https://en.wikipedia.org/wiki/Manaus) — Amazonas.
- [Natal](https://en.wikipedia.org/wiki/Natal)
- [Nova Iguaçu](https://en.wikipedia.org/wiki/Nova_Iguaçu)
- [Osasco](https://en.wikipedia.org/wiki/Osasco)
- [Porto Alegre](https://en.wikipedia.org/wiki/Porto_Alegre) — Rio Grande do
  Sul.
- [Recife](https://en.wikipedia.org/wiki/Recife) — Pernambuco.
- [Ribeirão Preto](https://en.wikipedia.org/wiki/Ribeirão_Preto)
- [Rio de Janeiro](https://en.wikipedia.org/wiki/Rio_de_Janeiro) — Rio de
  Janeiro.
- [Salvador](https://en.wikipedia.org/wiki/Salvador) — Bahia.
- [Sorocaba](https://en.wikipedia.org/wiki/Sorocaba)
- [São Bernardo do Campo](https://en.wikipedia.org/wiki/São_Bernardo_do_Campo)
- [São José dos Campos](https://en.wikipedia.org/wiki/São_José_dos_Campos)
- [São Luís](https://en.wikipedia.org/wiki/São_Luís)
- [São Paulo](https://en.wikipedia.org/wiki/São_Paulo) — São Paulo.
- [Teresina](https://en.wikipedia.org/wiki/Teresina)
- [Uberlândia](https://en.wikipedia.org/wiki/Uberlândia)

#### Chile

- [Concepción](https://en.wikipedia.org/wiki/Concepción) — Biobío.
- [Santiago](https://en.wikipedia.org/wiki/Santiago) — capital.
- [Viña del Mar](https://en.wikipedia.org/wiki/Viña_del_Mar) — Valparaíso.

#### Colombia

- [Barranquilla](https://en.wikipedia.org/wiki/Barranquilla) — Atlántico.
- [Bogotá](https://en.wikipedia.org/wiki/Bogotá) — capital.
- [Cali](https://en.wikipedia.org/wiki/Cali) — Valle del Cauca.
- [Cartagena](https://en.wikipedia.org/wiki/Cartagena) — Bolívar.
- [Cúcuta](https://en.wikipedia.org/wiki/Cúcuta)
- [Kennedy](https://en.wikipedia.org/wiki/Kennedy)
- [Medellín](https://en.wikipedia.org/wiki/Medellín) — Antioquia.

#### Ecuador

- [Cuenca](https://en.wikipedia.org/wiki/Cuenca) — Azuay.
- [Guayaquil](https://en.wikipedia.org/wiki/Guayaquil) — Guayas.
- [Quito](https://en.wikipedia.org/wiki/Quito) — capital.

#### Guyana

- [Georgetown](https://en.wikipedia.org/wiki/Georgetown) — capital.

#### Paraguay

- [Asunción](https://en.wikipedia.org/wiki/Asunción) — capital.

#### Peru

- [Arequipa](https://en.wikipedia.org/wiki/Arequipa) — Arequipa.
- [Callao](https://en.wikipedia.org/wiki/Callao)
- [Cusco](https://en.wikipedia.org/wiki/Cusco) — Cusco.
- [Lima](https://en.wikipedia.org/wiki/Lima) — capital.
- [Trujillo](https://en.wikipedia.org/wiki/Trujillo) — La Libertad.

#### Suriname

- [Paramaribo](https://en.wikipedia.org/wiki/Paramaribo) — capital.

#### Uruguay

- [Montevideo](https://en.wikipedia.org/wiki/Montevideo) — capital.

#### Venezuela

- [Barquisimeto](https://en.wikipedia.org/wiki/Barquisimeto)
- [Caracas](https://en.wikipedia.org/wiki/Caracas) — capital.
- [Ciudad Guayana](https://en.wikipedia.org/wiki/Ciudad_Guayana)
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
