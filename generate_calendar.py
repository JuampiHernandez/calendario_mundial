#!/usr/bin/env python3
"""Generate an importable .ics calendar for every FIFA World Cup 2026 match.

Data source: finalized schedule after the Final Draw (Dec 5, 2025) and the
March 31, 2026 qualifiers. Kickoff times are taken from the consistent
US Eastern Time column and converted to UTC. The entire tournament
(June 11 - July 19, 2026) runs in EDT, which is a constant UTC-4 offset,
so the conversion is simply: UTC = Eastern + 4h.

Group-stage events use the format:  "Argentina 🇦🇷 - France 🇫🇷"
Knockout events (teams still TBD) use:  "Round of 32 - Group A2 v Group B2"
"""

from datetime import datetime, timedelta, timezone

OUTPUT_FILE = "world_cup_2026.ics"
MATCH_DURATION = timedelta(hours=2)
EASTERN_TO_UTC = timedelta(hours=4)  # EDT = UTC-4 for the whole tournament

# Flag emoji for every qualified team. Scotland/England use the
# subdivision (regional) flag tag sequences.
FLAGS = {
    "Mexico": "🇲🇽",
    "South Africa": "🇿🇦",
    "South Korea": "🇰🇷",
    "Korea Republic": "🇰🇷",
    "Czechia": "🇨🇿",
    "Canada": "🇨🇦",
    "Switzerland": "🇨🇭",
    "Qatar": "🇶🇦",
    "Bosnia and Herzegovina": "🇧🇦",
    "Brazil": "🇧🇷",
    "Morocco": "🇲🇦",
    "Haiti": "🇭🇹",
    "Scotland": "🏴\U000e0067\U000e0062\U000e0073\U000e0063\U000e0074\U000e007f",
    "USA": "🇺🇸",
    "United States": "🇺🇸",
    "Paraguay": "🇵🇾",
    "Australia": "🇦🇺",
    "Türkiye": "🇹🇷",
    "Germany": "🇩🇪",
    "Curaçao": "🇨🇼",
    "Ivory Coast": "🇨🇮",
    "Côte d'Ivoire": "🇨🇮",
    "Ecuador": "🇪🇨",
    "Netherlands": "🇳🇱",
    "Japan": "🇯🇵",
    "Tunisia": "🇹🇳",
    "Sweden": "🇸🇪",
    "Belgium": "🇧🇪",
    "Egypt": "🇪🇬",
    "Iran": "🇮🇷",
    "New Zealand": "🇳🇿",
    "Spain": "🇪🇸",
    "Cape Verde": "🇨🇻",
    "Cabo Verde": "🇨🇻",
    "Saudi Arabia": "🇸🇦",
    "Uruguay": "🇺🇾",
    "France": "🇫🇷",
    "Senegal": "🇸🇳",
    "Norway": "🇳🇴",
    "Iraq": "🇮🇶",
    "Argentina": "🇦🇷",
    "Algeria": "🇩🇿",
    "Austria": "🇦🇹",
    "Jordan": "🇯🇴",
    "Portugal": "🇵🇹",
    "Uzbekistan": "🇺🇿",
    "Colombia": "🇨🇴",
    "Congo DR": "🇨🇩",
    "England": "🏴\U000e0067\U000e0062\U000e0065\U000e006e\U000e0067\U000e007f",
    "Croatia": "🇭🇷",
    "Ghana": "🇬🇭",
    "Panama": "🇵🇦",
}

