"""SLTC Media Unit Top Board Evaluation - Streamlit web app.

Run locally: streamlit run streamlit_app.py
Deploy: push to GitHub, then deploy via share.streamlit.io
"""

import streamlit as st
import pandas as pd
from data import (CANDIDATES, ROUND_CRITERIA, ROUND_WEIGHTS,
                  POSITION_TIERS, tier_for_score, tier_label, t)
import storage

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="SLTC Media Unit - Top Board Evaluation",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# THEME / CSS
# ============================================================
NAVY = "#0A3D62"
BLUE = "#1E6FB8"
LIGHT_BLUE = "#5DADE2"
PALE_BLUE = "#EBF5FB"
GOLD = "#F4B400"
GREEN = "#27AE60"
RED = "#C0392B"

st.markdown(f"""
<style>
    .main-header {{
        background: linear-gradient(135deg, {NAVY} 0%, {BLUE} 100%);
        padding: 20px 30px;
        border-radius: 10px;
        margin-bottom: 20px;
        color: white;
    }}
    .main-header h1 {{
        margin: 0;
        color: white !important;
        font-size: 24px;
    }}
    .main-header p {{
        margin: 5px 0 0 0;
        color: {PALE_BLUE} !important;
        font-size: 13px;
    }}
    .metric-card {{
        background: white;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid {BLUE};
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }}
    .tier-1 {{ color: {NAVY}; font-weight: bold; }}
    .tier-2 {{ color: {BLUE}; font-weight: bold; }}
    .tier-3 {{ color: {LIGHT_BLUE}; font-weight: bold; }}
    .tier-4 {{ color: {GOLD}; font-weight: bold; }}
    .tier-5 {{ color: #E67E22; font-weight: bold; }}
    .tier-6 {{ color: {GREEN}; font-weight: bold; }}
    .not-qualified {{ color: {RED}; font-weight: bold; }}
    div[data-testid="stMetricValue"] {{
        font-size: 22px;
    }}
    .info-box {{
        background: {PALE_BLUE};
        padding: 12px 16px;
        border-radius: 6px;
        border-left: 3px solid {BLUE};
        margin: 10px 0;
    }}
</style>
""", unsafe_allow_html=True)

# ============================================================
# SESSION STATE
# ============================================================
if "lang" not in st.session_state:
    st.session_state.lang = "en"
if "panellist_name" not in st.session_state:
    st.session_state.panellist_name = ""

lang = st.session_state.lang

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown(f"""
    <div style="text-align: center; padding: 10px 0 20px 0;">
        <h2 style="color: {NAVY}; margin: 0;">SLTC MEDIA UNIT</h2>
        <p style="color: #666; font-size: 12px; margin: 5px 0;">
            Sri Lanka Technology Campus<br>
            Top Board Evaluation 2025/26
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Language toggle
    col1, col2 = st.columns(2)
    with col1:
        if st.button("English", use_container_width=True,
                     type="primary" if lang == "en" else "secondary"):
            st.session_state.lang = "en"
            st.rerun()
    with col2:
        if st.button("සිංහල", use_container_width=True,
                     type="primary" if lang == "si" else "secondary"):
            st.session_state.lang = "si"
            st.rerun()

    st.divider()

    # Page nav
    page = st.radio(
        "📍 Navigation" if lang == "en" else "📍 සංචාලනය",
        ["🎯 Score Candidates" if lang == "en" else "🎯 ලකුණු දෙන්න",
         "📊 Final Results" if lang == "en" else "📊 අවසන් ප්‍රතිඵල",
         "ℹ️ About" if lang == "en" else "ℹ️ පිළිබඳව"],
        label_visibility="collapsed",
    )

    st.divider()

    # Panellist name persistent across reruns
    panellist = st.text_input(
        "👤 " + t("panellist_name", lang),
        value=st.session_state.panellist_name,
        key="panellist_input",
        help="This name will be saved with your scores"
            if lang == "en" else "මෙම නම ලකුණු සමඟ සුරැකේ"
    )
    if panellist != st.session_state.panellist_name:
        st.session_state.panellist_name = panellist

    st.divider()
    st.caption("💡 Tip: Different panellists can score the same candidate. "
               "The system averages all scores per round."
               if lang == "en" else
               "💡 ඉඟිය: එකම අපේක්ෂකයාට මණ්ඩල සාමාජිකයන් කිහිපදෙනෙකුට "
               "ලකුණු දිය හැක.")

# ============================================================
# MAIN HEADER
# ============================================================
st.markdown(f"""
<div class="main-header">
    <h1>{t("app_title", lang)}</h1>
    <p>{t("tagline", lang)}  •  2025 / 26</p>
</div>
""", unsafe_allow_html=True)


# ============================================================
# PAGE: SCORE CANDIDATES
# ============================================================
def page_scoring():
    if not st.session_state.panellist_name.strip():
        st.warning(
            "⚠️ Please enter your name in the sidebar before scoring."
            if lang == "en" else
            "⚠️ ලකුණු දීමට පෙර කරුණාකර ඔබේ නම side panel එකේ ඇතුළත් කරන්න."
        )
        return

    # Round selector
    st.subheader("🎯 " + t("select_round", lang))

    round_cols = st.columns(2)
    if "selected_round" not in st.session_state:
        st.session_state.selected_round = 1

    round_info = [
        (1, t("round1", lang) if False else "Round 1 — Current Top Board",
         "60%", "Past performance, attitude, capacity", NAVY),
        (2, "Round 2 — Past Top Board Members",
         "40%", "Position knowledge, vision, situations", BLUE),
    ]

    for col, (rn, title, weight, focus, color) in zip(round_cols, round_info):
        with col:
            is_selected = st.session_state.selected_round == rn
            label = f"{'✅ ' if is_selected else ''}Round {rn}\n{weight}"
            if st.button(
                f"**Round {rn}**  ({weight})\n\n{focus}",
                key=f"r{rn}_btn",
                use_container_width=True,
                type="primary" if is_selected else "secondary",
            ):
                st.session_state.selected_round = rn
                st.rerun()

    round_num = st.session_state.selected_round
    round_data = ROUND_CRITERIA[round_num]

    st.divider()

    # Round info
    st.markdown(f"""
    <div class="info-box">
        <b>{round_data[f'title_{lang}']}</b><br>
        <span style="color:#666;">Panel: {round_data[f'panel_{lang}']}  •  
        {t('weight', lang)}: <b>{int(ROUND_WEIGHTS[round_num]*100)}%</b></span>
    </div>
    """, unsafe_allow_html=True)

    # Candidate picker
    st.subheader("👥 " + t("select_candidate", lang))
    cand_options = {f"#{c['id']:02d}  {c['name']}  —  {c['first_choice']}": c
                    for c in CANDIDATES}
    selected_label = st.selectbox(
        t("select_candidate", lang),
        options=list(cand_options.keys()),
        label_visibility="collapsed",
    )
    candidate = cand_options[selected_label]

    # Candidate info card
    c1, c2, c3 = st.columns([2, 2, 2])
    with c1:
        st.metric("Name", candidate["name"])
    with c2:
        st.metric("Reg / Batch", f"{candidate['reg']} • {candidate['batch']}")
    with c3:
        st.metric(t("applied_for", lang), candidate["first_choice"])

    st.divider()

    # ============================================================
    # SCORING FORM
    # ============================================================
    col_form, col_saved = st.columns([3, 2], gap="large")

    with col_form:
        st.subheader("✎ " + (
            "Enter Your Scores" if lang == "en" else "ඔබේ ලකුණු ඇතුළත් කරන්න"
        ))

        # Use a form so all sliders submit together
        with st.form(key=f"score_form_{round_num}_{candidate['id']}"):
            marks = {}
            total = 0
            for crit in round_data["criteria"]:
                val = st.slider(
                    f"**{crit[lang]}**  —  Max: {crit['max']}",
                    min_value=0, max_value=int(crit["max"]),
                    value=0, step=1,
                    key=f"slider_{round_num}_{candidate['id']}_{crit['key']}",
                )
                marks[crit["key"]] = val
                total += val

            st.markdown(f"""
            <div style="background:{PALE_BLUE}; padding:15px;
                        border-radius:8px; border:2px solid {NAVY};
                        text-align:center; margin-top:10px;">
                <span style="color:{NAVY}; font-size:14px; font-weight:bold;">
                    {t('total', lang)}
                </span><br>
                <span style="color:{BLUE}; font-size:36px; font-weight:bold;">
                    {total}
                </span>
                <span style="color:#666; font-size:18px;"> / 100</span>
            </div>
            """, unsafe_allow_html=True)

            submitted = st.form_submit_button(
                t("save_scores", lang),
                use_container_width=True,
                type="primary",
            )

            if submitted:
                storage.add_score(
                    candidate["id"], round_num,
                    st.session_state.panellist_name, marks, total,
                )
                st.success(f"✅ {t('saved_msg', lang)}  →  {total}/100")
                st.balloons()

    with col_saved:
        st.subheader("📋 " + t("panellists_scored", lang))
        scores = storage.get_panellist_scores(candidate["id"], round_num)

        if not scores:
            st.info("— " + t("no_scores", lang))
        else:
            for s in scores:
                with st.container():
                    sc1, sc2 = st.columns([3, 1])
                    with sc1:
                        st.markdown(f"**{s['panellist']}**")
                        st.caption(f"📅 {s['updated_at']}")
                    with sc2:
                        st.markdown(f"<h3 style='color:{BLUE}; "
                                    f"margin:0; text-align:right;'>"
                                    f"{s['total']:.0f}</h3>",
                                    unsafe_allow_html=True)

                    # Delete button - only if it's this user's score
                    if s["panellist"].strip().lower() == \
                       st.session_state.panellist_name.strip().lower():
                        if st.button(
                            "🗑 Delete my score" if lang == "en"
                            else "🗑 මගේ ලකුණු මකන්න",
                            key=f"del_{candidate['id']}_{round_num}_{s['panellist']}",
                            use_container_width=True,
                        ):
                            storage.delete_panellist_score(
                                candidate["id"], round_num, s["panellist"]
                            )
                            st.rerun()
                    st.divider()

            # Summary
            avg = sum(s["total"] for s in scores) / len(scores)
            weighted = avg * ROUND_WEIGHTS[round_num]
            st.markdown(f"""
            <div style="background:{PALE_BLUE}; padding:12px;
                        border-radius:6px; border:1px solid {NAVY};
                        text-align:center; margin-top:10px;">
                <span style="color:{NAVY}; font-size:13px; font-weight:bold;">
                    {t('round_average', lang)}
                </span><br>
                <span style="color:{BLUE}; font-size:24px; font-weight:bold;">
                    {avg:.2f}
                </span><br>
                <span style="color:#666; font-size:12px;">
                    {t('weighted', lang)} ({int(ROUND_WEIGHTS[round_num]*100)}%): 
                    <b>{weighted:.2f}</b>
                </span>
            </div>
            """, unsafe_allow_html=True)


# ============================================================
# PAGE: FINAL RESULTS
# ============================================================
def page_results():
    st.subheader("📊 " + (
        "Final Results — All Candidates Ranked"
        if lang == "en" else
        "අවසන් ප්‍රතිඵල — සියලු අපේක්ෂකයන් ශ්‍රේණිගත කර ඇත"
    ))

    # Formula card
    st.markdown(f"""
    <div style="background:{PALE_BLUE}; padding:15px; border-radius:8px;
                border:2px solid {BLUE}; text-align:center; margin-bottom:20px;">
        <span style="font-size:16px; color:{NAVY};">
            <b>Final Score</b> &nbsp;=&nbsp;
            (Round 1 × <b style="color:{BLUE};">0.60</b>)
            &nbsp;+&nbsp;
            (Round 2 × <b style="color:{BLUE};">0.40</b>)
        </span>
    </div>
    """, unsafe_allow_html=True)

    # Compute and sort
    results = []
    for cand in CANDIDATES:
        res = storage.get_final_score(cand["id"], ROUND_WEIGHTS)
        results.append((cand, res))
    results.sort(key=lambda r: (-1 if r[1]["final"] is None else r[1]["final"]),
                 reverse=True)

    # Build dataframe view
    rows = []
    for rank, (cand, res) in enumerate(results, 1):
        r1 = res["breakdown"][1]
        r2 = res["breakdown"][2]
        final = res["final"]
        tier_n = tier_for_score(final) if final is not None else None
        tier_str = tier_label(tier_n, lang) if tier_n else (
            "Not scored" if lang == "en" else "ලකුණු නැත"
        )
        rows.append({
            "#": rank,
            "Candidate": cand["name"],
            "Reg": cand["reg"],
            "Applied For": cand["first_choice"],
            "R1 (60%)": f"{r1['avg']:.1f}" if r1["avg"] is not None else "—",
            "R2 (40%)": f"{r2['avg']:.1f}" if r2["avg"] is not None else "—",
            "Final": f"{final:.2f}" if final is not None else "—",
            "Tier": tier_str,
        })
    df = pd.DataFrame(rows)
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        height=600,
    )

    # Detailed cards expander
    with st.expander(
        "📋 " + ("Show detailed breakdown for each candidate"
                  if lang == "en" else "හැම අපේක්ෂකයාටම විස්තරාත්මක බෙදුම්කරණය")
    ):
        for rank, (cand, res) in enumerate(results, 1):
            final = res["final"]
            tier_n = tier_for_score(final) if final is not None else None

            with st.container():
                st.markdown(f"### #{rank} — {cand['name']}")
                st.caption(f"{cand['reg']}  •  {cand['faculty']}  •  "
                           f"{t('applied_for', lang)}: {cand['first_choice']}")

                c1, c2, c3, c4 = st.columns(4)
                with c1:
                    avg = res["breakdown"][1]["avg"]
                    st.metric("Round 1 (60%)",
                              f"{avg:.1f}" if avg is not None else "—",
                              f"Weighted: {res['breakdown'][1]['weighted']:.2f}"
                              if avg is not None else None)
                with c2:
                    avg = res["breakdown"][2]["avg"]
                    st.metric("Round 2 (40%)",
                              f"{avg:.1f}" if avg is not None else "—",
                              f"Weighted: {res['breakdown'][2]['weighted']:.2f}"
                              if avg is not None else None)
                with c3:
                    if final is not None:
                        st.metric(t("final_score", lang), f"{final:.2f}")
                    else:
                        st.metric(t("final_score", lang), "—")
                with c4:
                    if tier_n:
                        st.metric("Tier", f"Tier {tier_n}")
                    else:
                        st.metric("Tier", "—")
                st.divider()

    # CSV download
    st.divider()
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Download Results as CSV"
            if lang == "en" else "📥 ප්‍රතිඵල CSV එකක් ලෙස බාගත කරන්න",
        data=csv,
        file_name="sltc_evaluation_results.csv",
        mime="text/csv",
    )


# ============================================================
# PAGE: ABOUT
# ============================================================
def page_about():
    st.subheader("ℹ️ " + ("About this System" if lang == "en"
                          else "මෙම පද්ධතිය පිළිබඳව"))

    st.markdown(f"""
    ### {'Evaluation Framework' if lang == 'en' else 'ඇගයීම් රාමුව'}

    **2 Rounds:**
    - 🔵 **Round 1 — Current Top Board 24/25** (60% of final)
    - 🟦 **Round 2 — Past Top Board Members** (40% of final)

    ❌ Round 3 (Academic Panel) is **not** part of this evaluation cycle.

    ### {'Formula' if lang == 'en' else 'සූත්‍රය'}

    `Final Score = (R1 × 0.60) + (R2 × 0.40)`
    """)

    st.subheader("🏆 " + ("Position Tiers" if lang == "en" else "තනතුරු ස්ථර"))

    tier_df = pd.DataFrame([
        {"Tier": p["tier"], "Position": p["position"],
         "Seats": p["seats"], "Min Mark": f"≥ {p['cutoff']}"}
        for p in POSITION_TIERS
    ])
    st.dataframe(tier_df, use_container_width=True, hide_index=True)

    st.info(
        f"Total: **{len(POSITION_TIERS)} positions** to be filled, "
        f"with **{len(CANDIDATES)} candidates** applying."
        if lang == "en" else
        f"සම්පූර්ණයෙන් **{len(POSITION_TIERS)} තනතුරු** පුරවනු ලැබේ, "
        f"**{len(CANDIDATES)} අපේක්ෂකයන්** අයදුම් කර ඇත."
    )


# ============================================================
# ROUTER
# ============================================================
if page.startswith("🎯"):
    page_scoring()
elif page.startswith("📊"):
    page_results()
else:
    page_about()