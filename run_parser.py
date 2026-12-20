import urllib.request, urllib.error, urllib.parse, re, base64, ssl, os, shutil, time, json
from datetime import datetime, timedelta, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

ENCRYPTED_SOURCES = [
    "aHR0cHM6Ly9zYXRexHByZXNzdHYucnUvYXBrL3NldHYubTN1",                                                # satexpresstv.ru
    "aHR0cHM6Ly9yYXcuZ2l0aHVidXNlcmNvbnRlbnQuY29tL0RpbW9ub3ZpY2gvVFYvRGltb25vdmljaC9GUkVFL1RW",       # Dimonovich FREE TV
    "aHR0cHM6Ly9yYXcuZ2l0aHVidXNlcmNvbnRlbnQuY29tL0lQWTFTSEFSRUQvVmVyb25hVFYvcmVmcy9oZWFkcy9tYWluL1Zlcm9uYVRWLm0zdQ==", # VeronaTV
    "aHR0cDovL3N0cmVhbS5tY3F1YWNrLm5ldC8zNjkvaW5kZXgubTN1OA",
    "aHR0cHM6Ly9yYXcuZ2l0aHVidXNlcmNvbnRlbnQuY29tL2FydGVtLWFydDk5OC9JUFRWcnUvcmVmcy9oZWFkcy9tYWluL2lwdHYxMjYubTN1",     # iptv126.m3u
    "aHR0cHM6Ly9nY2xuay5jb20vbGY0SnRCTGM=",                                                           # gclnk.com
    "aHR0cHM6Ly9pcHR2LW9yZy5naXRodWIuaW8vaXB0di9pbmRleC5tM3U=",                                       # iptv-org index.m3u
    "aHR0cHM6Ly9yYXcuZ2l0aHVidXNlcmNvbnRlbnQuY29tL2ZyZWUtaXB0di9pcHR2L21hc3Rlci9jYW5hbHMvcnUubTN1",    # free-iptv russia
    "aHR0cHM6Ly9yYXcuZ2l0aHVidXNlcmNvbnRlbnQuY29tL0xhbmVpay9pcHR2L21hc3Rlci9pcHR2Lm0zdQ==",            # Laneik iptv list
    "aHR0cHM6Ly9yYXcuZ2l0aHVidXNlcmNvbnRlbnQuY29tLzFtcGgvaXB0di9tYWluL2JpZy1pcHR2Lm0zdQ==",            # big-iptv aggregator
    "aHR0cHM6Ly9zbW9sbnAuZ2l0aHViLmlvL0lQVFZydS9JUFRWc3RhYmxlLm0zdTg=",                               # IPTVru Stable Mirror
    "aHR0cHM6Ly9zbW9sbnAuZ2l0aHViLmlvL0lQVFZydS9JUFRWcnUubTN1"                                         # IPTVru Main Mirror
]

FAVORITE_CHANNELS = [
    "моя планета", "кино 1 international", "мосфильм золотая коллекция", "неизвестная планета", 
    "travel adventure", "индийское кино", "Travel Channel", "телепутешествия", "моя стихия", 
    "vf мосфильм", "нтв сериал", "nat geo wild", "viju explore", "discovery", "нтв хит",
    "живая планета", "глазами туриста", "animal planet", "national geographic",
    "родное кино", "любимое кино", "investigation discovery"
]

# В "urls" можно указывать список резервов по приоритету (от лучшего к запасному)
RESERVE_LINKS = {
    "моя планета": {
        "urls": ["https://viju.su"], 
        "tag": '#EXTINF:-1 tvg-id="Moya Planeta" tvg-logo="https://githubusercontent.com",Моя Планета'
    },
    "мосфильм золотая коллекция": {
        "urls": ["https://footprint.net"], 
        "tag": '#EXTINF:-1 tvg-id="Mosfilm Zolotaya Kollektsiya" tvg-logo="https://githubusercontent.com",Мосфильм. Золотая коллекция'
    },
    "vf мосфильм": {
        "urls": ["https://footprint.net"], 
        "tag": '#EXTINF:-1 tvg-id="vf-mosfilm" tvg-logo="https://githubusercontent.com",VF Мосфильм'
    },
    "телепутешествия": {
        "urls": ["https://pctv.ru"], 
        "tag": '#EXTINF:-1 tvg-id="Teleputeshestviya" tvg-logo="https://teletravel.tv",Телепутешествия'
    },
    "живая планета": {
        "urls": ["https://viju.su"], 
        "tag": '#EXTINF:-1 tvg-id="Zhivaya Planeta" tvg-logo="https://githubusercontent.com",Живая планета'
    },
    "родное кино": {
        "urls": ["https://cdnvideo.ru"], 
        "tag": '#EXTINF:-1 tvg-id="Rodnoe Kino" tvg-logo="https://githubusercontent.com",Родное Кино'
    },
    # --- МНОГОУРОВНЕВЫЕ РЕЗЕРВЫ ДЛЯ НОВЫХ КАНАЛОВ ---
    "discovery": {
        "urls": [
            "https://rtbcdn.ru",
            "https://rutube.ru",
            "https://rutube.ru"
        ],
        "tag": '#EXTINF:-1 tvg-id="Discovery Channel",Discovery Channel'
    },
    "investigation discovery": {
        "urls": [
            "https://rtbcdn.ru",
            "https://rutube.ru",
            "https://rutube.ru"
        ],
        "tag": '#EXTINF:-1 tvg-id="Investigation Discovery",Investigation Discovery'
    },
    "national geographic": {
        "urls": [
            "https://rtbcdn.ru",
            "https://rutube.ru",
            "https://rutube.ru"
        ],
        "tag": '#EXTINF:-1 tvg-id="National Geographic",National Geographic'
    },
    "travel adventure": {
        "urls": [
            "http://bolshoe.tv",
            "http://95.181.17"
        ],
        "tag": '#EXTINF:-1 tvg-id="Travel+Adventure HD",Travel+Adventure HD'
    },
    "Travel Channel": {
        "urls": [
            "https://rtbcdn.ru",
            "https://rutube.ru",
            "https://rutube.ru"
        ],
        "tag": '#EXTINF:-1 tvg-id="Travel Channel HD",Travel Channel HD'
    }
}

