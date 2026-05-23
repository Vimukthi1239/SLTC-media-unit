"""SLTC Media Unit Top Board Evaluation System - Data definitions.

UPDATED (v2):
- Round 3 (Academic Panel) removed - panel not coming
- Weights changed: R1 = 60%, R2 = 40% (was 40/40/20)
- Assistant Treasurer added to Tier 4
- 12 positions total (was 11)
"""

# ============================================================
# CANDIDATES (from Excom interview form responses)
# ============================================================
CANDIDATES = [
    {"id": 1, "name": "Induwara Lakdinu Balasooriya", "reg": "23UG1-0081",
     "batch": "10A", "faculty": "Engineering", "first_choice": "President"},
    {"id": 2, "name": "Seminda Fernando", "reg": "CIT-23-02-0122",
     "batch": "10B", "faculty": "Computing & IT", "first_choice": "President"},
    {"id": 3, "name": "Anuradha Chamika", "reg": "BUS-23-02-0161",
     "batch": "10B", "faculty": "Business", "first_choice": "President"},
    {"id": 4, "name": "A.M. Avishka Bandara", "reg": "CIT-23-02-0047",
     "batch": "10B", "faculty": "Computing & IT", "first_choice": "Vice President"},
    {"id": 5, "name": "C.T.M Chanuthi M. Ekanayake", "reg": "CIT-23-02-0054",
     "batch": "10B", "faculty": "Computing & IT", "first_choice": "Vice President"},
    {"id": 6, "name": "Malith Shehan", "reg": "CIT-23-02-0067",
     "batch": "10B", "faculty": "Computing & IT", "first_choice": "Vice President"},
    {"id": 7, "name": "Tehan Pinsara", "reg": "CIT-23-02-0075",
     "batch": "10B", "faculty": "Computing & IT", "first_choice": "Vice President"},
    {"id": 8, "name": "Samadhi Rajapaksha", "reg": "23UG1-0045",
     "batch": "10A", "faculty": "Engineering", "first_choice": "Secretary"},
    {"id": 9, "name": "Udani Sandunika", "reg": "BUS-23-02-0226",
     "batch": "10B", "faculty": "Business", "first_choice": "Secretary"},
    {"id": 10, "name": "Hithesh Maheepala", "reg": "CIT-23-02-0140",
     "batch": "10B", "faculty": "Computing & IT", "first_choice": "Coordinator"},
    {"id": 11, "name": "Imesha Abilash", "reg": "CIT-23-02-0177",
     "batch": "10B", "faculty": "Computing & IT", "first_choice": "Project Manager"},
    {"id": 12, "name": "Kaveesha Dilshan", "reg": "CIT-23-02-0127",
     "batch": "10B", "faculty": "Computing & IT", "first_choice": "Web/Social Media"},
    {"id": 13, "name": "Nakeshi Jayasooriya", "reg": "BUS-23-02-0193",
     "batch": "10B", "faculty": "Business", "first_choice": "Web/Social Media"},
    {"id": 14, "name": "Supipi Sonalee", "reg": "23UG1-0106",
     "batch": "10A", "faculty": "Technology", "first_choice": "Editor (English)"},
    {"id": 15, "name": "Vidumini Perera", "reg": "23UG1-0069",
     "batch": "10A", "faculty": "Computing & IT", "first_choice": "Editor (Sinhala)"},
    {"id": 16, "name": "Rusiri Ranmini", "reg": "—",
     "batch": "—", "faculty": "Computing & IT", "first_choice": "—"},
]

# ============================================================
# ROUND WEIGHTS - UPDATED: R1 = 60%, R2 = 40%, R3 removed
# ============================================================
ROUND_WEIGHTS = {1: 0.60, 2: 0.40}

# ============================================================
# ROUND CRITERIA - Round 3 removed
# Each round totals 100 marks within itself.
# ============================================================
ROUND_CRITERIA = {
    1: {  # Current Top Board
        "title_en": "Round 1 — Current Top Board",
        "title_si": "වටය 1 — වර්තමාන ටොප් බෝඩ්",
        "panel_en": "Current Top Board 24/25 (22 members)",
        "panel_si": "වර්තමාන ටොප් බෝඩ් 24/25 (සාමාජිකයන් 22)",
        "criteria": [
            {"key": "past_performance", "en": "Past Performance",
             "si": "පෙර කාර්ය සාධනය", "max": 25},
            {"key": "attitude", "en": "Attitude & Teamwork",
             "si": "ආකල්ප හා කණ්ඩායම් කාර්යය", "max": 20},
            {"key": "decision", "en": "Decision Making",
             "si": "තීරණ ගැනීම", "max": 15},
            {"key": "capacity", "en": "Work Capacity & Reliability",
             "si": "කාර්ය ධාරිතාව හා විශ්වසනීයත්වය", "max": 15},
            {"key": "leadership", "en": "Leadership & Initiative",
             "si": "නායකත්වය හා මූලිකත්වය", "max": 15},
            {"key": "communication", "en": "Communication",
             "si": "සන්නිවේදනය", "max": 10},
        ],
    },
    2: {  # Past Top Board
        "title_en": "Round 2 — Past Top Board Members",
        "title_si": "වටය 2 — පැරණි ටොප් බෝඩ් සාමාජිකයන්",
        "panel_en": "Past Top Board Members",
        "panel_si": "පැරණි ටොප් බෝඩ් සාමාජිකයන්",
        "criteria": [
            {"key": "position_knowledge", "en": "Position Knowledge & Responsibilities",
             "si": "තනතුර පිළිබඳ දැනුම හා වගකීම්", "max": 25},
            {"key": "situation_handling", "en": "Situation Handling & Problem Solving",
             "si": "තත්ත්වය හැසිරවීම හා ගැටළු විසඳීම", "max": 20},
            {"key": "vision", "en": "Vision for the Position",
             "si": "තනතුර සඳහා දැක්ම", "max": 15},
            {"key": "capacity_required", "en": "Capacity Required for the Position",
             "si": "තනතුර සඳහා අවශ්‍ය හැකියාව", "max": 15},
            {"key": "balancing", "en": "Balancing & Time Management",
             "si": "සමබරතාව හා කාල කළමනාකරණය", "max": 10},
            {"key": "challenges", "en": "Awareness of Media Unit Challenges",
             "si": "මාධ්‍ය ඒකක අභියෝග පිළිබඳ අවබෝධය", "max": 10},
            {"key": "communication2", "en": "Communication & Maturity",
             "si": "සන්නිවේදනය හා පරිණතභාවය", "max": 5},
        ],
    },
}

# ============================================================
# POSITION HIERARCHY - UPDATED: Assistant Treasurer added (12 total)
# ============================================================
POSITION_TIERS = [
    {"tier": 1, "position": "President", "cutoff": 80, "seats": 1},
    {"tier": 2, "position": "Vice President", "cutoff": 75, "seats": 1},
    {"tier": 3, "position": "Secretary", "cutoff": 70, "seats": 1},
    {"tier": 3, "position": "Treasurer", "cutoff": 70, "seats": 1},
    {"tier": 4, "position": "Assistant Secretary", "cutoff": 65, "seats": 1},
    {"tier": 4, "position": "Assistant Treasurer", "cutoff": 65, "seats": 1},
    {"tier": 5, "position": "Coordinator", "cutoff": 60, "seats": 2},
    {"tier": 5, "position": "Project Manager", "cutoff": 60, "seats": 1},
    {"tier": 6, "position": "Web / Social Media Handler", "cutoff": 55, "seats": 1},
    {"tier": 6, "position": "Multimedia Designer", "cutoff": 55, "seats": 1},
    {"tier": 6, "position": "Editor (English)", "cutoff": 55, "seats": 1},
    {"tier": 6, "position": "Editor (Sinhala)", "cutoff": 55, "seats": 1},
]


def tier_for_score(score):
    """Return the highest tier the score qualifies for (or None)."""
    if score is None:
        return None
    if score >= 80:
        return 1
    if score >= 75:
        return 2
    if score >= 70:
        return 3
    if score >= 65:
        return 4
    if score >= 60:
        return 5
    if score >= 55:
        return 6
    return None


def tier_label(tier, lang="en"):
    """Return a localized tier label."""
    if tier is None:
        return t("not_qualified", lang)
    if lang == "si":
        return f"ස්තර {tier}"
    return f"Tier {tier}"