# Each match: (number, "YYYY-MM-DD", "HH:MM" Eastern, home, away, group/round, stadium, city)
# For knockout matches, home/away are descriptive placeholders (no flags).
MATCHES = [
    # --- Group stage ---
    (1, "2026-06-11", "15:00", "Mexico", "South Africa", "Group A", "Estadio Azteca", "Mexico City"),
    (2, "2026-06-11", "22:00", "South Korea", "Czechia", "Group A", "Estadio Akron", "Guadalajara"),
    (3, "2026-06-12", "15:00", "Canada", "Bosnia and Herzegovina", "Group B", "BMO Field", "Toronto"),
    (4, "2026-06-12", "21:00", "USA", "Paraguay", "Group D", "SoFi Stadium", "Los Angeles"),
    (5, "2026-06-13", "21:00", "Haiti", "Scotland", "Group C", "Gillette Stadium", "Boston"),
    (6, "2026-06-13", "00:00", "Australia", "Türkiye", "Group D", "BC Place", "Vancouver"),
    (7, "2026-06-13", "18:00", "Brazil", "Morocco", "Group C", "MetLife Stadium", "New York/New Jersey"),
    (8, "2026-06-13", "15:00", "Qatar", "Switzerland", "Group B", "Levi's Stadium", "San Francisco Bay Area"),
    (9, "2026-06-14", "19:00", "Ivory Coast", "Ecuador", "Group E", "Lincoln Financial Field", "Philadelphia"),
    (10, "2026-06-14", "13:00", "Germany", "Curaçao", "Group E", "NRG Stadium", "Houston"),
    (11, "2026-06-14", "16:00", "Netherlands", "Japan", "Group F", "AT&T Stadium", "Dallas"),
    (12, "2026-06-14", "22:00", "Sweden", "Tunisia", "Group F", "Estadio BBVA", "Monterrey"),
    (13, "2026-06-15", "18:00", "Saudi Arabia", "Uruguay", "Group H", "Hard Rock Stadium", "Miami"),
    (14, "2026-06-15", "12:00", "Spain", "Cape Verde", "Group H", "Mercedes-Benz Stadium", "Atlanta"),
    (15, "2026-06-15", "21:00", "Iran", "New Zealand", "Group G", "SoFi Stadium", "Los Angeles"),
    (16, "2026-06-15", "15:00", "Belgium", "Egypt", "Group G", "Lumen Field", "Seattle"),
    (17, "2026-06-16", "15:00", "France", "Senegal", "Group I", "MetLife Stadium", "New York/New Jersey"),
    (18, "2026-06-16", "18:00", "Iraq", "Norway", "Group I", "Gillette Stadium", "Boston"),
    (19, "2026-06-16", "21:00", "Argentina", "Algeria", "Group J", "Arrowhead Stadium", "Kansas City"),
    (20, "2026-06-16", "00:00", "Austria", "Jordan", "Group J", "Levi's Stadium", "San Francisco Bay Area"),
    (21, "2026-06-17", "19:00", "Ghana", "Panama", "Group L", "BMO Field", "Toronto"),
    (22, "2026-06-17", "16:00", "England", "Croatia", "Group L", "AT&T Stadium", "Dallas"),
    (23, "2026-06-17", "13:00", "Portugal", "Congo DR", "Group K", "NRG Stadium", "Houston"),
    (24, "2026-06-17", "22:00", "Uzbekistan", "Colombia", "Group K", "Estadio Azteca", "Mexico City"),
    (25, "2026-06-18", "12:00", "Czechia", "South Africa", "Group A", "Mercedes-Benz Stadium", "Atlanta"),
    (26, "2026-06-18", "15:00", "Switzerland", "Bosnia and Herzegovina", "Group B", "SoFi Stadium", "Los Angeles"),
    (27, "2026-06-18", "18:00", "Canada", "Qatar", "Group B", "BC Place", "Vancouver"),
    (28, "2026-06-18", "21:00", "Mexico", "South Korea", "Group A", "Estadio Akron", "Guadalajara"),
    (29, "2026-06-19", "21:00", "Brazil", "Haiti", "Group C", "Lincoln Financial Field", "Philadelphia"),
    (30, "2026-06-19", "18:00", "Scotland", "Morocco", "Group C", "Gillette Stadium", "Boston"),
    (31, "2026-06-19", "23:00", "Türkiye", "Paraguay", "Group D", "Levi's Stadium", "San Francisco Bay Area"),
    (32, "2026-06-19", "15:00", "USA", "Australia", "Group D", "Lumen Field", "Seattle"),
    (33, "2026-06-20", "16:00", "Germany", "Ivory Coast", "Group E", "BMO Field", "Toronto"),
    (34, "2026-06-20", "20:00", "Ecuador", "Curaçao", "Group E", "Arrowhead Stadium", "Kansas City"),
    (35, "2026-06-20", "13:00", "Netherlands", "Sweden", "Group F", "NRG Stadium", "Houston"),
    (36, "2026-06-20", "00:00", "Tunisia", "Japan", "Group F", "Estadio BBVA", "Monterrey"),
    (37, "2026-06-21", "18:00", "Uruguay", "Cape Verde", "Group H", "Hard Rock Stadium", "Miami"),
    (38, "2026-06-21", "12:00", "Spain", "Saudi Arabia", "Group H", "Mercedes-Benz Stadium", "Atlanta"),
    (39, "2026-06-21", "15:00", "Belgium", "Iran", "Group G", "SoFi Stadium", "Los Angeles"),
    (40, "2026-06-21", "21:00", "New Zealand", "Egypt", "Group G", "BC Place", "Vancouver"),
    (41, "2026-06-22", "20:00", "Norway", "Senegal", "Group I", "MetLife Stadium", "New York/New Jersey"),
    (42, "2026-06-22", "17:00", "France", "Iraq", "Group I", "Lincoln Financial Field", "Philadelphia"),
    (43, "2026-06-22", "13:00", "Argentina", "Austria", "Group J", "AT&T Stadium", "Dallas"),
    (44, "2026-06-22", "23:00", "Jordan", "Algeria", "Group J", "Levi's Stadium", "San Francisco Bay Area"),
    (45, "2026-06-23", "16:00", "England", "Ghana", "Group L", "Gillette Stadium", "Boston"),
    (46, "2026-06-23", "19:00", "Panama", "Croatia", "Group L", "BMO Field", "Toronto"),
    (47, "2026-06-23", "13:00", "Portugal", "Uzbekistan", "Group K", "NRG Stadium", "Houston"),
    (48, "2026-06-23", "22:00", "Colombia", "Congo DR", "Group K", "Estadio Akron", "Guadalajara"),
    (49, "2026-06-24", "18:00", "Scotland", "Brazil", "Group C", "Hard Rock Stadium", "Miami"),
    (50, "2026-06-24", "18:00", "Morocco", "Haiti", "Group C", "Mercedes-Benz Stadium", "Atlanta"),
    (51, "2026-06-24", "15:00", "Switzerland", "Canada", "Group B", "BC Place", "Vancouver"),
    (52, "2026-06-24", "15:00", "Bosnia and Herzegovina", "Qatar", "Group B", "Lumen Field", "Seattle"),
    (53, "2026-06-24", "21:00", "Czechia", "Mexico", "Group A", "Estadio Azteca", "Mexico City"),
    (54, "2026-06-24", "21:00", "South Africa", "South Korea", "Group A", "Estadio BBVA", "Monterrey"),
    (55, "2026-06-25", "16:00", "Curaçao", "Ivory Coast", "Group E", "Lincoln Financial Field", "Philadelphia"),
    (56, "2026-06-25", "16:00", "Ecuador", "Germany", "Group E", "MetLife Stadium", "New York/New Jersey"),
    (57, "2026-06-25", "19:00", "Japan", "Sweden", "Group F", "AT&T Stadium", "Dallas"),
    (58, "2026-06-25", "19:00", "Tunisia", "Netherlands", "Group F", "Arrowhead Stadium", "Kansas City"),
    (59, "2026-06-25", "22:00", "Türkiye", "USA", "Group D", "SoFi Stadium", "Los Angeles"),
    (60, "2026-06-25", "22:00", "Paraguay", "Australia", "Group D", "Levi's Stadium", "San Francisco Bay Area"),
    (61, "2026-06-26", "15:00", "Norway", "France", "Group I", "Gillette Stadium", "Boston"),
    (62, "2026-06-26", "15:00", "Senegal", "Iraq", "Group I", "BMO Field", "Toronto"),
    (63, "2026-06-26", "23:00", "Egypt", "Iran", "Group G", "Lumen Field", "Seattle"),
    (64, "2026-06-26", "23:00", "New Zealand", "Belgium", "Group G", "BC Place", "Vancouver"),
    (65, "2026-06-26", "20:00", "Cape Verde", "Saudi Arabia", "Group H", "NRG Stadium", "Houston"),
    (66, "2026-06-26", "20:00", "Uruguay", "Spain", "Group H", "Estadio Akron", "Guadalajara"),
    (67, "2026-06-27", "17:00", "Panama", "England", "Group L", "MetLife Stadium", "New York/New Jersey"),
    (68, "2026-06-27", "17:00", "Croatia", "Ghana", "Group L", "Lincoln Financial Field", "Philadelphia"),
    (69, "2026-06-27", "22:00", "Algeria", "Austria", "Group J", "Arrowhead Stadium", "Kansas City"),
    (70, "2026-06-27", "22:00", "Jordan", "Argentina", "Group J", "AT&T Stadium", "Dallas"),
    (71, "2026-06-27", "19:30", "Colombia", "Portugal", "Group K", "Hard Rock Stadium", "Miami"),
    (72, "2026-06-27", "19:30", "Congo DR", "Uzbekistan", "Group K", "Mercedes-Benz Stadium", "Atlanta"),
    # --- Round of 32 (teams TBD) ---
    (73, "2026-06-28", "15:00", "Group A Runners-up", "Group B Runners-up", "Round of 32", "SoFi Stadium", "Los Angeles"),
    (74, "2026-06-29", "16:30", "Group E Winners", "Best 3rd (A/B/C/D/F)", "Round of 32", "Gillette Stadium", "Boston"),
    (75, "2026-06-29", "21:00", "Group F Winners", "Group C Runners-up", "Round of 32", "Estadio BBVA", "Monterrey"),
    (76, "2026-06-29", "13:00", "Group C Winners", "Group F Runners-up", "Round of 32", "NRG Stadium", "Houston"),
    (77, "2026-06-30", "17:00", "Group I Winners", "Best 3rd (C/D/F/G/H)", "Round of 32", "MetLife Stadium", "New York/New Jersey"),
    (78, "2026-06-30", "13:00", "Group E Runners-up", "Group I Runners-up", "Round of 32", "AT&T Stadium", "Dallas"),
    (79, "2026-06-30", "21:00", "Group A Winners", "Best 3rd (C/E/F/H/I)", "Round of 32", "Estadio Azteca", "Mexico City"),
    (80, "2026-07-01", "12:00", "Group L Winners", "Best 3rd (E/H/I/J/K)", "Round of 32", "Mercedes-Benz Stadium", "Atlanta"),
    (81, "2026-07-01", "20:00", "Group D Winners", "Best 3rd (B/E/F/I/J)", "Round of 32", "Levi's Stadium", "San Francisco Bay Area"),
    (82, "2026-07-01", "16:00", "Group G Winners", "Best 3rd (A/E/H/I/J)", "Round of 32", "Lumen Field", "Seattle"),
    (83, "2026-07-02", "19:00", "Group K Runners-up", "Group L Runners-up", "Round of 32", "BMO Field", "Toronto"),
    (84, "2026-07-02", "15:00", "Group H Winners", "Group J Runners-up", "Round of 32", "SoFi Stadium", "Los Angeles"),
    (85, "2026-07-02", "23:00", "Group B Winners", "Best 3rd (E/F/G/I/J)", "Round of 32", "BC Place", "Vancouver"),
    (86, "2026-07-03", "18:00", "Group J Winners", "Group H Runners-up", "Round of 32", "Hard Rock Stadium", "Miami"),
    (87, "2026-07-03", "21:30", "Group K Winners", "Best 3rd (D/E/I/J/L)", "Round of 32", "Arrowhead Stadium", "Kansas City"),
    (88, "2026-07-03", "14:00", "Group D Runners-up", "Group G Runners-up", "Round of 32", "AT&T Stadium", "Dallas"),
    # --- Round of 16 ---
    (89, "2026-07-04", "17:00", "Winner Match 74", "Winner Match 77", "Round of 16", "Lincoln Financial Field", "Philadelphia"),
    (90, "2026-07-04", "13:00", "Winner Match 73", "Winner Match 75", "Round of 16", "NRG Stadium", "Houston"),
    (91, "2026-07-05", "16:00", "Winner Match 76", "Winner Match 78", "Round of 16", "MetLife Stadium", "New York/New Jersey"),
    (92, "2026-07-05", "20:00", "Winner Match 79", "Winner Match 80", "Round of 16", "Estadio Azteca", "Mexico City"),
    (93, "2026-07-06", "15:00", "Winner Match 83", "Winner Match 84", "Round of 16", "AT&T Stadium", "Dallas"),
    (94, "2026-07-06", "20:00", "Winner Match 81", "Winner Match 82", "Round of 16", "Lumen Field", "Seattle"),
    (95, "2026-07-07", "12:00", "Winner Match 86", "Winner Match 88", "Round of 16", "Mercedes-Benz Stadium", "Atlanta"),
    (96, "2026-07-07", "16:00", "Winner Match 85", "Winner Match 87", "Round of 16", "BC Place", "Vancouver"),
    # --- Quarter-finals ---
    (97, "2026-07-09", "16:00", "Winner Match 89", "Winner Match 90", "Quarter-final", "Gillette Stadium", "Boston"),
    (98, "2026-07-10", "15:00", "Winner Match 93", "Winner Match 94", "Quarter-final", "SoFi Stadium", "Los Angeles"),
    (99, "2026-07-11", "17:00", "Winner Match 91", "Winner Match 92", "Quarter-final", "Hard Rock Stadium", "Miami"),
    (100, "2026-07-11", "21:00", "Winner Match 95", "Winner Match 96", "Quarter-final", "Arrowhead Stadium", "Kansas City"),
    # --- Semi-finals ---
    (101, "2026-07-14", "15:00", "Winner Match 97", "Winner Match 98", "Semi-final", "AT&T Stadium", "Dallas"),
    (102, "2026-07-15", "15:00", "Winner Match 99", "Winner Match 100", "Semi-final", "Mercedes-Benz Stadium", "Atlanta"),
    # --- Third place ---
    (103, "2026-07-18", "17:00", "Loser Match 101", "Loser Match 102", "Third-place play-off", "Hard Rock Stadium", "Miami"),
    # --- Final ---
    (104, "2026-07-19", "15:00", "Winner Match 101", "Winner Match 102", "Final", "MetLife Stadium", "New York/New Jersey"),
]

