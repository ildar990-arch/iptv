ENCRYPTED_SOURCES = [
    # --- ВАШИ ИСХОДНЫЕ ИСТОЧНИКИ ---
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
    "aHR0cHM6Ly9zbW9sbnAuZ2l0aHViLmlvL0lQVFZydS9JUFRWcnUubTN1",                                        # IPTVru Main Mirror

    # --- НОВЫЕ ДОПОЛНИТЕЛЬНЫЕ ИСТОЧНИКИ ---
    "aHR0cHM6Ly9uZ3JjaC5naXRodWIuaW8vaXB0di9ydV9mdWxsLm0zdQ==",                                        # ngrch/iptv ru_full.m3u
    "aHR0cHM6Ly9yYXcuZ2l0aHVidXNlcmNvbnRlbnQuY29tL0Nyb2NvVXNlci96YWJhdmEtcHJvamVjdC9yZWZzL2hlYWRzL21haW4vemFiYXZhLWZ1bGwubTN1", # zabava-full.m3u
    "aHR0cHM6Ly9pcHR2LW9yZy5naXRodWIuaW8vaXB0di9jb3VudHJpZXMvcnUubTN1",                               # iptv-org Russia
    "aHR0cHM6Ly9pcHR2LW9yZy5naXRodWIuaW8vaXB0di9jYXRlZ29yaWVzL2RvY3VtZW50YXJ5Lm0zdQ==",                 # iptv-org Documentary
    "aHR0cHM6Ly9yYXcuZ2l0aHVidXNlcmNvbnRlbnQuY29tL0ZyZWUtVFYvSVBUVi9tYXN0ZXIvcGxheWxpc3RzL3BsYXlsaXN0X3J1c3NpYS5tM3U4" # Free-TV Russia
]

FAVORITE_CHANNELS = [
    "моя планета", "кино 1 international", "мосфильм золотая коллекция", "неизвестная планета", 
    "travel adventure", "индийское кино", "Travel Channel", "телепутешествия", "моя стихия", 
    "vf мосфильм", "нтв сериал", "nat geo wild", "viju explore", "discovery", "нтв хит",
    "живая планета", "глазами туриста", "animal planet", "national geographic",
    "родное кино", "любимое кино", "investigation discovery"
]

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
    "discovery": {
        "urls": [
            "https://rtbcdn.ru",
            "https://rutube.ru",
            "https://rutube.ru"
        ],
        "tag": '#EXTINF:-1 tvg-id="Discovery Channel",Discovery Channel',
        "geo_bypass": True
    },
    "investigation discovery": {
        "urls": [
            "https://rtbcdn.ru",
            "https://rutube.ru",
            "https://rutube.ru"
        ],
        "tag": '#EXTINF:-1 tvg-id="Investigation Discovery",Investigation Discovery',
        "geo_bypass": True
    },
    "national geographic": {
        "urls": [
            "https://rtbcdn.ru",
            "https://rutube.ru",
            "https://rutube.ru"
        ],
        "tag": '#EXTINF:-1 tvg-id="National Geographic",National Geographic',
        "geo_bypass": True
    },
    "travel adventure": {
        "urls": [
            "http://bolshoe.tv",
            "http://95.181.17"
        ],
        "tag": '#EXTINF:-1 tvg-id="Travel+Adventure HD",Travel+Adventure HD',
        "geo_bypass": True
    },
    "Travel Channel": {
        "urls": [
            "https://rtbcdn.ru",
            "https://rutube.ru",
            "https://rutube.ru"
        ],
        "tag": '#EXTINF:-1 tvg-id="Travel Channel HD",Travel Channel HD',
        "geo_bypass": True
    }
}