# ============================================================
# UI STRINGS (bilingual)
# ============================================================
UI_STRINGS = {
    "app_title": {
        "en": "SLTC Media Unit — Top Board Evaluation 2025/26",
        "si": "SLTC මාධ්‍ය ඒකකය — ටොප් බෝඩ් ඇගයීම 2025/26",
    },
    "home_subtitle": {
        "en": "Sri Lanka Technology Campus",
        "si": "ශ්‍රී ලංකා තාක්ෂණ විශ්වවිද්‍යාලය",
    },
    "select_round": {
        "en": "Select a Round to Begin",
        "si": "ආරම්භ කිරීමට වටයක් තෝරන්න",
    },
    "view_results": {"en": "View Final Results", "si": "අවසන් ප්‍රතිඵල බලන්න"},
    "candidates": {"en": "Candidates", "si": "අපේක්ෂකයන්"},
    "back": {"en": "← Back", "si": "← ආපසු"},
    "score_candidate": {"en": "Score Candidate", "si": "අපේක්ෂකයාට ලකුණු දෙන්න"},
    "panellist_name": {"en": "Panellist Name", "si": "මණ්ඩල සාමාජිකයාගේ නම"},
    "save_scores": {"en": "Save Scores", "si": "ලකුණු සුරකින්න"},
    "criterion": {"en": "Criterion", "si": "නිර්ණායකය"},
    "max": {"en": "Max", "si": "උපරිම"},
    "score": {"en": "Score", "si": "ලකුණු"},
    "total": {"en": "TOTAL", "si": "සම්පූර්ණය"},
    "saved_msg": {
        "en": "Scores saved successfully!",
        "si": "ලකුණු සාර්ථකව සුරකින ලදී!",
    },
    "error_invalid": {
        "en": "Please enter valid scores between 0 and the max for each criterion.",
        "si": "කරුණාකර නිවැරදි ලකුණු ඇතුළත් කරන්න.",
    },
    "error_no_panellist": {
        "en": "Please enter the panellist's name.",
        "si": "කරුණාකර මණ්ඩල සාමාජිකයාගේ නම ඇතුළත් කරන්න.",
    },
    "panellist_scores": {"en": "Panellist Scores", "si": "මණ්ඩල සාමාජික ලකුණු"},
    "round_average": {"en": "Round Average", "si": "වට සාමාන්‍යය"},
    "weighted": {"en": "Weighted", "si": "බර පළවූ"},
    "final_score": {"en": "FINAL SCORE", "si": "අවසන් ලකුණු"},
    "tier": {"en": "Tier", "si": "ස්තරය"},
    "qualified_for": {"en": "Qualified for", "si": "සුදුසුකම් ලත්"},
    "not_qualified": {"en": "Not qualified", "si": "සුදුසුකම් නොලත්"},
    "no_scores_yet": {"en": "No scores yet", "si": "තවම ලකුණු නැත"},
    "applied_for": {"en": "Applied for", "si": "අයදුම් කළේ"},
    "language_toggle": {"en": "සිංහල", "si": "English"},
    "round1": {"en": "Round 1", "si": "වටය 1"},
    "round2": {"en": "Round 2", "si": "වටය 2"},
    "round3": {"en": "Round 3", "si": "වටය 3"},
    "final_results": {
        "en": "Final Results — All Candidates",
        "si": "අවසන් ප්‍රතිඵල — සියලු අපේක්ෂකයන්",
    },
    "back_to_home": {"en": "← Back to Home", "si": "← මුල් පිටුවට"},
    "no_candidate": {
        "en": "No candidate selected",
        "si": "අපේක්ෂකයෙක් තෝරා නැත",
    },
    "weight_label": {"en": "Weight", "si": "බර"},
    "weight": {"en": "Weight", "si": "බර"},
    "select_candidate": {
        "en": "Select a candidate",
        "si": "අපේක්ෂකයෙකු තෝරන්න",
    },
    "panellists_scored": {
        "en": "Saved panellist scores",
        "si": "සුරැකුණු මණ්ඩල සාමාජික ලකුණු",
    },
    "no_scores": {"en": "No scores yet", "si": "තවම ලකුණු නැත"},
    "tagline": {
        "en": "Top Board Evaluation for SLTC Media Unit",
        "si": "SLTC මාධ්‍ය ඒකකයේ ටොප් බෝඩ් ඇගයීම්",
    },
    "delete": {"en": "Delete", "si": "මකන්න"},
    "confirm_delete": {
        "en": "Delete this panellist's score?",
        "si": "මෙම මණ්ඩල සාමාජිකයාගේ ලකුණු මකන්නද?",
    },
    "all_panellists": {
        "en": "All saved scores from this panel",
        "si": "මෙම මණ්ඩලයේ සියලු සුරකින ලද ලකුණු",
    },
}


def t(key, lang="en"):
    """Translate helper."""
    return UI_STRINGS.get(key, {}).get(lang, key)