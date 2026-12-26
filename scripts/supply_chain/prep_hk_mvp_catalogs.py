#!/usr/bin/env python3
"""Prep entities / competitors / player overrides for HK supply-chain MVP hubs.

China-major-market rule: if a hub’s major market is China (or HK/Asia), stage
players and rivals prefer CN / HK / regional listings — not US-company dumps.
Dual-listed names prefer .HK. Does not call FMP.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts.build_supply_chain_mega_seeds import traditionalize  # noqa: E402

DATA = ROOT / "scripts" / "supply_chain" / "data"
ENT_PATH = DATA / "sc_entities.json"
COMP_PATH = DATA / "sc_competitors.json"
OVERRIDE_PATH = DATA / "sc_player_overrides.json"
PLAYERS_PATH = DATA / "sc_players.json"

# Short Traditional Chinese brands; never Simplified.
ENTITIES: dict[str, dict[str, str]] = {
    # MVP hubs
    "0700.HK": {"name_en": "Tencent", "name_zh": "騰訊", "exchange": "HKEX"},
    "9988.HK": {"name_en": "Alibaba", "name_zh": "阿里巴巴", "exchange": "HKEX"},
    "3690.HK": {"name_en": "Meituan", "name_zh": "美團", "exchange": "HKEX"},
    "1810.HK": {"name_en": "Xiaomi", "name_zh": "小米", "exchange": "HKEX"},
    "1211.HK": {"name_en": "BYD", "name_zh": "比亞迪", "exchange": "HKEX"},
    "0941.HK": {"name_en": "China Mobile", "name_zh": "中國移動", "exchange": "HKEX"},
    "0005.HK": {"name_en": "HSBC", "name_zh": "滙豐", "exchange": "HKEX"},
    "2318.HK": {"name_en": "Ping An", "name_zh": "中國平安", "exchange": "HKEX"},
    "0388.HK": {"name_en": "HKEX", "name_zh": "港交所", "exchange": "HKEX"},
    "0883.HK": {"name_en": "CNOOC", "name_zh": "中海油", "exchange": "HKEX"},
    "1299.HK": {"name_en": "AIA", "name_zh": "友邦", "exchange": "HKEX"},
    "0386.HK": {"name_en": "Sinopec", "name_zh": "中石化", "exchange": "HKEX"},
    # Internet / content / cloud
    "9618.HK": {"name_en": "JD.com", "name_zh": "京東", "exchange": "HKEX"},
    "9888.HK": {"name_en": "Baidu", "name_zh": "百度", "exchange": "HKEX"},
    "9999.HK": {"name_en": "NetEase", "name_zh": "網易", "exchange": "HKEX"},
    "1024.HK": {"name_en": "Kuaishou", "name_zh": "快手", "exchange": "HKEX"},
    "9626.HK": {"name_en": "Bilibili", "name_zh": "嗶哩嗶哩", "exchange": "HKEX"},
    "3888.HK": {"name_en": "Kingsoft", "name_zh": "金山軟件", "exchange": "HKEX"},
    "9698.HK": {"name_en": "GDS", "name_zh": "萬國數據", "exchange": "HKEX"},
    "0772.HK": {"name_en": "China Literature", "name_zh": "閱文集團", "exchange": "HKEX"},
    "9899.HK": {"name_en": "Cloud Music", "name_zh": "雲音樂", "exchange": "HKEX"},
    "6618.HK": {"name_en": "JD Health", "name_zh": "京東健康", "exchange": "HKEX"},
    # Telco / devices
    "0762.HK": {"name_en": "China Unicom", "name_zh": "中國聯通", "exchange": "HKEX"},
    "0728.HK": {"name_en": "China Telecom", "name_zh": "中國電信", "exchange": "HKEX"},
    "0788.HK": {"name_en": "China Tower", "name_zh": "中國鐵塔", "exchange": "HKEX"},
    "0763.HK": {"name_en": "ZTE", "name_zh": "中興通訊", "exchange": "HKEX"},
    "2342.HK": {"name_en": "Comba", "name_zh": "京信通信", "exchange": "HKEX"},
    "0992.HK": {"name_en": "Lenovo", "name_zh": "聯想", "exchange": "HKEX"},
    "2018.HK": {"name_en": "AAC Technologies", "name_zh": "瑞聲科技", "exchange": "HKEX"},
    "2038.HK": {"name_en": "FIH Mobile", "name_zh": "富智康", "exchange": "HKEX"},
    "3296.HK": {"name_en": "Huaqin", "name_zh": "華勤技術", "exchange": "HKEX"},
    "2382.HK": {"name_en": "Sunny Optical", "name_zh": "舜宇光學", "exchange": "HKEX"},
    "1478.HK": {"name_en": "Q Technology", "name_zh": "丘鈦科技", "exchange": "HKEX"},
    "0981.HK": {"name_en": "SMIC", "name_zh": "中芯國際", "exchange": "HKEX"},
    "1347.HK": {"name_en": "Hua Hong", "name_zh": "華虹半導體", "exchange": "HKEX"},
    "0522.HK": {"name_en": "ASMPT", "name_zh": "ASMPT", "exchange": "HKEX"},
    "1070.HK": {"name_en": "TCL Electronics", "name_zh": "TCL電子", "exchange": "HKEX"},
    "1378.HK": {"name_en": "China Hongqiao", "name_zh": "中國宏橋", "exchange": "HKEX"},
    "6869.HK": {"name_en": "YOFC", "name_zh": "長飛光纖", "exchange": "HKEX"},
    "0148.HK": {"name_en": "Kingboard Holdings", "name_zh": "建滔集團", "exchange": "HKEX"},
    "0189.HK": {"name_en": "Dongyue Group", "name_zh": "東岳集團", "exchange": "HKEX"},
    "1866.HK": {"name_en": "China XLX Fertiliser", "name_zh": "中國心連心化肥", "exchange": "HKEX"},
    # 0135 Kunlun / 1772 Ganfeng kept out of refining — affiliate / wrong-role (Bugbot #261).
    # Auto / battery
    "2015.HK": {"name_en": "Li Auto", "name_zh": "理想汽車", "exchange": "HKEX"},
    "9868.HK": {"name_en": "XPeng", "name_zh": "小鵬", "exchange": "HKEX"},
    "9866.HK": {"name_en": "NIO", "name_zh": "蔚來", "exchange": "HKEX"},
    "0175.HK": {"name_en": "Geely", "name_zh": "吉利汽車", "exchange": "HKEX"},
    "2333.HK": {"name_en": "Great Wall Motor", "name_zh": "長城汽車", "exchange": "HKEX"},
    "2238.HK": {"name_en": "GAC", "name_zh": "廣汽集團", "exchange": "HKEX"},
    "1114.HK": {"name_en": "Brilliance", "name_zh": "華晨中國", "exchange": "HKEX"},
    "1316.HK": {"name_en": "Nexteer", "name_zh": "耐世特", "exchange": "HKEX"},
    "1958.HK": {"name_en": "BAIC Motor", "name_zh": "北京汽車", "exchange": "HKEX"},
    "9863.HK": {"name_en": "Leapmotor", "name_zh": "零跑汽車", "exchange": "HKEX"},
    "3750.HK": {"name_en": "CATL", "name_zh": "寧德時代", "exchange": "HKEX"},
    "3800.HK": {"name_en": "GCL Technology", "name_zh": "協鑫科技", "exchange": "HKEX"},
    # Logistics / brands
    "2057.HK": {"name_en": "ZTO Express", "name_zh": "中通快遞", "exchange": "HKEX"},
    "1519.HK": {"name_en": "J&T Express", "name_zh": "極兔速遞", "exchange": "HKEX"},
    "2618.HK": {"name_en": "JD Logistics", "name_zh": "京東物流", "exchange": "HKEX"},
    "0636.HK": {"name_en": "KLN", "name_zh": "嘉里物流", "exchange": "HKEX"},
    "1055.HK": {"name_en": "China Southern Airlines", "name_zh": "中國南航", "exchange": "HKEX"},
    "2689.HK": {"name_en": "Nine Dragons Paper", "name_zh": "玖龍紙業", "exchange": "HKEX"},
    "2314.HK": {"name_en": "Lee & Man Paper", "name_zh": "理文造紙", "exchange": "HKEX"},
    "1812.HK": {"name_en": "Chenming Paper", "name_zh": "晨鳴紙業", "exchange": "HKEX"},
    "0316.HK": {"name_en": "OOIL", "name_zh": "東方海外", "exchange": "HKEX"},
    "1308.HK": {"name_en": "SITC", "name_zh": "海豐國際", "exchange": "HKEX"},
    "0144.HK": {"name_en": "CMPort", "name_zh": "招商港口", "exchange": "HKEX"},
    "1919.HK": {"name_en": "COSCO Shipping Holdings", "name_zh": "中遠海控", "exchange": "HKEX"},
    "BS6.SI": {"name_en": "Yangzijiang Shipbuilding", "name_zh": "揚子江船業", "exchange": "SGX"},
    "6198.HK": {"name_en": "Qingdao Port", "name_zh": "青島港", "exchange": "HKEX"},
    # Prefer HK dual listing for CSSC Offshore & Marine (COMEC / 中船防務).
    "0317.HK": {"name_en": "COMEC", "name_zh": "中船防務", "exchange": "HKEX"},
    "600150.SS": {"name_en": "CSSC", "name_zh": "中國船舶", "exchange": "SSE"},
    "2880.HK": {"name_en": "Liaoning Port", "name_zh": "遼寧港口", "exchange": "HKEX"},
    "1199.HK": {"name_en": "COSCO Shipping Ports", "name_zh": "中遠海運港口", "exchange": "HKEX"},
    "3369.HK": {"name_en": "Qinhuangdao Port", "name_zh": "秦港股份", "exchange": "HKEX"},
    "600320.SS": {"name_en": "ZPMC", "name_zh": "振華重工", "exchange": "SSE"},
    "2343.HK": {"name_en": "Pacific Basin", "name_zh": "太平洋航運", "exchange": "HKEX"},
    "1186.HK": {"name_en": "CRCC", "name_zh": "中國鐵建", "exchange": "HKEX"},
    "2603.TW": {"name_en": "Evergreen Marine", "name_zh": "長榮海運", "exchange": "TWSE"},
    "2510.HK": {"name_en": "T.S. Lines", "name_zh": "德翔海運", "exchange": "HKEX"},
    "1138.HK": {"name_en": "COSCO Shipping Energy", "name_zh": "中遠海能", "exchange": "HKEX"},
    "2020.HK": {"name_en": "ANTA", "name_zh": "安踏", "exchange": "HKEX"},
    "2331.HK": {"name_en": "Li Ning", "name_zh": "李寧", "exchange": "HKEX"},
    "2319.HK": {"name_en": "Mengniu", "name_zh": "蒙牛", "exchange": "HKEX"},
    "1044.HK": {"name_en": "Hengan", "name_zh": "恒安國際", "exchange": "HKEX"},
    # Banks / insurance / brokers
    "1398.HK": {"name_en": "ICBC", "name_zh": "工商銀行", "exchange": "HKEX"},
    "0939.HK": {"name_en": "CCB", "name_zh": "建設銀行", "exchange": "HKEX"},
    "3988.HK": {"name_en": "Bank of China", "name_zh": "中國銀行", "exchange": "HKEX"},
    "1288.HK": {"name_en": "ABC", "name_zh": "農業銀行", "exchange": "HKEX"},
    "2388.HK": {"name_en": "BOCHK", "name_zh": "中銀香港", "exchange": "HKEX"},
    "2888.HK": {"name_en": "Standard Chartered", "name_zh": "渣打集團", "exchange": "HKEX"},
    "0023.HK": {"name_en": "Bank of East Asia", "name_zh": "東亞銀行", "exchange": "HKEX"},
    # Batch 1 mega banks (≥HKD 100B) not already above
    "3968.HK": {"name_en": "CMB", "name_zh": "招商銀行", "exchange": "HKEX"},
    "3328.HK": {"name_en": "Bank of Communications", "name_zh": "交通銀行", "exchange": "HKEX"},
    "1658.HK": {"name_en": "PSBC", "name_zh": "郵儲銀行", "exchange": "HKEX"},
    "0998.HK": {"name_en": "China CITIC Bank", "name_zh": "中信銀行", "exchange": "HKEX"},
    "6818.HK": {"name_en": "China Everbright Bank", "name_zh": "中國光大銀行", "exchange": "HKEX"},
    "1988.HK": {"name_en": "China Minsheng Bank", "name_zh": "民生銀行", "exchange": "HKEX"},
    "2628.HK": {"name_en": "China Life", "name_zh": "中國人壽", "exchange": "HKEX"},
    "2328.HK": {"name_en": "PICC P&C", "name_zh": "人保財險", "exchange": "HKEX"},
    "1339.HK": {"name_en": "PICC Group", "name_zh": "中國人保", "exchange": "HKEX"},
    "0966.HK": {"name_en": "China Taiping", "name_zh": "中國太平", "exchange": "HKEX"},
    "2601.HK": {"name_en": "CPIC", "name_zh": "中國太保", "exchange": "HKEX"},
    "2378.HK": {"name_en": "Prudential", "name_zh": "保誠", "exchange": "HKEX"},
    "1508.HK": {"name_en": "China Re", "name_zh": "中國再保險", "exchange": "HKEX"},
    "6060.HK": {"name_en": "ZhongAn", "name_zh": "眾安在線", "exchange": "HKEX"},
    "1833.HK": {"name_en": "Ping An Good Doctor", "name_zh": "平安好醫生", "exchange": "HKEX"},
    "6030.HK": {"name_en": "CITIC Securities", "name_zh": "中信證券", "exchange": "HKEX"},
    "6886.HK": {"name_en": "Huatai Securities", "name_zh": "華泰證券", "exchange": "HKEX"},
    "3908.HK": {"name_en": "CICC", "name_zh": "中金公司", "exchange": "HKEX"},
    "1788.HK": {"name_en": "Guotai Junan Intl", "name_zh": "國泰君安國際", "exchange": "HKEX"},
    "1093.HK": {"name_en": "CSPC", "name_zh": "石藥集團", "exchange": "HKEX"},
    "1177.HK": {"name_en": "Sino Biopharm", "name_zh": "中國生物製藥", "exchange": "HKEX"},
    # Energy
    "0857.HK": {"name_en": "PetroChina", "name_zh": "中國石油", "exchange": "HKEX"},
    "2883.HK": {"name_en": "COSL", "name_zh": "中海油服", "exchange": "HKEX"},
    "3337.HK": {"name_en": "Anton Oilfield", "name_zh": "安東油田", "exchange": "HKEX"},
    "1033.HK": {"name_en": "Sinopec Oilfield Service", "name_zh": "中石化油服", "exchange": "HKEX"},
    "0338.HK": {"name_en": "Shanghai Petrochemical", "name_zh": "上海石化", "exchange": "HKEX"},
    "1088.HK": {"name_en": "China Shenhua", "name_zh": "中國神華", "exchange": "HKEX"},
    "1898.HK": {"name_en": "China Coal", "name_zh": "中煤能源", "exchange": "HKEX"},
    "1171.HK": {"name_en": "Yankuang Energy", "name_zh": "兗礦能源", "exchange": "HKEX"},
    "2688.HK": {"name_en": "ENN Energy", "name_zh": "新奧能源", "exchange": "HKEX"},
    "1193.HK": {"name_en": "CR Gas", "name_zh": "華潤燃氣", "exchange": "HKEX"},
    "0384.HK": {"name_en": "China Gas", "name_zh": "中國燃氣", "exchange": "HKEX"},
    "0135.HK": {"name_en": "Kunlun Energy", "name_zh": "昆侖能源", "exchange": "HKEX"},
    # Batch 5o — city-gas meters / network equipment peer
    "3393.HK": {"name_en": "Wasion", "name_zh": "威勝控股", "exchange": "HKEX"},
    "2899.HK": {"name_en": "Zijin Mining", "name_zh": "紫金礦業", "exchange": "HKEX"},
    # Regional non-HK (allowed when they supply/compete in CN market)
    "688036.SS": {"name_en": "Transsion", "name_zh": "傳音控股", "exchange": "SSE"},
    "002475.SZ": {"name_en": "Luxshare", "name_zh": "立訊精密", "exchange": "SZSE"},
    "005930.KS": {"name_en": "Samsung Electronics", "name_zh": "三星電子", "exchange": "KRX"},
    "2317.TW": {"name_en": "Hon Hai", "name_zh": "鴻海", "exchange": "TWSE"},
    "4938.TW": {"name_en": "Pegatron", "name_zh": "和碩", "exchange": "TWSE"},
    "TSM": {"name_en": "TSMC", "name_zh": "台積電", "exchange": "NYSE"},
    "PDD": {"name_en": "PDD", "name_zh": "拼多多", "exchange": "NASDAQ"},
    "TSLA": {"name_en": "Tesla", "name_zh": "特斯拉", "exchange": "NASDAQ"},
    "AAPL": {"name_en": "Apple", "name_zh": "蘋果", "exchange": "NASDAQ"},
    "ICE": {"name_en": "ICE", "name_zh": "洲際交易所", "exchange": "NYSE"},
    "CME": {"name_en": "CME", "name_zh": "芝商所", "exchange": "NASDAQ"},
    "1698.HK": {"name_en": "TME", "name_zh": "騰訊音樂", "exchange": "HKEX"},
    "0425.HK": {"name_en": "Minth", "name_zh": "敏實集團", "exchange": "HKEX"},
    "0868.HK": {"name_en": "Xinyi Glass", "name_zh": "信義玻璃", "exchange": "HKEX"},
    "0179.HK": {"name_en": "Johnson Electric", "name_zh": "德昌電機", "exchange": "HKEX"},
    "1585.HK": {"name_en": "Yadea", "name_zh": "雅迪", "exchange": "HKEX"},
    "0819.HK": {"name_en": "Tianneng Power", "name_zh": "天能動力", "exchange": "HKEX"},
    "2188.HK": {"name_en": "China Titans Energy", "name_zh": "中國泰坦能源", "exchange": "HKEX"},
    "0934.HK": {"name_en": "Sinopec Kantons", "name_zh": "中石化冠德", "exchange": "HKEX"},
    "1060.HK": {"name_en": "Ali Pictures", "name_zh": "阿里影業", "exchange": "HKEX"},
    "2799.HK": {"name_en": "China CITIC Financial AMC", "name_zh": "中國中信金融資產", "exchange": "HKEX"},
    "0881.HK": {"name_en": "Zhongsheng", "name_zh": "中升控股", "exchange": "HKEX"},
    "1268.HK": {"name_en": "Meidong Auto", "name_zh": "美東汽車", "exchange": "HKEX"},
    "3669.HK": {"name_en": "Yongda Auto", "name_zh": "永達汽車", "exchange": "HKEX"},
    "1119.HK": {"name_en": "iDreamSky", "name_zh": "創夢天地", "exchange": "HKEX"},
    "9992.HK": {"name_en": "Pop Mart", "name_zh": "泡泡瑪特", "exchange": "HKEX"},
    "1357.HK": {"name_en": "Meitu", "name_zh": "美圖", "exchange": "HKEX"},
    # Batch 3 — internet peers logistics / cloud / games / labels
    "3896.HK": {"name_en": "Kingsoft Cloud", "name_zh": "金山雲", "exchange": "HKEX"},
    "6936.HK": {"name_en": "SF Holding", "name_zh": "順豐控股", "exchange": "HKEX"},
    "0598.HK": {"name_en": "Sinotrans", "name_zh": "中外運", "exchange": "HKEX"},
    "0152.HK": {"name_en": "Shenzhen International", "name_zh": "深圳國際", "exchange": "HKEX"},
    "0777.HK": {"name_en": "NetDragon", "name_zh": "網龍", "exchange": "HKEX"},
    "0799.HK": {"name_en": "IGG", "name_zh": "IGG", "exchange": "HKEX"},
    "UMG": {"name_en": "Universal Music", "name_zh": "環球音樂", "exchange": "EURONEXT"},
    "SONY": {"name_en": "Sony", "name_zh": "索尼", "exchange": "NYSE"},
    "WMG": {"name_en": "Warner Music", "name_zh": "華納音樂", "exchange": "NASDAQ"},
    "SPOT": {"name_en": "Spotify", "name_zh": "Spotify", "exchange": "NYSE"},
    # Batch 4 — insurance / telecom hubs + HK mobile peer
    "6823.HK": {"name_en": "HKT", "name_zh": "香港電訊", "exchange": "HKEX"},
    "0008.HK": {"name_en": "PCCW", "name_zh": "電訊盈科", "exchange": "HKEX"},
    "0315.HK": {"name_en": "SmarTone", "name_zh": "數碼通", "exchange": "HKEX"},
    # Meituan fleet — two-wheel OEM / e-bike batteries / charging gear (not car OEM or city-gas).
    # Batch 5a — property developers + materials / contractors / sales
    "0016.HK": {"name_en": "SHKP", "name_zh": "新鴻基地產", "exchange": "HKEX"},
    "1109.HK": {"name_en": "CR Land", "name_zh": "華潤置地", "exchange": "HKEX"},
    "1113.HK": {"name_en": "CK Asset", "name_zh": "長實集團", "exchange": "HKEX"},
    "1972.HK": {"name_en": "Swire Properties", "name_zh": "太古地產", "exchange": "HKEX"},
    "0688.HK": {"name_en": "COLI", "name_zh": "中國海外發展", "exchange": "HKEX"},
    "0012.HK": {"name_en": "Henderson Land", "name_zh": "恒基地產", "exchange": "HKEX"},
    "0083.HK": {"name_en": "Sino Land", "name_zh": "信和置業", "exchange": "HKEX"},
    "0914.HK": {"name_en": "Conch Cement", "name_zh": "海螺水泥", "exchange": "HKEX"},
    "2009.HK": {"name_en": "BBMG", "name_zh": "金隅集團", "exchange": "HKEX"},
    "1800.HK": {"name_en": "CCCC", "name_zh": "中國交建", "exchange": "HKEX"},
    "3311.HK": {"name_en": "CSCI", "name_zh": "中國建築國際", "exchange": "HKEX"},
    "0390.HK": {"name_en": "China Railway Group", "name_zh": "中國中鐵", "exchange": "HKEX"},
    # Batch 5n — infra EPC hubs + stage peers (1186 already above with ports peers)
    "1618.HK": {"name_en": "MCC", "name_zh": "中國中冶", "exchange": "HKEX"},
    # Construction excavators/cranes H-share — not 0631 Sany Heavy Equipment (mining OEM).
    "6031.HK": {"name_en": "Sany Heavy Industry", "name_zh": "三一重工", "exchange": "HKEX"},
    "3339.HK": {"name_en": "Lonking", "name_zh": "龍工", "exchange": "HKEX"},
    "0323.HK": {"name_en": "Maanshan Iron & Steel", "name_zh": "馬鞍山鋼鐵", "exchange": "HKEX"},
    "0995.HK": {"name_en": "Anhui Expressway", "name_zh": "安徽皖通高速", "exchange": "HKEX"},
    "2423.HK": {"name_en": "KE Holdings", "name_zh": "貝殼", "exchange": "HKEX"},
    "9987.HK": {"name_en": "Yum China", "name_zh": "百勝中國", "exchange": "HKEX"},
    # Batch 5p — restaurant / tea-drink chain hubs + stage peers
    "2097.HK": {"name_en": "Mixue", "name_zh": "蜜雪集團", "exchange": "HKEX"},
    "1364.HK": {"name_en": "Guming", "name_zh": "古茗", "exchange": "HKEX"},
    "0999.HK": {"name_en": "Xiaocaiyuan", "name_zh": "小菜園", "exchange": "HKEX"},
    # Batch 5q — sportswear brands + specialty retail + CM / materials peers
    "1368.HK": {"name_en": "Xtep", "name_zh": "特步", "exchange": "HKEX"},
    "1361.HK": {"name_en": "361 Degrees", "name_zh": "三六一度", "exchange": "HKEX"},
    "6110.HK": {"name_en": "Topsports", "name_zh": "滔搏", "exchange": "HKEX"},
    "2313.HK": {"name_en": "Shenzhou", "name_zh": "申洲國際", "exchange": "HKEX"},
    "2299.HK": {"name_en": "Billion Industrial", "name_zh": "百宏", "exchange": "HKEX"},
    "1440.HK": {"name_en": "Star Shine", "name_zh": "應星控股", "exchange": "HKEX"},
    "0551.HK": {"name_en": "Yue Yuen", "name_zh": "裕元", "exchange": "HKEX"},
    "1836.HK": {"name_en": "Stella", "name_zh": "九興", "exchange": "HKEX"},
    "2232.HK": {"name_en": "Crystal", "name_zh": "晶苑", "exchange": "HKEX"},
    # Batch 5r — Macau casino resorts + aviation passenger peers
    "0027.HK": {"name_en": "Galaxy Entertainment", "name_zh": "銀河娛樂", "exchange": "HKEX"},
    "1928.HK": {"name_en": "Sands China", "name_zh": "金沙中國", "exchange": "HKEX"},
    "2282.HK": {"name_en": "MGM China", "name_zh": "美高梅中國", "exchange": "HKEX"},
    "1128.HK": {"name_en": "Wynn Macau", "name_zh": "永利澳門", "exchange": "HKEX"},
    "0880.HK": {"name_en": "SJM Holdings", "name_zh": "澳博控股", "exchange": "HKEX"},
    "0293.HK": {"name_en": "Cathay Pacific", "name_zh": "國泰航空", "exchange": "HKEX"},
    "0753.HK": {"name_en": "Air China", "name_zh": "中國國航", "exchange": "HKEX"},
    "1055.HK": {"name_en": "China Southern Airlines", "name_zh": "中國南航", "exchange": "HKEX"},
    # Batch 5s — beverage CPG hubs + packaging / duty-free / grocery peers
    "9633.HK": {"name_en": "Nongfu Spring", "name_zh": "農夫山泉", "exchange": "HKEX"},
    "1876.HK": {"name_en": "Budweiser APAC", "name_zh": "百威亞太", "exchange": "HKEX"},
    "0168.HK": {"name_en": "Tsingtao Brewery", "name_zh": "青島啤酒", "exchange": "HKEX"},
    "0291.HK": {"name_en": "CR Beer", "name_zh": "華潤啤酒", "exchange": "HKEX"},
    "0220.HK": {"name_en": "Uni-President China", "name_zh": "統一企業中國", "exchange": "HKEX"},
    # Packaging peer uses live 1812 Chenming (not delisted 0468 Greatview).
    "1880.HK": {"name_en": "CTG Duty Free", "name_zh": "中國中免", "exchange": "HKEX"},
    "6808.HK": {"name_en": "Sun Art", "name_zh": "高鑫零售", "exchange": "HKEX"},
    # Batch 5t — China expressway / toll-road operator hubs
    "0576.HK": {"name_en": "Zhejiang Expressway", "name_zh": "浙江滬杭甬", "exchange": "HKEX"},
    "0548.HK": {"name_en": "Shenzhen Expressway", "name_zh": "深圳高速", "exchange": "HKEX"},
    "0107.HK": {"name_en": "Sichuan Expressway", "name_zh": "四川成渝高速", "exchange": "HKEX"},
    "0177.HK": {"name_en": "Jiangsu Expressway", "name_zh": "江蘇寧滬高速", "exchange": "HKEX"},
    # Batch 5u — China water-utility hubs (regulated water; thin ≥5B tip)
    "0270.HK": {"name_en": "Guangdong Investment", "name_zh": "粵海投資", "exchange": "HKEX"},
    "0371.HK": {"name_en": "BEWG", "name_zh": "北控水務", "exchange": "HKEX"},
    "0855.HK": {"name_en": "China Water Affairs", "name_zh": "中國水務", "exchange": "HKEX"},
    # Batch 5v — China gold-mining hubs + jewellery offtake / mining-equipment peers
    "2259.HK": {"name_en": "Zijin Gold International", "name_zh": "紫金黃金國際", "exchange": "HKEX"},
    "1787.HK": {"name_en": "Shandong Gold", "name_zh": "山東黃金", "exchange": "HKEX"},
    "1818.HK": {"name_en": "Zhaojin Mining", "name_zh": "招金礦業", "exchange": "HKEX"},
    "6693.HK": {"name_en": "Chifeng Jilong", "name_zh": "赤峰黃金", "exchange": "HKEX"},
    "3939.HK": {"name_en": "Wanguo Gold", "name_zh": "萬國黃金集團", "exchange": "HKEX"},
    "0631.HK": {"name_en": "Sany Heavy Equipment", "name_zh": "三一國際", "exchange": "HKEX"},
    "0546.HK": {"name_en": "Fufeng Group", "name_zh": "阜豐集團", "exchange": "HKEX"},
    "1929.HK": {"name_en": "Chow Tai Fook", "name_zh": "周大福", "exchange": "HKEX"},
    "0590.HK": {"name_en": "Luk Fook", "name_zh": "六福集團", "exchange": "HKEX"},
    "0116.HK": {"name_en": "Chow Sang Sang", "name_zh": "周生生", "exchange": "HKEX"},
    # Batch 5w — China / HK passenger-airline hubs + airport / TravelSky peers
    "0670.HK": {"name_en": "China Eastern", "name_zh": "東方航空", "exchange": "HKEX"},
    "0696.HK": {"name_en": "TravelSky", "name_zh": "中國民航信息網絡", "exchange": "HKEX"},
    "0694.HK": {"name_en": "Beijing Capital Airport", "name_zh": "北京首都機場", "exchange": "HKEX"},
    "0357.HK": {"name_en": "Meilan Airport", "name_zh": "美蘭空港", "exchange": "HKEX"},
    # Mainland airport peer (A-share) — not 0152 Shenzhen International (toll/port logistics).
    "600009.SS": {"name_en": "Shanghai Airport", "name_zh": "上海機場", "exchange": "SSE"},
    # Batch 5x — China copper / base-metal mining hubs + electrical offtake peer
    "0358.HK": {"name_en": "Jiangxi Copper", "name_zh": "江西銅業", "exchange": "HKEX"},
    "1208.HK": {"name_en": "MMG", "name_zh": "五礦資源", "exchange": "HKEX"},
    "1258.HK": {"name_en": "China Nonferrous Mining", "name_zh": "中國有色礦業", "exchange": "HKEX"},
    "2362.HK": {"name_en": "Jinchuan International", "name_zh": "金川國際", "exchange": "HKEX"},
    "1888.HK": {"name_en": "Kingboard Laminates", "name_zh": "建滔積層板", "exchange": "HKEX"},
    "2727.HK": {"name_en": "Shanghai Electric", "name_zh": "上海電氣", "exchange": "HKEX"},
    # Batch 5y — China aluminum hubs + glass / auto offtake peers
    "1378.HK": {"name_en": "China Hongqiao", "name_zh": "中國宏橋", "exchange": "HKEX"},
    "2600.HK": {"name_en": "Chalco", "name_zh": "中國鋁業", "exchange": "HKEX"},
    "2610.HK": {"name_en": "Nanshan Aluminium", "name_zh": "南山鋁業國際", "exchange": "HKEX"},
    "0868.HK": {"name_en": "Xinyi Glass", "name_zh": "信義玻璃", "exchange": "HKEX"},
    "3606.HK": {"name_en": "Fuyao Glass", "name_zh": "福耀玻璃", "exchange": "HKEX"},
    "2333.HK": {"name_en": "Great Wall Motor", "name_zh": "長城汽車", "exchange": "HKEX"},
    # Batch 5z — China integrated steel hubs + auto / cement offtake peers
    "0323.HK": {"name_en": "Maanshan Iron & Steel", "name_zh": "馬鞍山鋼鐵", "exchange": "HKEX"},
    "0347.HK": {"name_en": "Angang Steel", "name_zh": "鞍鋼股份", "exchange": "HKEX"},
    "1053.HK": {"name_en": "Chongqing Iron & Steel", "name_zh": "重慶鋼鐵", "exchange": "HKEX"},
    "2238.HK": {"name_en": "GAC Group", "name_zh": "廣汽集團", "exchange": "HKEX"},
    "0914.HK": {"name_en": "Anhui Conch Cement", "name_zh": "海螺水泥", "exchange": "HKEX"},
    # Batch 6a — China cement hubs (0914 also offtake peer above)
    "6655.HK": {"name_en": "Huaxin Cement", "name_zh": "華新建材", "exchange": "HKEX"},
    "2009.HK": {"name_en": "BBMG", "name_zh": "金隅集團", "exchange": "HKEX"},
    "2233.HK": {"name_en": "West China Cement", "name_zh": "中國西部水泥", "exchange": "HKEX"},
    "1313.HK": {"name_en": "CR Building Materials", "name_zh": "華潤建材科技", "exchange": "HKEX"},
    # Batch 6b — China thermal IPP hubs + fuel / equipment / offtake peers
    "0902.HK": {"name_en": "Huaneng Power", "name_zh": "華能國際", "exchange": "HKEX"},
    "0836.HK": {"name_en": "CR Power", "name_zh": "華潤電力", "exchange": "HKEX"},
    "0991.HK": {"name_en": "Datang Power", "name_zh": "大唐發電", "exchange": "HKEX"},
    "1071.HK": {"name_en": "Huadian Power", "name_zh": "華電國際", "exchange": "HKEX"},
    "2380.HK": {"name_en": "China Power International", "name_zh": "中國電力", "exchange": "HKEX"},
    "1138.HK": {"name_en": "COSCO SHIPPING Energy", "name_zh": "中遠海能", "exchange": "HKEX"},
    "1133.HK": {"name_en": "Harbin Electric", "name_zh": "哈爾濱電氣", "exchange": "HKEX"},
    # Batch 6c — China renewable IPP hubs + wind OEM / poly / EPC peers
    "0916.HK": {"name_en": "Longyuan Power", "name_zh": "龍源電力", "exchange": "HKEX"},
    "0956.HK": {"name_en": "Suntien Green Energy", "name_zh": "新天綠能", "exchange": "HKEX"},
    "1811.HK": {"name_en": "CGN New Energy", "name_zh": "中廣核新能源", "exchange": "HKEX"},
    "1798.HK": {"name_en": "Datang Renewable", "name_zh": "大唐新能源", "exchange": "HKEX"},
    "3868.HK": {"name_en": "Xinyi Energy", "name_zh": "信義能源", "exchange": "HKEX"},
    "2208.HK": {"name_en": "Goldwind", "name_zh": "金風科技", "exchange": "HKEX"},
    "3800.HK": {"name_en": "GCL Technology", "name_zh": "協鑫科技", "exchange": "HKEX"},
    "3996.HK": {"name_en": "China Energy Engineering", "name_zh": "中國能建", "exchange": "HKEX"},
    # Batch 6d — China passenger auto OEM hubs (Geely/BYD/Li/XPeng/NIO already seeded)
    "2333.HK": {"name_en": "Great Wall Motor", "name_zh": "長城汽車", "exchange": "HKEX"},
    "9927.HK": {"name_en": "Seres", "name_zh": "賽力斯", "exchange": "HKEX"},
    "2238.HK": {"name_en": "GAC Group", "name_zh": "廣汽集團", "exchange": "HKEX"},
    "1114.HK": {"name_en": "Brilliance China Auto", "name_zh": "華晨中國", "exchange": "HKEX"},
    # Batch 6e — China auto Tier-1 parts hubs + true product rivals / ADAS customers
    "3606.HK": {"name_en": "Fuyao Glass", "name_zh": "福耀玻璃", "exchange": "HKEX"},
    "2525.HK": {"name_en": "Hesai", "name_zh": "禾賽", "exchange": "HKEX"},
    "2498.HK": {"name_en": "RoboSense", "name_zh": "速騰聚創", "exchange": "HKEX"},
    "1571.HK": {"name_en": "Xin Point", "name_zh": "信邦控股", "exchange": "HKEX"},
    "1057.HK": {"name_en": "Zhejiang Shibao", "name_zh": "浙江世寶", "exchange": "HKEX"},
    "9690.HK": {"name_en": "Tuhu", "name_zh": "途虎", "exchange": "HKEX"},
    "1882.HK": {"name_en": "Haitian International", "name_zh": "海天國際", "exchange": "HKEX"},
    "0470.HK": {"name_en": "Wuxi Lead", "name_zh": "先導智能", "exchange": "HKEX"},
    "3323.HK": {"name_en": "CNBM", "name_zh": "中國建材", "exchange": "HKEX"},
    "9660.HK": {"name_en": "Horizon Robotics", "name_zh": "地平線機器人", "exchange": "HKEX"},
    "6880.HK": {"name_en": "Momenta", "name_zh": "Momenta", "exchange": "HKEX"},
    "2026.HK": {"name_en": "Pony AI", "name_zh": "小馬智行", "exchange": "HKEX"},
    "6594.T": {"name_en": "Nidec", "name_zh": "日本電產", "exchange": "TSE"},
    # Batch 6f — leftover auto-parts hubs + true regional rivals / OEM customers
    "2025.HK": {"name_en": "Ruifeng Power", "name_zh": "瑞豐動力", "exchange": "HKEX"},
    "9973.HK": {"name_en": "Chery Automobile", "name_zh": "奇瑞汽車", "exchange": "HKEX"},
    "000683.SZ": {"name_en": "Berun Chemical", "name_zh": "博源化工", "exchange": "SZSE"},
    "601636.SS": {"name_en": "Kibing Group", "name_zh": "旗濱集團", "exchange": "SSE"},
    "603950.SS": {"name_en": "Changyuan Donggu", "name_zh": "長源東谷", "exchange": "SSE"},
    # Batch 6g — China white-goods hubs + component suppliers / A-share AC rival
    "0300.HK": {"name_en": "Midea Group", "name_zh": "美的集團", "exchange": "HKEX"},
    "6690.HK": {"name_en": "Haier Smart Home", "name_zh": "海爾智家", "exchange": "HKEX"},
    "0921.HK": {"name_en": "Hisense Home Appliances", "name_zh": "海信家電", "exchange": "HKEX"},
    "2580.HK": {"name_en": "Aux Electric", "name_zh": "奧克斯電氣", "exchange": "HKEX"},
    "2050.HK": {"name_en": "Sanhua Intelligent Controls", "name_zh": "三花智控", "exchange": "HKEX"},
    "000651.SZ": {"name_en": "Gree Electric", "name_zh": "格力電器", "exchange": "SZSE"},
    "600619.SS": {"name_en": "Shanghai Highly", "name_zh": "海立股份", "exchange": "SSE"},
    # Batch 6h — diversified metals miners. 2899 already listed; 3993 is the peer hub.
    "3993.HK": {"name_en": "CMOC Group", "name_zh": "洛陽鉬業", "exchange": "HKEX"},

    # Batch 5b — property management (物管)
    "1209.HK": {"name_en": "Mixc Lifestyle", "name_zh": "華潤萬象生活", "exchange": "HKEX"},
    "6098.HK": {"name_en": "Country Garden Services", "name_zh": "碧桂園服務", "exchange": "HKEX"},
    "2869.HK": {"name_en": "Greentown Service", "name_zh": "綠城服務", "exchange": "HKEX"},
    "2669.HK": {"name_en": "China Overseas Property", "name_zh": "中海物業", "exchange": "HKEX"},
    "3316.HK": {"name_en": "Binjiang Service", "name_zh": "濱江服務", "exchange": "HKEX"},
    # Mainland developers — external owners for PM chains (not hub group parents).
    "2202.HK": {"name_en": "China Vanke", "name_zh": "萬科", "exchange": "HKEX"},
    "0813.HK": {"name_en": "Shimao Group", "name_zh": "世茂集團", "exchange": "HKEX"},

    # Batch 5c — retail REIT / landlords + stage peers
    "0823.HK": {"name_en": "Link REIT", "name_zh": "領展房產基金", "exchange": "HKEX"},
    "1997.HK": {"name_en": "Wharf REIC", "name_zh": "九龍倉置業", "exchange": "HKEX"},
    "0101.HK": {"name_en": "Hang Lung Properties", "name_zh": "恒隆地產", "exchange": "HKEX"},
    "2778.HK": {"name_en": "Champion REIT", "name_zh": "冠君產業信託", "exchange": "HKEX"},
    "0778.HK": {"name_en": "Fortune REIT", "name_zh": "置富產業信託", "exchange": "HKEX"},
    "0014.HK": {"name_en": "Hysan", "name_zh": "希慎興業", "exchange": "HKEX"},
    "0002.HK": {"name_en": "CLP", "name_zh": "中電控股", "exchange": "HKEX"},
    "0003.HK": {"name_en": "HKCG", "name_zh": "香港中華煤氣", "exchange": "HKEX"},
    "6862.HK": {"name_en": "Haidilao", "name_zh": "海底撈", "exchange": "HKEX"},

    # Batch 5d — innovative biotech hubs + CDMO/CRO/wholesale peers
    "6160.HK": {"name_en": "BeOne Medicines", "name_zh": "百濟神州", "exchange": "HKEX"},
    "1801.HK": {"name_en": "Innovent", "name_zh": "信達生物", "exchange": "HKEX"},
    "9926.HK": {"name_en": "Akeso", "name_zh": "康方生物", "exchange": "HKEX"},
    "9995.HK": {"name_en": "RemeGen", "name_zh": "榮昌生物", "exchange": "HKEX"},
    "9688.HK": {"name_en": "Zai Lab", "name_zh": "再鼎醫藥", "exchange": "HKEX"},
    "1530.HK": {"name_en": "3SBio", "name_zh": "三生製藥", "exchange": "HKEX"},
    "2269.HK": {"name_en": "WuXi Biologics", "name_zh": "藥明生物", "exchange": "HKEX"},
    "2359.HK": {"name_en": "WuXi AppTec", "name_zh": "藥明康德", "exchange": "HKEX"},
    "1548.HK": {"name_en": "Genscript", "name_zh": "金斯瑞", "exchange": "HKEX"},
    "2228.HK": {"name_en": "XtalPi", "name_zh": "晶泰控股", "exchange": "HKEX"},
    "2268.HK": {"name_en": "WuXi XDC", "name_zh": "藥明合聯", "exchange": "HKEX"},
    "6821.HK": {"name_en": "Asymchem", "name_zh": "凱萊英", "exchange": "HKEX"},
    "3759.HK": {"name_en": "Pharmaron", "name_zh": "康龍化成", "exchange": "HKEX"},
    "3347.HK": {"name_en": "Tigermed", "name_zh": "泰格醫藥", "exchange": "HKEX"},
    "6127.HK": {"name_en": "Joinn", "name_zh": "昭衍新藥", "exchange": "HKEX"},
    "1099.HK": {"name_en": "Sinopharm", "name_zh": "國藥控股", "exchange": "HKEX"},
    "2607.HK": {"name_en": "SPH", "name_zh": "上海醫藥", "exchange": "HKEX"},
    "3320.HK": {"name_en": "CR Pharma", "name_zh": "華潤醫藥", "exchange": "HKEX"},

    # Batch 5e — mega securities brokers
    "2611.HK": {"name_en": "Guotai Haitong", "name_zh": "國泰海通", "exchange": "HKEX"},
    "1776.HK": {"name_en": "GF Securities", "name_zh": "廣發證券", "exchange": "HKEX"},
    "6099.HK": {"name_en": "CMS", "name_zh": "招商證券", "exchange": "HKEX"},
    "6066.HK": {"name_en": "CSC Financial", "name_zh": "中信建投", "exchange": "HKEX"},

    # Batch 5f — CXO hubs + customers / logistics peers
    "2196.HK": {"name_en": "Fosun Pharma", "name_zh": "復星醫藥", "exchange": "HKEX"},


    # Batch 5g — foundry / fabless / OSAT / peer entities
    "6809.HK": {"name_en": "Montage", "name_zh": "瀾起科技", "exchange": "HKEX"},
    "3986.HK": {"name_en": "Gigadevice", "name_zh": "兆易創新", "exchange": "HKEX"},
    "0501.HK": {"name_en": "OmniVision", "name_zh": "韋爾股份", "exchange": "HKEX"},
    "1385.HK": {"name_en": "Fudan Micro", "name_zh": "復旦微電", "exchange": "HKEX"},
    "3223.HK": {"name_en": "Ingenic", "name_zh": "君正", "exchange": "HKEX"},
    "2344.TW": {"name_en": "Winbond", "name_zh": "華邦電子", "exchange": "TWSE"},
    "2337.TW": {"name_en": "Macronix", "name_zh": "旺宏電子", "exchange": "TWSE"},
    "2408.TW": {"name_en": "Nanya Technology", "name_zh": "南亞科", "exchange": "TWSE"},
    "6723.T": {"name_en": "Renesas", "name_zh": "瑞薩電子", "exchange": "TSE"},
    "600584.SS": {"name_en": "JCET", "name_zh": "長電科技", "exchange": "SSE"},
    "002156.SZ": {"name_en": "TFME", "name_zh": "通富微電", "exchange": "SZSE"},
    # Wafer-fab process tools (not ASMPT packaging/SMT).
    "002371.SZ": {"name_en": "NAURA", "name_zh": "北方華創", "exchange": "SZSE"},
    "688012.SS": {"name_en": "AMEC", "name_zh": "中微公司", "exchange": "SSE"},
    "8035.T": {"name_en": "Tokyo Electron", "name_zh": "東京威力科創", "exchange": "TSE"},
    "000660.KS": {"name_en": "SK hynix", "name_zh": "SK 海力士", "exchange": "KRX"},
    "MU": {"name_en": "Micron Technology", "name_zh": "美光科技", "exchange": "NASDAQ"},
    "GFS": {"name_en": "GlobalFoundries", "name_zh": "GlobalFoundries", "exchange": "NASDAQ"},
    "2303.TW": {"name_en": "UMC", "name_zh": "聯電", "exchange": "TWSE"},
    "RMBS": {"name_en": "Rambus", "name_zh": "Rambus", "exchange": "NASDAQ"},
    "ALAB": {"name_en": "Astera Labs", "name_zh": "Astera Labs", "exchange": "NASDAQ"},
    "MRVL": {"name_en": "Marvell Technology", "name_zh": "邁威爾科技", "exchange": "NASDAQ"},
    "ON": {"name_en": "onsemi", "name_zh": "安森美", "exchange": "NASDAQ"},
    "STM": {"name_en": "STMicroelectronics", "name_zh": "意法半導體", "exchange": "NYSE"},
    "6758.T": {"name_en": "Sony Group", "name_zh": "索尼集團", "exchange": "TSE"},
    "ASML": {"name_en": "ASML", "name_zh": "ASML", "exchange": "NASDAQ"},
    "AMAT": {"name_en": "Applied Materials", "name_zh": "應用材料", "exchange": "NASDAQ"},
    "AMKR": {"name_en": "Amkor", "name_zh": "艾克爾", "exchange": "NASDAQ"},
    "AVT": {"name_en": "Avnet", "name_zh": "安富利", "exchange": "NASDAQ"},
    "ARW": {"name_en": "Arrow Electronics", "name_zh": "艾睿電子", "exchange": "NYSE"},
    "SNX": {"name_en": "TD Synnex", "name_zh": "SYNNEX", "exchange": "NYSE"},
    "ENTG": {"name_en": "Entegris", "name_zh": "Entegris", "exchange": "NASDAQ"},
    "4063.T": {"name_en": "Shin-Etsu Chemical", "name_zh": "信越化學", "exchange": "TSE"},
    "4091.T": {"name_en": "Nippon Sanso Holdings", "name_zh": "日本酸素控股", "exchange": "TSE"},

    # Batch 5h — optical / communications peers
    "3308.HK": {"name_en": "Zhongji Innolight", "name_zh": "中際旭創", "exchange": "HKEX"},
    "6166.HK": {"name_en": "CIG", "name_zh": "劍橋科技", "exchange": "HKEX"},
    "1879.HK": {"name_en": "Lightelligence", "name_zh": "曦智科技", "exchange": "HKEX"},
    "1888.HK": {"name_en": "Kingboard Laminates", "name_zh": "建滔積層板", "exchange": "HKEX"},
    "1415.HK": {"name_en": "Cowell", "name_zh": "高偉電子", "exchange": "HKEX"},
    "0285.HK": {"name_en": "BYD Electronic", "name_zh": "比亞迪電子", "exchange": "HKEX"},
    "5803.T": {"name_en": "Fujikura", "name_zh": "藤倉", "exchange": "TSE"},
    "5801.T": {"name_en": "Furukawa Electric", "name_zh": "古河電工", "exchange": "TSE"},
    "600487.SS": {"name_en": "Hengtong Optic-Electric", "name_zh": "亨通光電", "exchange": "SSE"},
    "LIN": {"name_en": "Linde", "name_zh": "林德集團", "exchange": "NASDAQ"},
    "APD": {"name_en": "Air Products", "name_zh": "空氣化工", "exchange": "NYSE"},
    "002008.SZ": {"name_en": "Han's Laser", "name_zh": "大族激光", "exchange": "SZSE"},
    "COHR": {"name_en": "Coherent", "name_zh": "相干光電", "exchange": "NYSE"},
    "LITE": {"name_en": "Lumentum", "name_zh": "Lumentum", "exchange": "NASDAQ"},
    "ERIC": {"name_en": "Ericsson", "name_zh": "Ericsson", "exchange": "NASDAQ"},
    "NOK": {"name_en": "Nokia", "name_zh": "Nokia", "exchange": "NYSE"},
    "CIEN": {"name_en": "Ciena", "name_zh": "Ciena", "exchange": "NYSE"},
    "GLW": {"name_en": "Corning", "name_zh": "康寧", "exchange": "NYSE"},
}

# Default players for china-local-life-v1
CHINA_LOCAL_LIFE_PLAYERS: dict[str, list[str]] = {
    "maps-cloud": ["9888.HK", "3888.HK", "9698.HK"],
    # Bank / clearing / internet-insurance rails — not HKEX.
    "payments": ["0005.HK", "1398.HK", "6060.HK"],
    # Two-wheel fleet OEM / e-bike traction batteries / charging gear — not car OEMs or city-gas.
    "fleet": ["1585.HK", "0819.HK", "2188.HK"],
    "merchants": ["2319.HK", "2020.HK", "1044.HK"],
    "ads": ["2020.HK", "2331.HK", "1044.HK"],
}

# Product/market rivals — China/HK first; dual-list prefer .HK.
COMPETITORS: dict[str, list[list[str]]] = {
    "0700.HK": [
        ["9999.HK", "遊戲／互動娛樂對手", "Games / interactive entertainment rival"],
        ["1024.HK", "短影音／資訊流廣告對手", "Short-video / feed-ads rival"],
        ["9988.HK", "中國互聯網生態對手", "China internet ecosystem rival"],
        ["9888.HK", "搜尋／廣告對手", "Search / advertising rival"],
        ["9626.HK", "影音內容對手", "Video content rival"],
    ],
    "9988.HK": [
        ["9618.HK", "中國電商對手", "China e-commerce rival"],
        ["PDD", "下沉市場電商對手", "Value e-commerce rival"],
        ["0700.HK", "中國互聯網生態對手", "China internet ecosystem rival"],
        ["3690.HK", "本地生活／即時零售對手", "Local services / instant retail rival"],
        ["6618.HK", "醫藥電商／健康零售對手", "Health e-commerce rival"],
    ],
    "3690.HK": [
        # Express/parcel carriers (中通／極兔) are logistics partners — not product rivals.
        ["9988.HK", "本地生活／即配生態對手（餓了麼等）", "Local services / delivery ecosystem rival"],
        ["9618.HK", "即時零售對手", "Instant retail rival"],
        ["6618.HK", "即時零售／健康電商對手", "Instant retail / health commerce rival"],
    ],
    "1810.HK": [
        ["AAPL", "智慧手機／裝置生態對手（中國亦直接競爭）", "Smartphone rival also active in China"],
        ["005930.KS", "全球／中國手機對手", "Handset rival in China / global"],
        ["688036.SS", "新興市場量產 Android 對手", "Emerging-market Android OEM rival"],
        ["0992.HK", "PC／消費電子對手", "PC / consumer electronics rival"],
    ],
    "1211.HK": [
        ["2015.HK", "中國新勢力電動車對手", "China EV rival"],
        ["9868.HK", "中國新勢力電動車對手", "China EV rival"],
        ["9866.HK", "中國新勢力電動車對手", "China EV rival"],
        ["9863.HK", "中國新勢力電動車對手", "China EV rival"],
        ["0175.HK", "中國整車對手", "China auto OEM rival"],
        ["TSLA", "在華銷售之電動車對手", "EV rival with China sales"],
    ],
    "0941.HK": [
        ["0762.HK", "中國移動通信對手", "China wireless telecom rival"],
        ["0728.HK", "中國移動通信對手", "China wireless telecom rival"],
    ],
    "0005.HK": [
        ["2388.HK", "香港零售／企業銀行對手", "Hong Kong banking rival"],
        ["2888.HK", "亞洲國際銀行對手", "Asia international banking rival"],
        ["0023.HK", "香港銀行對手", "Hong Kong banking rival"],
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
    ],
    # Batch 1 — ≥HKD 100B mega banks (rivals = true bank peers only; ≠ stages).
    "1398.HK": [
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
        ["3988.HK", "中國大型銀行對手", "China megabank rival"],
        ["1288.HK", "中國大型銀行對手", "China megabank rival"],
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["3328.HK", "中國大型銀行對手", "China megabank rival"],
    ],
    "3988.HK": [
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
        ["1288.HK", "中國大型銀行對手", "China megabank rival"],
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["0005.HK", "亞洲國際銀行對手", "Asia international banking rival"],
    ],
    "0939.HK": [
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["3988.HK", "中國大型銀行對手", "China megabank rival"],
        ["1288.HK", "中國大型銀行對手", "China megabank rival"],
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["3328.HK", "中國大型銀行對手", "China megabank rival"],
    ],
    "1288.HK": [
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["3988.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["1658.HK", "中國零售／縣域銀行對手", "China retail / county banking rival"],
    ],
    "3968.HK": [
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
        ["0005.HK", "亞洲國際／財富銀行對手", "Asia international / wealth banking rival"],
        ["2388.HK", "香港零售／企業銀行對手", "Hong Kong banking rival"],
        ["0998.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
    ],
    "3328.HK": [
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
        ["3988.HK", "中國大型銀行對手", "China megabank rival"],
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["0998.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
    ],
    "1658.HK": [
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["1288.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["1988.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
    ],
    "2388.HK": [
        ["0005.HK", "香港零售／企業銀行對手", "Hong Kong banking rival"],
        ["2888.HK", "亞洲國際銀行對手", "Asia international banking rival"],
        ["0023.HK", "香港銀行對手", "Hong Kong banking rival"],
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
    ],
    "0998.HK": [
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
        ["3328.HK", "中國大型銀行對手", "China megabank rival"],
        ["1988.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
    ],
    "2888.HK": [
        ["0005.HK", "亞洲國際銀行對手", "Asia international banking rival"],
        ["2388.HK", "香港零售／企業銀行對手", "Hong Kong banking rival"],
        ["0023.HK", "香港銀行對手", "Hong Kong banking rival"],
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
    ],
    "6818.HK": [
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["0998.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["1988.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["0939.HK", "中國大型銀行對手", "China megabank rival"],
    ],
    "1988.HK": [
        ["3968.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["0998.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["6818.HK", "中國股份制銀行對手", "China joint-stock bank rival"],
        ["1398.HK", "中國大型銀行對手", "China megabank rival"],
        ["1658.HK", "中國零售銀行對手", "China retail banking rival"],
    ],
    "2318.HK": [
        ["1299.HK", "壽險／綜合保險對手", "Life / multi-line insurance rival"],
        ["2628.HK", "中國壽險對手", "China life insurance rival"],
        ["2601.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["2328.HK", "中國產險對手", "China P&C insurance rival"],
        ["0966.HK", "中國保險集團對手", "China insurance group rival"],
    ],
    "0388.HK": [
        # Thin international peers only — stages are HK capital-markets ecosystem.
        ["ICE", "國際交易所／清算對手", "International exchange / clearing peer"],
        ["CME", "國際衍生品交易所對手", "International derivatives exchange peer"],
    ],
    "0883.HK": [
        ["0857.HK", "中國上游油氣對手", "China upstream oil & gas rival"],
        ["0386.HK", "中國油氣一體化對手", "China integrated oil & gas rival"],
        ["1088.HK", "中國能源上游對手", "China energy upstream rival"],
        ["1171.HK", "中國能源上游對手", "China energy upstream rival"],
    ],
    "1299.HK": [
        ["2318.HK", "亞洲壽險／綜合保險對手", "Asia life / multi-line insurance rival"],
        ["2628.HK", "中國壽險對手", "China life insurance rival"],
        ["2601.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["0966.HK", "中國保險集團對手", "China insurance group rival"],
        ["2378.HK", "亞洲壽險對手（港股）", "Asia life insurance rival (.HK)"],
    ],
    "0386.HK": [
        ["0857.HK", "中國油氣一體化對手", "China integrated oil & gas rival"],
        ["0883.HK", "中國上游油氣對手", "China upstream oil & gas rival"],
        ["1088.HK", "中國能源對手", "China energy rival"],
        ["1171.HK", "中國能源上游對手", "China energy upstream rival"],
    ],
    # Batch 3 — internet / ecommerce / games
    "9618.HK": [
        ["9988.HK", "中國電商對手", "China e-commerce rival"],
        ["PDD", "下沉市場電商對手", "Value e-commerce rival"],
        ["3690.HK", "即時零售／本地生活對手", "Instant retail / local services rival"],
        # Not 6618 JD Health — JD group affiliate, same rule as dropping 2618 from stages.
        ["0700.HK", "中國互聯網生態對手", "China internet ecosystem rival"],
    ],
    "9888.HK": [
        ["0700.HK", "中國互聯網生態對手", "China internet ecosystem rival"],
        ["1024.HK", "短影音／資訊流廣告對手", "Short-video / feed-ads rival"],
        ["9988.HK", "中國互聯網生態對手", "China internet ecosystem rival"],
        ["9626.HK", "影音內容／廣告對手", "Video content / ads rival"],
    ],
    "9999.HK": [
        ["0700.HK", "中國遊戲對手", "China games rival"],
        ["1119.HK", "中國手遊發行對手", "China mobile-games publishing rival"],
        ["0777.HK", "中國遊戲開發對手", "China games development rival"],
        ["0799.HK", "中國手遊對手", "China mobile-games rival"],
    ],
    "1024.HK": [
        ["0700.HK", "短影音／資訊流廣告對手", "Short-video / feed-ads rival"],
        ["9626.HK", "影音社區對手", "Video community rival"],
        ["9988.HK", "中國互聯網廣告對手", "China internet ads rival"],
        ["9888.HK", "搜尋／資訊流廣告對手", "Search / feed-ads rival"],
    ],
    "9626.HK": [
        ["1024.HK", "影音社區對手", "Video community rival"],
        ["9999.HK", "遊戲／影音內容對手", "Games / video content rival"],
        ["0700.HK", "中國互聯網生態對手", "China internet ecosystem rival"],
        ["1698.HK", "音樂／影音娛樂對手", "Music / A/V entertainment rival"],
    ],
    "0772.HK": [
        # Independent content peers only — not 1698 TME (Tencent sister, same rule as
        # dropping JD Health / JD Logistics affiliates from rival arcs).
        ["9899.HK", "音樂／內容平台對手", "Music / content platform rival"],
        ["9626.HK", "影音／UGC 內容對手", "Video / UGC content rival"],
        ["9999.HK", "網文／遊戲內容對手", "Literature / games content rival"],
    ],
    "1698.HK": [
        ["9899.HK", "中國音樂串流對手", "China music streaming rival"],
        ["1024.HK", "短影音／音樂娛樂對手", "Short-video / music entertainment rival"],
        ["9626.HK", "影音／音樂娛樂對手", "Video / music entertainment rival"],
        ["SPOT", "全球音樂串流對手", "Global music streaming rival"],
    ],
    # Batch 4 — insurance / telecom
    "2628.HK": [
        ["2318.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["1299.HK", "亞洲壽險對手", "Asia life insurance rival"],
        ["2601.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["0966.HK", "中國保險集團對手", "China insurance group rival"],
    ],
    "2601.HK": [
        ["2318.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["2628.HK", "中國壽險對手", "China life insurance rival"],
        ["1299.HK", "亞洲壽險對手", "Asia life insurance rival"],
        ["1339.HK", "中國保險集團對手", "China insurance group rival"],
    ],
    "1339.HK": [
        ["2318.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["2601.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["0966.HK", "中國保險集團對手", "China insurance group rival"],
        ["1299.HK", "亞洲壽險對手", "Asia life insurance rival"],
    ],
    "2378.HK": [
        ["1299.HK", "亞洲壽險對手", "Asia life insurance rival"],
        ["2318.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["2628.HK", "中國壽險對手", "China life insurance rival"],
        ["0966.HK", "中國保險集團對手", "China insurance group rival"],
    ],
    "0966.HK": [
        ["2318.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["2628.HK", "中國壽險對手", "China life insurance rival"],
        ["2601.HK", "中國綜合保險對手", "China multi-line insurance rival"],
        ["1299.HK", "亞洲壽險對手", "Asia life insurance rival"],
    ],
    "0728.HK": [
        ["0941.HK", "中國移動通信對手", "China wireless telecom rival"],
        ["0762.HK", "中國移動通信對手", "China wireless telecom rival"],
        # Prefer HKT operating telco as the single HK rival — not PCCW parent (group).
        ["6823.HK", "香港電信對手", "Hong Kong telecom rival"],
    ],
    "0762.HK": [
        ["0941.HK", "中國移動通信對手", "China wireless telecom rival"],
        ["0728.HK", "中國移動通信對手", "China wireless telecom rival"],
        # Same HK rival as 0728 — do not split PCCW/HKT group across hubs.
        ["6823.HK", "香港電信對手", "Hong Kong telecom rival"],
    ],
    # HKT / PCCW: HK-market rivals only. Never list each other (PCCW controls HKT).
    "6823.HK": [
        ["0941.HK", "香港流動電信對手", "Hong Kong mobile telecom rival"],
        ["0315.HK", "香港流動電信對手", "Hong Kong mobile telecom rival"],
        ["0728.HK", "中國電信對手", "China telecom rival"],
    ],
    "0008.HK": [
        ["0941.HK", "香港流動電信對手", "Hong Kong mobile telecom rival"],
        ["0315.HK", "香港流動電信對手", "Hong Kong mobile telecom rival"],
        ["0728.HK", "中國電信對手", "China telecom rival"],
    ],
    # Batch 2 — energy mega / coal / OFS
    "0857.HK": [
        ["0386.HK", "中國油氣一體化對手", "China integrated oil & gas rival"],
        ["0883.HK", "中國上游油氣對手", "China upstream oil & gas rival"],
        ["1088.HK", "中國能源／煤對手", "China energy / coal rival"],
        ["1171.HK", "中國能源上游對手", "China energy upstream rival"],
    ],
    "1088.HK": [
        ["1898.HK", "中國煤炭開採對手", "China coal mining rival"],
        ["1171.HK", "中國煤炭開採對手", "China coal mining rival"],
        ["0857.HK", "中國能源對手", "China energy rival"],
        ["0386.HK", "中國能源對手", "China energy rival"],
    ],
    "1171.HK": [
        ["1088.HK", "中國煤炭開採對手", "China coal mining rival"],
        ["1898.HK", "中國煤炭開採對手", "China coal mining rival"],
        ["0857.HK", "中國能源對手", "China energy rival"],
        ["0386.HK", "中國能源對手", "China energy rival"],
    ],
    "1898.HK": [
        ["1088.HK", "中國煤炭開採對手", "China coal mining rival"],
        ["1171.HK", "中國煤炭開採對手", "China coal mining rival"],
        ["0857.HK", "中國能源對手", "China energy rival"],
        ["0883.HK", "中國能源上游對手", "China energy upstream rival"],
    ],
    "2883.HK": [
        ["3337.HK", "中國油服對手", "China oilfield services rival"],
        ["1033.HK", "中國油服對手", "China oilfield services rival"],
        ["SLB", "全球油服對手", "Global oilfield services rival"],
    ],
    # Batch 5a — mega property developers
    "0016.HK": [
        ["1113.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["0012.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["0083.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["1972.HK", "香港地產開發對手", "Hong Kong property development rival"],
    ],
    "1109.HK": [
        ["0688.HK", "中國地產開發對手", "China property development rival"],
        ["0016.HK", "港／內地地產開發對手", "HK/China property development rival"],
        ["1113.HK", "港／內地地產開發對手", "HK/China property development rival"],
        ["0012.HK", "港／內地地產開發對手", "HK/China property development rival"],
    ],
    "1113.HK": [
        ["0016.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["0012.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["0083.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["1109.HK", "港／內地地產開發對手", "HK/China property development rival"],
    ],
    "1972.HK": [
        ["0016.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["1113.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["0012.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["0083.HK", "香港地產開發對手", "Hong Kong property development rival"],
    ],
    "0688.HK": [
        ["1109.HK", "中國地產開發對手", "China property development rival"],
        ["0016.HK", "港／內地地產開發對手", "HK/China property development rival"],
        ["1113.HK", "港／內地地產開發對手", "HK/China property development rival"],
        ["0012.HK", "港／內地地產開發對手", "HK/China property development rival"],
    ],
    "0012.HK": [
        ["0016.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["1113.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["0083.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["1972.HK", "香港地產開發對手", "Hong Kong property development rival"],
    ],
    "0083.HK": [
        ["0016.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["1113.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["0012.HK", "香港地產開發對手", "Hong Kong property development rival"],
        ["1972.HK", "香港地產開發對手", "Hong Kong property development rival"],
    ],

    # Batch 5b — property management peers (not parent developers)
    "1209.HK": [
        ["6098.HK", "中國物業管理對手", "China property management rival"],
        ["2869.HK", "中國物業管理對手", "China property management rival"],
        ["2669.HK", "中國物業管理對手", "China property management rival"],
        ["3316.HK", "中國物業管理對手", "China property management rival"],
    ],
    "6098.HK": [
        ["1209.HK", "中國物業管理對手", "China property management rival"],
        ["2869.HK", "中國物業管理對手", "China property management rival"],
        ["2669.HK", "中國物業管理對手", "China property management rival"],
        ["3316.HK", "中國物業管理對手", "China property management rival"],
    ],
    "2869.HK": [
        ["1209.HK", "中國物業管理對手", "China property management rival"],
        ["6098.HK", "中國物業管理對手", "China property management rival"],
        ["2669.HK", "中國物業管理對手", "China property management rival"],
        ["3316.HK", "中國物業管理對手", "China property management rival"],
    ],
    "2669.HK": [
        ["1209.HK", "中國物業管理對手", "China property management rival"],
        ["6098.HK", "中國物業管理對手", "China property management rival"],
        ["2869.HK", "中國物業管理對手", "China property management rival"],
        ["3316.HK", "中國物業管理對手", "China property management rival"],
    ],
    "3316.HK": [
        ["1209.HK", "中國物業管理對手", "China property management rival"],
        ["6098.HK", "中國物業管理對手", "China property management rival"],
        ["2869.HK", "中國物業管理對手", "China property management rival"],
        ["2669.HK", "中國物業管理對手", "China property management rival"],
    ],
    # Batch 5c — retail REIT / mall landlords vs office-led Champion split
    # Retail arc: Link / Fortune / mall landlords only — not office-led 2778 Champion.
    "0823.HK": [
        ["0778.HK", "香港零售 REIT 對手", "Hong Kong retail REIT rival"],
        ["1997.HK", "香港商場業主對手", "Hong Kong mall landlord rival"],
        ["0101.HK", "香港商場業主對手", "Hong Kong mall landlord rival"],
    ],
    "0778.HK": [
        ["0823.HK", "香港零售 REIT 對手", "Hong Kong retail REIT rival"],
        ["1997.HK", "香港商場業主對手", "Hong Kong mall landlord rival"],
        ["0101.HK", "香港商場業主對手", "Hong Kong mall landlord rival"],
    ],
    "1997.HK": [
        ["0823.HK", "香港零售 REIT 對手", "Hong Kong retail REIT rival"],
        ["0778.HK", "香港零售 REIT 對手", "Hong Kong retail REIT rival"],
        ["0101.HK", "香港商場業主對手", "Hong Kong mall landlord rival"],
    ],
    "0101.HK": [
        ["0823.HK", "香港零售 REIT 對手", "Hong Kong retail REIT rival"],
        ["0778.HK", "香港零售 REIT 對手", "Hong Kong retail REIT rival"],
        ["1997.HK", "香港商場業主對手", "Hong Kong mall landlord rival"],
    ],
    "2778.HK": [
        ["1997.HK", "香港辦公／綜合業主對手", "Hong Kong office / mixed landlord rival"],
        ["0101.HK", "香港辦公／綜合業主對手", "Hong Kong office / mixed landlord rival"],
        ["1972.HK", "香港辦公／綜合業主對手", "Hong Kong office / mixed landlord rival"],
        ["0014.HK", "香港辦公／綜合業主對手", "Hong Kong office / mixed landlord rival"],
    ],

    # Batch 5d — innovative biotech peers (not CDMO / distributors)
    "6160.HK": [
        ["1801.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9926.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9995.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9688.HK", "中國創新生技對手", "China innovative biotech rival"],
    ],
    "1801.HK": [
        ["6160.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9926.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9995.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["1530.HK", "中國生物製藥對手", "China biopharma rival"],
    ],
    "9926.HK": [
        ["6160.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["1801.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9995.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9688.HK", "中國創新生技對手", "China innovative biotech rival"],
    ],
    "9995.HK": [
        ["6160.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["1801.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9926.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["1530.HK", "中國生物製藥對手", "China biopharma rival"],
    ],
    "9688.HK": [
        ["6160.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["1801.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9926.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9995.HK", "中國創新生技對手", "China innovative biotech rival"],
    ],
    "1530.HK": [
        ["1801.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["6160.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9995.HK", "中國創新生技對手", "China innovative biotech rival"],
        ["9926.HK", "中國創新生技對手", "China innovative biotech rival"],
    ],

    # Batch 5e — mega securities brokers (peers only; HKEX not a rival)
    "6030.HK": [
        ["2611.HK", "中國券商對手", "China securities broker rival"],
        ["3908.HK", "中國投行／券商對手", "China IB / broker rival"],
        ["6886.HK", "中國券商對手", "China securities broker rival"],
        ["1776.HK", "中國券商對手", "China securities broker rival"],
    ],
    "2611.HK": [
        ["6030.HK", "中國券商對手", "China securities broker rival"],
        ["3908.HK", "中國投行／券商對手", "China IB / broker rival"],
        ["6886.HK", "中國券商對手", "China securities broker rival"],
        ["6099.HK", "中國券商對手", "China securities broker rival"],
    ],
    "1776.HK": [
        ["6030.HK", "中國券商對手", "China securities broker rival"],
        ["2611.HK", "中國券商對手", "China securities broker rival"],
        ["6886.HK", "中國券商對手", "China securities broker rival"],
        ["6066.HK", "中國券商對手", "China securities broker rival"],
    ],
    "6886.HK": [
        ["6030.HK", "中國券商對手", "China securities broker rival"],
        ["2611.HK", "中國券商對手", "China securities broker rival"],
        ["3908.HK", "中國投行／券商對手", "China IB / broker rival"],
        ["1776.HK", "中國券商對手", "China securities broker rival"],
    ],
    "3908.HK": [
        ["6030.HK", "中國券商對手", "China securities broker rival"],
        ["2611.HK", "中國券商對手", "China securities broker rival"],
        ["6886.HK", "中國券商對手", "China securities broker rival"],
        ["6066.HK", "中國券商對手", "China securities broker rival"],
    ],
    "6099.HK": [
        ["6030.HK", "中國券商對手", "China securities broker rival"],
        ["2611.HK", "中國券商對手", "China securities broker rival"],
        ["3908.HK", "中國投行／券商對手", "China IB / broker rival"],
        ["6066.HK", "中國券商對手", "China securities broker rival"],
    ],
    "6066.HK": [
        ["6030.HK", "中國券商對手", "China securities broker rival"],
        ["3908.HK", "中國投行／券商對手", "China IB / broker rival"],
        ["1776.HK", "中國券商對手", "China securities broker rival"],
        ["6099.HK", "中國券商對手", "China securities broker rival"],
    ],

    # Batch 5f — CXO peers (WuXi sisters are NOT rivals of each other)
    "2359.HK": [
        ["3759.HK", "中國 CXO 對手", "China CXO rival"],
        ["1548.HK", "中國生命科學服務對手", "China life-science services rival"],
        ["6821.HK", "中國 CDMO 對手", "China CDMO rival"],
        ["3347.HK", "中國臨床 CRO 對手", "China clinical CRO rival"],
    ],
    "2269.HK": [
        ["3759.HK", "中國 CXO／生物藥服務對手", "China CXO / biologics-services rival"],
        ["1548.HK", "中國生物藥／生命科學服務對手", "China biologics / life-science services rival"],
        ["6821.HK", "中國 CDMO 對手", "China CDMO rival"],
        ["6127.HK", "中國臨床前／生命科學服務對手", "China preclinical / life-science services rival"],
    ],
    "3759.HK": [
        ["2359.HK", "中國 CXO 對手", "China CXO rival"],
        ["2269.HK", "中國生物 CDMO 對手", "China biologics CDMO rival"],
        ["1548.HK", "中國生命科學服務對手", "China life-science services rival"],
        ["6821.HK", "中國 CDMO 對手", "China CDMO rival"],
    ],
    "2268.HK": [
        ["3759.HK", "中國 ADC／偶聯服務對手", "China ADC / conjugation-services rival"],
        ["6821.HK", "中國 CDMO／偶聯對手", "China CDMO / conjugation rival"],
        ["1548.HK", "中國生物藥服務對手", "China biologics-services rival"],
        ["2228.HK", "中國 AI 藥物研發／CXO 服務對手", "China AI drug-discovery / CXO services rival"],
    ],
    "1548.HK": [
        ["2359.HK", "中國 CXO 對手", "China CXO rival"],
        ["2269.HK", "中國生物 CDMO 對手", "China biologics CDMO rival"],
        ["3759.HK", "中國 CXO 對手", "China CXO rival"],
        ["6821.HK", "中國 CDMO 對手", "China CDMO rival"],
    ],
    "6821.HK": [
        ["2359.HK", "中國 CXO 對手", "China CXO rival"],
        ["2269.HK", "中國生物 CDMO 對手", "China biologics CDMO rival"],
        ["3759.HK", "中國 CXO 對手", "China CXO rival"],
        ["1548.HK", "中國生命科學服務對手", "China life-science services rival"],
    ],


    # Batch 5g — foundry / fabless rivals (stage ∩ rival = ∅; product-true arcs)
    "0981.HK": [
        ["1347.HK", "中國晶圓代工對手", "China foundry rival"],
        ["TSM", "先進製程代工對手", "Advanced foundry rival"],
        ["GFS", "全球晶圓代工對手", "Global foundry rival"],
        ["2303.TW", "成熟製程代工對手", "Mature-node foundry rival"],
    ],
    "1347.HK": [
        ["0981.HK", "中國晶圓代工對手", "China foundry rival"],
        ["TSM", "先進製程代工對手", "Advanced foundry rival"],
        ["GFS", "全球晶圓代工對手", "Global foundry rival"],
        ["2303.TW", "成熟製程代工對手", "Mature-node foundry rival"],
    ],
    # Montage — DDR RCD/DB + CXL memory-interface chips (merchant peers only)
    "6809.HK": [
        ["RMBS", "記憶體介面晶片對手", "Memory-interface chip rival"],
        ["6723.T", "DDR RCD／介面晶片對手", "DDR RCD / memory-interface rival"],
        ["ALAB", "CXL／高速互連對手", "CXL / high-speed interconnect rival"],
        ["MRVL", "CXL／記憶體互連對手", "CXL / memory-interconnect rival"],
    ],
    # Gigadevice — NOR flash + MCU (not CIS / memory-interface peers)
    "3986.HK": [
        ["2344.TW", "NOR／記憶體對手", "NOR flash / memory rival"],
        ["2337.TW", "NOR Flash對手", "NOR flash rival"],
        ["1385.HK", "中國MCU對手", "China MCU rival"],
        ["3223.HK", "中國MCU對手", "China MCU rival"],
    ],
    # OmniVision — CMOS image sensors
    "0501.HK": [
        ["6758.T", "CIS影像感測對手", "CIS image-sensor rival"],
        ["005930.KS", "CIS影像感測對手", "CIS image-sensor rival"],
        ["ON", "影像感測／模擬對手", "Image-sensor / analog rival"],
        ["STM", "影像感測／MCU對手", "Image-sensor / sensing rival"],
    ],

    # Batch 5h — optical / communications rivals
    "3308.HK": [
        ["6166.HK", "中國光模組對手", "China optical-module rival"],
        ["1879.HK", "中國光電／光模組對手", "China opto / optical-module rival"],
        ["COHR", "全球光電對手", "Global photonics rival"],
        ["LITE", "全球光模組對手", "Global optical-module rival"],
    ],
    "0763.HK": [
        ["2342.HK", "中國通訊設備對手", "China telecom-equipment rival"],
        ["ERIC", "全球通訊設備對手", "Global telecom-equipment rival"],
        ["NOK", "全球通訊設備對手", "Global telecom-equipment rival"],
        ["CIEN", "光傳輸／電信設備對手", "Optical-transport / telecom-equipment rival"],
    ],
    "6869.HK": [
        ["600487.SS", "中國光纖對手", "China optical-fiber rival"],
        ["4063.T", "光棒／光纖產品對手", "Optical-preform / fiber product rival"],
        ["GLW", "全球光纖對手", "Global optical-fiber rival"],
        ["5803.T", "日本光纖對手", "Japan optical-fiber rival"],
    ],
    "2382.HK": [
        ["1478.HK", "中國鏡頭模組對手", "China lens-module rival"],
        ["2018.HK", "中國精密光學／聲學對手", "China precision optics / acoustics rival"],
        ["1415.HK", "中國攝像頭模組對手", "China camera-module rival"],
        ["0501.HK", "影像感測鄰近對手", "Imaging-sensor adjacent rival"],
    ],
    "2018.HK": [
        ["2382.HK", "中國精密光學對手", "China precision-optics rival"],
        ["1478.HK", "中國鏡頭模組對手", "China lens-module rival"],
        ["1415.HK", "中國攝像頭模組對手", "China camera-module rival"],
        ["0285.HK", "消費電子精密零件對手", "CE precision-parts rival"],
    ],
    # Batch 5i — PC/CE OEM + EMS/ODM rivals
    "0992.HK": [
        ["1810.HK", "中國 PC／裝置 OEM 對手", "China PC / device OEM rival"],
        ["1070.HK", "中國消費電子 OEM 對手", "China CE OEM rival"],
        ["005930.KS", "全球／中國 PC／裝置對手", "Global / China PC / device rival"],
        ["AAPL", "全球裝置生態對手", "Global device ecosystem rival"],
    ],
    "0285.HK": [
        ["2038.HK", "中國 EMS／ODM 對手", "China EMS / ODM rival"],
        ["3296.HK", "中國 ODM／EMS 對手", "China ODM / EMS rival"],
        ["2317.TW", "全球 EMS 對手", "Global EMS rival"],
        ["002475.SZ", "中國電子製造對手", "China electronics manufacturing rival"],
    ],
    "3296.HK": [
        ["0285.HK", "中國 EMS／ODM 對手", "China EMS / ODM rival"],
        ["2038.HK", "中國 EMS／ODM 對手", "China EMS / ODM rival"],
        ["2317.TW", "全球 EMS 對手", "Global EMS rival"],
        ["002475.SZ", "中國電子製造對手", "China electronics manufacturing rival"],
    ],
    "2038.HK": [
        ["0285.HK", "中國 EMS／ODM 對手", "China EMS / ODM rival"],
        ["3296.HK", "中國 ODM／EMS 對手", "China ODM / EMS rival"],
        ["4938.TW", "台灣 EMS／ODM 對手", "Taiwan EMS / ODM rival"],
        ["002475.SZ", "中國電子製造對手", "China electronics manufacturing rival"],
    ],
    "1070.HK": [
        ["0992.HK", "中國消費電子／裝置 OEM 對手", "China CE / device OEM rival"],
        ["1810.HK", "中國裝置 OEM 對手", "China device OEM rival"],
        ["005930.KS", "全球消費電子對手", "Global CE rival"],
        ["AAPL", "全球裝置／消費電子對手", "Global device / CE rival"],
    ],
    # Batch 5j — battery + EV OEM rivals
    "3750.HK": [
        ["1211.HK", "中國動力電池／一體化對手", "China EV battery / integrated rival"],
        ["006400.KS", "全球動力電池對手", "Global EV battery rival"],
        ["373220.KS", "全球動力電池對手", "Global EV battery rival"],
        ["6752.T", "全球動力電池對手", "Global EV battery rival"],
    ],
    "2015.HK": [
        ["1211.HK", "中國電動車對手", "China EV rival"],
        ["9868.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["9866.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["0175.HK", "中國整車對手", "China auto OEM rival"],
        ["TSLA", "在華銷售之電動車對手", "EV rival with China sales"],
    ],
    "9868.HK": [
        ["1211.HK", "中國電動車對手", "China EV rival"],
        ["2015.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["9866.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["0175.HK", "中國整車對手", "China auto OEM rival"],
        ["TSLA", "在華銷售之電動車對手", "EV rival with China sales"],
    ],
    "9866.HK": [
        ["1211.HK", "中國電動車對手", "China EV rival"],
        ["2015.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["9868.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["0175.HK", "中國整車對手", "China auto OEM rival"],
        ["TSLA", "在華銷售之電動車對手", "EV rival with China sales"],
    ],
    "0175.HK": [
        ["1211.HK", "中國電動車／整車對手", "China EV / auto OEM rival"],
        ["2333.HK", "中國整車對手", "China auto OEM rival"],
        ["2015.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["9868.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["TSLA", "在華銷售之電動車對手", "EV rival with China sales"],
    ],
    # Batch 5k — container liners (1919↔0316 parent/sub: do not mutual-rival)
    "1919.HK": [
        ["1308.HK", "亞洲集裝箱航運對手", "Asia container liner rival"],
        ["2510.HK", "亞洲集裝箱航運對手", "Asia container liner rival"],
        ["2603.TW", "亞太集裝箱航運對手", "Asia-Pacific container liner rival"],
    ],
    "0316.HK": [
        ["1308.HK", "亞洲集裝箱航運對手", "Asia container liner rival"],
        ["2510.HK", "亞洲集裝箱航運對手", "Asia container liner rival"],
        ["2603.TW", "亞太集裝箱航運對手", "Asia-Pacific container liner rival"],
    ],
    "1308.HK": [
        ["1919.HK", "集裝箱航運對手", "Container liner rival"],
        ["0316.HK", "集裝箱航運對手", "Container liner rival"],
        ["2510.HK", "亞洲集裝箱航運對手", "Asia container liner rival"],
    ],
    "2510.HK": [
        ["1919.HK", "集裝箱航運對手", "Container liner rival"],
        ["0316.HK", "集裝箱航運對手", "Container liner rival"],
        ["1308.HK", "亞洲集裝箱航運對手", "Asia container liner rival"],
    ],
    # Batch 5l — port operators (peer ports only; liners stay on carriers stage)
    "0144.HK": [
        ["6198.HK", "中國港口營運對手", "China port operator rival"],
        ["2880.HK", "中國港口營運對手", "China port operator rival"],
        ["1199.HK", "中國港口營運對手", "China port operator rival"],
    ],
    "6198.HK": [
        ["0144.HK", "中國港口營運對手", "China port operator rival"],
        ["2880.HK", "中國港口營運對手", "China port operator rival"],
        ["1199.HK", "中國港口營運對手", "China port operator rival"],
    ],
    "2880.HK": [
        ["0144.HK", "中國港口營運對手", "China port operator rival"],
        ["6198.HK", "中國港口營運對手", "China port operator rival"],
        ["1199.HK", "中國港口營運對手", "China port operator rival"],
    ],
    "1199.HK": [
        ["0144.HK", "中國港口營運對手", "China port operator rival"],
        ["6198.HK", "中國港口營運對手", "China port operator rival"],
        ["2880.HK", "中國港口營運對手", "China port operator rival"],
    ],
    "3369.HK": [
        ["0144.HK", "中國港口營運對手", "China port operator rival"],
        ["1199.HK", "中國港口營運對手", "China port operator rival"],
        ["2880.HK", "中國港口營運對手", "China port operator rival"],
    ],
    # Batch 5m — express / parcel logistics
    "6936.HK": [
        ["2057.HK", "中國快遞對手", "China express rival"],
        ["1519.HK", "中國快遞對手", "China express rival"],
        ["2618.HK", "中國倉配／快遞對手", "China warehouse/express rival"],
    ],
    "2057.HK": [
        ["6936.HK", "中國快遞對手", "China express rival"],
        ["1519.HK", "中國快遞對手", "China express rival"],
        ["2618.HK", "中國倉配／快遞對手", "China warehouse/express rival"],
    ],
    "1519.HK": [
        ["6936.HK", "中國快遞對手", "China express rival"],
        ["2057.HK", "中國快遞對手", "China express rival"],
        ["2618.HK", "中國倉配／快遞對手", "China warehouse/express rival"],
    ],
    "2618.HK": [
        ["6936.HK", "中國快遞對手", "China express rival"],
        ["2057.HK", "中國快遞對手", "China express rival"],
        ["1519.HK", "中國快遞對手", "China express rival"],
    ],
    # KLN — no 6936 SF parent (~51% controller) on rival arc.
    "0636.HK": [
        ["2057.HK", "中國快遞對手", "China express rival"],
        ["2618.HK", "中國倉配／物流對手", "China warehouse/logistics rival"],
        ["0598.HK", "中國貨運／物流對手", "China freight/logistics rival"],
    ],
    # Batch 5n — infrastructure EPC / civil contractors
    "0390.HK": [
        ["1186.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["1800.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["1618.HK", "中國基建 EPC 對手", "China infra EPC rival"],
    ],
    "1186.HK": [
        ["0390.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["1800.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["3311.HK", "中國建築／基建對手", "China construction / infra rival"],
    ],
    "1800.HK": [
        ["0390.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["1186.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["1618.HK", "中國基建 EPC 對手", "China infra EPC rival"],
    ],
    "3311.HK": [
        ["1800.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["0390.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["1618.HK", "中國基建 EPC 對手", "China infra EPC rival"],
    ],
    "1618.HK": [
        ["0390.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["1186.HK", "中國基建 EPC 對手", "China infra EPC rival"],
        ["1800.HK", "中國基建 EPC 對手", "China infra EPC rival"],
    ],
    # Batch 5o — city-gas distributors (no 1083 Towngas Smart = HKCG affiliate).
    "0003.HK": [
        ["2688.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["1193.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["0384.HK", "中國城市燃氣對手", "China city-gas rival"],
    ],
    "2688.HK": [
        ["0003.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["1193.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["0384.HK", "中國城市燃氣對手", "China city-gas rival"],
    ],
    "0135.HK": [
        ["0003.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["2688.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["1193.HK", "中國城市燃氣對手", "China city-gas rival"],
    ],
    "1193.HK": [
        ["0003.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["2688.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["0384.HK", "中國城市燃氣對手", "China city-gas rival"],
    ],
    "0384.HK": [
        ["0003.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["2688.HK", "中國城市燃氣對手", "China city-gas rival"],
        ["1193.HK", "中國城市燃氣對手", "China city-gas rival"],
    ],
    # Batch 5p — restaurant / tea-drink chains (China peers only; not MCD/SBUX pad).
    "9987.HK": [
        ["6862.HK", "中國餐飲連鎖對手", "China restaurant-chain rival"],
        ["2097.HK", "中國茶飲／餐飲對手", "China tea-drink / restaurant rival"],
        ["1364.HK", "中國茶飲／餐飲對手", "China tea-drink / restaurant rival"],
    ],
    "6862.HK": [
        ["9987.HK", "中國餐飲連鎖對手", "China restaurant-chain rival"],
        ["2097.HK", "中國茶飲／餐飲對手", "China tea-drink / restaurant rival"],
        ["0999.HK", "中國正餐連鎖對手", "China casual-dining rival"],
    ],
    "2097.HK": [
        ["1364.HK", "中國茶飲連鎖對手", "China tea-drink rival"],
        ["9987.HK", "中國餐飲連鎖對手", "China restaurant-chain rival"],
        ["0999.HK", "中國正餐連鎖對手", "China casual-dining rival"],
    ],
    "1364.HK": [
        ["2097.HK", "中國茶飲連鎖對手", "China tea-drink rival"],
        ["9987.HK", "中國餐飲連鎖對手", "China restaurant-chain rival"],
        ["6862.HK", "中國餐飲連鎖對手", "China restaurant-chain rival"],
    ],
    "0999.HK": [
        ["6862.HK", "中國餐飲連鎖對手", "China restaurant-chain rival"],
        ["9987.HK", "中國餐飲連鎖對手", "China restaurant-chain rival"],
        ["1364.HK", "中國茶飲／餐飲對手", "China tea-drink / restaurant rival"],
    ],
    # Batch 5q — sportswear brands (peers only; Topsports is channel not brand rival).
    "2020.HK": [
        ["2331.HK", "中國運動服飾對手", "China sportswear rival"],
        ["1368.HK", "中國運動服飾對手", "China sportswear rival"],
        ["1361.HK", "中國運動服飾對手", "China sportswear rival"],
    ],
    "2331.HK": [
        ["2020.HK", "中國運動服飾對手", "China sportswear rival"],
        ["1368.HK", "中國運動服飾對手", "China sportswear rival"],
        ["1361.HK", "中國運動服飾對手", "China sportswear rival"],
    ],
    "1368.HK": [
        ["2020.HK", "中國運動服飾對手", "China sportswear rival"],
        ["2331.HK", "中國運動服飾對手", "China sportswear rival"],
        ["1361.HK", "中國運動服飾對手", "China sportswear rival"],
    ],
    "1361.HK": [
        ["2020.HK", "中國運動服飾對手", "China sportswear rival"],
        ["2331.HK", "中國運動服飾對手", "China sportswear rival"],
        ["1368.HK", "中國運動服飾對手", "China sportswear rival"],
    ],
    # Topsports — brand DTC / specialty share-of-wallet rivals (not on stores stage).
    "6110.HK": [
        ["2020.HK", "中國運動品牌直營對手", "China sportswear brand DTC rival"],
        ["2331.HK", "中國運動品牌直營對手", "China sportswear brand DTC rival"],
        ["1368.HK", "中國運動品牌直營對手", "China sportswear brand DTC rival"],
    ],
    # Batch 5r — Macau casino peers only (not Melco 0200 / Naga 3918 this tip).
    "0027.HK": [
        ["1928.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["2282.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["1128.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
    ],
    "1928.HK": [
        ["0027.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["2282.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["1128.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
    ],
    "2282.HK": [
        ["0027.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["1928.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["0880.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
    ],
    "1128.HK": [
        ["0027.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["1928.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["0880.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
    ],
    "0880.HK": [
        ["0027.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["1928.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
        ["2282.HK", "澳門博彩度假對手", "Macau casino-resort rival"],
    ],
    # Batch 5s — soft-drink vs beer rival arcs (1880 is retail stage, not rival).
    "9633.HK": [
        ["0220.HK", "中國軟飲／飲料對手", "China soft-drink / beverage rival"],
        ["0322.HK", "中國軟飲／方便食品對手", "China soft-drink / convenience-food rival"],
        ["0151.HK", "中國休閒／飲料對手", "China snack / beverage rival"],
    ],
    "0220.HK": [
        ["9633.HK", "中國軟飲／包裝水對手", "China soft-drink / bottled-water rival"],
        ["0322.HK", "中國軟飲／方便食品對手", "China soft-drink / convenience-food rival"],
        ["0151.HK", "中國休閒／飲料對手", "China snack / beverage rival"],
    ],
    "1876.HK": [
        ["0168.HK", "中國啤酒對手", "China beer rival"],
        ["0291.HK", "中國啤酒對手", "China beer rival"],
    ],
    "0168.HK": [
        ["1876.HK", "中國啤酒對手", "China beer rival"],
        ["0291.HK", "中國啤酒對手", "China beer rival"],
    ],
    "0291.HK": [
        ["1876.HK", "中國啤酒對手", "China beer rival"],
        ["0168.HK", "中國啤酒對手", "China beer rival"],
    ],
    # Batch 5t — peer toll-road operators only (not logistics conglomerates).
    "0576.HK": [
        ["0995.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0548.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0177.HK", "中國收費高速對手", "China toll-expressway rival"],
    ],
    "0995.HK": [
        ["0576.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0548.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0107.HK", "中國收費高速對手", "China toll-expressway rival"],
    ],
    "0548.HK": [
        ["0576.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0995.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0177.HK", "中國收費高速對手", "China toll-expressway rival"],
    ],
    "0107.HK": [
        ["0576.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0995.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0548.HK", "中國收費高速對手", "China toll-expressway rival"],
    ],
    "0177.HK": [
        ["0576.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0548.HK", "中國收費高速對手", "China toll-expressway rival"],
        ["0995.HK", "中國收費高速對手", "China toll-expressway rival"],
    ],
    # Batch 5u — peer regulated water utilities only (not city-gas / IPP).
    "0270.HK": [
        ["0371.HK", "中國水務公用對手", "China water-utility rival"],
        ["0855.HK", "中國水務公用對手", "China water-utility rival"],
    ],
    "0371.HK": [
        ["0270.HK", "中國水務公用對手", "China water-utility rival"],
        ["0855.HK", "中國水務公用對手", "China water-utility rival"],
    ],
    "0855.HK": [
        ["0270.HK", "中國水務公用對手", "China water-utility rival"],
        ["0371.HK", "中國水務公用對手", "China water-utility rival"],
    ],
    # Batch 5v — peer gold miners only (not 2899 Zijin Mining parent of 2259; not jewellery).
    "2259.HK": [
        ["1787.HK", "中國金礦對手", "China gold-mining rival"],
        ["1818.HK", "中國金礦對手", "China gold-mining rival"],
        ["6693.HK", "中國金礦對手", "China gold-mining rival"],
    ],
    "1787.HK": [
        ["2259.HK", "中國金礦對手", "China gold-mining rival"],
        ["1818.HK", "中國金礦對手", "China gold-mining rival"],
        ["3939.HK", "中國金礦對手", "China gold-mining rival"],
    ],
    "1818.HK": [
        ["2259.HK", "中國金礦對手", "China gold-mining rival"],
        ["1787.HK", "中國金礦對手", "China gold-mining rival"],
        ["6693.HK", "中國金礦對手", "China gold-mining rival"],
    ],
    "6693.HK": [
        ["2259.HK", "中國金礦對手", "China gold-mining rival"],
        ["1787.HK", "中國金礦對手", "China gold-mining rival"],
        ["1818.HK", "中國金礦對手", "China gold-mining rival"],
    ],
    "3939.HK": [
        ["1787.HK", "中國金礦對手", "China gold-mining rival"],
        ["1818.HK", "中國金礦對手", "China gold-mining rival"],
        ["6693.HK", "中國金礦對手", "China gold-mining rival"],
    ],
    # Batch 5w — peer passenger airlines only (not airports / TravelSky / fuel).
    "0293.HK": [
        ["1055.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
        ["0753.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
        ["0670.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
    ],
    "1055.HK": [
        ["0293.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
        ["0753.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
        ["0670.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
    ],
    "0753.HK": [
        ["0293.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
        ["1055.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
        ["0670.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
    ],
    "0670.HK": [
        ["0293.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
        ["1055.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
        ["0753.HK", "中港航空客運對手", "China / HK passenger-airline rival"],
    ],
    # Batch 5x — peer copper / base-metal miners only (not gold; not 2899 Zijin).
    "0358.HK": [
        ["1208.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
        ["1258.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
        ["2362.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
    ],
    "1208.HK": [
        ["0358.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
        ["1258.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
        ["2362.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
    ],
    "1258.HK": [
        ["0358.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
        ["1208.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
        ["2362.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
    ],
    "2362.HK": [
        ["0358.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
        ["1208.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
        ["1258.HK", "中國銅／有色礦對手", "China copper / base-metal mining rival"],
    ],
    # Batch 5y — peer China aluminum only (not RUSAL 0486; not Chalieco 2068).
    "1378.HK": [
        ["2600.HK", "中國鋁業對手", "China aluminum rival"],
        ["2610.HK", "中國鋁業對手", "China aluminum rival"],
    ],
    "2600.HK": [
        ["1378.HK", "中國鋁業對手", "China aluminum rival"],
        ["2610.HK", "中國鋁業對手", "China aluminum rival"],
    ],
    "2610.HK": [
        ["1378.HK", "中國鋁業對手", "China aluminum rival"],
        ["2600.HK", "中國鋁業對手", "China aluminum rival"],
    ],
    # Batch 5z — peer integrated steel mills only (not specialty 0826 / Deep Source 0990).
    "0323.HK": [
        ["0347.HK", "中國綜合鋼鐵對手", "China integrated steel rival"],
        ["1053.HK", "中國綜合鋼鐵對手", "China integrated steel rival"],
    ],
    "0347.HK": [
        ["0323.HK", "中國綜合鋼鐵對手", "China integrated steel rival"],
        ["1053.HK", "中國綜合鋼鐵對手", "China integrated steel rival"],
    ],
    "1053.HK": [
        ["0323.HK", "中國綜合鋼鐵對手", "China integrated steel rival"],
        ["0347.HK", "中國綜合鋼鐵對手", "China integrated steel rival"],
    ],
    # Batch 6a — peer cement / building-materials only (not Lesso 2128 pipes).
    "0914.HK": [
        ["6655.HK", "中國水泥對手", "China cement rival"],
        ["2009.HK", "中國水泥對手", "China cement rival"],
        ["2233.HK", "中國水泥對手", "China cement rival"],
        ["1313.HK", "中國水泥對手", "China cement rival"],
    ],
    "6655.HK": [
        ["0914.HK", "中國水泥對手", "China cement rival"],
        ["2009.HK", "中國水泥對手", "China cement rival"],
        ["2233.HK", "中國水泥對手", "China cement rival"],
        ["1313.HK", "中國水泥對手", "China cement rival"],
    ],
    "2009.HK": [
        ["0914.HK", "中國水泥對手", "China cement rival"],
        ["6655.HK", "中國水泥對手", "China cement rival"],
        ["2233.HK", "中國水泥對手", "China cement rival"],
        ["1313.HK", "中國水泥對手", "China cement rival"],
    ],
    "2233.HK": [
        ["0914.HK", "中國水泥對手", "China cement rival"],
        ["6655.HK", "中國水泥對手", "China cement rival"],
        ["2009.HK", "中國水泥對手", "China cement rival"],
        ["1313.HK", "中國水泥對手", "China cement rival"],
    ],
    "1313.HK": [
        ["0914.HK", "中國水泥對手", "China cement rival"],
        ["6655.HK", "中國水泥對手", "China cement rival"],
        ["2009.HK", "中國水泥對手", "China cement rival"],
        ["2233.HK", "中國水泥對手", "China cement rival"],
    ],
    # Batch 6b — peer thermal / conventional IPP only (not nuclear 1816 / wind 0916).
    "0902.HK": [
        ["0836.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["0991.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["1071.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["2380.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
    ],
    "0836.HK": [
        ["0902.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["0991.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["1071.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["2380.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
    ],
    "0991.HK": [
        ["0902.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["0836.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["1071.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["2380.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
    ],
    "1071.HK": [
        ["0902.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["0836.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["0991.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["2380.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
    ],
    "2380.HK": [
        ["0902.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["0836.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["0991.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
        ["1071.HK", "中國火力 IPP 對手", "China thermal IPP rival"],
    ],
    # Batch 6c — peer renewable IPP only (not nuclear 1816 / thermal / HK regulated).
    "0916.HK": [
        ["0956.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["1811.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["1798.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["3868.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
    ],
    "0956.HK": [
        ["0916.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["1811.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["1798.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["3868.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
    ],
    "1811.HK": [
        ["0916.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["0956.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["1798.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["3868.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
    ],
    "1798.HK": [
        ["0916.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["0956.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["1811.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["3868.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
    ],
    "3868.HK": [
        ["0916.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["0956.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["1811.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
        ["1798.HK", "中國可再生 IPP 對手", "China renewable IPP rival"],
    ],
    # Batch 6d — China passenger auto OEM peers (plus seeded Geely/BYD/Li as rivals).
    "2333.HK": [
        ["0175.HK", "中國整車對手", "China auto OEM rival"],
        ["1211.HK", "中國電動車／整車對手", "China EV / auto OEM rival"],
        ["9927.HK", "中國整車對手", "China auto OEM rival"],
        ["2238.HK", "中國整車對手", "China auto OEM rival"],
        ["2015.HK", "中國新勢力電動車對手", "China NEV rival"],
    ],
    "9927.HK": [
        ["0175.HK", "中國整車對手", "China auto OEM rival"],
        ["1211.HK", "中國電動車／整車對手", "China EV / auto OEM rival"],
        ["2333.HK", "中國整車對手", "China auto OEM rival"],
        ["2015.HK", "中國新勢力電動車對手", "China NEV rival"],
        ["9868.HK", "中國新勢力電動車對手", "China NEV rival"],
    ],
    "2238.HK": [
        ["0175.HK", "中國整車對手", "China auto OEM rival"],
        ["1211.HK", "中國電動車／整車對手", "China EV / auto OEM rival"],
        ["2333.HK", "中國整車對手", "China auto OEM rival"],
        ["9927.HK", "中國整車對手", "China auto OEM rival"],
        ["1114.HK", "中國整車對手", "China auto OEM rival"],
    ],
    "1114.HK": [
        ["0175.HK", "中國整車對手", "China auto OEM rival"],
        ["1211.HK", "中國電動車／整車對手", "China EV / auto OEM rival"],
        ["2333.HK", "中國整車對手", "China auto OEM rival"],
        ["2238.HK", "中國整車對手", "China auto OEM rival"],
        ["9927.HK", "中國整車對手", "China auto OEM rival"],
    ],
    # Batch 6e — true product rivals only (glass ≠ trim ≠ lidar ≠ motors ≠ steering).
    "3606.HK": [
        ["0868.HK", "汽車玻璃對手", "Auto glass rival"],
    ],
    "0425.HK": [
        ["1571.HK", "汽車飾件對手", "Auto trim rival"],
    ],
    "2525.HK": [
        ["2498.HK", "車載激光雷達對手", "Auto lidar rival"],
    ],
    "0179.HK": [
        ["6594.T", "微電機／驅動對手", "Micro-motor / motion rival"],
    ],
    "1316.HK": [
        ["1057.HK", "汽車轉向系統對手", "Auto steering rival"],
    ],
    # Batch 6f — leftover parts hubs. Product-true rivals only; batch peers are not mutual rivals.
    "0868.HK": [
        ["3606.HK", "汽車玻璃對手", "Auto glass rival"],
        ["601636.SS", "浮法玻璃對手", "Float glass rival"],
    ],
    "2025.HK": [
        ["603950.SS", "缸體／缸蓋對手", "Cylinder block / head rival"],
    ],
    "1057.HK": [
        ["1316.HK", "汽車轉向系統對手", "Auto steering rival"],
    ],
    # Batch 6g — white goods. Product-true rivals only; channels/components stay off the rival arc.
    "0300.HK": [
        ["6690.HK", "白電對手", "White-goods rival"],
        ["000651.SZ", "空調對手", "Air-conditioner rival"],
        ["0921.HK", "暖通／冰洗對手", "HVAC / fridge-washer rival"],
    ],
    "6690.HK": [
        ["0300.HK", "白電對手", "White-goods rival"],
        ["000651.SZ", "空調對手", "Air-conditioner rival"],
        ["0921.HK", "暖通／冰洗對手", "HVAC / fridge-washer rival"],
    ],
    "0921.HK": [
        ["0300.HK", "白電對手", "White-goods rival"],
        ["6690.HK", "白電對手", "White-goods rival"],
        ["000651.SZ", "空調對手", "Air-conditioner rival"],
    ],
    "2580.HK": [
        ["0300.HK", "空調對手", "Air-conditioner rival"],
        ["000651.SZ", "空調對手", "Air-conditioner rival"],
        ["6690.HK", "空調對手", "Air-conditioner rival"],
    ],
    # Batch 6h — diversified miners. Copper peers are rivals; 2259 Zijin Gold stays off (affiliate).
    "2899.HK": [
        ["3993.HK", "多金屬礦對手", "Diversified-metals mining rival"],
        ["0358.HK", "銅／有色礦對手", "Copper / base-metal mining rival"],
        ["1208.HK", "銅／有色礦對手", "Copper / base-metal mining rival"],
    ],
    "3993.HK": [
        ["2899.HK", "多金屬礦對手", "Diversified-metals mining rival"],
        ["0358.HK", "銅／有色礦對手", "Copper / base-metal mining rival"],
        ["1208.HK", "銅／有色礦對手", "Copper / base-metal mining rival"],
    ],
}

# Default players for china-platform-builder-v1 (also written into sc_players.json).
# External inputs/partners only — no game/IP (Tencent self-creates games).
CHINA_PLATFORM_BUILDER_PLAYERS: dict[str, list[str]] = {
    "infra": ["9698.HK", "3888.HK", "0788.HK"],
    "distribution": ["0941.HK", "0762.HK", "1810.HK"],
    "payments": ["0005.HK", "1398.HK", "6060.HK"],
    "advertisers": ["2020.HK", "2331.HK", "2319.HK"],
}

OVERRIDES: dict[str, dict[str, list[str]]] = {
    "0700.HK": {
        # china-platform-builder-v1 — external partners only; games/WeChat self-built ≠ SC stages.
        "infra": ["9698.HK", "3888.HK", "0788.HK"],
        "distribution": ["0941.HK", "0762.HK", "1810.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "advertisers": ["2020.HK", "2331.HK", "2319.HK"],
    },
    "9988.HK": {
        "supply": ["2020.HK", "2331.HK", "2319.HK"],
        # Warehouse / port fulfillment vs express last-mile — no cross-stage player dupes.
        "fulfillment": ["0144.HK", "0316.HK", "1308.HK"],
        # Bank / clearing rails — HKEX ≠ e-commerce payments.
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        # External ad / media partners (not Alibaba's own traffic stack).
        "traffic": ["9888.HK", "1024.HK", "9626.HK"],
        # Express parcel only — no ocean liners; 1308 stays on fulfillment/port.
        "lastmile": ["2057.HK", "1519.HK", "2618.HK"],
    },
    "3690.HK": {
        # china-local-life-v1 — CPG on merchants/ads; platform peers stay on rival arc.
        "maps-cloud": ["9888.HK", "3888.HK", "9698.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        # Two-wheel fleet OEM / e-bike batteries / charging gear — not car OEMs or city-gas.
        "fleet": ["1585.HK", "0819.HK", "2188.HK"],
        "merchants": ["2319.HK", "2020.HK", "1044.HK"],
        "ads": ["2020.HK", "2331.HK", "1044.HK"],
    },
    "1810.HK": {
        # True materials (miner / glass / aluminum) — foundries belong in components.
        "materials": ["2899.HK", "0868.HK", "1378.HK"],
        "components": ["TSM", "0981.HK", "2382.HK"],
        "assembly": ["2317.TW", "002475.SZ", "2038.HK"],  # FIH = ODM supplier, not rival
        "distribution": ["1308.HK", "0316.HK", "0144.HK"],
        "retail": ["0762.HK", "0728.HK", "0941.HK"],
    },
    "0941.HK": {        # Optical / RAN / antenna — YOFC fiber, not ASMPT semiconductor assembly gear.
        "equipment": ["0763.HK", "2342.HK", "6869.HK"],
        "towers": ["0788.HK", "2342.HK", "0763.HK"],
        # Handset / CE OEM brands — AAC acoustics is a component, not a device OEM.
        "devices": ["1810.HK", "0992.HK", "1070.HK"],
        "content": ["0700.HK", "0772.HK", "1698.HK"],
        "customers": ["9988.HK", "3888.HK", "1398.HK"],
    },
    "0005.HK": {
        # HKEX OK on funding (capital-markets contra); not on payments / risk-rating.
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],  # bank cloud/fintech — not SMIC foundry
        # Keep megabank rivals (1398/0939) off stages — use non-rival payment rails.
        "payments": ["0700.HK", "6060.HK", "3988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        # Corporate / institutional clients — not brokers-as-retail-channels.
        "channels": ["9988.HK", "0700.HK", "1810.HK"],
    },
    # Batch 1 mega banks — shared China/HK external rails; rival banks stay off stages.
    "1398.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "3988.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "0939.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "1288.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "3968.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "3328.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "1658.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "2388.HK": {
        # Parent 3988 stays off stages (group affiliate rule).
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "0998.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "2888.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "6818.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "1988.HK": {
        "funding": ["0388.HK", "6030.HK", "3908.HK"],
        "tech": ["0700.HK", "9988.HK", "3888.HK"],
        "payments": ["0700.HK", "6060.HK", "9988.HK"],
        "data-risk": ["6030.HK", "2799.HK", "0700.HK"],
        "channels": ["1810.HK", "1211.HK", "0941.HK"],
    },
    "2318.HK": {
        # True reinsurer only — ZhongAn ≈ peer/adjacent; HKEX ≠ reinsurance.
        "reinsurance": ["1508.HK"],
        "data": ["6030.HK", "0700.HK", "3888.HK"],
        "investments": ["1398.HK", "0939.HK", "0388.HK"],  # HKEX OK as capital-markets venue
        "distribution": ["1398.HK", "0939.HK", "3988.HK"],
        # External pharma / medical — not 1833 Ping An Good Doctor (own ecosystem).
        "claims": ["1093.HK", "1177.HK"],
    },
    "0388.HK": {
        # Brokers = exchange members (labels patched in hk mvp builder); not peer venues.
        "venues": ["6030.HK", "6886.HK", "3908.HK"],
        # Settlement / custody banks — not random brokers as "market data".
        "data": ["0005.HK", "2388.HK", "1398.HK"],
        "tech": ["3888.HK", "0700.HK", "6060.HK"],  # not SMIC
        "buy-side": ["0005.HK", "1299.HK", "2318.HK"],
        "issuers": ["0700.HK", "9988.HK", "1810.HK"],
    },
    "0883.HK": {
        # External OFS only — drop 2883 COSL (CNOOC-group affiliate).
        "services": ["3337.HK", "1033.HK", "SLB"],
        # Crude marine logistics stand-in — not affiliate OFS as fake E&P.
        "upstream": ["1138.HK", "1919.HK", "0316.HK"],
        "midstream": ["0144.HK", "1138.HK", "1919.HK"],
        # Independent specialty chem / fertiliser offtakers — not Kunlun (PetroChina gas)
        # or Ganfeng lithium; not Sinopec-group 0338/0934 plants.
        "refining": ["0148.HK", "0189.HK", "1866.HK"],
        "marketing": ["2688.HK", "1193.HK", "0384.HK"],
    },
    "1299.HK": {
        "reinsurance": ["1508.HK"],
        "data": ["6030.HK", "0700.HK", "3888.HK"],
        "investments": ["0005.HK", "1398.HK", "0388.HK"],
        "distribution": ["0005.HK", "2388.HK", "2888.HK"],
        # Independent pharma / medical — not rival-ecosystem 1833 Good Doctor.
        "claims": ["1093.HK", "1177.HK"],
    },
    "0386.HK": {
        # External OFS — drop 1033 Sinopec Oilfield Service (group affiliate).
        "services": ["2883.HK", "3337.HK", "SLB"],
        # External crude marine logistics — not affiliate OFS as fake upstream.
        "upstream": ["1138.HK", "1919.HK", "0316.HK"],
        "midstream": ["0144.HK", "1138.HK", "1919.HK"],
        # Independent specialty chem / fertiliser offtakers — keep distinct from
        # retail gas marketing; not Kunlun (PetroChina) or Ganfeng lithium.
        "refining": ["0148.HK", "0189.HK", "1866.HK"],
        "marketing": ["2688.HK", "1193.HK", "0384.HK"],
    },
    # Batch 3 — internet / ecommerce / games
    "9618.HK": {
        "supply": ["2020.HK", "2331.HK", "2319.HK"],
        # External warehouse/port/liner — 1308 SITC belongs here (not last-mile);
        # not 2618 JD Logistics (group affiliate).
        "fulfillment": ["0598.HK", "0152.HK", "1308.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["9888.HK", "1024.HK", "9626.HK"],
        # Express/parcel only — no ocean liners; not 2618 JD Logistics affiliate.
        "lastmile": ["2057.HK", "1519.HK", "6936.HK"],
    },
    "9888.HK": {
        "infra": ["9698.HK", "3896.HK", "0788.HK"],
        "distribution": ["0941.HK", "0762.HK", "1810.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "advertisers": ["2020.HK", "2331.HK", "2319.HK"],
    },
    "9999.HK": {
        # Cloud/IDC/CDN — China Telecom, not China Tower (tower ≠ game infra).
        "infra": ["9698.HK", "3896.HK", "0728.HK"],
        "distribution": ["0941.HK", "0762.HK", "1810.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        # External UA / co-publish — not self-built studios; rivals stay off stages.
        "ua-publish": ["1024.HK", "9626.HK", "9888.HK"],
    },
    "1024.HK": {
        "infra": ["9698.HK", "3896.HK", "0728.HK"],
        "distribution": ["0941.HK", "0762.HK", "1810.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "advertisers": ["2020.HK", "2331.HK", "2319.HK"],
        "game-publish": ["1119.HK", "0777.HK", "0799.HK"],
    },
    "9626.HK": {
        "infra": ["9698.HK", "3896.HK", "0728.HK"],
        "distribution": ["0941.HK", "0762.HK", "1810.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "advertisers": ["2020.HK", "2331.HK", "2319.HK"],
        "game-publish": ["1119.HK", "0777.HK", "0799.HK"],
    },
    "0772.HK": {
        "infra": ["9698.HK", "3896.HK", "0788.HK"],
        "distribution": ["0941.HK", "0762.HK", "1810.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "advertisers": ["2020.HK", "2331.HK", "2319.HK"],
    },
    "1698.HK": {
        "labels": ["UMG", "SONY", "WMG"],
        "infra": ["9698.HK", "3896.HK", "0728.HK"],
        "distribution": ["0941.HK", "0762.HK", "1810.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "advertisers": ["2020.HK", "2331.HK", "2319.HK"],
    },
    # Batch 4 — insurance (align 2318/1299 scrub)
    "2628.HK": {
        "reinsurance": ["1508.HK"],
        "data": ["6030.HK", "0700.HK", "3888.HK"],
        "investments": ["1398.HK", "0939.HK", "0388.HK"],
        "distribution": ["1398.HK", "0939.HK", "3988.HK"],
        "claims": ["1093.HK", "1177.HK"],
    },
    "2601.HK": {
        "reinsurance": ["1508.HK"],
        "data": ["6030.HK", "0700.HK", "3888.HK"],
        "investments": ["1398.HK", "0939.HK", "0388.HK"],
        "distribution": ["1398.HK", "0939.HK", "3988.HK"],
        "claims": ["1093.HK", "1177.HK"],
    },
    "1339.HK": {
        "reinsurance": ["1508.HK"],
        "data": ["6030.HK", "0700.HK", "3888.HK"],
        "investments": ["1398.HK", "0939.HK", "0388.HK"],
        "distribution": ["1398.HK", "0939.HK", "3988.HK"],
        "claims": ["1093.HK", "1177.HK"],
    },
    "2378.HK": {
        "reinsurance": ["1508.HK"],
        "data": ["6030.HK", "0700.HK", "3888.HK"],
        "investments": ["0005.HK", "1398.HK", "0388.HK"],
        "distribution": ["0005.HK", "2388.HK", "2888.HK"],
        "claims": ["1093.HK", "1177.HK"],
    },
    "0966.HK": {
        "reinsurance": ["1508.HK"],
        "data": ["6030.HK", "0700.HK", "3888.HK"],
        "investments": ["1398.HK", "0939.HK", "0388.HK"],
        "distribution": ["1398.HK", "0939.HK", "3988.HK"],
        "claims": ["1093.HK", "1177.HK"],
    },
    # Batch 4 — telecom (align 0941 Batch0 devices scrub)
    "0728.HK": {        # Optical / RAN / antenna — YOFC fiber, not ASMPT semiconductor assembly gear.
        "equipment": ["0763.HK", "2342.HK", "6869.HK"],
        "towers": ["0788.HK", "2342.HK", "0763.HK"],
        # Keep devices pinned to HK OEMs — do not fall through to telecom-v1 AAPL/Samsung/SONY.
        "devices": ["1810.HK", "0992.HK", "1070.HK"],
        "content": ["0700.HK", "0772.HK", "1698.HK"],
        "customers": ["9988.HK", "3888.HK", "1398.HK"],
    },
    "0762.HK": {        "equipment": ["0763.HK", "2342.HK", "6869.HK"],
        "towers": ["0788.HK", "2342.HK", "0763.HK"],
        "devices": ["1810.HK", "0992.HK", "1070.HK"],
        "content": ["0700.HK", "0772.HK", "1698.HK"],
        "customers": ["9988.HK", "3888.HK", "1398.HK"],
    },
    "6823.HK": {        "equipment": ["0763.HK", "2342.HK", "6869.HK"],
        "towers": ["0788.HK", "2342.HK", "0763.HK"],
        "devices": ["1810.HK", "0992.HK", "1070.HK"],
        "content": ["0700.HK", "0772.HK", "1698.HK"],
        "customers": ["9988.HK", "3888.HK", "1398.HK"],
    },
    "0008.HK": {        "equipment": ["0763.HK", "2342.HK", "6869.HK"],
        "towers": ["0788.HK", "2342.HK", "0763.HK"],
        "devices": ["1810.HK", "0992.HK", "1070.HK"],
        "content": ["0700.HK", "0772.HK", "1698.HK"],
        "customers": ["9988.HK", "3888.HK", "1398.HK"],
    },
    # Batch 5i — OEM
    "0992.HK": {
        "materials": ["2899.HK", "0868.HK", "1378.HK"],
        "components": ["TSM", "0981.HK", "1347.HK"],
        "assembly": ["3296.HK", "0285.HK", "2038.HK"],
        "distribution": ["2057.HK", "1519.HK", "0316.HK"],
        "retail": ["0941.HK", "0762.HK", "0728.HK"],
    },
    "1070.HK": {
        "materials": ["2899.HK", "0868.HK", "1378.HK"],
        "components": ["TSM", "0981.HK", "1347.HK"],
        "assembly": ["3296.HK", "0285.HK", "2038.HK"],
        "distribution": ["2057.HK", "1519.HK", "0316.HK"],
        "retail": ["0941.HK", "0762.HK", "0728.HK"],
    },
    # Batch 5i — EMS / ODM (assembly stage = brand OEM customers)
    "0285.HK": {
        "materials": ["2899.HK", "0868.HK", "1378.HK"],
        "components": ["TSM", "0981.HK", "1347.HK"],
        "assembly": ["1810.HK", "0992.HK", "1070.HK"],
        "distribution": ["2057.HK", "1519.HK", "0316.HK"],
        "retail": ["0941.HK", "0762.HK", "9988.HK"],
    },
    "3296.HK": {
        "materials": ["2899.HK", "0868.HK", "1378.HK"],
        "components": ["TSM", "0981.HK", "1347.HK"],
        "assembly": ["1810.HK", "0992.HK", "1070.HK"],
        "distribution": ["2057.HK", "1519.HK", "0316.HK"],
        "retail": ["0941.HK", "0762.HK", "9988.HK"],
    },
    "2038.HK": {
        "materials": ["2899.HK", "0868.HK", "1378.HK"],
        "components": ["TSM", "0981.HK", "1347.HK"],
        "assembly": ["1810.HK", "0992.HK", "1070.HK"],
        "distribution": ["2057.HK", "1519.HK", "0316.HK"],
        "retail": ["0941.HK", "0762.HK", "9988.HK"],
    },
    # Batch 2 — PetroChina IOC / coal / COSL
    "0857.HK": {
        # External OFS (2883 is listed CNOOC-group OFS — OK as PetroChina supplier).
        "services": ["2883.HK", "3337.HK", "SLB"],
        "midstream": ["1138.HK", "1919.HK", "0144.HK"],
        "chemicals": ["0148.HK", "0189.HK", "1866.HK"],
        "equipment": ["1072.HK", "2727.HK", "1157.HK"],
        "customers": ["0002.HK", "1816.HK", "0293.HK"],
    },
    "1088.HK": {
        "equipment": ["1157.HK", "1766.HK", "3898.HK"],
        "logistics": ["0390.HK", "0144.HK", "1919.HK"],
        "power": ["1816.HK", "0836.HK", "0902.HK"],
        "chem": ["0148.HK", "0189.HK", "1866.HK"],
    },
    "1171.HK": {
        "equipment": ["1157.HK", "1766.HK", "3898.HK"],
        "logistics": ["0390.HK", "0144.HK", "1919.HK"],
        "power": ["1816.HK", "0836.HK", "0902.HK"],
        "chem": ["0148.HK", "0189.HK", "1866.HK"],
    },
    "1898.HK": {
        "equipment": ["1157.HK", "1766.HK", "3898.HK"],
        "logistics": ["0390.HK", "0144.HK", "1919.HK"],
        "power": ["1816.HK", "0836.HK", "0902.HK"],
        "chem": ["0148.HK", "0189.HK", "1866.HK"],
    },
    "2883.HK": {
        # Equipment OEMs — OFS peers stay on rival arc (stage∩rival=∅).
        "equipment": ["1072.HK", "2727.HK", "1157.HK"],
        # EPC / project contractors — not OFS peers (label patched in builder).
        "services": ["0390.HK", "1800.HK", "3311.HK"],
        # Parent/group oil majors are customers, not rivals.
        "upstream": ["0883.HK", "0857.HK", "0386.HK"],
        "midstream": ["1138.HK", "1919.HK", "0144.HK"],
        "customers": ["0002.HK", "1816.HK", "0293.HK"],
    },
    # Batch 5a — property developers (shared stages; no affiliate PM)
    "0016.HK": {
        "materials": ["0914.HK", "1378.HK", "2009.HK"],
        "contractors": ["1800.HK", "3311.HK", "0390.HK"],
        "financing": ["0005.HK", "2388.HK", "1398.HK"],
        "sales": ["2423.HK", "0700.HK", "1024.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
    },
    "1109.HK": {
        "materials": ["0914.HK", "1378.HK", "2009.HK"],
        "contractors": ["1800.HK", "3311.HK", "0390.HK"],
        "financing": ["1398.HK", "0939.HK", "0005.HK"],
        # External sales reach — not 1209 Mixc (CR group affiliate).
        "sales": ["2423.HK", "0700.HK", "1024.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
    },
    "1113.HK": {
        "materials": ["0914.HK", "1378.HK", "2009.HK"],
        "contractors": ["1800.HK", "3311.HK", "0390.HK"],
        "financing": ["0005.HK", "2388.HK", "1398.HK"],
        "sales": ["2423.HK", "0700.HK", "1024.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
    },
    "1972.HK": {
        "materials": ["0914.HK", "1378.HK", "2009.HK"],
        "contractors": ["1800.HK", "3311.HK", "0390.HK"],
        "financing": ["0005.HK", "2388.HK", "1398.HK"],
        "sales": ["2423.HK", "0700.HK", "1024.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
    },
    "0688.HK": {
        "materials": ["0914.HK", "1378.HK", "2009.HK"],
        "contractors": ["1800.HK", "3311.HK", "0390.HK"],
        "financing": ["1398.HK", "0939.HK", "0005.HK"],
        "sales": ["2423.HK", "0700.HK", "1024.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
    },
    "0012.HK": {
        "materials": ["0914.HK", "1378.HK", "2009.HK"],
        "contractors": ["1800.HK", "3311.HK", "0390.HK"],
        "financing": ["0005.HK", "2388.HK", "1398.HK"],
        "sales": ["2423.HK", "0700.HK", "1024.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
    },
    "0083.HK": {
        "materials": ["0914.HK", "1378.HK", "2009.HK"],
        "contractors": ["1800.HK", "3311.HK", "0390.HK"],
        "financing": ["0005.HK", "2388.HK", "1398.HK"],
        "sales": ["2423.HK", "0700.HK", "1024.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
    },

    # Batch 5b — property management (no group developer affiliates on stages)
    "1209.HK": {
        # Mainland building energy — not HK CLP/Towngas; not 1193/0836 CR-group utilities.
        "energy": ["2688.HK", "0384.HK", "0135.HK"],
        "tech": ["0700.HK", "3888.HK", "1810.HK"],
        "insurance": ["2318.HK", "2328.HK", "2601.HK"],
        "vas": ["3690.HK", "9988.HK", "9618.HK"],
        # External mainland owners — not 1109 CR Land (group affiliate); not HK landlords.
        "owners": ["0960.HK", "0688.HK", "2202.HK"],
    },
    "6098.HK": {
        "energy": ["2688.HK", "1193.HK", "0384.HK"],
        "tech": ["0700.HK", "3888.HK", "1810.HK"],
        "insurance": ["2318.HK", "2328.HK", "2601.HK"],
        "vas": ["3690.HK", "9988.HK", "9618.HK"],
        # Not 2007 Country Garden Holdings (group affiliate).
        "owners": ["0960.HK", "0688.HK", "1109.HK"],
    },
    "2869.HK": {
        "energy": ["2688.HK", "1193.HK", "0384.HK"],
        "tech": ["0700.HK", "3888.HK", "1810.HK"],
        "insurance": ["2318.HK", "2328.HK", "2601.HK"],
        "vas": ["3690.HK", "9988.HK", "9618.HK"],
        # Not 3900 Greentown China (group affiliate).
        "owners": ["0960.HK", "0688.HK", "2202.HK"],
    },
    "2669.HK": {
        "energy": ["2688.HK", "1193.HK", "0384.HK"],
        "tech": ["0700.HK", "3888.HK", "1810.HK"],
        "insurance": ["2318.HK", "2328.HK", "2601.HK"],
        "vas": ["3690.HK", "9988.HK", "9618.HK"],
        # Not 0688 COLI (group affiliate).
        "owners": ["0960.HK", "1109.HK", "2202.HK"],
    },
    "3316.HK": {
        "energy": ["2688.HK", "1193.HK", "0384.HK"],
        "tech": ["0700.HK", "3888.HK", "1810.HK"],
        "insurance": ["2318.HK", "2328.HK", "2601.HK"],
        "vas": ["3690.HK", "9988.HK", "9618.HK"],
        # Mainland developers who outsource PM — not HK landlords 0016/1113/1972.
        "owners": ["0960.HK", "0688.HK", "2202.HK"],
    },

    # Batch 5c — retail REIT / landlords (HK peers; tenants = brand/F&B only)
    "0823.HK": {
        "construction": ["1800.HK", "3311.HK", "0390.HK"],
        "systems": ["0002.HK", "0003.HK", "2688.HK"],
        "proptech": ["0700.HK", "3888.HK", "1810.HK"],
        # Brand / F&B mall tenants only — not 3690 Meituan.
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
        "capital": ["0005.HK", "2388.HK", "1398.HK"],
    },
    "1997.HK": {
        # External chain only — not 0004 Wharf Holdings (group affiliate).
        "construction": ["1800.HK", "3311.HK", "0390.HK"],
        "systems": ["0002.HK", "0003.HK", "2688.HK"],
        "proptech": ["0700.HK", "3888.HK", "1810.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
        "capital": ["0005.HK", "2388.HK", "1398.HK"],
    },
    "0101.HK": {
        # External chain only — not 0010 Hang Lung Group (group affiliate).
        "construction": ["1800.HK", "3311.HK", "0390.HK"],
        "systems": ["0002.HK", "0003.HK", "2688.HK"],
        "proptech": ["0700.HK", "3888.HK", "1810.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
        "capital": ["0005.HK", "2388.HK", "1398.HK"],
    },
    "2778.HK": {
        # External chain only — not 0041 Great Eagle (sponsor affiliate).
        "construction": ["1800.HK", "3311.HK", "0390.HK"],
        "systems": ["0002.HK", "0003.HK", "2688.HK"],
        "proptech": ["0700.HK", "3888.HK", "1810.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
        "capital": ["0005.HK", "2388.HK", "1398.HK"],
    },
    "0778.HK": {
        "construction": ["1800.HK", "3311.HK", "0390.HK"],
        "systems": ["0002.HK", "0003.HK", "2688.HK"],
        "proptech": ["0700.HK", "3888.HK", "1810.HK"],
        "tenants": ["2020.HK", "9987.HK", "6862.HK"],
        "capital": ["0005.HK", "2388.HK", "1398.HK"],
    },

    # Batch 5d — innovative biotech (external CDMO/CRO/wholesale/payers; no cross-stage dups)
    # api = manufacturing CDMO only (XDC/Asymchem/WuXi Bio); Pharmaron 3759 is CRO → clinical.
    "6160.HK": {
        "tools-cdmo": ["2359.HK", "1548.HK", "2228.HK"],
        "api": ["2268.HK", "6821.HK", "2269.HK"],
        "clinical": ["3347.HK", "6127.HK", "3759.HK"],
        "wholesale": ["1099.HK", "2607.HK", "3320.HK"],
        "payers": ["2318.HK", "1299.HK", "1339.HK"],
    },
    "1801.HK": {
        "tools-cdmo": ["2359.HK", "1548.HK", "2228.HK"],
        "api": ["2268.HK", "6821.HK", "2269.HK"],
        "clinical": ["3347.HK", "6127.HK", "3759.HK"],
        "wholesale": ["1099.HK", "2607.HK", "3320.HK"],
        "payers": ["2318.HK", "1299.HK", "1339.HK"],
    },
    "9926.HK": {
        "tools-cdmo": ["2359.HK", "1548.HK", "2228.HK"],
        "api": ["2268.HK", "6821.HK", "2269.HK"],
        "clinical": ["3347.HK", "6127.HK", "3759.HK"],
        "wholesale": ["1099.HK", "2607.HK", "3320.HK"],
        "payers": ["2318.HK", "1299.HK", "1339.HK"],
    },
    "9995.HK": {
        "tools-cdmo": ["2359.HK", "1548.HK", "2228.HK"],
        "api": ["2268.HK", "6821.HK", "2269.HK"],
        "clinical": ["3347.HK", "6127.HK", "3759.HK"],
        "wholesale": ["1099.HK", "2607.HK", "3320.HK"],
        "payers": ["2318.HK", "1299.HK", "1339.HK"],
    },
    "9688.HK": {
        "tools-cdmo": ["2359.HK", "1548.HK", "2228.HK"],
        "api": ["2268.HK", "6821.HK", "2269.HK"],
        "clinical": ["3347.HK", "6127.HK", "3759.HK"],
        "wholesale": ["1099.HK", "2607.HK", "3320.HK"],
        "payers": ["2318.HK", "1299.HK", "1339.HK"],
    },
    "1530.HK": {
        "tools-cdmo": ["2359.HK", "1548.HK", "2228.HK"],
        "api": ["2268.HK", "6821.HK", "2269.HK"],
        "clinical": ["3347.HK", "6127.HK", "3759.HK"],
        "wholesale": ["1099.HK", "2607.HK", "3320.HK"],
        "payers": ["2318.HK", "1299.HK", "1339.HK"],
    },

    # Batch 5e — securities brokers (HKEX on clearing only; peer brokers on rival arc)
    "6030.HK": {
        "clearing": ["0388.HK", "0005.HK", "2388.HK"],
        "funding": ["1398.HK", "0939.HK", "3988.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "institutions": ["2318.HK", "1299.HK", "1339.HK"],
        "retail": ["9988.HK", "1024.HK", "3690.HK"],
    },
    "2611.HK": {
        "clearing": ["0388.HK", "0005.HK", "2388.HK"],
        "funding": ["1398.HK", "0939.HK", "3988.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "institutions": ["2318.HK", "1299.HK", "1339.HK"],
        "retail": ["9988.HK", "1024.HK", "3690.HK"],
    },
    "1776.HK": {
        "clearing": ["0388.HK", "0005.HK", "2388.HK"],
        "funding": ["1398.HK", "0939.HK", "3988.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "institutions": ["2318.HK", "1299.HK", "1339.HK"],
        "retail": ["9988.HK", "1024.HK", "3690.HK"],
    },
    "6886.HK": {
        "clearing": ["0388.HK", "0005.HK", "2388.HK"],
        "funding": ["1398.HK", "0939.HK", "3988.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "institutions": ["2318.HK", "1299.HK", "1339.HK"],
        "retail": ["9988.HK", "1024.HK", "3690.HK"],
    },
    "3908.HK": {
        "clearing": ["0388.HK", "0005.HK", "2388.HK"],
        "funding": ["1398.HK", "0939.HK", "3988.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "institutions": ["2318.HK", "1299.HK", "1339.HK"],
        "retail": ["9988.HK", "1024.HK", "3690.HK"],
    },
    "6099.HK": {
        "clearing": ["0388.HK", "0005.HK", "2388.HK"],
        "funding": ["1398.HK", "0939.HK", "3988.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "institutions": ["2318.HK", "1299.HK", "1339.HK"],
        "retail": ["9988.HK", "1024.HK", "3690.HK"],
    },
    "6066.HK": {
        "clearing": ["0388.HK", "0005.HK", "2388.HK"],
        "funding": ["1398.HK", "0939.HK", "3988.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "institutions": ["2318.HK", "1299.HK", "1339.HK"],
        "retail": ["9988.HK", "1024.HK", "3690.HK"],
    },

    # Batch 5f — CXO (WuXi sisters off stages)
    "2359.HK": {
        "utilities": ["0002.HK", "0003.HK", "2688.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "customers": ["6160.HK", "1801.HK", "9926.HK"],
        "logistics": ["2057.HK", "1519.HK", "6936.HK"],
        "funding": ["0005.HK", "1398.HK", "0939.HK"],
    },
    "2269.HK": {
        "utilities": ["0002.HK", "0003.HK", "2688.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "customers": ["6160.HK", "1801.HK", "9926.HK"],
        "logistics": ["2057.HK", "1519.HK", "6936.HK"],
        "funding": ["0005.HK", "1398.HK", "0939.HK"],
    },
    "3759.HK": {
        "utilities": ["0002.HK", "0003.HK", "2688.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "customers": ["6160.HK", "1801.HK", "9926.HK"],
        "logistics": ["2057.HK", "1519.HK", "6936.HK"],
        "funding": ["0005.HK", "1398.HK", "0939.HK"],
    },
    "2268.HK": {
        "utilities": ["0002.HK", "0003.HK", "2688.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "customers": ["6160.HK", "1801.HK", "9926.HK"],
        "logistics": ["2057.HK", "1519.HK", "6936.HK"],
        "funding": ["0005.HK", "1398.HK", "0939.HK"],
    },
    "1548.HK": {
        "utilities": ["0002.HK", "0003.HK", "2688.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "customers": ["6160.HK", "1801.HK", "9926.HK"],
        "logistics": ["2057.HK", "1519.HK", "6936.HK"],
        "funding": ["0005.HK", "1398.HK", "0939.HK"],
    },
    "6821.HK": {
        "utilities": ["0002.HK", "0003.HK", "2688.HK"],
        "tech": ["0700.HK", "3888.HK", "9698.HK"],
        "customers": ["6160.HK", "1801.HK", "9926.HK"],
        "logistics": ["2057.HK", "1519.HK", "6936.HK"],
        "funding": ["0005.HK", "1398.HK", "0939.HK"],
    },


    # Batch 5g — foundry hubs (wafers / process chem / specialty gas — not mining)
    # equipment = wafer-fab tools (NAURA/AMEC/TEL) — not ASMPT packaging/SMT.
    "0981.HK": {
        "equipment": ["002371.SZ", "688012.SS", "8035.T"],
        "materials": ["4063.T", "ENTG", "4091.T"],
        "osat": ["600584.SS", "002156.SZ", "AMKR"],
        "fabless": ["6809.HK", "3986.HK", "0501.HK"],
        "platforms": ["1810.HK", "0992.HK", "1211.HK"],
    },
    "1347.HK": {
        "equipment": ["002371.SZ", "688012.SS", "8035.T"],
        "materials": ["4063.T", "ENTG", "4091.T"],
        "osat": ["600584.SS", "002156.SZ", "AMKR"],
        "fabless": ["6809.HK", "3986.HK", "0501.HK"],
        "platforms": ["1810.HK", "0992.HK", "1211.HK"],
    },
    # Batch 5g — fabless hubs (channel = electronics distributors, not EMS)
    # osat-memory = HBM/DRAM suppliers (not OSAT packaging houses).
    # Avoid 005930.KS / 2344.TW here — they sit on OmniVision / Gigadevice rival arcs.
    "6809.HK": {
        "equipment": ["002371.SZ", "688012.SS", "8035.T"],
        "foundry": ["0981.HK", "1347.HK", "TSM"],
        "osat-memory": ["000660.KS", "MU", "2408.TW"],
        "customers": ["1810.HK", "0992.HK", "1211.HK"],
        "channel": ["AVT", "ARW", "SNX"],
    },
    "3986.HK": {
        "equipment": ["002371.SZ", "688012.SS", "8035.T"],
        "foundry": ["0981.HK", "1347.HK", "TSM"],
        "osat-memory": ["000660.KS", "MU", "2408.TW"],
        "customers": ["1810.HK", "0992.HK", "1211.HK"],
        "channel": ["AVT", "ARW", "SNX"],
    },
    "0501.HK": {
        "equipment": ["002371.SZ", "688012.SS", "8035.T"],
        "foundry": ["0981.HK", "1347.HK", "TSM"],
        "osat-memory": ["000660.KS", "MU", "2408.TW"],
        "customers": ["1810.HK", "0992.HK", "1211.HK"],
        "channel": ["AVT", "ARW", "SNX"],
    },

    # Batch 5h — optical / communications (fiber/glass materials — not Zijin Mining)
    "3308.HK": {
        "materials": ["6869.HK", "0868.HK", "GLW"],
        "chips": ["0981.HK", "6809.HK", "0501.HK"],
        "modules": ["0285.HK", "2038.HK", "0522.HK"],
        "customers": ["0941.HK", "0762.HK", "1810.HK"],
        "logistics": ["2057.HK", "1519.HK", "0316.HK"],
    },
    "0763.HK": {
        "materials": ["6869.HK", "0868.HK", "GLW"],
        "chips": ["0981.HK", "1347.HK", "6809.HK"],
        "modules": ["0285.HK", "2038.HK", "0522.HK"],
        "customers": ["0941.HK", "0762.HK", "0728.HK"],
        "logistics": ["2057.HK", "1519.HK", "0316.HK"],
    },
    # YOFC: energy/utilities + drawing specialty gases (He) / industrial gas majors.
    # Fiber/preform product peers (Hengtong/Shin-Etsu/Corning/Fujikura) stay on rivals only.
    "6869.HK": {
        "materials": ["2688.HK", "0386.HK", "0002.HK"],
        "chips": ["4091.T", "LIN", "APD"],
        "modules": ["0285.HK", "2038.HK", "3308.HK"],
        "customers": ["0941.HK", "0762.HK", "0763.HK"],
        "logistics": ["2057.HK", "1519.HK", "0316.HK"],
    },
    "2382.HK": {
        "materials": ["6869.HK", "0868.HK", "GLW"],
        "chips": ["0981.HK", "6809.HK", "1347.HK"],
        "modules": ["0285.HK", "2038.HK", "0522.HK"],
        "customers": ["1810.HK", "0992.HK", "1211.HK"],
        "logistics": ["2057.HK", "1519.HK", "0316.HK"],
    },
    "2018.HK": {
        "materials": ["6869.HK", "0868.HK", "GLW"],
        "chips": ["0981.HK", "6809.HK", "0501.HK"],
        "modules": ["2038.HK", "0522.HK", "2317.TW"],
        "customers": ["1810.HK", "0941.HK", "1211.HK"],
        "logistics": ["2057.HK", "1519.HK", "0316.HK"],
    },
    # Batch 5j — CATL battery + EV / auto OEMs
    "3750.HK": {
        "materials": ["1772.HK", "3993.HK", "ALB"],
        "equipment": ["0470.HK", "688006.SS", "300124.SZ"],
        "cell-materials": ["002812.SZ", "002709.SZ", "603659.SS"],
        "customers": ["2015.HK", "9868.HK", "0175.HK"],
        "logistics": ["1919.HK", "0316.HK", "1308.HK"],
    },
    "2015.HK": {
        "materials": ["2899.HK", "3800.HK"],
        "components": ["3750.HK", "1316.HK", "2018.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],
        "energy": ["3800.HK", "2688.HK", "1193.HK"],
    },
    "9868.HK": {
        "materials": ["2899.HK", "3800.HK"],
        "components": ["3750.HK", "1316.HK", "2018.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],
        "energy": ["3800.HK", "2688.HK", "1193.HK"],
    },
    "9866.HK": {
        "materials": ["2899.HK", "3800.HK"],
        "components": ["3750.HK", "1316.HK", "2018.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],
        "energy": ["3800.HK", "2688.HK", "1193.HK"],
    },
    "0175.HK": {
        "materials": ["2899.HK", "3800.HK"],
        "components": ["3750.HK", "1316.HK", "2018.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],
        "energy": ["3800.HK", "2688.HK", "1193.HK"],
    },
    "1211.HK": {
        # CATL = battery (components), not raw materials; glass stays Tier-1 assembly.
        "materials": ["2899.HK", "3800.HK"],
        "components": ["3750.HK", "1316.HK", "2018.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],  # Tier-1 body/chassis — not EMS
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],  # China auto dealerships (中升／美東／永達)
        # Charging / energy services — no CATL duplicate; thin gas utilities as grid proxies.
        "energy": ["3800.HK", "2688.HK", "1193.HK"],
    },
    # Batch 5k — container liners
    "1919.HK": {
        "shipbuilding": ["600150.SS", "0317.HK", "BS6.SI"],
        "bunker-fuel": ["0386.HK", "0857.HK", "0883.HK"],
        "ports": ["0144.HK", "6198.HK", "2880.HK"],
        "inland-logistics": ["6936.HK", "0598.HK", "2618.HK"],
        "shippers": ["9988.HK", "9618.HK", "1810.HK"],
    },
    "0316.HK": {
        "shipbuilding": ["600150.SS", "0317.HK", "BS6.SI"],
        "bunker-fuel": ["0386.HK", "0857.HK", "0883.HK"],
        "ports": ["0144.HK", "6198.HK", "2880.HK"],
        "inland-logistics": ["6936.HK", "0598.HK", "2618.HK"],
        "shippers": ["9988.HK", "9618.HK", "1810.HK"],
    },
    "1308.HK": {
        "shipbuilding": ["600150.SS", "0317.HK", "BS6.SI"],
        "bunker-fuel": ["0386.HK", "0857.HK", "0883.HK"],
        "ports": ["0144.HK", "6198.HK", "2880.HK"],
        "inland-logistics": ["6936.HK", "0598.HK", "2618.HK"],
        "shippers": ["9988.HK", "9618.HK", "1810.HK"],
    },
    "2510.HK": {
        "shipbuilding": ["600150.SS", "0317.HK", "BS6.SI"],
        "bunker-fuel": ["0386.HK", "0857.HK", "0883.HK"],
        "ports": ["0144.HK", "6198.HK", "2880.HK"],
        "inland-logistics": ["6936.HK", "0598.HK", "2618.HK"],
        "shippers": ["9988.HK", "9618.HK", "1810.HK"],
    },
    # Batch 5l — port operators (peer ports on rival arc only)
    "0144.HK": {
        "equipment": ["600320.SS", "1157.HK", "1800.HK"],
        "carriers": ["1919.HK", "0316.HK", "1308.HK"],
        "inland-logistics": ["0598.HK", "6936.HK", "2618.HK"],
        "energy": ["0386.HK", "0857.HK", "2688.HK"],
        "shippers": ["9988.HK", "9618.HK", "1810.HK"],
    },
    "6198.HK": {
        "equipment": ["600320.SS", "1157.HK", "1800.HK"],
        "carriers": ["1919.HK", "0316.HK", "1308.HK"],
        "inland-logistics": ["0598.HK", "6936.HK", "2618.HK"],
        "energy": ["0386.HK", "0857.HK", "2688.HK"],
        "shippers": ["9988.HK", "9618.HK", "1810.HK"],
    },
    "2880.HK": {
        "equipment": ["600320.SS", "1157.HK", "1800.HK"],
        "carriers": ["1919.HK", "0316.HK", "1308.HK"],
        "inland-logistics": ["0598.HK", "6936.HK", "2618.HK"],
        "energy": ["0386.HK", "0857.HK", "2688.HK"],
        "shippers": ["9988.HK", "9618.HK", "1810.HK"],
    },
    "1199.HK": {
        "equipment": ["600320.SS", "1157.HK", "1800.HK"],
        # COSCO Holdings is a liner customer of COSCO Ports — not a rival.
        "carriers": ["1919.HK", "0316.HK", "1308.HK"],
        "inland-logistics": ["0598.HK", "6936.HK", "2618.HK"],
        "energy": ["0386.HK", "0857.HK", "2688.HK"],
        "shippers": ["9988.HK", "9618.HK", "1810.HK"],
    },
    # Qinhuangdao = coal / bulk port — not container e-comm template.
    "3369.HK": {
        "equipment": ["600320.SS", "1157.HK", "1800.HK"],
        # Dry-bulk / energy marine callers + freight forwarder — not container lessor 2866.
        "carriers": ["2343.HK", "1138.HK", "0598.HK"],
        # Coal rail hinterland — not JD parcel 2618.
        "inland-logistics": ["0390.HK", "1766.HK", "1186.HK"],
        "energy": ["0836.HK", "0902.HK", "1816.HK"],  # thermal / power offtakers
        "shippers": ["1088.HK", "1171.HK", "1898.HK"],  # coal producers
    },
    # Batch 5m — express / parcel (external linehaul; no hub-owned fleet as upstream)
    "6936.HK": {
        "equipment": ["300124.SZ", "1157.HK", "0179.HK"],
        "linehaul": ["0753.HK", "1055.HK", "0670.HK"],
        "shippers": ["9988.HK", "3690.HK", "1810.HK"],
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "settlement": ["0005.HK", "1398.HK", "6060.HK"],
    },
    "2057.HK": {
        "equipment": ["300124.SZ", "1157.HK", "0179.HK"],
        "linehaul": ["0753.HK", "1055.HK", "0670.HK"],
        "shippers": ["9988.HK", "3690.HK", "1810.HK"],
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "settlement": ["0005.HK", "1398.HK", "6060.HK"],
    },
    "1519.HK": {
        "equipment": ["300124.SZ", "1157.HK", "0179.HK"],
        "linehaul": ["0753.HK", "1055.HK", "0670.HK"],
        "shippers": ["9988.HK", "3690.HK", "1810.HK"],
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "settlement": ["0005.HK", "1398.HK", "6060.HK"],
    },
    # JD Logistics — no 9618 JD.com parent on shippers.
    "2618.HK": {
        "equipment": ["300124.SZ", "1157.HK", "0179.HK"],
        "linehaul": ["0753.HK", "1055.HK", "0670.HK"],
        "shippers": ["9988.HK", "3690.HK", "1810.HK"],
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "settlement": ["0005.HK", "1398.HK", "6060.HK"],
    },
    # KLN — no 6936 SF parent on rivals (see COMPETITORS).
    "0636.HK": {
        "equipment": ["300124.SZ", "1157.HK", "0179.HK"],
        "linehaul": ["0753.HK", "1055.HK", "0293.HK"],
        "shippers": ["9988.HK", "3690.HK", "1810.HK"],
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "settlement": ["0005.HK", "1398.HK", "6060.HK"],
    },
    # Batch 5n — infra EPC (external equipment/materials; peer EPC on rivals only)
    "0390.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "systems": ["1766.HK", "3898.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
        "owners": ["0144.HK", "0995.HK", "0002.HK"],
    },
    "1186.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "systems": ["1766.HK", "3898.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
        "owners": ["0144.HK", "0995.HK", "0002.HK"],
    },
    "1800.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "systems": ["1766.HK", "3898.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
        "owners": ["0144.HK", "0995.HK", "0002.HK"],
    },
    "3311.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "systems": ["1766.HK", "3898.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
        "owners": ["0144.HK", "0995.HK", "0002.HK"],
    },
    "1618.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "systems": ["1766.HK", "3898.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
        "owners": ["0144.HK", "0995.HK", "0002.HK"],
    },
    # Batch 5o — city-gas (external wholesale/logistics/equipment/EPC/offtake).
    "0003.HK": {
        "wholesale": ["0135.HK", "0883.HK", "0386.HK"],
        "logistics": ["1138.HK", "0934.HK", "1199.HK"],
        "equipment": ["3393.HK", "1072.HK", "1157.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "offtake": ["0002.HK", "1816.HK", "0868.HK"],
    },
    "2688.HK": {
        "wholesale": ["0135.HK", "0883.HK", "0386.HK"],
        "logistics": ["1138.HK", "0934.HK", "1199.HK"],
        "equipment": ["3393.HK", "1072.HK", "1157.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "offtake": ["0002.HK", "1816.HK", "0868.HK"],
    },
    # Kunlun — no 0857 PetroChina parent on wholesale.
    "0135.HK": {
        "wholesale": ["0883.HK", "0386.HK", "0934.HK"],
        "logistics": ["1138.HK", "1199.HK", "0144.HK"],
        "equipment": ["3393.HK", "1072.HK", "1157.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "offtake": ["0002.HK", "1816.HK", "0868.HK"],
    },
    # CR Gas — offtake uses CLP/CGN/Xinyi; not 0836 CR Power (same group).
    "1193.HK": {
        "wholesale": ["0135.HK", "0883.HK", "0386.HK"],
        "logistics": ["1138.HK", "0934.HK", "1199.HK"],
        "equipment": ["3393.HK", "1072.HK", "1157.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "offtake": ["0002.HK", "1816.HK", "0868.HK"],
    },
    "0384.HK": {
        "wholesale": ["0135.HK", "0883.HK", "0386.HK"],
        "logistics": ["1138.HK", "0934.HK", "1199.HK"],
        "equipment": ["3393.HK", "1072.HK", "1157.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "offtake": ["0002.HK", "1816.HK", "0868.HK"],
    },
    # Batch 5p — restaurant / tea-drink (mall landlords; Meituan traffic).
    "9987.HK": {
        "inputs": ["2319.HK", "0322.HK", "0151.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "stores": ["0823.HK", "1997.HK", "0101.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["3690.HK", "0700.HK", "1024.HK"],
    },
    # Haidilao — no 1579 Yihai affiliate condiment on inputs.
    "6862.HK": {
        "inputs": ["2319.HK", "0322.HK", "0151.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "stores": ["0823.HK", "1997.HK", "0101.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["3690.HK", "0700.HK", "1024.HK"],
    },
    "2097.HK": {
        "inputs": ["2319.HK", "0322.HK", "0151.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "stores": ["0823.HK", "1997.HK", "0101.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["3690.HK", "0700.HK", "1024.HK"],
    },
    "1364.HK": {
        "inputs": ["2319.HK", "0322.HK", "0151.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "stores": ["0823.HK", "1997.HK", "0101.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["3690.HK", "0700.HK", "1024.HK"],
    },
    "0999.HK": {
        "inputs": ["2319.HK", "0322.HK", "0151.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "stores": ["0823.HK", "1997.HK", "0101.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["3690.HK", "0700.HK", "1024.HK"],
    },
    # Batch 5q — sportswear brands (Topsports on stores; peer brands rivals only).
    "2020.HK": {
        "materials": ["2313.HK", "2299.HK", "1440.HK"],
        "manufacturing": ["0551.HK", "1836.HK", "2232.HK"],
        "stores": ["6110.HK", "0823.HK", "1997.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    "2331.HK": {
        "materials": ["2313.HK", "2299.HK", "1440.HK"],
        "manufacturing": ["0551.HK", "1836.HK", "2232.HK"],
        "stores": ["6110.HK", "0823.HK", "1997.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    "1368.HK": {
        "materials": ["2313.HK", "2299.HK", "1440.HK"],
        "manufacturing": ["0551.HK", "1836.HK", "2232.HK"],
        "stores": ["6110.HK", "0823.HK", "1997.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    "1361.HK": {
        "materials": ["2313.HK", "2299.HK", "1440.HK"],
        "manufacturing": ["0551.HK", "1836.HK", "2232.HK"],
        "stores": ["6110.HK", "0823.HK", "1997.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    # Topsports — mall landlords only; brand DTC rivals stay off stages.
    "6110.HK": {
        "materials": ["2313.HK", "2299.HK", "1440.HK"],
        "manufacturing": ["0551.HK", "1836.HK", "2232.HK"],
        "stores": ["0823.HK", "1997.HK", "0101.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    # Batch 5r — Macau casinos (construction / airlines / F&B / payments / China traffic).
    "0027.HK": {
        "construction": ["3311.HK", "1800.HK", "0390.HK"],
        "passenger": ["0293.HK", "0753.HK", "1055.HK"],
        "hospitality": ["9987.HK", "6862.HK", "3690.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "9988.HK"],
    },
    "1928.HK": {
        "construction": ["3311.HK", "1800.HK", "0390.HK"],
        "passenger": ["0293.HK", "0753.HK", "1055.HK"],
        "hospitality": ["9987.HK", "6862.HK", "3690.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "9988.HK"],
    },
    "2282.HK": {
        "construction": ["3311.HK", "1800.HK", "0390.HK"],
        "passenger": ["0293.HK", "0753.HK", "1055.HK"],
        "hospitality": ["9987.HK", "6862.HK", "3690.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "9988.HK"],
    },
    "1128.HK": {
        "construction": ["3311.HK", "1800.HK", "0390.HK"],
        "passenger": ["0293.HK", "0753.HK", "1055.HK"],
        "hospitality": ["9987.HK", "6862.HK", "3690.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "9988.HK"],
    },
    "0880.HK": {
        "construction": ["3311.HK", "1800.HK", "0390.HK"],
        "passenger": ["0293.HK", "0753.HK", "1055.HK"],
        "hospitality": ["9987.HK", "6862.HK", "3690.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "9988.HK"],
    },
    # Batch 5s — beverage CPG (packaging / express / retail+duty-free / payments / traffic).
    "9633.HK": {
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "retail": ["1880.HK", "6808.HK", "9988.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    "1876.HK": {
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "retail": ["1880.HK", "6808.HK", "9988.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    "0168.HK": {
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "retail": ["1880.HK", "6808.HK", "9988.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    "0291.HK": {
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "retail": ["1880.HK", "6808.HK", "9988.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    "0220.HK": {
        "packaging": ["2689.HK", "2314.HK", "1812.HK"],
        "logistics": ["2057.HK", "1519.HK", "2618.HK"],
        "retail": ["1880.HK", "6808.HK", "9988.HK"],
        "payments": ["0005.HK", "1398.HK", "6060.HK"],
        "traffic": ["0700.HK", "1024.HK", "3690.HK"],
    },
    # Batch 5t — expressway operators (equipment / materials / EPC / ITS / financing).
    "0576.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "systems": ["3898.HK", "1766.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0995.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "systems": ["3898.HK", "1766.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0548.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "systems": ["3898.HK", "1766.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0107.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "systems": ["3898.HK", "1766.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0177.HK": {
        "equipment": ["1157.HK", "6031.HK", "3339.HK"],
        "materials": ["0914.HK", "2009.HK", "0323.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "systems": ["3898.HK", "1766.HK", "1072.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    # Batch 5u — water utilities (equipment / chemicals / EPC / energy / financing).
    # Own plants/networks stay off stages; peer water utilities rivals-only.
    "0270.HK": {
        "equipment": ["3393.HK", "1072.HK", "1157.HK"],
        "chemicals": ["0148.HK", "0189.HK", "1866.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "energy": ["0002.HK", "0836.HK", "0902.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0371.HK": {
        "equipment": ["3393.HK", "1072.HK", "1157.HK"],
        "chemicals": ["0148.HK", "0189.HK", "1866.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "energy": ["0002.HK", "0836.HK", "0902.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0855.HK": {
        "equipment": ["3393.HK", "1072.HK", "1157.HK"],
        "chemicals": ["0148.HK", "0189.HK", "1866.HK"],
        "epc": ["1800.HK", "0390.HK", "3311.HK"],
        "energy": ["0002.HK", "0836.HK", "0902.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    # Batch 5v — gold miners (equipment / chemicals / energy / logistics / jewellery).
    # Own mines stay off stages; peer gold miners rivals-only; no 2899 Zijin parent pad.
    "2259.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "jewellery": ["1929.HK", "0590.HK", "0116.HK"],
    },
    "1787.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "jewellery": ["1929.HK", "0590.HK", "0116.HK"],
    },
    "1818.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "jewellery": ["1929.HK", "0590.HK", "0116.HK"],
    },
    "6693.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "jewellery": ["1929.HK", "0590.HK", "0116.HK"],
    },
    "3939.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "jewellery": ["1929.HK", "0590.HK", "0116.HK"],
    },
    # Batch 5w — passenger airlines (jet fuel / IT / airports / cargo / financing).
    # Own fleet/routes stay off stages; peer airlines rivals-only.
    # Airports: true airport operators only — not 0152 Shenzhen International (toll/port).
    "0293.HK": {
        "jet-fuel": ["0386.HK", "0857.HK", "0883.HK"],
        "airline-it": ["0696.HK", "0700.HK", "3888.HK"],
        "airports": ["0694.HK", "0357.HK", "600009.SS"],
        "cargo-logistics": ["2618.HK", "2057.HK", "1919.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "1055.HK": {
        "jet-fuel": ["0386.HK", "0857.HK", "0883.HK"],
        "airline-it": ["0696.HK", "0700.HK", "3888.HK"],
        "airports": ["0694.HK", "0357.HK", "600009.SS"],
        "cargo-logistics": ["2618.HK", "2057.HK", "1919.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0753.HK": {
        "jet-fuel": ["0386.HK", "0857.HK", "0883.HK"],
        "airline-it": ["0696.HK", "0700.HK", "3888.HK"],
        "airports": ["0694.HK", "0357.HK", "600009.SS"],
        "cargo-logistics": ["2618.HK", "2057.HK", "1919.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0670.HK": {
        "jet-fuel": ["0386.HK", "0857.HK", "0883.HK"],
        "airline-it": ["0696.HK", "0700.HK", "3888.HK"],
        "airports": ["0694.HK", "0357.HK", "600009.SS"],
        "cargo-logistics": ["2618.HK", "2057.HK", "1919.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    # Batch 5x — copper miners (equipment / chemicals / energy / logistics / offtake).
    # Own mines/smelters stay off stages; peer copper miners rivals-only.
    "0358.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["1888.HK", "1072.HK", "2727.HK"],
    },
    "1208.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["1888.HK", "1072.HK", "2727.HK"],
    },
    "1258.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["1888.HK", "1072.HK", "2727.HK"],
    },
    "2362.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["1888.HK", "1072.HK", "2727.HK"],
    },
    # Batch 5y — aluminum (equipment / chemicals / energy / logistics / glass-auto offtake).
    # Own bauxite/alumina/smelters stay off stages; peer aluminum rivals-only; no 2068 Chalieco.
    "1378.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["0868.HK", "3606.HK", "2333.HK"],
    },
    "2600.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["0868.HK", "3606.HK", "2333.HK"],
    },
    "2610.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["0868.HK", "3606.HK", "2333.HK"],
    },
    # Batch 5z — integrated steel (equipment / coking-coal / energy / logistics / auto-cement offtake).
    # Own blast furnaces stay off stages; peer steel mills rivals-only.
    "0323.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "coking-coal": ["1088.HK", "1171.HK", "1898.HK"],
        "energy": ["0836.HK", "0902.HK", "1816.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["2333.HK", "2238.HK", "0914.HK"],
    },
    "0347.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "coking-coal": ["1088.HK", "1171.HK", "1898.HK"],
        "energy": ["0836.HK", "0902.HK", "1816.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["2333.HK", "2238.HK", "0914.HK"],
    },
    "1053.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "coking-coal": ["1088.HK", "1171.HK", "1898.HK"],
        "energy": ["0836.HK", "0902.HK", "1816.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "offtake": ["2333.HK", "2238.HK", "0914.HK"],
    },
    # Batch 6a — cement (equipment / energy / logistics / rebar / EPC offtake).
    # Own quarries/kilns stay off stages; peer cement rivals-only; no 0836 on any hub
    # (avoids CR Power affiliate pad on 1313 CR Building Materials).
    # Rebar uses integrated steel mills — not laminate/fluorochem/amino-acid pads.
    "0914.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "energy": ["1088.HK", "0902.HK", "1816.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "rebar": ["0323.HK", "0347.HK", "1053.HK"],
        "offtake": ["1800.HK", "3311.HK", "0390.HK"],
    },
    "6655.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "energy": ["1088.HK", "0902.HK", "1816.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "rebar": ["0323.HK", "0347.HK", "1053.HK"],
        "offtake": ["1800.HK", "3311.HK", "0390.HK"],
    },
    "2009.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "energy": ["1088.HK", "0902.HK", "1816.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "rebar": ["0323.HK", "0347.HK", "1053.HK"],
        "offtake": ["1800.HK", "3311.HK", "0390.HK"],
    },
    "2233.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "energy": ["1088.HK", "0902.HK", "1816.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "rebar": ["0323.HK", "0347.HK", "1053.HK"],
        "offtake": ["1800.HK", "3311.HK", "0390.HK"],
    },
    "1313.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "energy": ["1088.HK", "0902.HK", "1816.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        "rebar": ["0323.HK", "0347.HK", "1053.HK"],
        "offtake": ["1800.HK", "3311.HK", "0390.HK"],
    },
    # Batch 6b — thermal IPP (equipment / coal fuel / logistics / industrial offtake / financing).
    # Own plants stay off stages; peer IPPs rivals-only; no CR Gas/CR Building on 0836.
    # Equipment: Big Three turbine/generator OEMs — not Zoomlion / not CRRC Times rail.
    "0902.HK": {
        "equipment": ["1072.HK", "2727.HK", "1133.HK"],
        "fuel": ["1088.HK", "1171.HK", "1898.HK"],
        "logistics": ["0144.HK", "1919.HK", "1138.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0836.HK": {
        "equipment": ["1072.HK", "2727.HK", "1133.HK"],
        "fuel": ["1088.HK", "1171.HK", "1898.HK"],
        "logistics": ["0144.HK", "1919.HK", "1138.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0991.HK": {
        "equipment": ["1072.HK", "2727.HK", "1133.HK"],
        "fuel": ["1088.HK", "1171.HK", "1898.HK"],
        "logistics": ["0144.HK", "1919.HK", "1138.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "1071.HK": {
        "equipment": ["1072.HK", "2727.HK", "1133.HK"],
        "fuel": ["1088.HK", "1171.HK", "1898.HK"],
        "logistics": ["0144.HK", "1919.HK", "1138.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "2380.HK": {
        "equipment": ["1072.HK", "2727.HK", "1133.HK"],
        "fuel": ["1088.HK", "1171.HK", "1898.HK"],
        "logistics": ["0144.HK", "1919.HK", "1138.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    # Batch 6c — renewable IPP. Own plants off stages; peers rivals-only.
    # No 1816 CGN Power pad on 1811; no Xinyi Glass/Solar pads on 3868.
    "0916.HK": {
        "equipment": ["2208.HK", "1072.HK", "2727.HK"],
        "materials": ["3800.HK", "0323.HK", "0347.HK"],
        "epc": ["3996.HK", "1800.HK", "3311.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "0956.HK": {
        "equipment": ["2208.HK", "1072.HK", "2727.HK"],
        "materials": ["3800.HK", "0323.HK", "0347.HK"],
        "epc": ["3996.HK", "1800.HK", "3311.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "1811.HK": {
        "equipment": ["2208.HK", "1072.HK", "2727.HK"],
        "materials": ["3800.HK", "0323.HK", "0347.HK"],
        "epc": ["3996.HK", "1800.HK", "3311.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "1798.HK": {
        "equipment": ["2208.HK", "1072.HK", "2727.HK"],
        "materials": ["3800.HK", "0323.HK", "0347.HK"],
        "epc": ["3996.HK", "1800.HK", "3311.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    "3868.HK": {
        "equipment": ["2208.HK", "1072.HK", "2727.HK"],
        "materials": ["3800.HK", "0323.HK", "0347.HK"],
        "epc": ["3996.HK", "1800.HK", "3311.HK"],
        "offtake": ["1378.HK", "2600.HK", "0914.HK"],
        "financing": ["0939.HK", "1398.HK", "3988.HK"],
    },
    # Batch 6d — passenger auto OEM (same China chain as Geely/BYD; OEMs rivals-only).
    "2333.HK": {
        "materials": ["2899.HK", "1772.HK", "0323.HK"],
        "components": ["3750.HK", "3606.HK", "1316.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],
        "energy": ["2688.HK", "1193.HK", "0836.HK"],
    },
    "9927.HK": {
        "materials": ["2899.HK", "1772.HK", "0323.HK"],
        "components": ["3750.HK", "3606.HK", "1316.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],
        "energy": ["2688.HK", "1193.HK", "0836.HK"],
    },
    "2238.HK": {
        "materials": ["2899.HK", "1772.HK", "0323.HK"],
        "components": ["3750.HK", "3606.HK", "1316.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],
        "energy": ["2688.HK", "1193.HK", "0836.HK"],
    },
    "1114.HK": {
        "materials": ["2899.HK", "1772.HK", "0323.HK"],
        "components": ["3750.HK", "3606.HK", "1316.HK"],
        "assembly": ["0425.HK", "0868.HK", "0179.HK"],
        "dealers": ["0881.HK", "1268.HK", "3669.HK"],
        "energy": ["2688.HK", "1193.HK", "0836.HK"],
    },
    # Batch 6e — auto Tier-1. OEMs are customers; peer parts stay rivals-only.
    # No 0868 on 3606 (Xinyi is auto-glass rival). No hub self-products on stages.
    "3606.HK": {
        "materials": ["3323.HK", "2600.HK", "0323.HK"],
        "equipment": ["1882.HK", "0470.HK", "0522.HK"],
        "customers": ["0175.HK", "1211.HK", "2333.HK"],
        "aftermarket": ["0881.HK", "1268.HK", "9690.HK"],
        "logistics": ["1919.HK", "0144.HK", "0636.HK"],
    },
    "0425.HK": {
        "materials": ["0323.HK", "0347.HK", "2600.HK"],
        "equipment": ["1882.HK", "0470.HK", "0522.HK"],
        "customers": ["0175.HK", "1211.HK", "2333.HK"],
        "aftermarket": ["0881.HK", "1268.HK", "9690.HK"],
        "logistics": ["1919.HK", "0144.HK", "0636.HK"],
    },
    "2525.HK": {
        "materials": ["0981.HK", "1347.HK", "2382.HK"],
        "equipment": ["0470.HK", "0522.HK", "1882.HK"],
        "customers": ["0175.HK", "1211.HK", "2333.HK"],
        "aftermarket": ["9660.HK", "6880.HK", "2026.HK"],
        "logistics": ["1919.HK", "0144.HK", "0636.HK"],
    },
    "0179.HK": {
        "materials": ["0323.HK", "0347.HK", "2600.HK"],
        "equipment": ["1882.HK", "0470.HK", "0522.HK"],
        "customers": ["0175.HK", "1211.HK", "2333.HK"],
        "aftermarket": ["0881.HK", "1268.HK", "9690.HK"],
        "logistics": ["1919.HK", "0144.HK", "0636.HK"],
    },
    "1316.HK": {
        "materials": ["0323.HK", "0347.HK", "2600.HK"],
        "equipment": ["1882.HK", "0470.HK", "0522.HK"],
        "customers": ["0175.HK", "1211.HK", "2333.HK"],
        "aftermarket": ["0881.HK", "1268.HK", "9690.HK"],
        "logistics": ["1919.HK", "0144.HK", "0636.HK"],
    },
    # Batch 6f — leftover auto parts. Rivals stay off stages; no Xinyi Solar affiliate.
    "0868.HK": {
        "materials": ["000683.SZ", "1193.HK", "2688.HK"],
        "equipment": ["0470.HK", "0522.HK", "1882.HK"],
        "customers": ["1109.HK", "0175.HK", "1211.HK"],
        "aftermarket": ["0881.HK", "1268.HK", "9690.HK"],
        "logistics": ["1919.HK", "0144.HK", "0636.HK"],
    },
    "2025.HK": {
        "materials": ["0323.HK", "0347.HK", "2600.HK"],
        "equipment": ["1882.HK", "0470.HK", "0522.HK"],
        "customers": ["1211.HK", "0175.HK", "9973.HK"],
        "aftermarket": ["0881.HK", "1268.HK", "9690.HK"],
        "logistics": ["1919.HK", "0144.HK", "0636.HK"],
    },
    "1057.HK": {
        "materials": ["0323.HK", "0347.HK", "2600.HK"],
        "equipment": ["1882.HK", "0470.HK", "0522.HK"],
        "customers": ["0175.HK", "9973.HK", "9863.HK"],
        "aftermarket": ["0881.HK", "1268.HK", "9690.HK"],
        "logistics": ["1919.HK", "0144.HK", "0636.HK"],
    },
    # Batch 6g — white goods. Rivals stay off stages; no captive compressors / Haier logistics / Hisense Hitachi.
    "0300.HK": {
        "materials": ["0358.HK", "2600.HK", "0323.HK"],
        # Midea makes GMCC compressors — external valves/motors and molding equipment only.
        "components": ["2050.HK", "0179.HK", "1882.HK"],
        "channels": ["9618.HK", "9988.HK", "6808.HK"],
        "logistics": ["2618.HK", "6936.HK", "0636.HK"],
    },
    "6690.HK": {
        "materials": ["0358.HK", "2600.HK", "0323.HK"],
        "components": ["2050.HK", "600619.SS", "0179.HK"],
        "channels": ["9618.HK", "9988.HK", "6808.HK"],
        # Haier RRS / Gooday captive logistics stay off stages.
        "logistics": ["2618.HK", "6936.HK", "0636.HK"],
    },
    "0921.HK": {
        "materials": ["0358.HK", "2600.HK", "0323.HK"],
        "components": ["2050.HK", "600619.SS", "0179.HK"],
        "channels": ["9618.HK", "9988.HK", "6808.HK"],
        "logistics": ["2618.HK", "6936.HK", "0636.HK"],
    },
    "2580.HK": {
        "materials": ["0358.HK", "2600.HK", "0323.HK"],
        # Aux has captive compressor capacity — keep Highly off; use external valves/motors/molding.
        "components": ["2050.HK", "0179.HK", "1882.HK"],
        "channels": ["9618.HK", "9988.HK", "6808.HK"],
        "logistics": ["2618.HK", "6936.HK", "0636.HK"],
    },
    # Batch 6h — diversified miners. Own mines/smelters off stages; no 2259 affiliate.
    "2899.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        # Gold jewellery plus copper CCL / electrical offtake.
        "offtake": ["1929.HK", "1888.HK", "1072.HK"],
    },
    "3993.HK": {
        "equipment": ["1157.HK", "0631.HK", "3339.HK"],
        "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
        "energy": ["1088.HK", "0836.HK", "0902.HK"],
        "logistics": ["0144.HK", "1919.HK", "0316.HK"],
        # Copper electrical offtake plus CATL cobalt / battery demand.
        "offtake": ["1888.HK", "1072.HK", "3750.HK"],
    },
}


CHINA_PROPERTY_DEV_PLAYERS: dict[str, list[str]] = {
    "materials": ["0914.HK", "1378.HK", "2009.HK"],
    "contractors": ["1800.HK", "3311.HK", "0390.HK"],
    "financing": ["0005.HK", "2388.HK", "1398.HK"],
    "sales": ["2423.HK", "0700.HK", "1024.HK"],
    # Brand / F&B mall tenants only — not 3690 Meituan (local-services platform).
    "tenants": ["2020.HK", "9987.HK", "6862.HK"],
}



CHINA_PROPERTY_MGMT_PLAYERS: dict[str, list[str]] = {
    "energy": ["2688.HK", "1193.HK", "0384.HK"],
    "tech": ["0700.HK", "3888.HK", "1810.HK"],
    # Property / public-liability P&C — Ping An + PICC P&C + CPIC;
    # not 1299 AIA (life); not 1339 PICC Group (parent of 2328).
    "insurance": ["2318.HK", "2328.HK", "2601.HK"],
    "vas": ["3690.HK", "9988.HK", "9618.HK"],
    # Mainland developer clients of outsourced PM — not HK landlords.
    "owners": ["0960.HK", "0688.HK", "2202.HK"],
}




CHINA_BROKER_PLAYERS: dict[str, list[str]] = {
    "clearing": ["0388.HK", "0005.HK", "2388.HK"],
    "funding": ["1398.HK", "0939.HK", "3988.HK"],
    "tech": ["0700.HK", "3888.HK", "9698.HK"],
    "institutions": ["2318.HK", "1299.HK", "1339.HK"],
    "retail": ["9988.HK", "1024.HK", "3690.HK"],
}

CHINA_CXO_PLAYERS: dict[str, list[str]] = {
    "utilities": ["0002.HK", "0003.HK", "2688.HK"],
    "tech": ["0700.HK", "3888.HK", "9698.HK"],
    "customers": ["6160.HK", "1801.HK", "9926.HK"],
    "logistics": ["2057.HK", "1519.HK", "6936.HK"],
    "funding": ["0005.HK", "1398.HK", "0939.HK"],
}



CHINA_OPTICAL_COMMS_PLAYERS: dict[str, list[str]] = {
    "materials": ["6869.HK", "0868.HK", "GLW"],
    "chips": ["0981.HK", "6809.HK", "0501.HK"],
    "modules": ["0285.HK", "2038.HK", "0522.HK"],
    "customers": ["0941.HK", "0762.HK", "1810.HK"],
    "logistics": ["2057.HK", "1519.HK", "0316.HK"],
}

CHINA_EV_BATTERY_PLAYERS: dict[str, list[str]] = {
        "materials": ["1772.HK", "3993.HK", "ALB"],
        "equipment": ["0470.HK", "688006.SS", "300124.SZ"],
        "cell-materials": ["002812.SZ", "002709.SZ", "603659.SS"],
        "customers": ["2015.HK", "9868.HK", "0175.HK"],
        # Ocean / industrial battery logistics — not parcel express (2618.HK).
        "logistics": ["1919.HK", "0316.HK", "1308.HK"],
}

CHINA_CONTAINER_SHIPPING_PLAYERS: dict[str, list[str]] = {
    # Prefer HK dual listing for COMEC / 中船防務 (not A-share 600685.SS).
    "shipbuilding": ["600150.SS", "0317.HK", "BS6.SI"],
    "bunker-fuel": ["0386.HK", "0857.HK", "0883.HK"],
    "ports": ["0144.HK", "6198.HK", "2880.HK"],
    "inland-logistics": ["6936.HK", "0598.HK", "2618.HK"],
    "shippers": ["9988.HK", "9618.HK", "1810.HK"],
}

CHINA_PORT_OPERATOR_PLAYERS: dict[str, list[str]] = {
    "equipment": ["600320.SS", "1157.HK", "1800.HK"],
    "carriers": ["1919.HK", "0316.HK", "1308.HK"],
    "inland-logistics": ["0598.HK", "6936.HK", "2618.HK"],
    "energy": ["0386.HK", "0857.HK", "2688.HK"],
    "shippers": ["9988.HK", "9618.HK", "1810.HK"],
}

CHINA_EXPRESS_LOGISTICS_PLAYERS: dict[str, list[str]] = {
    "equipment": ["300124.SZ", "1157.HK", "0179.HK"],
    "linehaul": ["0753.HK", "1055.HK", "0670.HK"],
    "shippers": ["9988.HK", "3690.HK", "1810.HK"],
    # Containerboard / packaging paper only — not Kingboard laminates (0148).
    "packaging": ["2689.HK", "2314.HK", "1812.HK"],
    "settlement": ["0005.HK", "1398.HK", "6060.HK"],
}

CHINA_INFRA_EPC_PLAYERS: dict[str, list[str]] = {
    # Civil construction OEMs — Zoomlion / Sany Heavy Industry / Lonking
    # (not 0631 Sany Heavy Equipment mining).
    "equipment": ["1157.HK", "6031.HK", "3339.HK"],
    "materials": ["0914.HK", "2009.HK", "0323.HK"],
    "systems": ["1766.HK", "3898.HK", "1072.HK"],
    "financing": ["0939.HK", "1398.HK", "3988.HK"],
    "owners": ["0144.HK", "0995.HK", "0002.HK"],
}

CHINA_CITY_GAS_PLAYERS: dict[str, list[str]] = {
    # Wholesale prefers Kunlun midstream/city-gas adjacency over PetroChina parent pad.
    "wholesale": ["0135.HK", "0883.HK", "0386.HK"],
    # LNG tanker / terminals / energy-import ports — not 1919 container liner.
    "logistics": ["1138.HK", "0934.HK", "1199.HK"],
    "equipment": ["3393.HK", "1072.HK", "1157.HK"],
    "epc": ["1800.HK", "0390.HK", "3311.HK"],
    # Power/industrial offtake — not peer city-gas; not CR Power on CR Gas hubs.
    "offtake": ["0002.HK", "1816.HK", "0868.HK"],
}

CHINA_RESTAURANT_PLAYERS: dict[str, list[str]] = {
    "inputs": ["2319.HK", "0322.HK", "0151.HK"],
    "logistics": ["2057.HK", "1519.HK", "2618.HK"],
    # Mall / retail landlords — not port 0144 pad.
    "stores": ["0823.HK", "1997.HK", "0101.HK"],
    "payments": ["0005.HK", "1398.HK", "6060.HK"],
    # Local-services + social traffic for dine-out / delivery.
    "traffic": ["3690.HK", "0700.HK", "1024.HK"],
}

CHINA_SPORTSWEAR_PLAYERS: dict[str, list[str]] = {
    "materials": ["2313.HK", "2299.HK", "1440.HK"],
    "manufacturing": ["0551.HK", "1836.HK", "2232.HK"],
    # Specialty + mall — brand hubs; Topsports override drops self / brand rivals.
    "stores": ["6110.HK", "0823.HK", "1997.HK"],
    "payments": ["0005.HK", "1398.HK", "6060.HK"],
    "traffic": ["0700.HK", "1024.HK", "3690.HK"],
}

MACAU_CASINO_PLAYERS: dict[str, list[str]] = {
    "construction": ["3311.HK", "1800.HK", "0390.HK"],
    "passenger": ["0293.HK", "0753.HK", "1055.HK"],
    "hospitality": ["9987.HK", "6862.HK", "3690.HK"],
    "payments": ["0005.HK", "1398.HK", "6060.HK"],
    # China digital acquisition — not Booking / Expedia OTA pad.
    "traffic": ["0700.HK", "1024.HK", "9988.HK"],
}

CHINA_BEVERAGE_CPG_PLAYERS: dict[str, list[str]] = {
    # Live containerboard / packaging paper — not delisted 0468 Greatview; not US KO/PEP pad.
    "packaging": ["2689.HK", "2314.HK", "1812.HK"],
    "logistics": ["2057.HK", "1519.HK", "2618.HK"],
    # Duty-free + grocery + ecommerce — 1880 in-band channel, not rival.
    "retail": ["1880.HK", "6808.HK", "9988.HK"],
    "payments": ["0005.HK", "1398.HK", "6060.HK"],
    # China social / short-video / local-services — not US search pad.
    "traffic": ["0700.HK", "1024.HK", "3690.HK"],
}

CHINA_EXPRESSWAY_PLAYERS: dict[str, list[str]] = {
    # Civil construction OEMs — Zoomlion / Sany Heavy Industry / Lonking.
    "equipment": ["1157.HK", "6031.HK", "3339.HK"],
    "materials": ["0914.HK", "2009.HK", "0323.HK"],
    "epc": ["1800.HK", "0390.HK", "3311.HK"],
    # ITS / traction & power systems — not US toll-tech pads.
    "systems": ["3898.HK", "1766.HK", "1072.HK"],
    "financing": ["0939.HK", "1398.HK", "3988.HK"],
}

CHINA_WATER_UTILITY_PLAYERS: dict[str, list[str]] = {
    # Smart meters / power-electrical / civil equipment — not captive plants.
    "equipment": ["3393.HK", "1072.HK", "1157.HK"],
    "chemicals": ["0148.HK", "0189.HK", "1866.HK"],
    "epc": ["1800.HK", "0390.HK", "3311.HK"],
    # Plant electricity — not peer water utilities or city-gas rivals.
    "energy": ["0002.HK", "0836.HK", "0902.HK"],
    "financing": ["0939.HK", "1398.HK", "3988.HK"],
}

CHINA_GOLD_MINING_PLAYERS: dict[str, list[str]] = {
    # Mining / heavy equipment — Zoomlion / Sany Heavy Equipment / Lonking.
    "equipment": ["1157.HK", "0631.HK", "3339.HK"],
    "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
    # Mine power / fuel adjacency — not peer gold miners.
    "energy": ["1088.HK", "0836.HK", "0902.HK"],
    "logistics": ["0144.HK", "1919.HK", "0316.HK"],
    # Jewellery retail offtake — not US gold pads; not mining rivals.
    "jewellery": ["1929.HK", "0590.HK", "0116.HK"],
}

CHINA_AIRLINE_PLAYERS: dict[str, list[str]] = {
    "jet-fuel": ["0386.HK", "0857.HK", "0883.HK"],
    # TravelSky + cloud/software — not US GDS pad; not airline rivals.
    "airline-it": ["0696.HK", "0700.HK", "3888.HK"],
    # True airport operators — not 0152 Shenzhen International (toll/port logistics).
    "airports": ["0694.HK", "0357.HK", "600009.SS"],
    "cargo-logistics": ["2618.HK", "2057.HK", "1919.HK"],
    "financing": ["0939.HK", "1398.HK", "3988.HK"],
}

CHINA_COPPER_MINING_PLAYERS: dict[str, list[str]] = {
    "equipment": ["1157.HK", "0631.HK", "3339.HK"],
    "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
    "energy": ["1088.HK", "0836.HK", "0902.HK"],
    "logistics": ["0144.HK", "1919.HK", "0316.HK"],
    # CCL / electrical equipment offtake — not US copper pads; not mining rivals.
    "offtake": ["1888.HK", "1072.HK", "2727.HK"],
}

CHINA_ALUMINUM_PLAYERS: dict[str, list[str]] = {
    "equipment": ["1157.HK", "0631.HK", "3339.HK"],
    "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
    "energy": ["1088.HK", "0836.HK", "0902.HK"],
    "logistics": ["0144.HK", "1919.HK", "0316.HK"],
    # Glass / auto offtake — not US aluminum pads; not aluminum rivals; not 2068 Chalieco.
    "offtake": ["0868.HK", "3606.HK", "2333.HK"],
}

CHINA_STEEL_PLAYERS: dict[str, list[str]] = {
    "equipment": ["1157.HK", "0631.HK", "3339.HK"],
    "coking-coal": ["1088.HK", "1171.HK", "1898.HK"],
    "energy": ["0836.HK", "0902.HK", "1816.HK"],
    "logistics": ["0144.HK", "1919.HK", "0316.HK"],
    # Auto / cement offtake — not US steel pads; not steel-mill rivals.
    "offtake": ["2333.HK", "2238.HK", "0914.HK"],
}

CHINA_CEMENT_PLAYERS: dict[str, list[str]] = {
    "equipment": ["1157.HK", "0631.HK", "3339.HK"],
    # Avoid 0836 CR Power — affiliate pad risk for 1313 CR Building Materials.
    "energy": ["1088.HK", "0902.HK", "1816.HK"],
    "logistics": ["0144.HK", "1919.HK", "0316.HK"],
    # RC rebar from integrated steel — not laminate/fluorochem/amino-acid pads.
    "rebar": ["0323.HK", "0347.HK", "1053.HK"],
    # Infra EPC offtake — not US cement pads; not cement rivals.
    "offtake": ["1800.HK", "3311.HK", "0390.HK"],
}

CHINA_IPP_PLAYERS: dict[str, list[str]] = {
    # Big Three turbine/generator OEMs — not Zoomlion / not CRRC Times rail.
    "equipment": ["1072.HK", "2727.HK", "1133.HK"],
    "fuel": ["1088.HK", "1171.HK", "1898.HK"],
    "logistics": ["0144.HK", "1919.HK", "1138.HK"],
    # Power-intensive industrial offtake — not US utility pads; not IPP rivals.
    "offtake": ["1378.HK", "2600.HK", "0914.HK"],
    "financing": ["0939.HK", "1398.HK", "3988.HK"],
}

CHINA_RENEWABLE_IPP_PLAYERS: dict[str, list[str]] = {
    # Wind turbine OEM + power equipment — not construction machinery / rail.
    "equipment": ["2208.HK", "1072.HK", "2727.HK"],
    # Poly + tower steel — not Xinyi Glass/Solar (3868 affiliate risk); not renewable rivals.
    "materials": ["3800.HK", "0323.HK", "0347.HK"],
    "epc": ["3996.HK", "1800.HK", "3311.HK"],
    # Power-intensive industrial offtake — not nuclear 1816 affiliate pad; not renewable rivals.
    "offtake": ["1378.HK", "2600.HK", "0914.HK"],
    "financing": ["0939.HK", "1398.HK", "3988.HK"],
}

CHINA_AUTO_PARTS_PLAYERS: dict[str, list[str]] = {
    "materials": ["0323.HK", "0347.HK", "2600.HK"],
    "equipment": ["1882.HK", "0470.HK", "0522.HK"],
    "customers": ["0175.HK", "1211.HK", "2333.HK"],
    "aftermarket": ["0881.HK", "1268.HK", "9690.HK"],
    "logistics": ["1919.HK", "0144.HK", "0636.HK"],
}

CHINA_APPLIANCE_PLAYERS: dict[str, list[str]] = {
    "materials": ["0358.HK", "2600.HK", "0323.HK"],
    "components": ["2050.HK", "600619.SS", "0179.HK"],
    "channels": ["9618.HK", "9988.HK", "6808.HK"],
    "logistics": ["2618.HK", "6936.HK", "0636.HK"],
}

CHINA_DIVERSIFIED_MINING_PLAYERS: dict[str, list[str]] = {
    "equipment": ["1157.HK", "0631.HK", "3339.HK"],
    "chemicals": ["0148.HK", "0189.HK", "0546.HK"],
    "energy": ["1088.HK", "0836.HK", "0902.HK"],
    "logistics": ["0144.HK", "1919.HK", "0316.HK"],
    "offtake": ["1929.HK", "1888.HK", "1072.HK"],
}


CHINA_COAL_PLAYERS: dict[str, list[str]] = {
    "equipment": ["1157.HK", "1766.HK", "3898.HK"],
    "logistics": ["0390.HK", "0144.HK", "1919.HK"],
    "power": ["1816.HK", "0836.HK", "0902.HK"],
    "chem": ["0148.HK", "0189.HK", "1866.HK"],
}


def _trad_comp_rows(rows: list[list[str]]) -> list[list[str]]:
    out = []
    for ticker, zh, en in rows:
        out.append([ticker, traditionalize(zh), en])
    return out


def main() -> int:
    entities = json.loads(ENT_PATH.read_text(encoding="utf-8"))
    competitors = json.loads(COMP_PATH.read_text(encoding="utf-8"))
    overrides = json.loads(OVERRIDE_PATH.read_text(encoding="utf-8"))
    players = json.loads(PLAYERS_PATH.read_text(encoding="utf-8"))

    for ticker, meta in ENTITIES.items():
        entities[ticker] = {
            "name_en": meta["name_en"],
            "name_zh": traditionalize(meta["name_zh"]),
            "exchange": meta["exchange"],
        }

    # Drop superseded / delisted tickers that must not linger after dual-list swaps.
    for dead in (
        "600685.SS",  # COMEC dual list → prefer 0317.HK
        "601989.SS",  # CSIC delisted Sep 2025 after absorption
    ):
        entities.pop(dead, None)

    for hub, rows in COMPETITORS.items():
        competitors[hub] = _trad_comp_rows(rows)

    for hub, stages in OVERRIDES.items():
        overrides[hub] = {sid: list(ticks) for sid, ticks in stages.items()}

    players["china-platform-builder-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_PLATFORM_BUILDER_PLAYERS.items()
    }
    players["china-local-life-v1"] = {sid: list(ticks) for sid, ticks in CHINA_LOCAL_LIFE_PLAYERS.items()}
    players["china-coal-v1"] = {sid: list(ticks) for sid, ticks in CHINA_COAL_PLAYERS.items()}
    players["china-property-dev-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_PROPERTY_DEV_PLAYERS.items()
    }
    players["china-property-mgmt-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_PROPERTY_MGMT_PLAYERS.items()
    }
    players["china-broker-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_BROKER_PLAYERS.items()
    }
    players["china-cxo-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_CXO_PLAYERS.items()
    }
    players["china-optical-comms-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_OPTICAL_COMMS_PLAYERS.items()
    }
    players["china-ev-battery-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_EV_BATTERY_PLAYERS.items()
    }
    players["china-container-shipping-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_CONTAINER_SHIPPING_PLAYERS.items()
    }
    players["china-port-operator-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_PORT_OPERATOR_PLAYERS.items()
    }
    players["china-express-logistics-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_EXPRESS_LOGISTICS_PLAYERS.items()
    }
    players["china-infra-epc-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_INFRA_EPC_PLAYERS.items()
    }
    players["china-city-gas-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_CITY_GAS_PLAYERS.items()
    }
    players["china-restaurant-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_RESTAURANT_PLAYERS.items()
    }
    players["china-sportswear-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_SPORTSWEAR_PLAYERS.items()
    }
    players["macau-casino-v1"] = {
        sid: list(ticks) for sid, ticks in MACAU_CASINO_PLAYERS.items()
    }
    players["china-beverage-cpg-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_BEVERAGE_CPG_PLAYERS.items()
    }
    players["china-expressway-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_EXPRESSWAY_PLAYERS.items()
    }
    players["china-water-utility-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_WATER_UTILITY_PLAYERS.items()
    }
    players["china-gold-mining-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_GOLD_MINING_PLAYERS.items()
    }
    players["china-airline-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_AIRLINE_PLAYERS.items()
    }
    players["china-copper-mining-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_COPPER_MINING_PLAYERS.items()
    }
    players["china-aluminum-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_ALUMINUM_PLAYERS.items()
    }
    players["china-steel-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_STEEL_PLAYERS.items()
    }
    players["china-cement-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_CEMENT_PLAYERS.items()
    }
    players["china-ipp-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_IPP_PLAYERS.items()
    }
    players["china-renewable-ipp-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_RENEWABLE_IPP_PLAYERS.items()
    }
    players["china-auto-parts-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_AUTO_PARTS_PLAYERS.items()
    }
    players["china-appliance-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_APPLIANCE_PLAYERS.items()
    }
    players["china-diversified-mining-v1"] = {
        sid: list(ticks) for sid, ticks in CHINA_DIVERSIFIED_MINING_PLAYERS.items()
    }
    # Do NOT overwrite shared semiconductor-fabless/foundry defaults here —
    # those templates are global (TSM/INTC/NVDA fall-through). HK Batch5g
    # curation lives only in OVERRIDES / hub seed label patches.

    ENT_PATH.write_text(json.dumps(entities, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    COMP_PATH.write_text(json.dumps(competitors, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OVERRIDE_PATH.write_text(json.dumps(overrides, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    PLAYERS_PATH.write_text(json.dumps(players, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Updated entities(+{len(ENTITIES)}), competitors hubs={len(COMPETITORS)}, "
        f"overrides hubs={len(OVERRIDES)}, china-platform-builder + china-local-life players"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
