"""Settings for the sequential Craftland match run.

Fill map2 through map20 with the map codes you want to use. Empty entries
reuse map1 so the default setup can still complete a 20-match run.
"""

map1 = "8A63A019BB35200E2E812C9B7A3B5168J313"
map2 = ""
map3 = ""
map4 = ""
map5 = ""
map6 = ""
map7 = ""
map8 = ""
map9 = ""
map10 = ""
map11 = ""
map12 = ""
map13 = ""
map14 = ""
map15 = ""
map16 = ""
map17 = ""
map18 = ""
map19 = ""
map20 = ""

TOTAL_MATCHES = 20
MAP_CODES = tuple(
    value.strip()
    for value in (
        map1, map2, map3, map4, map5, map6, map7, map8, map9, map10,
        map11, map12, map13, map14, map15, map16, map17, map18, map19, map20,
    )
)


def map_code_for_match(match_number: int) -> str:
    """Return the configured map code for a 1-based match number."""
    if not 1 <= match_number <= TOTAL_MATCHES:
        raise ValueError(f"match_number must be between 1 and {TOTAL_MATCHES}")
    return MAP_CODES[match_number - 1] or MAP_CODES[0]