GROUP_PREFIXES = ("Group A", "Group B", "Group C", "Group D", "Group E", "Group F",
                  "Group G", "Group H", "Group I", "Group J", "Group K", "Group L")


def is_group_match(stage: str) -> bool:
    return stage.startswith("Group ") and len(stage) <= 8  # "Group A".."Group L"


def team_label(name: str) -> str:
    flag = FLAGS.get(name)
    return f"{name} {flag}" if flag else name


def summary(number: int, home: str, away: str, stage: str) -> str:
    if is_group_match(stage):
        return f"{team_label(home)} - {team_label(away)}"
    return f"{stage} - {home} v {away}"


def escape(text: str) -> str:
    return (text.replace("\\", "\\\\")
                .replace(";", "\\;")
                .replace(",", "\\,")
                .replace("\n", "\\n"))


def fold(line: str) -> str:
    """Fold lines longer than 75 octets per RFC 5545 (byte-aware)."""
    raw = line.encode("utf-8")
    if len(raw) <= 75:
        return line
    chunks = []
    current = b""
    for ch in line:
        enc = ch.encode("utf-8")
        limit = 75 if not chunks else 74  # continuation lines start with a space
        if len(current) + len(enc) > limit:
            chunks.append(current)
            current = b""
        current += enc
    chunks.append(current)
    return "\r\n ".join(c.decode("utf-8") for c in chunks)


