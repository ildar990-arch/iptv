import urllib.request, urllib.parse, re, base64, ssl, os, shutil, time, json
from datetime import datetime, timedelta, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from sources_config import ENCRYPTED_SOURCES, FAVORITE_CHANNELS, RESERVE_LINKS

CACHE_FILE = "working_cache.json"

def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def save_cache(data):
    try:
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

def decode_url(s):
    try:
        return base64.b64decode(s.encode("utf-8")).decode("utf-8")
    except Exception:
        return ""

def clean_string(s):
    return re.sub(r"[^a-zA-Z0-9а-яёА-ЯЁ]", "", s.lower())

def clean_group_title(tag):
    return re.sub(r'\s*group-title="[^"]*"', '', tag)

def get_quality_score(c):
    s = str(c).upper()
    if "1080" in s or "FHD" in s:
        return 20
    if "HD" in s or "720" in s:
        return 10
    return 0

def is_blocked_stream(url):
    u = url.lower()
    bad = ["tricolor", "cinerama", "36e", "56e", "dre", "scrambled", "92.243.", "85.203.", "test-stream", "dummy"]
    return any(p in u for p in bad)

def is_token_expired(url):
    now = time.time()
    buf = 600
    m1 = re.search(r'/(\d{10})/[a-f0-9]{32}/', url)
    if m1 and now + buf >= int(m1.group(1)):
        return True
    m2 = re.search(r'[?&]e=(\d{10})', url)
    if m2 and now + buf >= int(m2.group(1)):
        return True
    m3 = re.search(r'wmsAuthSign=([^&]+)', url)
    if m3:
        try:
            raw = base64.b64decode(urllib.parse.unquote(m3.group(1))).decode("utf-8", errors="ignore")
            p = dict(urllib.parse.parse_qsl(raw))
            if "server_time" in p and "validminutes" in p:
                dt = datetime.strptime(p["server_time"], "%m/%d/%Y %I:%M:%S %p").replace(tzinfo=timezone.utc)
                if now + buf >= (dt + timedelta(minutes=int(p["validminutes"]))).timestamp():
                    return True
        except Exception:
            pass
    return False

def check_url(url, geo_bypass=False):
    if is_blocked_stream(url) or is_token_expired(url):
        return False
    if geo_bypass:
        return True
    try:
        headers = {"User-Agent": "Mozilla/5.0", "Referer": "https://rutube.ru"}
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=5) as r:
            if r.status != 200:
                return False
            chunk = r.read(2048).decode("utf-8", errors="ignore")
            return "#EXTM3U" in chunk and ("#EXTINF" in chunk or "#EXT-X-STREAM-INF" in chunk)
    except Exception:
        return False

def parse_source(enc):
    url = decode_url(enc)
    if not url:
        return []
    res = []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            cur = ""
            for line in r.read().decode("utf-8", errors="ignore").splitlines():
                line = line.strip()
                if line.startswith("#EXTINF"):
                    cur = line
                elif line.startswith("http") and cur:
                    res.append((cur, line))
                    cur = ""
    except Exception:
        pass
    return res

def is_strict_match(fav, cand):
    if fav == cand:
        return True
    return any(cand == fav + suf for suf in ["hd", "fhd", "50fps", "orig"])

def match_channel(fav, c_name):
    if fav == "нтвсериал":
        return c_name in ["нтвсериал", "нтвсериалы"]
    if fav == "телепутешествия":
        return fav in c_name and not any(x in c_name for x in ["hd2", "world", "международный"])
    if fav == "discovery":
        return fav in c_name and "science" not in c_name and "world" not in c_name
    if fav == "моя стихия":
        return "моястихия" in c_name or is_strict_match("морской", c_name)
    return is_strict_match(fav, c_name)

def main():
    ssl._create_default_https_context = ssl._create_unverified_context
    cache = load_cache()
    all_p = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        for f in as_completed([ex.submit(parse_source, s) for s in ENCRYPTED_SOURCES]):
            all_p.extend(f.result())

    matched = {}
    fav_c = [clean_string(ch) for ch in FAVORITE_CHANNELS]
    for inf, url in all_p:
        m = re.search(r",([^,\n\r]+)$", inf)
        if not m:
            continue
        c_name = clean_string(m.group(1).strip())
        if "скораяпомощь" in c_name:
            continue
        for i, fav in enumerate(fav_c):
            if match_channel(fav, c_name):
                matched.setdefault(FAVORITE_CHANNELS[i], []).append((inf, url))
                break

    final = ["#EXTM3U\n"]
    added = set()

    for ch in FAVORITE_CHANNELS:
        done = False
        if ch in RESERVE_LINKS:
            r = RESERVE_LINKS[ch]
            urls = r.get("urls", [r["url"]] if "url" in r else [])
            for idx, u in enumerate(urls):
                if u not in added and check_url(u, r.get("geo_bypass", False)):
                    final.append(f"{r['tag']}\n{u}\n")
                    added.add(u)
                    done = True
                    print(f"[OK] {ch} -> резерв #{idx + 1}")
                    break

        if not done and ch in cache:
            ci, cu = cache[ch]["inf"], cache[ch]["url"]
            if cu not in added and check_url(cu):
                final.append(f"{ci}\n{cu}\n")
                added.add(cu)
                done = True
                print(f"[CACHE] {ch} -> из кэша")

        if not done and ch in matched:
            matched[ch].sort(key=lambda x: get_quality_score(x[0]), reverse=True)
            for inf, url in matched[ch]:
                if url not in added and ".m3u" in url.lower() and check_url(url):
                    c_inf = clean_group_title(inf)
                    final.append(f"{c_inf}\n{url}\n")
                    added.add(url)
                    cache[ch] = {"inf": c_inf, "url": url}
                    done = True
                    print(f"[FALLBACK] {ch} -> новый поток")
                    break

        if not done:
            print(f"[WARN] {ch} -> не найден")

    save_cache(cache)

    if os.path.exists("playlist.m3u") and len(added) > 0:
        try:
            shutil.copyfile("playlist.m3u", "playlist_backup.m3u")
        except Exception:
            pass

    with open("playlist.m3u", "w", encoding="utf-8") as f:
        f.writelines(final)
    print(f"Готово! Каналов в плейлисте: {len(added)}")

if __name__ == "__main__":
    main()

