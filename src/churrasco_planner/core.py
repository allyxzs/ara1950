"""Churrasco planning core: cuts, sides, charcoal, drinks, timing, safety.

Deterministic and offline. Quantities are planning estimates for a Brazilian
barbecue; internal temperatures follow common food-safety guidance and never
replace a food thermometer or official guidance.
"""

# share of total raw meat, grill minutes per side/batch, safe internal temp C
CUTS = [
    {"id": "picanha", "share": 0.30, "grill_min": 18, "temp_c": 63, "rest_min": 10},
    {"id": "fraldinha", "share": 0.20, "grill_min": 14, "temp_c": 63, "rest_min": 8},
    {"id": "linguica", "share": 0.20, "grill_min": 16, "temp_c": 71, "rest_min": 3},
    {"id": "frango", "share": 0.15, "grill_min": 25, "temp_c": 74, "rest_min": 5},
    {"id": "costela", "share": 0.15, "grill_min": 150, "temp_c": 88, "rest_min": 15},
]
APPETITE = {"light": 0.35, "regular": 0.45, "hearty": 0.60}  # kg raw meat / person


def _num(v, lo, hi, field):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not (lo <= v <= hi):
        raise ValueError(f"{field} must be a number between {lo} and {hi}")
    return float(v)


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    guests = data.get("guests", 12)
    if isinstance(guests, bool) or not isinstance(guests, int) or not (1 <= guests <= 500):
        raise ValueError("guests must be an integer between 1 and 500")
    appetite = data.get("appetite", "regular")
    if appetite not in APPETITE:
        raise ValueError("appetite must be light, regular or hearty")
    hours = _num(data.get("hours", 4), 1, 12, "hours")
    kids = data.get("kids", 0)
    if isinstance(kids, bool) or not isinstance(kids, int) or not (0 <= kids <= guests):
        raise ValueError("kids must be an integer between 0 and guests")
    vegetarians = data.get("vegetarians", 0)
    if isinstance(vegetarians, bool) or not isinstance(vegetarians, int) or not (0 <= vegetarians <= guests):
        raise ValueError("vegetarians must be an integer between 0 and guests")
    start = str(data.get("start", "12:00"))
    try:
        sh, sm = (int(x) for x in start.split(":"))
        assert 0 <= sh <= 23 and 0 <= sm <= 59
    except Exception:
        raise ValueError("start must be HH:MM")

    meat_eaters = guests - vegetarians
    effective = (meat_eaters - kids) + 0.5 * kids
    per_person = APPETITE[appetite] * (1 + 0.05 * max(0.0, hours - 3))
    total_meat = round(effective * per_person, 2)
    cuts = []
    for c in CUTS:
        cuts.append({
            "cut": c["id"], "kg": round(total_meat * c["share"], 2),
            "share_pct": round(c["share"] * 100), "grill_min": c["grill_min"],
            "safe_temp_c": c["temp_c"], "rest_min": c["rest_min"],
        })
    charcoal = round(max(2.0, total_meat * 0.8 + hours * 0.7), 1)
    sides = {
        "farofa_kg": round(guests * 0.05, 2),
        "vinagrete_kg": round(guests * 0.08, 2),
        "pao_de_alho_units": guests * 2,
        "salad_kg": round(guests * 0.07, 2),
        "veggie_skewers": vegetarians * 3,
        "coarse_salt_g": round(total_meat * 12),
    }
    drinks = {
        "soda_l": round(guests * 0.5 * hours / 4, 1),
        "water_l": round(guests * 0.4 * hours / 4, 1),
        "beer_cans_350ml": round((guests - kids) * 2.5 * hours / 4),
        "ice_kg": round(guests * 0.5, 1),
    }
    def clock(offset_min):
        t = (sh * 60 + sm + offset_min) % (24 * 60)
        return f"{t // 60:02d}:{t % 60:02d}"
    timeline = [
        {"time": clock(-180), "step": "season_costela"},
        {"time": clock(-150), "step": "costela_on"},
        {"time": clock(-45), "step": "light_fire"},
        {"time": clock(-20), "step": "linguica_frango_on"},
        {"time": clock(0), "step": "guests_arrive"},
        {"time": clock(15), "step": "picanha_fraldinha_on"},
        {"time": clock(45), "step": "first_round"},
        {"time": clock(int(hours * 60) - 30), "step": "last_round"},
    ]
    warnings = ["use_thermometer", "keep_raw_separate", "two_hour_rule"]
    if vegetarians:
        warnings.append("veggie_grill_zone")
    return {
        "guests": guests, "kids": kids, "vegetarians": vegetarians,
        "appetite": appetite, "hours": hours, "start": start,
        "meat_per_person_kg": round(per_person, 3), "total_meat_kg": total_meat,
        "cuts": cuts, "charcoal_kg": charcoal, "sides": sides, "drinks": drinks,
        "timeline": timeline, "safety_warnings": warnings,
    }


DEMO_INPUT = {"guests": 12, "kids": 2, "vegetarians": 1, "appetite": "regular",
              "hours": 4, "start": "12:00"}


def demo():
    return plan(dict(DEMO_INPUT))