def to_utc_stamp(date_str: str, time_str: str) -> str:
    eastern = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
    utc = eastern + EASTERN_TO_UTC
    return utc.strftime("%Y%m%dT%H%M%SZ")


def build_calendar() -> str:
    now = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//calendario_mundial//World Cup 2026//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:FIFA World Cup 2026",
        "X-WR-TIMEZONE:UTC",
        "X-WR-CALDESC:All 104 matches of the FIFA World Cup 2026 (USA / Canada / Mexico).",
    ]

    for number, date_str, time_str, home, away, stage, stadium, city in MATCHES:
        dtstart = to_utc_stamp(date_str, time_str)
        dtend = (datetime.strptime(dtstart, "%Y%m%dT%H%M%SZ") + MATCH_DURATION).strftime("%Y%m%dT%H%M%SZ")
        title = summary(number, home, away, stage)
        location = f"{stadium}, {city}"
        description = f"Match {number} | {stage} | FIFA World Cup 2026"

        lines += [
            "BEGIN:VEVENT",
            f"UID:wc2026-match-{number}@calendario-mundial",
            f"DTSTAMP:{now}",
            f"DTSTART:{dtstart}",
            f"DTEND:{dtend}",
            fold(f"SUMMARY:{escape(title)}"),
            fold(f"LOCATION:{escape(location)}"),
            fold(f"DESCRIPTION:{escape(description)}"),
            "STATUS:CONFIRMED",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]

    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


def main() -> None:
    ics = build_calendar()
    with open(OUTPUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(ics)
    print(f"Wrote {OUTPUT_FILE} with {len(MATCHES)} matches.")


if __name__ == "__main__":
    main()
