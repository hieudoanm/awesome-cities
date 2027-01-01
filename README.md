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
`packages/data/` is structured CSV data: 195 countries with UN-style regions and
1024 cities keyed to them. **The art collection** in `packages/assets/arts/`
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

The macOS explorer is distributed as a zipped `.app` on
[GitHub Releases](https://github.com/hieudoanm/awesome-cities/releases) — early
builds are unsigned, so right-click → Open on first launch. The landing site at
[hieudoanm.github.io/awesome-cities](https://hieudoanm.github.io/awesome-cities/)
is the download page.

```sh
curl -fsSL https://raw.githubusercontent.com/hieudoanm/awesome-cities/master/scripts/install.sh | bash
```

## Explore regions

| Continent     | Regions | Cities |
| ------------- | ------: | -----: |
| Africa        |       5 |    129 |
| Asia          |       5 |    561 |
| Europe        |       4 |    135 |
| North America |       3 |    113 |
| Oceania       |       4 |     22 |
| South America |       1 |     64 |

## City directory

The full directory below is generated from `packages/data/cities.csv` and
`packages/data/countries.csv` — do not edit it by hand. Capitals are tagged
`· capital`.

## Africa

### Eastern Africa

- [Addis Ababa](https://en.wikipedia.org/wiki/Addis_Ababa) — Ethiopia, capital.
- [Antananarivo](https://en.wikipedia.org/wiki/Antananarivo) — Madagascar,
  capital.
- [Asmara](https://en.wikipedia.org/wiki/Asmara) — Eritrea, capital.
- [Blantyre](https://en.wikipedia.org/wiki/Blantyre) — Malawi.
- [Bujumbura](https://en.wikipedia.org/wiki/Bujumbura) — Burundi.
- [Bulawayo](https://en.wikipedia.org/wiki/Bulawayo) — Zimbabwe.
- [Dar es Salaam](https://en.wikipedia.org/wiki/Dar_es_Salaam) — Tanzania.
- [Djibouti City](https://en.wikipedia.org/wiki/Djibouti_City) — Djibouti,
  capital.
- [Dodoma](https://en.wikipedia.org/wiki/Dodoma) — Tanzania, capital.
- [Gitega](https://en.wikipedia.org/wiki/Gitega) — Burundi, capital.
- [Harare](https://en.wikipedia.org/wiki/Harare) — Zimbabwe, capital.
- [Juba](https://en.wikipedia.org/wiki/Juba) — South Sudan, capital.
- [Kakamega](https://en.wikipedia.org/wiki/Kakamega) — Kenya.
- [Kampala](https://en.wikipedia.org/wiki/Kampala) — Uganda, capital.
- [Kigali](https://en.wikipedia.org/wiki/Kigali) — Rwanda, capital.
- [Lilongwe](https://en.wikipedia.org/wiki/Lilongwe) — Malawi, capital.
- [Lusaka](https://en.wikipedia.org/wiki/Lusaka) — Zambia, capital.
- [Maputo](https://en.wikipedia.org/wiki/Maputo) — Mozambique, capital.
- [Matola](https://en.wikipedia.org/wiki/Matola) — Mozambique.
- [Mogadishu](https://en.wikipedia.org/wiki/Mogadishu) — Somalia, capital.
- [Mombasa](https://en.wikipedia.org/wiki/Mombasa) — Kenya.
- [Moroni](https://en.wikipedia.org/wiki/Moroni) — Comoros, capital.
- [Mwanza](https://en.wikipedia.org/wiki/Mwanza) — Tanzania.
- [Nairobi](https://en.wikipedia.org/wiki/Nairobi) — Kenya, capital.
- [Nampula](https://en.wikipedia.org/wiki/Nampula) — Mozambique.
- [Port Louis](https://en.wikipedia.org/wiki/Port_Louis) — Mauritius, capital.
- [Victoria](https://en.wikipedia.org/wiki/Victoria) — Seychelles, capital.
- [Zanzibar](https://en.wikipedia.org/wiki/Zanzibar) — Tanzania.

### Middle Africa

- [Bangui](https://en.wikipedia.org/wiki/Bangui) — Central African Republic,
  capital.
- [Brazzaville](https://en.wikipedia.org/wiki/Brazzaville) — Congo, capital.
- [Bukavu](https://en.wikipedia.org/wiki/Bukavu) — Democratic Republic of the
  Congo.
- [Douala](https://en.wikipedia.org/wiki/Douala) — Littoral, Cameroon.
- [Kananga](https://en.wikipedia.org/wiki/Kananga) — Democratic Republic of the
  Congo.
- [Kikolo](https://en.wikipedia.org/wiki/Kikolo) — Angola.
- [Kinshasa](https://en.wikipedia.org/wiki/Kinshasa) — Democratic Republic of
  the Congo, capital.
- [Kisangani](https://en.wikipedia.org/wiki/Kisangani) — Democratic Republic of
  the Congo.
- [Kolwezi](https://en.wikipedia.org/wiki/Kolwezi) — Democratic Republic of the
  Congo.
- [Libreville](https://en.wikipedia.org/wiki/Libreville) — Gabon, capital.
- [Luanda](https://en.wikipedia.org/wiki/Luanda) — Angola, capital.
- [Lubumbashi](https://en.wikipedia.org/wiki/Lubumbashi) — Democratic Republic
  of the Congo.
- [Maianga](https://en.wikipedia.org/wiki/Maianga) — Angola.
- [Malabo](https://en.wikipedia.org/wiki/Malabo) — Equatorial Guinea, capital.
- [Mbuji-Mayi](https://en.wikipedia.org/wiki/Mbuji-Mayi) — Democratic Republic
  of the Congo.
- [Mulenvos](https://en.wikipedia.org/wiki/Mulenvos) — Angola.
- [N'Djamena](https://en.wikipedia.org/wiki/N'Djamena) — Chad, capital.
- [Pointe-Noire](https://en.wikipedia.org/wiki/Pointe-Noire) — Congo.
- [São Tomé](https://en.wikipedia.org/wiki/São_Tomé) — Sao Tome and Principe,
  capital.
- [Viana](https://en.wikipedia.org/wiki/Viana) — Angola.
- [Yaoundé](https://en.wikipedia.org/wiki/Yaoundé) — Cameroon, capital.

### Northern Africa

- [Agadir](https://en.wikipedia.org/wiki/Agadir) — Morocco.
- [Alexandria](https://en.wikipedia.org/wiki/Alexandria) — Egypt.
- [Algiers](https://en.wikipedia.org/wiki/Algiers) — Algeria, capital.
- [Benghazi](https://en.wikipedia.org/wiki/Benghazi) — Libya.
- [Cairo](https://en.wikipedia.org/wiki/Cairo) — Egypt, capital.
- [Casablanca](https://en.wikipedia.org/wiki/Casablanca) — Morocco.
- [Constantine](https://en.wikipedia.org/wiki/Constantine) — Algeria.
- [Fes](https://en.wikipedia.org/wiki/Fes) — Morocco.
- [Giza](https://en.wikipedia.org/wiki/Giza) — Egypt.
- [Khartoum](https://en.wikipedia.org/wiki/Khartoum) — Sudan, capital.
- [Khartoum North](https://en.wikipedia.org/wiki/Khartoum_North) — Sudan.
- [Marrakech](https://en.wikipedia.org/wiki/Marrakech) — Morocco.
- [Marrakesh](https://en.wikipedia.org/wiki/Marrakesh) — Morocco.
- [Meknes](https://en.wikipedia.org/wiki/Meknes) — Morocco.
- [Omdurman](https://en.wikipedia.org/wiki/Omdurman) — Sudan.
- [Oran](https://en.wikipedia.org/wiki/Oran) — Algeria.
- [Port Said](https://en.wikipedia.org/wiki/Port_Said) — Egypt.
- [Rabat](https://en.wikipedia.org/wiki/Rabat) — Morocco, capital.
- [Salé](https://en.wikipedia.org/wiki/Salé) — Morocco.
- [Shubrā al Khaymah](https://en.wikipedia.org/wiki/Shubrā_al_Khaymah) — Egypt.
- [Suez](https://en.wikipedia.org/wiki/Suez) — Egypt.
- [Tangier](https://en.wikipedia.org/wiki/Tangier) — Morocco.
- [Tripoli](https://en.wikipedia.org/wiki/Tripoli) — Libya, capital.
- [Tunis](https://en.wikipedia.org/wiki/Tunis) — Tunisia, capital.

### Southern Africa

- [Cape Town](https://en.wikipedia.org/wiki/Cape_Town) — Western Cape, South
  Africa.
- [Durban](https://en.wikipedia.org/wiki/Durban) — KwaZulu-Natal, South Africa.
- [Evaton](https://en.wikipedia.org/wiki/Evaton) — South Africa.
- [Gaborone](https://en.wikipedia.org/wiki/Gaborone) — Botswana, capital.
- [Gqeberha](https://en.wikipedia.org/wiki/Gqeberha) — South Africa.
- [Johannesburg](https://en.wikipedia.org/wiki/Johannesburg) — Gauteng, South
  Africa.
- [Maseru](https://en.wikipedia.org/wiki/Maseru) — Lesotho, capital.
- [Mbabane](https://en.wikipedia.org/wiki/Mbabane) — Eswatini, capital.
- [Pietermaritzburg](https://en.wikipedia.org/wiki/Pietermaritzburg) — South
  Africa.
- [Pretoria](https://en.wikipedia.org/wiki/Pretoria) — South Africa, capital.
- [Soshanguve](https://en.wikipedia.org/wiki/Soshanguve) — South Africa.
- [Soweto](https://en.wikipedia.org/wiki/Soweto) — South Africa.
- [Windhoek](https://en.wikipedia.org/wiki/Windhoek) — Namibia, capital.

### Western Africa

- [Aba](https://en.wikipedia.org/wiki/Aba) — Nigeria.
- [Abeokuta](https://en.wikipedia.org/wiki/Abeokuta) — Nigeria.
- [Abidjan](https://en.wikipedia.org/wiki/Abidjan) — Côte d'Ivoire.
- [Abobo](https://en.wikipedia.org/wiki/Abobo) — Côte d'Ivoire.
- [Abuja](https://en.wikipedia.org/wiki/Abuja) — Nigeria, capital.
- [Accra](https://en.wikipedia.org/wiki/Accra) — Ghana, capital.
- [Akure](https://en.wikipedia.org/wiki/Akure) — Nigeria.
- [Bamako](https://en.wikipedia.org/wiki/Bamako) — Mali, capital.
- [Banjul](https://en.wikipedia.org/wiki/Banjul) — Gambia, capital.
- [Bauchi](https://en.wikipedia.org/wiki/Bauchi) — Nigeria.
- [Benin City](https://en.wikipedia.org/wiki/Benin_City) — Nigeria.
- [Bissau](https://en.wikipedia.org/wiki/Bissau) — Guinea-Bissau, capital.
- [Bobo-Dioulasso](https://en.wikipedia.org/wiki/Bobo-Dioulasso) — Burkina Faso.
- [Bouaké](https://en.wikipedia.org/wiki/Bouaké) — Côte d'Ivoire.
- [Camayenne](https://en.wikipedia.org/wiki/Camayenne) — Guinea.
- [Conakry](https://en.wikipedia.org/wiki/Conakry) — Guinea, capital.
- [Dakar](https://en.wikipedia.org/wiki/Dakar) — Senegal, capital.
- [Enugu](https://en.wikipedia.org/wiki/Enugu) — Nigeria.
- [Freetown](https://en.wikipedia.org/wiki/Freetown) — Sierra Leone, capital.
- [Ibadan](https://en.wikipedia.org/wiki/Ibadan) — Nigeria.
- [Ilorin](https://en.wikipedia.org/wiki/Ilorin) — Nigeria.
- [Jos](https://en.wikipedia.org/wiki/Jos) — Nigeria.
- [Kaduna](https://en.wikipedia.org/wiki/Kaduna) — Nigeria.
- [Kano](https://en.wikipedia.org/wiki/Kano) — Nigeria.
- [Kumasi](https://en.wikipedia.org/wiki/Kumasi) — Ghana.
- [Lagos](https://en.wikipedia.org/wiki/Lagos) — Lagos, Nigeria.
- [Lomé](https://en.wikipedia.org/wiki/Lomé) — Togo, capital.
- [Maiduguri](https://en.wikipedia.org/wiki/Maiduguri) — Nigeria.
- [Monrovia](https://en.wikipedia.org/wiki/Monrovia) — Liberia, capital.
- [Niamey](https://en.wikipedia.org/wiki/Niamey) — Niger, capital.
- [Nouakchott](https://en.wikipedia.org/wiki/Nouakchott) — Mauritania, capital.
- [Onitsha](https://en.wikipedia.org/wiki/Onitsha) — Nigeria.
- [Ouagadougou](https://en.wikipedia.org/wiki/Ouagadougou) — Burkina Faso,
  capital.
- [Oyo](https://en.wikipedia.org/wiki/Oyo) — Nigeria.
- [Pikine](https://en.wikipedia.org/wiki/Pikine) — Senegal.
- [Port Harcourt](https://en.wikipedia.org/wiki/Port_Harcourt) — Nigeria.
- [Porto-Novo](https://en.wikipedia.org/wiki/Porto-Novo) — Benin, capital.
- [Praia](https://en.wikipedia.org/wiki/Praia) — Cabo Verde, capital.
- [Sokoto](https://en.wikipedia.org/wiki/Sokoto) — Nigeria.
- [Touba](https://en.wikipedia.org/wiki/Touba) — Senegal.
- [Warri](https://en.wikipedia.org/wiki/Warri) — Nigeria.
- [Yamoussoukro](https://en.wikipedia.org/wiki/Yamoussoukro) — Côte d'Ivoire,
  capital.
- [Zaria](https://en.wikipedia.org/wiki/Zaria) — Nigeria.

## Asia

### Central Asia

- [Almaty](https://en.wikipedia.org/wiki/Almaty) — Kazakhstan.
- [Andijon](https://en.wikipedia.org/wiki/Andijon) — Uzbekistan.
- [Ashgabat](https://en.wikipedia.org/wiki/Ashgabat) — Turkmenistan, capital.
- [Astana](https://en.wikipedia.org/wiki/Astana) — Kazakhstan, capital.
- [Bishkek](https://en.wikipedia.org/wiki/Bishkek) — Kyrgyzstan, capital.
- [Bukhara](https://en.wikipedia.org/wiki/Bukhara) — Uzbekistan.
- [Dushanbe](https://en.wikipedia.org/wiki/Dushanbe) — Tajikistan, capital.
- [Namangan](https://en.wikipedia.org/wiki/Namangan) — Uzbekistan.
- [Osh](https://en.wikipedia.org/wiki/Osh) — Kyrgyzstan.
- [Samarkand](https://en.wikipedia.org/wiki/Samarkand) — Uzbekistan.
- [Shymkent](https://en.wikipedia.org/wiki/Shymkent) — Kazakhstan.
- [Tashkent](https://en.wikipedia.org/wiki/Tashkent) — Uzbekistan, capital.

### East Asia

- [Adachi](https://en.wikipedia.org/wiki/Adachi) — Japan.
- [Aihara](https://en.wikipedia.org/wiki/Aihara) — Japan.
- [Ankang](https://en.wikipedia.org/wiki/Ankang) — China.
- [Anqing](https://en.wikipedia.org/wiki/Anqing) — China.
- [Anshan](https://en.wikipedia.org/wiki/Anshan) — China.
- [Anshun](https://en.wikipedia.org/wiki/Anshun) — China.
- [Anyang](https://en.wikipedia.org/wiki/Anyang) — China.
- [Bao'an](https://en.wikipedia.org/wiki/Bao'an) — China.
- [Baoding](https://en.wikipedia.org/wiki/Baoding) — China.
- [Baoji](https://en.wikipedia.org/wiki/Baoji) — China.
- [Baoshan](https://en.wikipedia.org/wiki/Baoshan) — China.
- [Baotou](https://en.wikipedia.org/wiki/Baotou) — China.
- [Bayan Nur](https://en.wikipedia.org/wiki/Bayan_Nur) — China.
- [Bazhong](https://en.wikipedia.org/wiki/Bazhong) — China.
- [Beijing](https://en.wikipedia.org/wiki/Beijing) — China, capital.
- [Bengbu](https://en.wikipedia.org/wiki/Bengbu) — China.
- [Benxi](https://en.wikipedia.org/wiki/Benxi) — China.
- [Bijie](https://en.wikipedia.org/wiki/Bijie) — China.
- [Bozhou](https://en.wikipedia.org/wiki/Bozhou) — China.
- [Bucheon-si](https://en.wikipedia.org/wiki/Bucheon-si) — South Korea.
- [Busan](https://en.wikipedia.org/wiki/Busan) — South Korea.
- [Changchun](https://en.wikipedia.org/wiki/Changchun) — China.
- [Changde](https://en.wikipedia.org/wiki/Changde) — China.
- [Changning](https://en.wikipedia.org/wiki/Changning) — China.
- [Changsha](https://en.wikipedia.org/wiki/Changsha) — China.
- [Changshu](https://en.wikipedia.org/wiki/Changshu) — China.
- [Changwon](https://en.wikipedia.org/wiki/Changwon) — South Korea.
- [Changzhi](https://en.wikipedia.org/wiki/Changzhi) — China.
- [Changzhou](https://en.wikipedia.org/wiki/Changzhou) — China.
- [Chaozhou](https://en.wikipedia.org/wiki/Chaozhou) — China.
- [Chengde](https://en.wikipedia.org/wiki/Chengde) — China.
- [Chengdu](https://en.wikipedia.org/wiki/Chengdu) — Sichuan, China.
- [Chengtangcun](https://en.wikipedia.org/wiki/Chengtangcun) — China.
- [Chenzhou](https://en.wikipedia.org/wiki/Chenzhou) — China.
- [Cheongju-si](https://en.wikipedia.org/wiki/Cheongju-si) — South Korea.
- [Chiba](https://en.wikipedia.org/wiki/Chiba) — Japan.
- [Chongqing](https://en.wikipedia.org/wiki/Chongqing) — China.
- [Chuzhou](https://en.wikipedia.org/wiki/Chuzhou) — China.
- [Cixi](https://en.wikipedia.org/wiki/Cixi) — China.
- [Daegu](https://en.wikipedia.org/wiki/Daegu) — South Korea.
- [Daejeon](https://en.wikipedia.org/wiki/Daejeon) — South Korea.
- [Dalian](https://en.wikipedia.org/wiki/Dalian) — China.
- [Dandong](https://en.wikipedia.org/wiki/Dandong) — China.
- [Daqing](https://en.wikipedia.org/wiki/Daqing) — China.
- [Datong](https://en.wikipedia.org/wiki/Datong) — China.
- [Daye](https://en.wikipedia.org/wiki/Daye) — China.
- [Dazhou](https://en.wikipedia.org/wiki/Dazhou) — China.
- [Deyang](https://en.wikipedia.org/wiki/Deyang) — China.
- [Dongguan](https://en.wikipedia.org/wiki/Dongguan) — China.
- [Dongying](https://en.wikipedia.org/wiki/Dongying) — China.
- [Edogawe](https://en.wikipedia.org/wiki/Edogawe) — Japan.
- [Feicheng](https://en.wikipedia.org/wiki/Feicheng) — China.
- [Fengxiang](https://en.wikipedia.org/wiki/Fengxiang) — China.
- [Foshan](https://en.wikipedia.org/wiki/Foshan) — China.
- [Fukuoka](https://en.wikipedia.org/wiki/Fukuoka) — Japan.
- [Fushun](https://en.wikipedia.org/wiki/Fushun) — China.
- [Fuyang](https://en.wikipedia.org/wiki/Fuyang) — China.
- [Fuzhou](https://en.wikipedia.org/wiki/Fuzhou) — China.
- [Ganzhou](https://en.wikipedia.org/wiki/Ganzhou) — China.
- [Goyang-si](https://en.wikipedia.org/wiki/Goyang-si) — South Korea.
- [Guangzhou](https://en.wikipedia.org/wiki/Guangzhou) — Guangdong, China.
- [Guang’an](https://en.wikipedia.org/wiki/Guang’an) — China.
- [Guankou](https://en.wikipedia.org/wiki/Guankou) — China.
- [Guigang](https://en.wikipedia.org/wiki/Guigang) — China.
- [Guilin](https://en.wikipedia.org/wiki/Guilin) — China.
- [Guiyang](https://en.wikipedia.org/wiki/Guiyang) — China.
- [Guli](https://en.wikipedia.org/wiki/Guli) — China.
- [Gwangju](https://en.wikipedia.org/wiki/Gwangju) — South Korea.
- [Haikou](https://en.wikipedia.org/wiki/Haikou) — China.
- [Hamamatsu](https://en.wikipedia.org/wiki/Hamamatsu) — Japan.
- [Handan](https://en.wikipedia.org/wiki/Handan) — China.
- [Hangzhou](https://en.wikipedia.org/wiki/Hangzhou) — China.
- [Hanzhong](https://en.wikipedia.org/wiki/Hanzhong) — China.
- [Harbin](https://en.wikipedia.org/wiki/Harbin) — China.
- [Hefei](https://en.wikipedia.org/wiki/Hefei) — China.
- [Hegang](https://en.wikipedia.org/wiki/Hegang) — China.
- [Hengyang](https://en.wikipedia.org/wiki/Hengyang) — China.
- [Heshan](https://en.wikipedia.org/wiki/Heshan) — China.
- [Heze](https://en.wikipedia.org/wiki/Heze) — China.
- [Hezhou](https://en.wikipedia.org/wiki/Hezhou) — China.
- [Hiroshima](https://en.wikipedia.org/wiki/Hiroshima) — Japan.
- [Hohhot](https://en.wikipedia.org/wiki/Hohhot) — China.
- [Hondlon](https://en.wikipedia.org/wiki/Hondlon) — China.
- [Hong Kong](https://en.wikipedia.org/wiki/Hong_Kong) — China.
- [Huai'an](https://en.wikipedia.org/wiki/Huai'an) — China.
- [Huaibei](https://en.wikipedia.org/wiki/Huaibei) — China.
- [Huainan](https://en.wikipedia.org/wiki/Huainan) — China.
- [Huizhou](https://en.wikipedia.org/wiki/Huizhou) — China.
- [Huludao](https://en.wikipedia.org/wiki/Huludao) — China.
- [Huzhou](https://en.wikipedia.org/wiki/Huzhou) — China.
- [Incheon](https://en.wikipedia.org/wiki/Incheon) — South Korea.
- [Jiading](https://en.wikipedia.org/wiki/Jiading) — China.
- [Jiangmen](https://en.wikipedia.org/wiki/Jiangmen) — China.
- [Jiangyin](https://en.wikipedia.org/wiki/Jiangyin) — China.
- [Jiaojiang](https://en.wikipedia.org/wiki/Jiaojiang) — China.
- [Jiaozuo](https://en.wikipedia.org/wiki/Jiaozuo) — China.
- [Jiaxing](https://en.wikipedia.org/wiki/Jiaxing) — China.
- [Jieyang](https://en.wikipedia.org/wiki/Jieyang) — China.
- [Jilin](https://en.wikipedia.org/wiki/Jilin) — China.
- [Jinan](https://en.wikipedia.org/wiki/Jinan) — China.
- [Jingzhou](https://en.wikipedia.org/wiki/Jingzhou) — China.
- [Jing’an](https://en.wikipedia.org/wiki/Jing’an) — China.
- [Jinhua](https://en.wikipedia.org/wiki/Jinhua) — China.
- [Jining](https://en.wikipedia.org/wiki/Jining) — China.
- [Jinjiang](https://en.wikipedia.org/wiki/Jinjiang) — China.
- [Jinshan](https://en.wikipedia.org/wiki/Jinshan) — China.
- [Jinzhong](https://en.wikipedia.org/wiki/Jinzhong) — China.
- [Jinzhou](https://en.wikipedia.org/wiki/Jinzhou) — China.
- [Jiujiang](https://en.wikipedia.org/wiki/Jiujiang) — China.
- [Kaifeng](https://en.wikipedia.org/wiki/Kaifeng) — China.
- [Kawasaki](https://en.wikipedia.org/wiki/Kawasaki) — Japan.
- [Kitakyushu](https://en.wikipedia.org/wiki/Kitakyushu) — Japan.
- [Kobe](https://en.wikipedia.org/wiki/Kobe) — Japan.
- [Kumamoto](https://en.wikipedia.org/wiki/Kumamoto) — Japan.
- [Kunming](https://en.wikipedia.org/wiki/Kunming) — China.
- [Kunshan](https://en.wikipedia.org/wiki/Kunshan) — China.
- [Kyoto](https://en.wikipedia.org/wiki/Kyoto) — Japan.
- [Laibin](https://en.wikipedia.org/wiki/Laibin) — China.
- [Laiwu](https://en.wikipedia.org/wiki/Laiwu) — China.
- [Laiyang](https://en.wikipedia.org/wiki/Laiyang) — China.
- [Langfang](https://en.wikipedia.org/wiki/Langfang) — China.
- [Lanzhou](https://en.wikipedia.org/wiki/Lanzhou) — China.
- [Lhasa](https://en.wikipedia.org/wiki/Lhasa) — China.
- [Lianjiang](https://en.wikipedia.org/wiki/Lianjiang) — China.
- [Lianyungang](https://en.wikipedia.org/wiki/Lianyungang) — China.
- [Liaocheng](https://en.wikipedia.org/wiki/Liaocheng) — China.
- [Linfen](https://en.wikipedia.org/wiki/Linfen) — China.
- [Linyi](https://en.wikipedia.org/wiki/Linyi) — China.
- [Liupanshui](https://en.wikipedia.org/wiki/Liupanshui) — China.
- [Liuzhou](https://en.wikipedia.org/wiki/Liuzhou) — China.
- [Longyan](https://en.wikipedia.org/wiki/Longyan) — China.
- [Luohe](https://en.wikipedia.org/wiki/Luohe) — China.
- [Luohu District](https://en.wikipedia.org/wiki/Luohu_District) — China.
- [Luoyang](https://en.wikipedia.org/wiki/Luoyang) — China.
- [Luzhou](https://en.wikipedia.org/wiki/Luzhou) — China.
- [Lu’an](https://en.wikipedia.org/wiki/Lu’an) — China.
- [Lüliang](https://en.wikipedia.org/wiki/Lüliang) — China.
- [Macau](https://en.wikipedia.org/wiki/Macau) — China.
- [Maoming](https://en.wikipedia.org/wiki/Maoming) — China.
- [Ma’anshan](https://en.wikipedia.org/wiki/Ma’anshan) — China.
- [Meishan](https://en.wikipedia.org/wiki/Meishan) — China.
- [Meizhou](https://en.wikipedia.org/wiki/Meizhou) — China.
- [Mianyang](https://en.wikipedia.org/wiki/Mianyang) — China.
- [Minhang](https://en.wikipedia.org/wiki/Minhang) — China.
- [Nagoya](https://en.wikipedia.org/wiki/Nagoya) — Japan.
- [Nanchang](https://en.wikipedia.org/wiki/Nanchang) — China.
- [Nanchong](https://en.wikipedia.org/wiki/Nanchong) — China.
- [Nanhai](https://en.wikipedia.org/wiki/Nanhai) — China.
- [Nanjing](https://en.wikipedia.org/wiki/Nanjing) — China.
- [Nanning](https://en.wikipedia.org/wiki/Nanning) — China.
- [Nantong](https://en.wikipedia.org/wiki/Nantong) — China.
- [Nanyang](https://en.wikipedia.org/wiki/Nanyang) — China.
- [Neijiang](https://en.wikipedia.org/wiki/Neijiang) — China.
- [Niigata](https://en.wikipedia.org/wiki/Niigata) — Japan.
- [Ningbo](https://en.wikipedia.org/wiki/Ningbo) — China.
- [Okayama](https://en.wikipedia.org/wiki/Okayama) — Japan.
- [Ordos](https://en.wikipedia.org/wiki/Ordos) — China.
- [Osaka](https://en.wikipedia.org/wiki/Osaka) — Japan.
- [Panjin](https://en.wikipedia.org/wiki/Panjin) — China.
- [Panzhihua](https://en.wikipedia.org/wiki/Panzhihua) — China.
- [Pingdingshan](https://en.wikipedia.org/wiki/Pingdingshan) — China.
- [Pingxiang](https://en.wikipedia.org/wiki/Pingxiang) — China.
- [Pudong](https://en.wikipedia.org/wiki/Pudong) — China.
- [Puning](https://en.wikipedia.org/wiki/Puning) — China.
- [Putian](https://en.wikipedia.org/wiki/Putian) — China.
- [Putuo](https://en.wikipedia.org/wiki/Putuo) — China.
- [Puxi](https://en.wikipedia.org/wiki/Puxi) — China.
- [Puyang](https://en.wikipedia.org/wiki/Puyang) — China.
- [Pyongyang](https://en.wikipedia.org/wiki/Pyongyang) — North Korea, capital.
- [Qingdao](https://en.wikipedia.org/wiki/Qingdao) — China.
- [Qingpu](https://en.wikipedia.org/wiki/Qingpu) — China.
- [Qingshan](https://en.wikipedia.org/wiki/Qingshan) — China.
- [Qingyang](https://en.wikipedia.org/wiki/Qingyang) — China.
- [Qingyuan](https://en.wikipedia.org/wiki/Qingyuan) — China.
- [Qinhuangdao](https://en.wikipedia.org/wiki/Qinhuangdao) — China.
- [Qinzhou](https://en.wikipedia.org/wiki/Qinzhou) — China.
- [Qiqihar](https://en.wikipedia.org/wiki/Qiqihar) — China.
- [Quanzhou](https://en.wikipedia.org/wiki/Quanzhou) — China.
- [Qujing](https://en.wikipedia.org/wiki/Qujing) — China.
- [Quzhou](https://en.wikipedia.org/wiki/Quzhou) — China.
- [Rui’an](https://en.wikipedia.org/wiki/Rui’an) — China.
- [Sagamihara](https://en.wikipedia.org/wiki/Sagamihara) — Japan.
- [Saitama](https://en.wikipedia.org/wiki/Saitama) — Japan.
- [Sakai](https://en.wikipedia.org/wiki/Sakai) — Japan.
- [Sanhe](https://en.wikipedia.org/wiki/Sanhe) — China.
- [Sanya](https://en.wikipedia.org/wiki/Sanya) — China.
- [Sapporo](https://en.wikipedia.org/wiki/Sapporo) — Japan.
- [Sendai](https://en.wikipedia.org/wiki/Sendai) — Japan.
- [Seongnam-si](https://en.wikipedia.org/wiki/Seongnam-si) — South Korea.
- [Seoul](https://en.wikipedia.org/wiki/Seoul) — South Korea, capital.
- [Setagaya](https://en.wikipedia.org/wiki/Setagaya) — Japan.
- [Shanghai](https://en.wikipedia.org/wiki/Shanghai) — China.
- [Shangqiu](https://en.wikipedia.org/wiki/Shangqiu) — China.
- [Shangrao](https://en.wikipedia.org/wiki/Shangrao) — China.
- [Shangyu](https://en.wikipedia.org/wiki/Shangyu) — China.
- [Shantou](https://en.wikipedia.org/wiki/Shantou) — China.
- [Shaoguan](https://en.wikipedia.org/wiki/Shaoguan) — China.
- [Shaoxing](https://en.wikipedia.org/wiki/Shaoxing) — China.
- [Shaoyang](https://en.wikipedia.org/wiki/Shaoyang) — China.
- [Shenyang](https://en.wikipedia.org/wiki/Shenyang) — China.
- [Shenzhen](https://en.wikipedia.org/wiki/Shenzhen) — Guangdong, China.
- [Shijiazhuang](https://en.wikipedia.org/wiki/Shijiazhuang) — China.
- [Shiyan](https://en.wikipedia.org/wiki/Shiyan) — China.
- [Shizuishan](https://en.wikipedia.org/wiki/Shizuishan) — China.
- [Shizuoka](https://en.wikipedia.org/wiki/Shizuoka) — Japan.
- [Songjiang](https://en.wikipedia.org/wiki/Songjiang) — China.
- [Suqian](https://en.wikipedia.org/wiki/Suqian) — China.
- [Suwon](https://en.wikipedia.org/wiki/Suwon) — South Korea.
- [Suzhou](https://en.wikipedia.org/wiki/Suzhou) — China.
- [Taicang](https://en.wikipedia.org/wiki/Taicang) — China.
- [Taiyuan](https://en.wikipedia.org/wiki/Taiyuan) — China.
- [Taizhou](https://en.wikipedia.org/wiki/Taizhou) — China.
- [Tai’an](https://en.wikipedia.org/wiki/Tai’an) — China.
- [Tangshan](https://en.wikipedia.org/wiki/Tangshan) — China.
- [Tianjin](https://en.wikipedia.org/wiki/Tianjin) — China.
- [Tianshui](https://en.wikipedia.org/wiki/Tianshui) — China.
- [Tokyo](https://en.wikipedia.org/wiki/Tokyo) — Japan, capital.
- [Ulaanbaatar](https://en.wikipedia.org/wiki/Ulaanbaatar) — Mongolia, capital.
- [Ulan Bator](https://en.wikipedia.org/wiki/Ulan_Bator) — Mongolia.
- [Ulsan](https://en.wikipedia.org/wiki/Ulsan) — South Korea.
- [Urumqi](https://en.wikipedia.org/wiki/Urumqi) — China.
- [Wanxian](https://en.wikipedia.org/wiki/Wanxian) — China.
- [Wanzhou](https://en.wikipedia.org/wiki/Wanzhou) — China.
- [Weifang](https://en.wikipedia.org/wiki/Weifang) — China.
- [Weihai](https://en.wikipedia.org/wiki/Weihai) — China.
- [Weinan](https://en.wikipedia.org/wiki/Weinan) — China.
- [Wenzhou](https://en.wikipedia.org/wiki/Wenzhou) — China.
- [Wuchang](https://en.wikipedia.org/wiki/Wuchang) — China.
- [Wuchuan](https://en.wikipedia.org/wiki/Wuchuan) — China.
- [Wuhan](https://en.wikipedia.org/wiki/Wuhan) — China.
- [Wuhu](https://en.wikipedia.org/wiki/Wuhu) — China.
- [Wuwei](https://en.wikipedia.org/wiki/Wuwei) — China.
- [Wuxi](https://en.wikipedia.org/wiki/Wuxi) — China.
- [Wuzhong](https://en.wikipedia.org/wiki/Wuzhong) — China.
- [Wuzhou](https://en.wikipedia.org/wiki/Wuzhou) — China.
- [Xi'an](https://en.wikipedia.org/wiki/Xi'an) — China.
- [Xiamen](https://en.wikipedia.org/wiki/Xiamen) — China.
- [Xiangtan](https://en.wikipedia.org/wiki/Xiangtan) — China.
- [Xiangyang](https://en.wikipedia.org/wiki/Xiangyang) — China.
- [Xianyang](https://en.wikipedia.org/wiki/Xianyang) — China.
- [Xiaogan](https://en.wikipedia.org/wiki/Xiaogan) — China.
- [Xingtai](https://en.wikipedia.org/wiki/Xingtai) — China.
- [Xining](https://en.wikipedia.org/wiki/Xining) — China.
- [Xinxiang](https://en.wikipedia.org/wiki/Xinxiang) — China.
- [Xinyang](https://en.wikipedia.org/wiki/Xinyang) — China.
- [Xinyi](https://en.wikipedia.org/wiki/Xinyi) — China.
- [Xinyu](https://en.wikipedia.org/wiki/Xinyu) — China.
- [Xi’an](https://en.wikipedia.org/wiki/Xi’an) — China.
- [Xuancheng](https://en.wikipedia.org/wiki/Xuancheng) — China.
- [Xuchang](https://en.wikipedia.org/wiki/Xuchang) — China.
- [Xuhui](https://en.wikipedia.org/wiki/Xuhui) — China.
- [Xuzhou](https://en.wikipedia.org/wiki/Xuzhou) — China.
- [Yancheng](https://en.wikipedia.org/wiki/Yancheng) — China.
- [Yangjiang](https://en.wikipedia.org/wiki/Yangjiang) — China.
- [Yangpu](https://en.wikipedia.org/wiki/Yangpu) — China.
- [Yangquan](https://en.wikipedia.org/wiki/Yangquan) — China.
- [Yangzhou](https://en.wikipedia.org/wiki/Yangzhou) — China.
- [Yantai](https://en.wikipedia.org/wiki/Yantai) — China.
- [Yibin](https://en.wikipedia.org/wiki/Yibin) — China.
- [Yichang](https://en.wikipedia.org/wiki/Yichang) — China.
- [Yichun](https://en.wikipedia.org/wiki/Yichun) — China.
- [Yinchuan](https://en.wikipedia.org/wiki/Yinchuan) — China.
- [Yishui](https://en.wikipedia.org/wiki/Yishui) — China.
- [Yiwu](https://en.wikipedia.org/wiki/Yiwu) — China.
- [Yixing](https://en.wikipedia.org/wiki/Yixing) — China.
- [Yokohama](https://en.wikipedia.org/wiki/Yokohama) — Kanagawa, Japan.
- [Yongzhou](https://en.wikipedia.org/wiki/Yongzhou) — China.
- [Yueyang](https://en.wikipedia.org/wiki/Yueyang) — China.
- [Yulin](https://en.wikipedia.org/wiki/Yulin) — China.
- [Yunfu](https://en.wikipedia.org/wiki/Yunfu) — China.
- [Zaozhuang](https://en.wikipedia.org/wiki/Zaozhuang) — China.
- [Zhabei](https://en.wikipedia.org/wiki/Zhabei) — China.
- [Zhangjiagang](https://en.wikipedia.org/wiki/Zhangjiagang) — China.
- [Zhangjiakou](https://en.wikipedia.org/wiki/Zhangjiakou) — China.
- [Zhanjiang](https://en.wikipedia.org/wiki/Zhanjiang) — China.
- [Zhaoqing](https://en.wikipedia.org/wiki/Zhaoqing) — China.
- [Zhaotong](https://en.wikipedia.org/wiki/Zhaotong) — China.
- [Zhengzhou](https://en.wikipedia.org/wiki/Zhengzhou) — China.
- [Zhenjiang](https://en.wikipedia.org/wiki/Zhenjiang) — China.
- [Zhongshan](https://en.wikipedia.org/wiki/Zhongshan) — China.
- [Zhongwei](https://en.wikipedia.org/wiki/Zhongwei) — China.
- [Zhoushan](https://en.wikipedia.org/wiki/Zhoushan) — China.
- [Zhu Cheng City](https://en.wikipedia.org/wiki/Zhu_Cheng_City) — China.
- [Zhuanghe](https://en.wikipedia.org/wiki/Zhuanghe) — China.
- [Zhuhai](https://en.wikipedia.org/wiki/Zhuhai) — China.
- [Zhumadian](https://en.wikipedia.org/wiki/Zhumadian) — China.
- [Zhuzhou](https://en.wikipedia.org/wiki/Zhuzhou) — China.
- [Zibo](https://en.wikipedia.org/wiki/Zibo) — China.
- [Zigong](https://en.wikipedia.org/wiki/Zigong) — China.
- [Ziyang](https://en.wikipedia.org/wiki/Ziyang) — China.
- [Zoucheng](https://en.wikipedia.org/wiki/Zoucheng) — China.
- [Zunyi](https://en.wikipedia.org/wiki/Zunyi) — China.
- [Ōta](https://en.wikipedia.org/wiki/Ōta) — Japan.

### Southeast Asia

- [Antipolo](https://en.wikipedia.org/wiki/Antipolo) — Philippines.
- [Balikpapan](https://en.wikipedia.org/wiki/Balikpapan) — Indonesia.
- [Bandar Lampung](https://en.wikipedia.org/wiki/Bandar_Lampung) — Indonesia.
- [Bandar Seri Begawan](https://en.wikipedia.org/wiki/Bandar_Seri_Begawan) —
  Brunei, capital.
- [Bandung](https://en.wikipedia.org/wiki/Bandung) — Indonesia.
- [Bangkok](https://en.wikipedia.org/wiki/Bangkok) — Thailand, capital.
- [Batam](https://en.wikipedia.org/wiki/Batam) — Indonesia.
- [Bekasi](https://en.wikipedia.org/wiki/Bekasi) — Indonesia.
- [Biên Hòa](https://en.wikipedia.org/wiki/Biên_Hòa) — Vietnam.
- [Bogor](https://en.wikipedia.org/wiki/Bogor) — Indonesia.
- [Budta](https://en.wikipedia.org/wiki/Budta) — Philippines.
- [Cagayan de Oro](https://en.wikipedia.org/wiki/Cagayan_de_Oro) — Philippines.
- [Caloocan](https://en.wikipedia.org/wiki/Caloocan) — Philippines.
- [Can Tho](https://en.wikipedia.org/wiki/Can_Tho) — Vietnam.
- [Cebu City](https://en.wikipedia.org/wiki/Cebu_City) — Philippines.
- [Chiang Mai](https://en.wikipedia.org/wiki/Chiang_Mai) — Thailand.
- [Da Nang](https://en.wikipedia.org/wiki/Da_Nang) — Vietnam.
- [Davao](https://en.wikipedia.org/wiki/Davao) — Philippines.
- [Denpasar](https://en.wikipedia.org/wiki/Denpasar) — Indonesia.
- [Depok](https://en.wikipedia.org/wiki/Depok) — Indonesia.
- [Dili](https://en.wikipedia.org/wiki/Dili) — Timor-Leste, capital.
- [General Santos](https://en.wikipedia.org/wiki/General_Santos) — Philippines.
- [George Town](https://en.wikipedia.org/wiki/George_Town) — Penang, Malaysia.
- [Hai Phong](https://en.wikipedia.org/wiki/Hai_Phong) — Vietnam.
- [Haiphong](https://en.wikipedia.org/wiki/Haiphong) — Vietnam.
- [Hanoi](https://en.wikipedia.org/wiki/Hanoi) — Vietnam, capital.
- [Ho Chi Minh City](https://en.wikipedia.org/wiki/Ho_Chi_Minh_City) — Vietnam.
- [Hue](https://en.wikipedia.org/wiki/Hue) — Vietnam.
- [Ipoh](https://en.wikipedia.org/wiki/Ipoh) — Malaysia.
- [Jakarta](https://en.wikipedia.org/wiki/Jakarta) — Indonesia, capital.
- [Jepara](https://en.wikipedia.org/wiki/Jepara) — Indonesia.
- [Johor Bahru](https://en.wikipedia.org/wiki/Johor_Bahru) — Malaysia.
- [Kampung Baru Subang](https://en.wikipedia.org/wiki/Kampung_Baru_Subang) —
  Malaysia.
- [Khon Kaen](https://en.wikipedia.org/wiki/Khon_Kaen) — Thailand.
- [Kuala Lumpur](https://en.wikipedia.org/wiki/Kuala_Lumpur) — Malaysia,
  capital.
- [Luang Prabang](https://en.wikipedia.org/wiki/Luang_Prabang) — Laos.
- [Makassar](https://en.wikipedia.org/wiki/Makassar) — Indonesia.
- [Malang](https://en.wikipedia.org/wiki/Malang) — Indonesia.
- [Malingao](https://en.wikipedia.org/wiki/Malingao) — Philippines.
- [Mandalay](https://en.wikipedia.org/wiki/Mandalay) — Myanmar.
- [Manila](https://en.wikipedia.org/wiki/Manila) — Philippines, capital.
- [Medan](https://en.wikipedia.org/wiki/Medan) — Indonesia.
- [Nakhon Ratchasima](https://en.wikipedia.org/wiki/Nakhon_Ratchasima) —
  Thailand.
- [Nay Pyi Taw](https://en.wikipedia.org/wiki/Nay_Pyi_Taw) — Myanmar.
- [Naypyidaw](https://en.wikipedia.org/wiki/Naypyidaw) — Myanmar, capital.
- [Padang](https://en.wikipedia.org/wiki/Padang) — Indonesia.
- [Palembang](https://en.wikipedia.org/wiki/Palembang) — Indonesia.
- [Paranaque City](https://en.wikipedia.org/wiki/Paranaque_City) — Philippines.
- [Pasig City](https://en.wikipedia.org/wiki/Pasig_City) — Philippines.
- [Pekanbaru](https://en.wikipedia.org/wiki/Pekanbaru) — Indonesia.
- [Petaling Jaya](https://en.wikipedia.org/wiki/Petaling_Jaya) — Malaysia.
- [Phnom Penh](https://en.wikipedia.org/wiki/Phnom_Penh) — Cambodia, capital.
- [Quezon City](https://en.wikipedia.org/wiki/Quezon_City) — Philippines.
- [Samarinda](https://en.wikipedia.org/wiki/Samarinda) — Indonesia.
- [Semarang](https://en.wikipedia.org/wiki/Semarang) — Indonesia.
- [Serang](https://en.wikipedia.org/wiki/Serang) — Indonesia.
- [Shah Alam](https://en.wikipedia.org/wiki/Shah_Alam) — Malaysia.
- [Siem Reap](https://en.wikipedia.org/wiki/Siem_Reap) — Cambodia.
- [Singapore](https://en.wikipedia.org/wiki/Singapore) — Singapore, capital.
- [South Tangerang](https://en.wikipedia.org/wiki/South_Tangerang) — Indonesia.
- [Subang Jaya](https://en.wikipedia.org/wiki/Subang_Jaya) — Malaysia.
- [Surabaya](https://en.wikipedia.org/wiki/Surabaya) — Indonesia.
- [Taguig](https://en.wikipedia.org/wiki/Taguig) — Philippines.
- [Takeo](https://en.wikipedia.org/wiki/Takeo) — Cambodia.
- [Tangerang](https://en.wikipedia.org/wiki/Tangerang) — Indonesia.
- [Tasikmalaya](https://en.wikipedia.org/wiki/Tasikmalaya) — Indonesia.
- [Thanh Hóa](https://en.wikipedia.org/wiki/Thanh_Hóa) — Vietnam.
- [Valenzuela](https://en.wikipedia.org/wiki/Valenzuela) — Philippines.
- [Vientiane](https://en.wikipedia.org/wiki/Vientiane) — Laos, capital.
- [Vinh](https://en.wikipedia.org/wiki/Vinh) — Vietnam.
- [Yangon](https://en.wikipedia.org/wiki/Yangon) — Myanmar.
- [Zamboanga](https://en.wikipedia.org/wiki/Zamboanga) — Philippines.

### Southern Asia

- [Agra](https://en.wikipedia.org/wiki/Agra) — Uttar Pradesh, India.
- [Ahmedabad](https://en.wikipedia.org/wiki/Ahmedabad) — Gujarat, India.
- [Ahvaz](https://en.wikipedia.org/wiki/Ahvaz) — Iran.
- [Alīgarh](https://en.wikipedia.org/wiki/Alīgarh) — India.
- [Amritsar](https://en.wikipedia.org/wiki/Amritsar) — Punjab, India.
- [Arifwala](https://en.wikipedia.org/wiki/Arifwala) — Pakistan.
- [Aurangabad](https://en.wikipedia.org/wiki/Aurangabad) — India.
- [Bahawalpur](https://en.wikipedia.org/wiki/Bahawalpur) — Pakistan.
- [Bannu](https://en.wikipedia.org/wiki/Bannu) — Pakistan.
- [Bareilly](https://en.wikipedia.org/wiki/Bareilly) — India.
- [Battagram](https://en.wikipedia.org/wiki/Battagram) — Pakistan.
- [Bengaluru](https://en.wikipedia.org/wiki/Bengaluru) — Karnataka, India.
- [Bhayandar](https://en.wikipedia.org/wiki/Bhayandar) — India.
- [Bhiwandi](https://en.wikipedia.org/wiki/Bhiwandi) — India.
- [Bhopal](https://en.wikipedia.org/wiki/Bhopal) — Madhya Pradesh, India.
- [Bhubaneswar](https://en.wikipedia.org/wiki/Bhubaneswar) — India.
- [Chandigarh](https://en.wikipedia.org/wiki/Chandigarh) — Chandigarh, India.
- [Chattogram](https://en.wikipedia.org/wiki/Chattogram) — Bangladesh.
- [Chennai](https://en.wikipedia.org/wiki/Chennai) — Tamil Nadu, India.
- [Chittagong](https://en.wikipedia.org/wiki/Chittagong) — Bangladesh.
- [Coimbatore](https://en.wikipedia.org/wiki/Coimbatore) — Tamil Nadu, India.
- [Delhi](https://en.wikipedia.org/wiki/Delhi) — India.
- [Dera Ismail Khan](https://en.wikipedia.org/wiki/Dera_Ismail_Khan) — Pakistan.
- [Dhaka](https://en.wikipedia.org/wiki/Dhaka) — Bangladesh, capital.
- [Dhanbad](https://en.wikipedia.org/wiki/Dhanbad) — India.
- [Dhārāvi](https://en.wikipedia.org/wiki/Dhārāvi) — India.
- [Dombivali](https://en.wikipedia.org/wiki/Dombivali) — India.
- [Faisalabad](https://en.wikipedia.org/wiki/Faisalabad) — Pakistan.
- [Faridabad](https://en.wikipedia.org/wiki/Faridabad) — India.
- [Gazipur](https://en.wikipedia.org/wiki/Gazipur) — Bangladesh.
- [Ghāziābād](https://en.wikipedia.org/wiki/Ghāziābād) — India.
- [Gujranwala](https://en.wikipedia.org/wiki/Gujranwala) — Pakistan.
- [Gurugram](https://en.wikipedia.org/wiki/Gurugram) — India.
- [Guwahati](https://en.wikipedia.org/wiki/Guwahati) — Assam, India.
- [Gwalior](https://en.wikipedia.org/wiki/Gwalior) — India.
- [Herat](https://en.wikipedia.org/wiki/Herat) — Afghanistan.
- [Howrah](https://en.wikipedia.org/wiki/Howrah) — India.
- [Hubballi](https://en.wikipedia.org/wiki/Hubballi) — India.
- [Hyderabad](https://en.wikipedia.org/wiki/Hyderabad) — Telangana, India.
- [Indore](https://en.wikipedia.org/wiki/Indore) — Madhya Pradesh, India.
- [Isfahan](https://en.wikipedia.org/wiki/Isfahan) — Iran.
- [Islamabad](https://en.wikipedia.org/wiki/Islamabad) — Pakistan, capital.
- [Jabalpur](https://en.wikipedia.org/wiki/Jabalpur) — India.
- [Jaipur](https://en.wikipedia.org/wiki/Jaipur) — Rajasthan, India.
- [Jalandhar](https://en.wikipedia.org/wiki/Jalandhar) — India.
- [Jamshedpur](https://en.wikipedia.org/wiki/Jamshedpur) — India.
- [Jodhpur](https://en.wikipedia.org/wiki/Jodhpur) — India.
- [Kabul](https://en.wikipedia.org/wiki/Kabul) — Afghanistan, capital.
- [Kallakurichi](https://en.wikipedia.org/wiki/Kallakurichi) — India.
- [Kalyān](https://en.wikipedia.org/wiki/Kalyān) — India.
- [Kanayannur](https://en.wikipedia.org/wiki/Kanayannur) — India.
- [Kandahar](https://en.wikipedia.org/wiki/Kandahar) — Afghanistan.
- [Kanpur](https://en.wikipedia.org/wiki/Kanpur) — Uttar Pradesh, India.
- [Karachi](https://en.wikipedia.org/wiki/Karachi) — Sindh, Pakistan.
- [Karaj](https://en.wikipedia.org/wiki/Karaj) — Iran.
- [Kathmandu](https://en.wikipedia.org/wiki/Kathmandu) — Nepal, capital.
- [Khulna](https://en.wikipedia.org/wiki/Khulna) — Bangladesh.
- [Kochi](https://en.wikipedia.org/wiki/Kochi) — Kerala, India.
- [Kolkata](https://en.wikipedia.org/wiki/Kolkata) — West Bengal, India.
- [Kota](https://en.wikipedia.org/wiki/Kota) — India.
- [Lahore](https://en.wikipedia.org/wiki/Lahore) — Pakistan.
- [Lucknow](https://en.wikipedia.org/wiki/Lucknow) — Uttar Pradesh, India.
- [Ludhiana](https://en.wikipedia.org/wiki/Ludhiana) — Punjab, India.
- [Madurai](https://en.wikipedia.org/wiki/Madurai) — Tamil Nadu, India.
- [Malé](https://en.wikipedia.org/wiki/Malé) — Maldives, capital.
- [Mashhad](https://en.wikipedia.org/wiki/Mashhad) — Razavi Khorasan, Iran.
- [Meerut](https://en.wikipedia.org/wiki/Meerut) — India.
- [Morādābād](https://en.wikipedia.org/wiki/Morādābād) — India.
- [Multan](https://en.wikipedia.org/wiki/Multan) — Pakistan.
- [Mumbai](https://en.wikipedia.org/wiki/Mumbai) — Maharashtra, India.
- [Muzaffarābād](https://en.wikipedia.org/wiki/Muzaffarābād) — Pakistan.
- [Mysuru](https://en.wikipedia.org/wiki/Mysuru) — India.
- [Nagpur](https://en.wikipedia.org/wiki/Nagpur) — Maharashtra, India.
- [Najafgarh](https://en.wikipedia.org/wiki/Najafgarh) — India.
- [Narela](https://en.wikipedia.org/wiki/Narela) — India.
- [Nashik](https://en.wikipedia.org/wiki/Nashik) — Maharashtra, India.
- [Navi Mumbai](https://en.wikipedia.org/wiki/Navi_Mumbai) — India.
- [New Delhi](https://en.wikipedia.org/wiki/New_Delhi) — India, capital.
- [Nowrangapur](https://en.wikipedia.org/wiki/Nowrangapur) — India.
- [Patna](https://en.wikipedia.org/wiki/Patna) — Bihar, India.
- [Peshawar](https://en.wikipedia.org/wiki/Peshawar) — Pakistan.
- [Pimpri](https://en.wikipedia.org/wiki/Pimpri) — India.
- [Pimpri-Chinchwad](https://en.wikipedia.org/wiki/Pimpri-Chinchwad) — India.
- [Pokhara](https://en.wikipedia.org/wiki/Pokhara) — Nepal.
- [Prayagraj](https://en.wikipedia.org/wiki/Prayagraj) — India.
- [Pune](https://en.wikipedia.org/wiki/Pune) — Maharashtra, India.
- [Qom](https://en.wikipedia.org/wiki/Qom) — Iran.
- [Quetta](https://en.wikipedia.org/wiki/Quetta) — Pakistan.
- [Raipur](https://en.wikipedia.org/wiki/Raipur) — India.
- [Rajkot](https://en.wikipedia.org/wiki/Rajkot) — Gujarat, India.
- [Rajshahi](https://en.wikipedia.org/wiki/Rajshahi) — Bangladesh.
- [Ranchi](https://en.wikipedia.org/wiki/Ranchi) — India.
- [Rangpur](https://en.wikipedia.org/wiki/Rangpur) — Bangladesh.
- [Rasapūdipalem](https://en.wikipedia.org/wiki/Rasapūdipalem) — India.
- [Rawalpindi](https://en.wikipedia.org/wiki/Rawalpindi) — Pakistan.
- [Rohini](https://en.wikipedia.org/wiki/Rohini) — India.
- [Salem](https://en.wikipedia.org/wiki/Salem) — India.
- [Sargodha](https://en.wikipedia.org/wiki/Sargodha) — Pakistan.
- [Shiraz](https://en.wikipedia.org/wiki/Shiraz) — Iran.
- [Shivaji Nagar](https://en.wikipedia.org/wiki/Shivaji_Nagar) — India.
- [Sholapur](https://en.wikipedia.org/wiki/Sholapur) — India.
- [Sialkot](https://en.wikipedia.org/wiki/Sialkot) — Pakistan.
- [Sri Jayawardenepura Kotte](https://en.wikipedia.org/wiki/Sri_Jayawardenepura_Kotte)
  — Sri Lanka, capital.
- [Srinagar](https://en.wikipedia.org/wiki/Srinagar) — India.
- [Surat](https://en.wikipedia.org/wiki/Surat) — Gujarat, India.
- [Tabriz](https://en.wikipedia.org/wiki/Tabriz) — Iran.
- [Tehran](https://en.wikipedia.org/wiki/Tehran) — Iran, capital.
- [Thimphu](https://en.wikipedia.org/wiki/Thimphu) — Bhutan, capital.
- [Thiruvananthapuram](https://en.wikipedia.org/wiki/Thiruvananthapuram) —
  India.
- [Thāne](https://en.wikipedia.org/wiki/Thāne) — India.
- [Tiruchirappalli](https://en.wikipedia.org/wiki/Tiruchirappalli) — India.
- [Tirunelveli](https://en.wikipedia.org/wiki/Tirunelveli) — India.
- [Tiruppur](https://en.wikipedia.org/wiki/Tiruppur) — India.
- [Vadodara](https://en.wikipedia.org/wiki/Vadodara) — Gujarat, India.
- [Varanasi](https://en.wikipedia.org/wiki/Varanasi) — Uttar Pradesh, India.
- [Vijayawada](https://en.wikipedia.org/wiki/Vijayawada) — India.
- [Virār](https://en.wikipedia.org/wiki/Virār) — India.
- [Visakhapatnam](https://en.wikipedia.org/wiki/Visakhapatnam) — Andhra Pradesh,
  India.
- [Warangal](https://en.wikipedia.org/wiki/Warangal) — India.

### Western Asia

- [Abu Dhabi](https://en.wikipedia.org/wiki/Abu_Dhabi) — United Arab Emirates,
  capital.
- [Abū Ghurayb](https://en.wikipedia.org/wiki/Abū_Ghurayb) — Iraq.
- [Adana](https://en.wikipedia.org/wiki/Adana) — Turkey.
- [Aden](https://en.wikipedia.org/wiki/Aden) — Yemen.
- [Al Ain City](https://en.wikipedia.org/wiki/Al_Ain_City) — United Arab
  Emirates.
- [Al Mawşil al Jadīdah](https://en.wikipedia.org/wiki/Al_Mawşil_al_Jadīdah) —
  Iraq.
- [Al Ḩudaydah](https://en.wikipedia.org/wiki/Al_Ḩudaydah) — Yemen.
- [Aleppo](https://en.wikipedia.org/wiki/Aleppo) — Syria.
- [Amman](https://en.wikipedia.org/wiki/Amman) — Jordan, capital.
- [Ankara](https://en.wikipedia.org/wiki/Ankara) — Turkey, capital.
- [Antalya](https://en.wikipedia.org/wiki/Antalya) — Turkey.
- [Baghdad](https://en.wikipedia.org/wiki/Baghdad) — Iraq, capital.
- [Baku](https://en.wikipedia.org/wiki/Baku) — Azerbaijan, capital.
- [Basra](https://en.wikipedia.org/wiki/Basra) — Iraq.
- [Basrah](https://en.wikipedia.org/wiki/Basrah) — Iraq.
- [Bağcılar](https://en.wikipedia.org/wiki/Bağcılar) — Turkey.
- [Beirut](https://en.wikipedia.org/wiki/Beirut) — Lebanon, capital.
- [Buraydah](https://en.wikipedia.org/wiki/Buraydah) — Saudi Arabia.
- [Bursa](https://en.wikipedia.org/wiki/Bursa) — Turkey.
- [Damascus](https://en.wikipedia.org/wiki/Damascus) — Syria, capital.
- [Dammam](https://en.wikipedia.org/wiki/Dammam) — Saudi Arabia.
- [Diyarbakır](https://en.wikipedia.org/wiki/Diyarbakır) — Turkey.
- [Doha](https://en.wikipedia.org/wiki/Doha) — Qatar, capital.
- [Dubai](https://en.wikipedia.org/wiki/Dubai) — United Arab Emirates.
- [Erbil](https://en.wikipedia.org/wiki/Erbil) — Iraq.
- [Erzurum](https://en.wikipedia.org/wiki/Erzurum) — Turkey.
- [Esenyurt](https://en.wikipedia.org/wiki/Esenyurt) — Turkey.
- [Eskişehir](https://en.wikipedia.org/wiki/Eskişehir) — Turkey.
- [Gaziantep](https://en.wikipedia.org/wiki/Gaziantep) — Turkey.
- [Haifa](https://en.wikipedia.org/wiki/Haifa) — Israel.
- [Homs](https://en.wikipedia.org/wiki/Homs) — Syria.
- [Ibb](https://en.wikipedia.org/wiki/Ibb) — Yemen.
- [Istanbul](https://en.wikipedia.org/wiki/Istanbul) — Turkey.
- [Izmir](https://en.wikipedia.org/wiki/Izmir) — Turkey.
- [Jeddah](https://en.wikipedia.org/wiki/Jeddah) — Makkah, Saudi Arabia.
- [Jerusalem](https://en.wikipedia.org/wiki/Jerusalem) — Israel, capital.
- [Karbala](https://en.wikipedia.org/wiki/Karbala) — Iraq.
- [Kayseri](https://en.wikipedia.org/wiki/Kayseri) — Turkey.
- [Kirkuk](https://en.wikipedia.org/wiki/Kirkuk) — Iraq.
- [Konya](https://en.wikipedia.org/wiki/Konya) — Turkey.
- [Kuwait City](https://en.wikipedia.org/wiki/Kuwait_City) — Kuwait, capital.
- [Küçükçekmece](https://en.wikipedia.org/wiki/Küçükçekmece) — Turkey.
- [Latakia](https://en.wikipedia.org/wiki/Latakia) — Syria.
- [Madinah](https://en.wikipedia.org/wiki/Madinah) — Saudi Arabia.
- [Makkah](https://en.wikipedia.org/wiki/Makkah) — Saudi Arabia.
- [Malatya](https://en.wikipedia.org/wiki/Malatya) — Turkey.
- [Manama](https://en.wikipedia.org/wiki/Manama) — Bahrain, capital.
- [Mosul](https://en.wikipedia.org/wiki/Mosul) — Iraq.
- [Muscat](https://en.wikipedia.org/wiki/Muscat) — Oman, capital.
- [Nicosia](https://en.wikipedia.org/wiki/Nicosia) — Cyprus, capital.
- [Ramallah](https://en.wikipedia.org/wiki/Ramallah) — Palestine, capital.
- [Ra’s Bayrūt](https://en.wikipedia.org/wiki/Ra’s_Bayrūt) — Lebanon.
- [Riyadh](https://en.wikipedia.org/wiki/Riyadh) — Saudi Arabia, capital.
- [Sadr City](https://en.wikipedia.org/wiki/Sadr_City) — Iraq.
- [Sana'a](https://en.wikipedia.org/wiki/Sana'a) — Yemen, capital.
- [Sanaa](https://en.wikipedia.org/wiki/Sanaa) — Yemen.
- [Sharjah](https://en.wikipedia.org/wiki/Sharjah) — United Arab Emirates.
- [Sulaymaniyah](https://en.wikipedia.org/wiki/Sulaymaniyah) — Iraq.
- [Sulţānah](https://en.wikipedia.org/wiki/Sulţānah) — Saudi Arabia.
- [Taiz](https://en.wikipedia.org/wiki/Taiz) — Yemen.
- [Tbilisi](https://en.wikipedia.org/wiki/Tbilisi) — Georgia, capital.
- [Tel Aviv](https://en.wikipedia.org/wiki/Tel_Aviv) — Israel.
- [Yerevan](https://en.wikipedia.org/wiki/Yerevan) — Armenia, capital.
- [Zarqa](https://en.wikipedia.org/wiki/Zarqa) — Jordan.
- [Çankaya](https://en.wikipedia.org/wiki/Çankaya) — Turkey.

## Europe

### Eastern Europe

- [Bratislava](https://en.wikipedia.org/wiki/Bratislava) — Slovakia, capital.
- [Brno](https://en.wikipedia.org/wiki/Brno) — Czechia.
- [Bucharest](https://en.wikipedia.org/wiki/Bucharest) — Romania, capital.
- [Budapest](https://en.wikipedia.org/wiki/Budapest) — Hungary, capital.
- [Chelyabinsk](https://en.wikipedia.org/wiki/Chelyabinsk) — Russia.
- [Chisinau](https://en.wikipedia.org/wiki/Chisinau) — Moldova, capital.
- [Cluj-Napoca](https://en.wikipedia.org/wiki/Cluj-Napoca) — Romania.
- [Dnipro](https://en.wikipedia.org/wiki/Dnipro) — Ukraine.
- [Donetsk](https://en.wikipedia.org/wiki/Donetsk) — Ukraine.
- [Gdańsk](https://en.wikipedia.org/wiki/Gdańsk) — Pomerania, Poland.
- [Kazan](https://en.wikipedia.org/wiki/Kazan) — Russia.
- [Kharkiv](https://en.wikipedia.org/wiki/Kharkiv) — Ukraine.
- [Kraków](https://en.wikipedia.org/wiki/Kraków) — Lesser Poland, Poland.
- [Krasnodar](https://en.wikipedia.org/wiki/Krasnodar) — Russia.
- [Krasnoyarsk](https://en.wikipedia.org/wiki/Krasnoyarsk) — Russia.
- [Kyiv](https://en.wikipedia.org/wiki/Kyiv) — Ukraine, capital.
- [Lviv](https://en.wikipedia.org/wiki/Lviv) — Ukraine.
- [Minsk](https://en.wikipedia.org/wiki/Minsk) — Belarus, capital.
- [Moscow](https://en.wikipedia.org/wiki/Moscow) — Russia, capital.
- [Nizhniy Novgorod](https://en.wikipedia.org/wiki/Nizhniy_Novgorod) — Russia.
- [Nizhny Novgorod](https://en.wikipedia.org/wiki/Nizhny_Novgorod) — Russia.
- [Novosibirsk](https://en.wikipedia.org/wiki/Novosibirsk) — Russia.
- [Odesa](https://en.wikipedia.org/wiki/Odesa) — Ukraine.
- [Omsk](https://en.wikipedia.org/wiki/Omsk) — Russia.
- [Perm](https://en.wikipedia.org/wiki/Perm) — Russia.
- [Pest](https://en.wikipedia.org/wiki/Pest) — Hungary.
- [Plovdiv](https://en.wikipedia.org/wiki/Plovdiv) — Bulgaria.
- [Prague](https://en.wikipedia.org/wiki/Prague) — Czechia, capital.
- [Rostov-on-Don](https://en.wikipedia.org/wiki/Rostov-on-Don) — Russia.
- [Saint Petersburg](https://en.wikipedia.org/wiki/Saint_Petersburg) — Russia.
- [Samara](https://en.wikipedia.org/wiki/Samara) — Russia.
- [Saratov](https://en.wikipedia.org/wiki/Saratov) — Russia.
- [Sofia](https://en.wikipedia.org/wiki/Sofia) — Bulgaria, capital.
- [Tolyatti](https://en.wikipedia.org/wiki/Tolyatti) — Russia.
- [Tyumen](https://en.wikipedia.org/wiki/Tyumen) — Russia.
- [Ufa](https://en.wikipedia.org/wiki/Ufa) — Russia.
- [Vladivostok](https://en.wikipedia.org/wiki/Vladivostok) — Russia.
- [Volgograd](https://en.wikipedia.org/wiki/Volgograd) — Russia.
- [Voronezh](https://en.wikipedia.org/wiki/Voronezh) — Russia.
- [Warsaw](https://en.wikipedia.org/wiki/Warsaw) — Poland, capital.
- [Wrocław](https://en.wikipedia.org/wiki/Wrocław) — Lower Silesia, Poland.
- [Yekaterinburg](https://en.wikipedia.org/wiki/Yekaterinburg) — Russia.
- [Zaporizhzhya](https://en.wikipedia.org/wiki/Zaporizhzhya) — Ukraine.

### Northern Europe

- [Aarhus](https://en.wikipedia.org/wiki/Aarhus) — Denmark.
- [Belfast](https://en.wikipedia.org/wiki/Belfast) — Northern Ireland, United
  Kingdom.
- [Bergen](https://en.wikipedia.org/wiki/Bergen) — Norway.
- [Birmingham](https://en.wikipedia.org/wiki/Birmingham) — England, United
  Kingdom.
- [Bristol](https://en.wikipedia.org/wiki/Bristol) — England, United Kingdom.
- [Copenhagen](https://en.wikipedia.org/wiki/Copenhagen) — Denmark, capital.
- [Cork](https://en.wikipedia.org/wiki/Cork) — Ireland.
- [Dublin](https://en.wikipedia.org/wiki/Dublin) — Ireland, capital.
- [Edinburgh](https://en.wikipedia.org/wiki/Edinburgh) — Scotland, United
  Kingdom.
- [Glasgow](https://en.wikipedia.org/wiki/Glasgow) — Scotland, United Kingdom.
- [Gothenburg](https://en.wikipedia.org/wiki/Gothenburg) — Sweden.
- [Helsinki](https://en.wikipedia.org/wiki/Helsinki) — Finland, capital.
- [Leeds](https://en.wikipedia.org/wiki/Leeds) — England, United Kingdom.
- [Liverpool](https://en.wikipedia.org/wiki/Liverpool) — England, United
  Kingdom.
- [London](https://en.wikipedia.org/wiki/London) — United Kingdom, capital.
- [Manchester](https://en.wikipedia.org/wiki/Manchester) — England, United
  Kingdom.
- [Newcastle upon Tyne](https://en.wikipedia.org/wiki/Newcastle_upon_Tyne) —
  England, United Kingdom.
- [Nottingham](https://en.wikipedia.org/wiki/Nottingham) — England, United
  Kingdom.
- [Oslo](https://en.wikipedia.org/wiki/Oslo) — Norway, capital.
- [Reykjavik](https://en.wikipedia.org/wiki/Reykjavik) — Iceland, capital.
- [Riga](https://en.wikipedia.org/wiki/Riga) — Latvia, capital.
- [Sheffield](https://en.wikipedia.org/wiki/Sheffield) — England, United
  Kingdom.
- [Southampton](https://en.wikipedia.org/wiki/Southampton) — England, United
  Kingdom.
- [Stockholm](https://en.wikipedia.org/wiki/Stockholm) — Sweden, capital.
- [Tallinn](https://en.wikipedia.org/wiki/Tallinn) — Estonia, capital.
- [Tampere](https://en.wikipedia.org/wiki/Tampere) — Finland.
- [Vilnius](https://en.wikipedia.org/wiki/Vilnius) — Lithuania, capital.

### Southern Europe

- [Andorra la Vella](https://en.wikipedia.org/wiki/Andorra_la_Vella) — Andorra,
  capital.
- [Athens](https://en.wikipedia.org/wiki/Athens) — Greece, capital.
- [Barcelona](https://en.wikipedia.org/wiki/Barcelona) — Catalonia, Spain.
- [Belgrade](https://en.wikipedia.org/wiki/Belgrade) — Serbia, capital.
- [Bilbao](https://en.wikipedia.org/wiki/Bilbao) — Basque Country, Spain.
- [Bologna](https://en.wikipedia.org/wiki/Bologna) — Emilia-Romagna, Italy.
- [Florence](https://en.wikipedia.org/wiki/Florence) — Tuscany, Italy.
- [Genoa](https://en.wikipedia.org/wiki/Genoa) — Liguria, Italy.
- [Lisbon](https://en.wikipedia.org/wiki/Lisbon) — Portugal, capital.
- [Ljubljana](https://en.wikipedia.org/wiki/Ljubljana) — Slovenia, capital.
- [Madrid](https://en.wikipedia.org/wiki/Madrid) — Spain, capital.
- [Milan](https://en.wikipedia.org/wiki/Milan) — Lombardy, Italy.
- [Naples](https://en.wikipedia.org/wiki/Naples) — Campania, Italy.
- [Novi Sad](https://en.wikipedia.org/wiki/Novi_Sad) — Serbia.
- [Podgorica](https://en.wikipedia.org/wiki/Podgorica) — Montenegro, capital.
- [Porto](https://en.wikipedia.org/wiki/Porto) — Portugal.
- [Rome](https://en.wikipedia.org/wiki/Rome) — Italy, capital.
- [San Marino](https://en.wikipedia.org/wiki/San_Marino) — San Marino, capital.
- [Sarajevo](https://en.wikipedia.org/wiki/Sarajevo) — Bosnia and Herzegovina,
  capital.
- [Seville](https://en.wikipedia.org/wiki/Seville) — Andalusia, Spain.
- [Skopje](https://en.wikipedia.org/wiki/Skopje) — North Macedonia, capital.
- [Split](https://en.wikipedia.org/wiki/Split) — Croatia.
- [Thessaloniki](https://en.wikipedia.org/wiki/Thessaloniki) — Greece.
- [Tirana](https://en.wikipedia.org/wiki/Tirana) — Albania, capital.
- [Turin](https://en.wikipedia.org/wiki/Turin) — Piedmont, Italy.
- [Valencia](https://en.wikipedia.org/wiki/Valencia) — Valencian Community,
  Spain.
- [Valletta](https://en.wikipedia.org/wiki/Valletta) — Malta, capital.
- [Vatican City](https://en.wikipedia.org/wiki/Vatican_City) — Vatican City,
  capital.
- [Venice](https://en.wikipedia.org/wiki/Venice) — Veneto, Italy.
- [Zagreb](https://en.wikipedia.org/wiki/Zagreb) — Croatia, capital.

### Western Europe

- [Amsterdam](https://en.wikipedia.org/wiki/Amsterdam) — Netherlands, capital.
- [Antwerp](https://en.wikipedia.org/wiki/Antwerp) — Belgium.
- [Berlin](https://en.wikipedia.org/wiki/Berlin) — Germany, capital.
- [Bern](https://en.wikipedia.org/wiki/Bern) — Switzerland, capital.
- [Bordeaux](https://en.wikipedia.org/wiki/Bordeaux) — France.
- [Brussels](https://en.wikipedia.org/wiki/Brussels) — Belgium, capital.
- [Cologne](https://en.wikipedia.org/wiki/Cologne) — Germany.
- [Dresden](https://en.wikipedia.org/wiki/Dresden) — Germany.
- [Düsseldorf](https://en.wikipedia.org/wiki/Düsseldorf) — Germany.
- [Frankfurt](https://en.wikipedia.org/wiki/Frankfurt) — Hessen, Germany.
- [Geneva](https://en.wikipedia.org/wiki/Geneva) — Switzerland.
- [Ghent](https://en.wikipedia.org/wiki/Ghent) — Belgium.
- [Graz](https://en.wikipedia.org/wiki/Graz) — Austria.
- [Hamburg](https://en.wikipedia.org/wiki/Hamburg) — Germany.
- [Köln](https://en.wikipedia.org/wiki/Köln) — Germany.
- [Leipzig](https://en.wikipedia.org/wiki/Leipzig) — Germany.
- [Lille](https://en.wikipedia.org/wiki/Lille) — France.
- [Luxembourg](https://en.wikipedia.org/wiki/Luxembourg) — Luxembourg, capital.
- [Lyon](https://en.wikipedia.org/wiki/Lyon) — France.
- [Marseille](https://en.wikipedia.org/wiki/Marseille) — France.
- [Monaco](https://en.wikipedia.org/wiki/Monaco) — Monaco, capital.
- [Munich](https://en.wikipedia.org/wiki/Munich) — Bavaria, Germany.
- [Nantes](https://en.wikipedia.org/wiki/Nantes) — France.
- [Nice](https://en.wikipedia.org/wiki/Nice) — France.
- [Nuremberg](https://en.wikipedia.org/wiki/Nuremberg) — Bavaria, Germany.
- [Paris](https://en.wikipedia.org/wiki/Paris) — France, capital.
- [Rotterdam](https://en.wikipedia.org/wiki/Rotterdam) — Netherlands.
- [Salzburg](https://en.wikipedia.org/wiki/Salzburg) — Austria.
- [Strasbourg](https://en.wikipedia.org/wiki/Strasbourg) — France.
- [Stuttgart](https://en.wikipedia.org/wiki/Stuttgart) — Germany.
- [The Hague](https://en.wikipedia.org/wiki/The_Hague) — Netherlands.
- [Toulouse](https://en.wikipedia.org/wiki/Toulouse) — France.
- [Vaduz](https://en.wikipedia.org/wiki/Vaduz) — Liechtenstein, capital.
- [Vienna](https://en.wikipedia.org/wiki/Vienna) — Austria, capital.
- [Zurich](https://en.wikipedia.org/wiki/Zurich) — Switzerland.

## North America

### Caribbean

- [Basseterre](https://en.wikipedia.org/wiki/Basseterre) — Saint Kitts and
  Nevis, capital.
- [Bridgetown](https://en.wikipedia.org/wiki/Bridgetown) — Barbados, capital.
- [Castries](https://en.wikipedia.org/wiki/Castries) — Saint Lucia, capital.
- [Havana](https://en.wikipedia.org/wiki/Havana) — Cuba, capital.
- [Kingston](https://en.wikipedia.org/wiki/Kingston) — Jamaica, capital.
- [Kingstown](https://en.wikipedia.org/wiki/Kingstown) — Saint Vincent and the
  Grenadines, capital.
- [Nassau](https://en.wikipedia.org/wiki/Nassau) — Bahamas, capital.
- [Port of Spain](https://en.wikipedia.org/wiki/Port_of_Spain) — Trinidad and
  Tobago, capital.
- [Port-au-Prince](https://en.wikipedia.org/wiki/Port-au-Prince) — Haiti,
  capital.
- [Roseau](https://en.wikipedia.org/wiki/Roseau) — Dominica, capital.
- [Saint George's](https://en.wikipedia.org/wiki/Saint_George's) — Grenada,
  capital.
- [Saint John's](https://en.wikipedia.org/wiki/Saint_John's) — Antigua and
  Barbuda, capital.
- [Santiago de Cuba](https://en.wikipedia.org/wiki/Santiago_de_Cuba) — Cuba.
- [Santiago de los Caballeros](https://en.wikipedia.org/wiki/Santiago_de_los_Caballeros)
  — Dominican Republic.
- [Santo Domingo](https://en.wikipedia.org/wiki/Santo_Domingo) — Dominican
  Republic, capital.
- [Santo Domingo Este](https://en.wikipedia.org/wiki/Santo_Domingo_Este) —
  Dominican Republic.
- [Santo Domingo Oeste](https://en.wikipedia.org/wiki/Santo_Domingo_Oeste) —
  Dominican Republic.

### Central America

- [Aguascalientes](https://en.wikipedia.org/wiki/Aguascalientes) — Mexico.
- [Belmopan](https://en.wikipedia.org/wiki/Belmopan) — Belize, capital.
- [Cancún](https://en.wikipedia.org/wiki/Cancún) — Quintana Roo, Mexico.
- [Chihuahua](https://en.wikipedia.org/wiki/Chihuahua) — Mexico.
- [Ciudad Juárez](https://en.wikipedia.org/wiki/Ciudad_Juárez) — Mexico.
- [Ciudad Nezahualcoyotl](https://en.wikipedia.org/wiki/Ciudad_Nezahualcoyotl) —
  Mexico.
- [Culiacán](https://en.wikipedia.org/wiki/Culiacán) — Mexico.
- [Ecatepec de Morelos](https://en.wikipedia.org/wiki/Ecatepec_de_Morelos) —
  Mexico.
- [Guadalajara](https://en.wikipedia.org/wiki/Guadalajara) — Jalisco, Mexico.
- [Guatemala City](https://en.wikipedia.org/wiki/Guatemala_City) — Guatemala,
  capital.
- [Gustavo Adolfo Madero](https://en.wikipedia.org/wiki/Gustavo_Adolfo_Madero) —
  Mexico.
- [Hermosillo](https://en.wikipedia.org/wiki/Hermosillo) — Mexico.
- [Iztapalapa](https://en.wikipedia.org/wiki/Iztapalapa) — Mexico.
- [León](https://en.wikipedia.org/wiki/León) — Guanajuato, Mexico.
- [León de los Aldama](https://en.wikipedia.org/wiki/León_de_los_Aldama) —
  Mexico.
- [Managua](https://en.wikipedia.org/wiki/Managua) — Nicaragua, capital.
- [Mexicali](https://en.wikipedia.org/wiki/Mexicali) — Mexico.
- [Mexico City](https://en.wikipedia.org/wiki/Mexico_City) — Mexico, capital.
- [Monterrey](https://en.wikipedia.org/wiki/Monterrey) — Nuevo León, Mexico.
- [Morelia](https://en.wikipedia.org/wiki/Morelia) — Mexico.
- [Mérida](https://en.wikipedia.org/wiki/Mérida) — Mexico.
- [Naucalpan de Juárez](https://en.wikipedia.org/wiki/Naucalpan_de_Juárez) —
  Mexico.
- [Panama City](https://en.wikipedia.org/wiki/Panama_City) — Panama, capital.
- [Puebla](https://en.wikipedia.org/wiki/Puebla) — Puebla, Mexico.
- [Saltillo](https://en.wikipedia.org/wiki/Saltillo) — Mexico.
- [San José](https://en.wikipedia.org/wiki/San_José) — Costa Rica, capital.
- [San Luis Potosí](https://en.wikipedia.org/wiki/San_Luis_Potosí) — Mexico.
- [San Pedro Sula](https://en.wikipedia.org/wiki/San_Pedro_Sula) — Honduras.
- [San Salvador](https://en.wikipedia.org/wiki/San_Salvador) — El Salvador,
  capital.
- [Santiago de Querétaro](https://en.wikipedia.org/wiki/Santiago_de_Querétaro) —
  Mexico.
- [Tegucigalpa](https://en.wikipedia.org/wiki/Tegucigalpa) — Honduras, capital.
- [Tijuana](https://en.wikipedia.org/wiki/Tijuana) — Baja California, Mexico.
- [Torreón](https://en.wikipedia.org/wiki/Torreón) — Mexico.
- [Zapopan](https://en.wikipedia.org/wiki/Zapopan) — Mexico.
- [Álvaro Obregón](https://en.wikipedia.org/wiki/Álvaro_Obregón) — Mexico.

### Northern America

- [Anchorage](https://en.wikipedia.org/wiki/Anchorage) — Alaska, United States.
- [Atlanta](https://en.wikipedia.org/wiki/Atlanta) — Georgia, United States.
- [Austin](https://en.wikipedia.org/wiki/Austin) — Texas, United States.
- [Baltimore](https://en.wikipedia.org/wiki/Baltimore) — Maryland, United
  States.
- [Boston](https://en.wikipedia.org/wiki/Boston) — Massachusetts, United States.
- [Brooklyn](https://en.wikipedia.org/wiki/Brooklyn) — New York, United States.
- [Buffalo](https://en.wikipedia.org/wiki/Buffalo) — New York, United States.
- [Calgary](https://en.wikipedia.org/wiki/Calgary) — Alberta, Canada.
- [Charlotte](https://en.wikipedia.org/wiki/Charlotte) — North Carolina, United
  States.
- [Chicago](https://en.wikipedia.org/wiki/Chicago) — Illinois, United States.
- [Cincinnati](https://en.wikipedia.org/wiki/Cincinnati) — Ohio, United States.
- [Cleveland](https://en.wikipedia.org/wiki/Cleveland) — Ohio, United States.
- [Columbus](https://en.wikipedia.org/wiki/Columbus) — Ohio, United States.
- [Dallas](https://en.wikipedia.org/wiki/Dallas) — Texas, United States.
- [Denver](https://en.wikipedia.org/wiki/Denver) — Colorado, United States.
- [Detroit](https://en.wikipedia.org/wiki/Detroit) — Michigan, United States.
- [Edmonton](https://en.wikipedia.org/wiki/Edmonton) — Alberta, Canada.
- [Fort Worth](https://en.wikipedia.org/wiki/Fort_Worth) — Texas, United States.
- [Honolulu](https://en.wikipedia.org/wiki/Honolulu) — Hawaii, United States.
- [Houston](https://en.wikipedia.org/wiki/Houston) — Texas, United States.
- [Indianapolis](https://en.wikipedia.org/wiki/Indianapolis) — Indiana, United
  States.
- [Jacksonville](https://en.wikipedia.org/wiki/Jacksonville) — Florida, United
  States.
- [Kansas City](https://en.wikipedia.org/wiki/Kansas_City) — Missouri, United
  States.
- [Las Vegas](https://en.wikipedia.org/wiki/Las_Vegas) — Nevada, United States.
- [Los Angeles](https://en.wikipedia.org/wiki/Los_Angeles) — California, United
  States.
- [Louisville](https://en.wikipedia.org/wiki/Louisville) — Kentucky, United
  States.
- [Manhattan](https://en.wikipedia.org/wiki/Manhattan) — New York, United
  States.
- [Memphis](https://en.wikipedia.org/wiki/Memphis) — Tennessee, United States.
- [Miami](https://en.wikipedia.org/wiki/Miami) — Florida, United States.
- [Milwaukee](https://en.wikipedia.org/wiki/Milwaukee) — Wisconsin, United
  States.
- [Minneapolis](https://en.wikipedia.org/wiki/Minneapolis) — Minnesota, United
  States.
- [Mississauga](https://en.wikipedia.org/wiki/Mississauga) — Canada.
- [Montreal](https://en.wikipedia.org/wiki/Montreal) — Quebec, Canada.
- [Nashville](https://en.wikipedia.org/wiki/Nashville) — Tennessee, United
  States.
- [New Orleans](https://en.wikipedia.org/wiki/New_Orleans) — Louisiana, United
  States.
- [New York City](https://en.wikipedia.org/wiki/New_York_City) — New York,
  United States.
- [Orlando](https://en.wikipedia.org/wiki/Orlando) — Florida, United States.
- [Ottawa](https://en.wikipedia.org/wiki/Ottawa) — Canada, capital.
- [Philadelphia](https://en.wikipedia.org/wiki/Philadelphia) — Pennsylvania,
  United States.
- [Phoenix](https://en.wikipedia.org/wiki/Phoenix) — Arizona, United States.
- [Pittsburgh](https://en.wikipedia.org/wiki/Pittsburgh) — Pennsylvania, United
  States.
- [Portland](https://en.wikipedia.org/wiki/Portland) — Oregon, United States.
- [Quebec City](https://en.wikipedia.org/wiki/Quebec_City) — Quebec, Canada.
- [Queens](https://en.wikipedia.org/wiki/Queens) — New York, United States.
- [Raleigh](https://en.wikipedia.org/wiki/Raleigh) — North Carolina, United
  States.
- [Sacramento](https://en.wikipedia.org/wiki/Sacramento) — California, United
  States.
- [Salt Lake City](https://en.wikipedia.org/wiki/Salt_Lake_City) — Utah, United
  States.
- [San Antonio](https://en.wikipedia.org/wiki/San_Antonio) — Texas, United
  States.
- [San Diego](https://en.wikipedia.org/wiki/San_Diego) — California, United
  States.
- [San Francisco](https://en.wikipedia.org/wiki/San_Francisco) — California,
  United States.
- [San Jose](https://en.wikipedia.org/wiki/San_Jose) — California, United
  States.
- [Seattle](https://en.wikipedia.org/wiki/Seattle) — Washington, United States.
- [St. Louis](https://en.wikipedia.org/wiki/St._Louis) — Missouri, United
  States.
- [Tampa](https://en.wikipedia.org/wiki/Tampa) — Florida, United States.
- [The Bronx](https://en.wikipedia.org/wiki/The_Bronx) — New York, United
  States.
- [Toronto](https://en.wikipedia.org/wiki/Toronto) — Ontario, Canada.
- [Tucson](https://en.wikipedia.org/wiki/Tucson) — Arizona, United States.
- [Vancouver](https://en.wikipedia.org/wiki/Vancouver) — British Columbia,
  Canada.
- [Washington](https://en.wikipedia.org/wiki/Washington) — United States.
- [Washington, D.C.](https://en.wikipedia.org/wiki/Washington,_D.C.) — United
  States, capital.
- [Winnipeg](https://en.wikipedia.org/wiki/Winnipeg) — Manitoba, Canada.

## Oceania

### Australia and New Zealand

- [Adelaide](https://en.wikipedia.org/wiki/Adelaide) — South Australia,
  Australia.
- [Auckland](https://en.wikipedia.org/wiki/Auckland) — New Zealand.
- [Brisbane](https://en.wikipedia.org/wiki/Brisbane) — Queensland, Australia.
- [Canberra](https://en.wikipedia.org/wiki/Canberra) — Australia, capital.
- [Christchurch](https://en.wikipedia.org/wiki/Christchurch) — New Zealand.
- [Gold Coast](https://en.wikipedia.org/wiki/Gold_Coast) — Queensland,
  Australia.
- [Melbourne](https://en.wikipedia.org/wiki/Melbourne) — Victoria, Australia.
- [Perth](https://en.wikipedia.org/wiki/Perth) — Western Australia, Australia.
- [Sydney](https://en.wikipedia.org/wiki/Sydney) — New South Wales, Australia.
- [Wellington](https://en.wikipedia.org/wiki/Wellington) — New Zealand, capital.

### Melanesia

- [Honiara](https://en.wikipedia.org/wiki/Honiara) — Solomon Islands, capital.
- [Port Moresby](https://en.wikipedia.org/wiki/Port_Moresby) — Papua New Guinea,
  capital.
- [Port Vila](https://en.wikipedia.org/wiki/Port_Vila) — Vanuatu, capital.
- [Suva](https://en.wikipedia.org/wiki/Suva) — Fiji, capital.

### Micronesia

- [Majuro](https://en.wikipedia.org/wiki/Majuro) — Marshall Islands, capital.
- [Ngerulmud](https://en.wikipedia.org/wiki/Ngerulmud) — Palau, capital.
- [Palikir](https://en.wikipedia.org/wiki/Palikir) — Micronesia, capital.
- [South Tarawa](https://en.wikipedia.org/wiki/South_Tarawa) — Kiribati,
  capital.
- [Yaren](https://en.wikipedia.org/wiki/Yaren) — Nauru, capital.

### Polynesia

- [Apia](https://en.wikipedia.org/wiki/Apia) — Samoa, capital.
- [Funafuti](https://en.wikipedia.org/wiki/Funafuti) — Tuvalu, capital.
- [Nukuʻalofa](https://en.wikipedia.org/wiki/Nukuʻalofa) — Tonga, capital.

## South America

### South America

- [Arequipa](https://en.wikipedia.org/wiki/Arequipa) — Arequipa, Peru.
- [Asunción](https://en.wikipedia.org/wiki/Asunción) — Paraguay, capital.
- [Barquisimeto](https://en.wikipedia.org/wiki/Barquisimeto) — Venezuela.
- [Barranquilla](https://en.wikipedia.org/wiki/Barranquilla) — Atlántico,
  Colombia.
- [Belo Horizonte](https://en.wikipedia.org/wiki/Belo_Horizonte) — Minas Gerais,
  Brazil.
- [Belém](https://en.wikipedia.org/wiki/Belém) — Brazil.
- [Bogotá](https://en.wikipedia.org/wiki/Bogotá) — Colombia, capital.
- [Brasília](https://en.wikipedia.org/wiki/Brasília) — Brazil, capital.
- [Buenos Aires](https://en.wikipedia.org/wiki/Buenos_Aires) — Argentina,
  capital.
- [Cali](https://en.wikipedia.org/wiki/Cali) — Valle del Cauca, Colombia.
- [Callao](https://en.wikipedia.org/wiki/Callao) — Peru.
- [Campinas](https://en.wikipedia.org/wiki/Campinas) — Brazil.
- [Campo Grande](https://en.wikipedia.org/wiki/Campo_Grande) — Brazil.
- [Caracas](https://en.wikipedia.org/wiki/Caracas) — Venezuela, capital.
- [Cartagena](https://en.wikipedia.org/wiki/Cartagena) — Bolívar, Colombia.
- [Ciudad Guayana](https://en.wikipedia.org/wiki/Ciudad_Guayana) — Venezuela.
- [Cochabamba](https://en.wikipedia.org/wiki/Cochabamba) — Cochabamba, Bolivia.
- [Concepción](https://en.wikipedia.org/wiki/Concepción) — Biobío, Chile.
- [Cuenca](https://en.wikipedia.org/wiki/Cuenca) — Azuay, Ecuador.
- [Curitiba](https://en.wikipedia.org/wiki/Curitiba) — Paraná, Brazil.
- [Cusco](https://en.wikipedia.org/wiki/Cusco) — Cusco, Peru.
- [Córdoba](https://en.wikipedia.org/wiki/Córdoba) — Córdoba, Argentina.
- [Cúcuta](https://en.wikipedia.org/wiki/Cúcuta) — Colombia.
- [Duque de Caxias](https://en.wikipedia.org/wiki/Duque_de_Caxias) — Brazil.
- [El Alto](https://en.wikipedia.org/wiki/El_Alto) — Bolivia.
- [Fortaleza](https://en.wikipedia.org/wiki/Fortaleza) — Ceará, Brazil.
- [Georgetown](https://en.wikipedia.org/wiki/Georgetown) — Guyana, capital.
- [Goiânia](https://en.wikipedia.org/wiki/Goiânia) — Brazil.
- [Guarulhos](https://en.wikipedia.org/wiki/Guarulhos) — Brazil.
- [Guayaquil](https://en.wikipedia.org/wiki/Guayaquil) — Guayas, Ecuador.
- [João Pessoa](https://en.wikipedia.org/wiki/João_Pessoa) — Brazil.
- [Kennedy](https://en.wikipedia.org/wiki/Kennedy) — Colombia.
- [La Paz](https://en.wikipedia.org/wiki/La_Paz) — Bolivia.
- [Lima](https://en.wikipedia.org/wiki/Lima) — Peru, capital.
- [Maceió](https://en.wikipedia.org/wiki/Maceió) — Brazil.
- [Manaus](https://en.wikipedia.org/wiki/Manaus) — Amazonas, Brazil.
- [Maracaibo](https://en.wikipedia.org/wiki/Maracaibo) — Zulia, Venezuela.
- [Medellín](https://en.wikipedia.org/wiki/Medellín) — Antioquia, Colombia.
- [Mendoza](https://en.wikipedia.org/wiki/Mendoza) — Mendoza, Argentina.
- [Montevideo](https://en.wikipedia.org/wiki/Montevideo) — Uruguay, capital.
- [Natal](https://en.wikipedia.org/wiki/Natal) — Brazil.
- [Nova Iguaçu](https://en.wikipedia.org/wiki/Nova_Iguaçu) — Brazil.
- [Osasco](https://en.wikipedia.org/wiki/Osasco) — Brazil.
- [Paramaribo](https://en.wikipedia.org/wiki/Paramaribo) — Suriname, capital.
- [Porto Alegre](https://en.wikipedia.org/wiki/Porto_Alegre) — Rio Grande do
  Sul, Brazil.
- [Quito](https://en.wikipedia.org/wiki/Quito) — Ecuador, capital.
- [Recife](https://en.wikipedia.org/wiki/Recife) — Pernambuco, Brazil.
- [Ribeirão Preto](https://en.wikipedia.org/wiki/Ribeirão_Preto) — Brazil.
- [Rio de Janeiro](https://en.wikipedia.org/wiki/Rio_de_Janeiro) — Rio de
  Janeiro, Brazil.
- [Rosario](https://en.wikipedia.org/wiki/Rosario) — Santa Fe, Argentina.
- [Salvador](https://en.wikipedia.org/wiki/Salvador) — Bahia, Brazil.
- [Santa Cruz de la Sierra](https://en.wikipedia.org/wiki/Santa_Cruz_de_la_Sierra)
  — Santa Cruz, Bolivia.
- [Santiago](https://en.wikipedia.org/wiki/Santiago) — Chile, capital.
- [Sorocaba](https://en.wikipedia.org/wiki/Sorocaba) — Brazil.
- [Sucre](https://en.wikipedia.org/wiki/Sucre) — Bolivia, capital.
- [São Bernardo do Campo](https://en.wikipedia.org/wiki/São_Bernardo_do_Campo) —
  Brazil.
- [São José dos Campos](https://en.wikipedia.org/wiki/São_José_dos_Campos) —
  Brazil.
- [São Luís](https://en.wikipedia.org/wiki/São_Luís) — Brazil.
- [São Paulo](https://en.wikipedia.org/wiki/São_Paulo) — São Paulo, Brazil.
- [Teresina](https://en.wikipedia.org/wiki/Teresina) — Brazil.
- [Trujillo](https://en.wikipedia.org/wiki/Trujillo) — La Libertad, Peru.
- [Uberlândia](https://en.wikipedia.org/wiki/Uberlândia) — Brazil.
- [Valencia](https://en.wikipedia.org/wiki/Valencia) — Carabobo, Venezuela.
- [Viña del Mar](https://en.wikipedia.org/wiki/Viña_del_Mar) — Valparaíso,
  Chile.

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

- `packages/data/countries.csv` — country, capital, continent, region
- `packages/data/cities.csv` — the city corpus; slugs are stable identifiers
- `packages/data/provinces_states.csv` — first-level administrative divisions;
  incorporates data from the
  [Countries States Cities Database](https://github.com/dr5hn/countries-states-cities-database),
  used under the
  [ODC Open Database License (ODbL-1.0)](https://github.com/dr5hn/countries-states-cities-database/blob/master/LICENSE)
  at upstream commit `67ca9cb2f4fbf6d78f632bc3f2a11e3847d3133c`
- City population ranking beyond the curated capitals and majors uses the
  [GeoNames](https://www.geonames.org/) geographical database, licensed
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Pixel-art scenes are original works generated by the pipeline in
  `packages/assets/arts/` — no third-party artwork

## About

Awesome Cities is maintained by [@hieudoanm](https://github.com/hieudoanm). The
README is a generated artifact — edit the CSVs or
`packages/data/export_readme.py` and regenerate. MIT licensed.