CACHE_FILE = "working_cache.json"

def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def save_cache(cache_data):
    try:
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(cache_data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

def decode_url(s):
    try: return base64.b64decode(s.encode("utf-8")).decode("utf-8")
    except: return ""

def clean_string(s): 
    return re.sub(r"[^a-zA-Z0-9а-яёА-ЯЁ]", "", s.lower())

def clean_group_title(tag_line):
    return re.sub(r'\s*group-title="[^"]*"', '', tag_line)

def get_quality_score(c): 
    s = str(c).upper()
    if "1080" in s or "FHD" in s: return 20
    if "HD" in s or "720" in s: return 10
    return 0

def is_blocked_stream(url):
    url_lower = url.lower()
    blocked_patterns = [
        "tricolor", "cinerama", "36e", "56e", "dre", "scrambled", 
        "92.243.", "85.203.", "test-stream", "dummy"
    ]
    return any(pattern in url_lower for pattern in blocked_patterns)

def is_token_expired(url):
    now_ts = time.time()
    buffer_sec = 600  # Запас 10 минут до окончания срока действия токена

    m_rtb = re.search(r'/(\d{10})/[a-f0-9]{32}/', url)
    if m_rtb and now_ts + buffer_sec >= int(m_rtb.group(1)):
        return True

    m_exp = re.search(r'[?&]e=(\d{10})', url)
    if m_exp and now_ts + buffer_sec >= int(m_exp.group(1)):
        return True

    m_wms = re.search(r'wmsAuthSign=([^&]+)', url)
    if m_wms:
        try:
            raw_b64 = urllib.parse.unquote(m_wms.group(1))
            decoded = base64.b64decode(raw_b64).decode('utf-8', errors='ignore')
            params = dict(urllib.parse.parse_qsl(decoded))
            if 'server_time' in params and 'validminutes' in params:
                srv_dt = datetime.strptime(params['server_time'], "%m/%d/%Y %I:%M:%S %p").replace(tzinfo=timezone.utc)
                exp_ts = (srv_dt + timedelta(minutes=int(params['validminutes']))).timestamp()
                if now_ts + buffer_sec >= exp_ts:
                    return True
        except Exception:
            pass
    return False

def check_url(url):
    """Проверяет не только HTTP 200, но и наличие реального HLS-плейлиста внутри."""
    if is_blocked_stream(url) or is_token_expired(url):
        return False
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            "Referer": "https://rutube.ru"
        }
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=5) as r:
            if r.status != 200:
                return False
            # Читаем первые 2048 байт, чтобы убедиться, что это живой плейлист, а не заглушка
            chunk = r.read(2048).decode("utf-8", errors="ignore")
            if "#EXTM3U" in chunk and ("#EXTINF" in chunk or "#EXT-X-STREAM-INF" in chunk):
                return True
            return False
    except Exception:
        return False

def parse_source(enc_url):
    url = decode_url(enc_url)
    if not url: return []
    res = []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            lines = r.read().decode("utf-8", errors="ignore").splitlines()
            cur = ""
            for l in lines:
                l = l.strip()
                if l.startswith("#EXTINF"): cur = l
                elif l.startswith("http") and cur: 
                    res.append((cur, l))
                    cur = ""
    except Exception:
        pass
    return res

def is_strict_match(fav_clean, cand_clean):
    if fav_clean == cand_clean:
        return True
    for suffix in ["hd", "fhd", "50fps", "orig"]:
        if cand_clean == fav_clean + suffix:
            return True
    return False

def main():
    ssl._create_default_https_context = ssl._create_unverified_context
    cache = load_cache()
    all_p = []

    with ThreadPoolExecutor(max_workers=12) as ex:
        futures = [ex.submit(parse_source, s) for s in ENCRYPTED_SOURCES]
        for f in as_completed(futures): 
            all_p.extend(f.result())
            
    matched = {}
    fav_c = [clean_string(ch) for ch in FAVORITE_CHANNELS]
    for inf, url in all_p:
        m = re.search(r",([^,\n\r]+)$", inf)
        if m:
            name = m.group(1).strip()
            c_name = clean_string(name)
            if "скораяпомощь" in c_name: 
                continue
            for i, fav in enumerate(fav_c):
                ok = False
                if fav == "нтвсериал" and c_name in ["нтвсериал", "нтвсериалы"]: 
                    ok = True
                elif fav == "телепутешествия" and fav in c_name and not any(x in c_name for x in ["hd2", "world", "международный"]): 
                    ok = True
                elif fav == "discovery" and fav in c_name and "science" not in c_name and "world" not in c_name: 
                    ok = True
                elif fav == "моя стихия" and ("моястихия" in c_name or is_strict_match("морской", c_name)):
                    ok = True
                elif fav not in ["нтвсериал", "телепутешествия", "discovery", "моя стихия"]:
