"""SLTC Media Unit Top Board Evaluation System — main GUI app.

Run with: python app.py

Features:
- Home screen with 3 round buttons + Final Results button
- Round screen showing all candidates
- Scoring screen for entering marks per criterion
- Results screen showing weighted final scores and tier qualification
- Bilingual UI (English / Sinhala) - toggle at top right
- All scores saved to scores.json (auto)
"""

import tkinter as tk
from tkinter import ttk, messagebox
from data import (CANDIDATES, ROUND_CRITERIA, ROUND_WEIGHTS,
                  POSITION_TIERS, tier_for_score, t)
import storage


# ============================================================
# THEME — SLTC Media Unit blue / white
# ============================================================
NAVY = "#0A3D62"
BLUE = "#1E6FB8"
LIGHT_BLUE = "#5DADE2"
PALE_BLUE = "#EBF5FB"
WHITE = "#FFFFFF"
DARK = "#1B2631"
GREY = "#7F8C8D"
SOFT = "#FBFCFD"
LINE = "#D5DBDB"
GOLD = "#F4B400"
GREEN = "#27AE60"
RED = "#C0392B"

ROUND_COLORS = {1: NAVY, 2: BLUE, 3: LIGHT_BLUE}

FONT_FAMILY = "Helvetica"  # Universal; Tk picks a sensible default
BIG_FONT = (FONT_FAMILY, 18, "bold")
H1_FONT = (FONT_FAMILY, 16, "bold")
H2_FONT = (FONT_FAMILY, 13, "bold")
BODY_FONT = (FONT_FAMILY, 11)
SMALL_FONT = (FONT_FAMILY, 9)


# ============================================================
# Main App
# ============================================================
class SLTCApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SLTC Media Unit — Top Board Evaluation 2025/26")
        self.geometry("1100x720")
        self.minsize(900, 600)
        self.configure(bg=PALE_BLUE)
        self.lang = "en"  # current UI language

        # Container for swappable frames
        self.container = tk.Frame(self, bg=PALE_BLUE)
        self.container.pack(fill="both", expand=True)

        self.show_home()

    def set_lang(self, lang):
        self.lang = lang
        # Refresh whatever screen is currently shown
        self._refresh_current()

    def _refresh_current(self):
        # Re-call last show_* method
        pass  # Each screen handles its own refresh by storing args

    def clear_container(self):
        for w in self.container.winfo_children():
            w.destroy()

    # ---------- Top header bar (used by every screen) ----------
    def render_header(self, parent, subtitle_key=None):
        bar = tk.Frame(parent, bg=NAVY, height=70)
        bar.pack(fill="x", side="top")
        bar.pack_propagate(False)

        left = tk.Frame(bar, bg=NAVY)
        left.pack(side="left", fill="y", padx=20)

        title = tk.Label(left, text="SLTC MEDIA UNIT",
                         font=(FONT_FAMILY, 14, "bold"),
                         fg=WHITE, bg=NAVY)
        title.pack(anchor="w", pady=(12, 0))

        sub = t(subtitle_key or "home_subtitle", self.lang)
        subt = tk.Label(left, text=sub,
                        font=(FONT_FAMILY, 9),
                        fg=LIGHT_BLUE, bg=NAVY)
        subt.pack(anchor="w")

        # Language toggle on right
        right = tk.Frame(bar, bg=NAVY)
        right.pack(side="right", fill="y", padx=20)

        lang_btn = tk.Button(
            right, text=t("language_toggle", self.lang),
            command=self.toggle_lang,
            bg=BLUE, fg=WHITE, activebackground=LIGHT_BLUE,
            activeforeground=WHITE, relief="flat", borderwidth=0,
            padx=14, pady=6, cursor="hand2",
            font=(FONT_FAMILY, 10, "bold"),
        )
        lang_btn.pack(pady=18)

        # Thin gold accent line
        accent = tk.Frame(parent, bg=GOLD, height=3)
        accent.pack(fill="x", side="top")

    def toggle_lang(self):
        self.lang = "si" if self.lang == "en" else "en"
        # Re-show whatever current screen
        if hasattr(self, "_current_screen"):
            screen, args = self._current_screen
            screen(*args)

    # =========================================================
    # SCREEN 1: HOME
    # =========================================================
    def show_home(self):
        self._current_screen = (self.show_home, ())
        self.clear_container()
        self.render_header(self.container, "home_subtitle")

        body = tk.Frame(self.container, bg=PALE_BLUE)
        body.pack(fill="both", expand=True, padx=40, pady=20)

        # Title
        title = tk.Label(body, text=t("app_title", self.lang),
                         font=BIG_FONT, fg=NAVY, bg=PALE_BLUE)
        title.pack(pady=(20, 8))

        sub = tk.Label(body, text=t("select_round", self.lang),
                       font=H2_FONT, fg=DARK, bg=PALE_BLUE)
        sub.pack(pady=(0, 30))

        # Three round cards
        cards = tk.Frame(body, bg=PALE_BLUE)
        cards.pack(pady=10)

        round_info = [
            (1, "round1", "60%", "Past performance,\nattitude, capacity", NAVY),
            (2, "round2", "40%", "Position knowledge,\nvision, situations", BLUE),
        ]
        for rn, key, weight, focus, color in round_info:
            self._make_round_card(cards, rn, key, weight, focus, color)

        # Final Results button
        results_btn = tk.Button(
            body, text="📊  " + t("view_results", self.lang),
            command=self.show_results,
            bg=GOLD, fg=NAVY, activebackground="#E0A800",
            activeforeground=NAVY, relief="flat", borderwidth=0,
            padx=30, pady=12, cursor="hand2",
            font=(FONT_FAMILY, 12, "bold"),
        )
        results_btn.pack(pady=30)

        # Footer ribbon
        footer = tk.Frame(self.container, bg=NAVY, height=30)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)
        tk.Label(footer,
                 text=f"15 candidates  •  {len(POSITION_TIERS)} positions  •  Confidential",
                 font=SMALL_FONT, fg=WHITE, bg=NAVY).pack(pady=6)

    def _make_round_card(self, parent, round_num, key, weight, focus, color):
        card = tk.Frame(parent, bg=WHITE, relief="flat", borderwidth=0,
                        highlightbackground=color, highlightthickness=2)
        card.pack(side="left", padx=12, pady=10)

        header = tk.Frame(card, bg=color, width=260, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text=t(key, self.lang).upper(),
                 font=(FONT_FAMILY, 16, "bold"),
                 fg=WHITE, bg=color).pack(pady=(12, 0))
        tk.Label(header, text=f"{t('weight_label', self.lang)}: {weight}",
                 font=SMALL_FONT, fg=WHITE, bg=color).pack()

        body = tk.Frame(card, bg=WHITE, width=260, height=180)
        body.pack(fill="both", expand=True)
        body.pack_propagate(False)

        round_data = ROUND_CRITERIA[round_num]
        panel_label = round_data[f"panel_{self.lang}"]
        tk.Label(body, text=panel_label,
                 font=(FONT_FAMILY, 10, "bold"),
                 fg=NAVY, bg=WHITE, wraplength=240, justify="center"
                 ).pack(pady=(15, 5))
        tk.Label(body, text=focus,
                 font=SMALL_FONT, fg=GREY, bg=WHITE,
                 justify="center").pack(pady=5)

        btn = tk.Button(body, text="▶  " + t("score_candidate", self.lang),
                        command=lambda r=round_num: self.show_round(r),
                        bg=color, fg=WHITE, activebackground=NAVY,
                        activeforeground=WHITE, relief="flat", borderwidth=0,
                        padx=20, pady=8, cursor="hand2",
                        font=(FONT_FAMILY, 10, "bold"))
        btn.pack(pady=15)

    # =========================================================
    # SCREEN 2: ROUND - candidate list
    # =========================================================
    def show_round(self, round_num):
        self._current_screen = (self.show_round, (round_num,))
        self.clear_container()
        self.render_header(self.container)

        color = ROUND_COLORS[round_num]
        round_data = ROUND_CRITERIA[round_num]

        # Sub-header
        sub_bar = tk.Frame(self.container, bg=color, height=50)
        sub_bar.pack(fill="x")
        sub_bar.pack_propagate(False)

        back_btn = tk.Button(sub_bar, text=t("back", self.lang),
                             command=self.show_home,
                             bg=color, fg=WHITE, activebackground=NAVY,
                             activeforeground=WHITE, relief="flat",
                             borderwidth=0, padx=10, cursor="hand2",
                             font=(FONT_FAMILY, 10, "bold"))
        back_btn.pack(side="left", padx=15, pady=10)

        title_text = round_data[f"title_{self.lang}"]
        tk.Label(sub_bar, text=title_text,
                 font=(FONT_FAMILY, 14, "bold"), fg=WHITE, bg=color
                 ).pack(side="left", padx=10)

        weight = ROUND_WEIGHTS[round_num]
        tk.Label(sub_bar,
                 text=f"{t('weight_label', self.lang)}: {int(weight*100)}%",
                 font=(FONT_FAMILY, 11), fg=WHITE, bg=color
                 ).pack(side="right", padx=20)

        # Body — scrollable candidate list
        body = tk.Frame(self.container, bg=PALE_BLUE)
        body.pack(fill="both", expand=True, padx=30, pady=20)

        tk.Label(body, text=t("candidates", self.lang),
                 font=H1_FONT, fg=NAVY, bg=PALE_BLUE
                 ).pack(anchor="w", pady=(0, 10))

        # Scrollable area
        canvas = tk.Canvas(body, bg=PALE_BLUE, highlightthickness=0)
        scrollbar = ttk.Scrollbar(body, orient="vertical", command=canvas.yview)
        scrollable = tk.Frame(canvas, bg=PALE_BLUE)
        scrollable.bind("<Configure>",
                        lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mouse-wheel scroll
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        for cand in CANDIDATES:
            self._make_candidate_row(scrollable, cand, round_num, color)

    def _make_candidate_row(self, parent, cand, round_num, color):
        row = tk.Frame(parent, bg=WHITE, relief="flat",
                       highlightbackground=LINE, highlightthickness=1)
        row.pack(fill="x", pady=4)

        # Left: avatar circle
        avatar = tk.Frame(row, bg=color, width=60, height=60)
        avatar.pack(side="left", padx=(10, 0), pady=10)
        avatar.pack_propagate(False)
        initials = "".join([w[0] for w in cand["name"].split()[:2]]).upper()
        tk.Label(avatar, text=initials, font=H2_FONT, fg=WHITE, bg=color
                 ).pack(expand=True)

        # Middle: details
        info = tk.Frame(row, bg=WHITE)
        info.pack(side="left", fill="both", expand=True, padx=15, pady=10)
        tk.Label(info, text=cand["name"], font=(FONT_FAMILY, 12, "bold"),
                 fg=NAVY, bg=WHITE).pack(anchor="w")
        meta = f"{cand['reg']}  •  {cand['batch']}  •  {cand['faculty']}"
        tk.Label(info, text=meta, font=SMALL_FONT, fg=GREY, bg=WHITE
                 ).pack(anchor="w")
        applied = (f"{t('applied_for', self.lang)}: "
                   f"{cand['first_choice']}")
        tk.Label(info, text=applied, font=(FONT_FAMILY, 10, "italic"),
                 fg=BLUE, bg=WHITE).pack(anchor="w", pady=(2, 0))

        # Right: status + button
        right = tk.Frame(row, bg=WHITE)
        right.pack(side="right", padx=10, pady=10)

        scores = storage.get_panellist_scores(cand["id"], round_num)
        if scores:
            avg = sum(s["total"] for s in scores) / len(scores)
            status_text = f"{len(scores)} panellist(s)  •  Avg: {avg:.1f}/100"
            status_color = GREEN
        else:
            status_text = t("no_scores_yet", self.lang)
            status_color = GREY
        tk.Label(right, text=status_text, font=SMALL_FONT,
                 fg=status_color, bg=WHITE).pack(anchor="e", pady=(0, 6))

        btn = tk.Button(right, text="▶  " + t("score_candidate", self.lang),
                        command=lambda c=cand: self.show_scoring(c, round_num),
                        bg=color, fg=WHITE, activebackground=NAVY,
                        activeforeground=WHITE, relief="flat", borderwidth=0,
                        padx=15, pady=6, cursor="hand2",
                        font=(FONT_FAMILY, 10, "bold"))
        btn.pack(anchor="e")

    # =========================================================
    # SCREEN 3: SCORING
    # =========================================================
    def show_scoring(self, candidate, round_num):
        self._current_screen = (self.show_scoring, (candidate, round_num))
        self.clear_container()
        self.render_header(self.container)

        color = ROUND_COLORS[round_num]
        round_data = ROUND_CRITERIA[round_num]

        # Sub-header with candidate name
        sub_bar = tk.Frame(self.container, bg=color, height=70)
        sub_bar.pack(fill="x")
        sub_bar.pack_propagate(False)

        back_btn = tk.Button(sub_bar, text=t("back", self.lang),
                             command=lambda: self.show_round(round_num),
                             bg=color, fg=WHITE, activebackground=NAVY,
                             activeforeground=WHITE, relief="flat",
                             borderwidth=0, padx=10, cursor="hand2",
                             font=(FONT_FAMILY, 10, "bold"))
        back_btn.pack(side="left", padx=15)

        info_box = tk.Frame(sub_bar, bg=color)
        info_box.pack(side="left", padx=10, pady=10)
        tk.Label(info_box, text=candidate["name"],
                 font=(FONT_FAMILY, 14, "bold"), fg=WHITE, bg=color
                 ).pack(anchor="w")
        meta = (f"{candidate['reg']}  •  {round_data[f'title_{self.lang}']}  "
                f"•  {t('applied_for', self.lang)}: {candidate['first_choice']}")
        tk.Label(info_box, text=meta, font=SMALL_FONT, fg=PALE_BLUE, bg=color
                 ).pack(anchor="w")

        # Body — split into entry form (left) and saved-scores list (right)
        body = tk.Frame(self.container, bg=PALE_BLUE)
        body.pack(fill="both", expand=True, padx=20, pady=15)

        left_panel = tk.Frame(body, bg=WHITE,
                              highlightbackground=LINE, highlightthickness=1)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))

        right_panel = tk.Frame(body, bg=WHITE, width=340,
                               highlightbackground=LINE, highlightthickness=1)
        right_panel.pack(side="right", fill="y")
        right_panel.pack_propagate(False)

        # ---- Left: entry form ----
        tk.Label(left_panel,
                 text="✎ " + t("score_candidate", self.lang),
                 font=H1_FONT, fg=NAVY, bg=WHITE
                 ).pack(anchor="w", padx=20, pady=(15, 5))

        # Panellist name field
        name_frame = tk.Frame(left_panel, bg=WHITE)
        name_frame.pack(fill="x", padx=20, pady=(5, 15))
        tk.Label(name_frame, text=t("panellist_name", self.lang) + ":",
                 font=(FONT_FAMILY, 11, "bold"), fg=NAVY, bg=WHITE
                 ).pack(side="left")
        panellist_var = tk.StringVar()
        panellist_entry = tk.Entry(name_frame, textvariable=panellist_var,
                                    font=BODY_FONT, width=30,
                                    relief="solid", borderwidth=1)
        panellist_entry.pack(side="left", padx=10, ipady=5)

        # Criteria entry table
        table_frame = tk.Frame(left_panel, bg=WHITE)
        table_frame.pack(fill="both", expand=True, padx=20)

        # Header row
        hdr = tk.Frame(table_frame, bg=NAVY)
        hdr.pack(fill="x")
        tk.Label(hdr, text="#", font=(FONT_FAMILY, 10, "bold"),
                 fg=WHITE, bg=NAVY, width=4
                 ).pack(side="left", pady=8)
        tk.Label(hdr, text=t("criterion", self.lang),
                 font=(FONT_FAMILY, 10, "bold"), fg=WHITE, bg=NAVY,
                 anchor="w"
                 ).pack(side="left", padx=10, pady=8, fill="x", expand=True)
        tk.Label(hdr, text=t("max", self.lang),
                 font=(FONT_FAMILY, 10, "bold"), fg=WHITE, bg=NAVY, width=8
                 ).pack(side="left", pady=8)
        tk.Label(hdr, text=t("score", self.lang),
                 font=(FONT_FAMILY, 10, "bold"), fg=WHITE, bg=NAVY, width=10
                 ).pack(side="left", padx=10, pady=8)

        # Rows
        score_vars = {}
        for i, crit in enumerate(round_data["criteria"], 1):
            row_bg = SOFT if i % 2 == 0 else WHITE
            r = tk.Frame(table_frame, bg=row_bg)
            r.pack(fill="x")
            tk.Label(r, text=str(i), font=BODY_FONT,
                     fg=DARK, bg=row_bg, width=4
                     ).pack(side="left", pady=8)
            tk.Label(r, text=crit[self.lang], font=BODY_FONT,
                     fg=DARK, bg=row_bg, anchor="w"
                     ).pack(side="left", padx=10, pady=8,
                            fill="x", expand=True)
            tk.Label(r, text=str(crit["max"]),
                     font=(FONT_FAMILY, 11, "bold"), fg=NAVY,
                     bg=row_bg, width=8
                     ).pack(side="left", pady=8)
            v = tk.StringVar()
            score_vars[crit["key"]] = (v, crit["max"])
            entry = tk.Entry(r, textvariable=v, font=BODY_FONT,
                              width=8, relief="solid", borderwidth=1,
                              justify="center")
            entry.pack(side="left", padx=10, pady=6, ipady=4)

        # Total row
        total_row = tk.Frame(table_frame, bg=PALE_BLUE,
                             highlightbackground=NAVY, highlightthickness=1)
        total_row.pack(fill="x", pady=(2, 0))
        tk.Label(total_row, text="", bg=PALE_BLUE, width=4
                 ).pack(side="left", pady=8)
        tk.Label(total_row, text=t("total", self.lang),
                 font=(FONT_FAMILY, 12, "bold"), fg=NAVY, bg=PALE_BLUE,
                 anchor="w"
                 ).pack(side="left", padx=10, pady=8,
                        fill="x", expand=True)
        tk.Label(total_row, text="100",
                 font=(FONT_FAMILY, 12, "bold"), fg=NAVY, bg=PALE_BLUE,
                 width=8
                 ).pack(side="left", pady=8)
        total_label = tk.Label(total_row, text="0",
                                font=(FONT_FAMILY, 13, "bold"),
                                fg=BLUE, bg=PALE_BLUE, width=10)
        total_label.pack(side="left", padx=10, pady=8)

        # Live total update
        def update_total(*_):
            total = 0
            for key, (var, mx) in score_vars.items():
                try:
                    val = float(var.get()) if var.get() else 0
                    if 0 <= val <= mx:
                        total += val
                except ValueError:
                    pass
            total_label.config(text=f"{total:.1f}")
        for var, _ in score_vars.values():
            var.trace_add("write", update_total)

        # Save button
        def save_scores():
            name = panellist_var.get().strip()
            if not name:
                messagebox.showerror("Error", t("error_no_panellist", self.lang))
                return

            marks = {}
            total = 0
            for key, (var, mx) in score_vars.items():
                txt = var.get().strip()
                if not txt:
                    messagebox.showerror("Error", t("error_invalid", self.lang))
                    return
                try:
                    val = float(txt)
                except ValueError:
                    messagebox.showerror("Error", t("error_invalid", self.lang))
                    return
                if val < 0 or val > mx:
                    messagebox.showerror(
                        "Error",
                        f"{t('error_invalid', self.lang)} (max for this criterion = {mx})")
                    return
                marks[key] = val
                total += val

            storage.add_score(candidate["id"], round_num, name, marks, total)
            messagebox.showinfo("Saved", t("saved_msg", self.lang) +
                                  f"\n\n{name}: {total:.1f}/100")
            # Refresh
            self.show_scoring(candidate, round_num)

        save_btn = tk.Button(left_panel, text="💾  " + t("save_scores", self.lang),
                              command=save_scores,
                              bg=GREEN, fg=WHITE, activebackground="#1e8449",
                              activeforeground=WHITE, relief="flat",
                              borderwidth=0, padx=20, pady=10, cursor="hand2",
                              font=(FONT_FAMILY, 12, "bold"))
        save_btn.pack(pady=15)

        # ---- Right: panellist scores list ----
        tk.Label(right_panel,
                 text="📋 " + t("panellist_scores", self.lang),
                 font=H1_FONT, fg=NAVY, bg=WHITE
                 ).pack(anchor="w", padx=15, pady=(15, 5))
        tk.Label(right_panel, text=t("all_panellists", self.lang),
                 font=SMALL_FONT, fg=GREY, bg=WHITE,
                 wraplength=300, justify="left"
                 ).pack(anchor="w", padx=15, pady=(0, 10))

        # Scrollable list of saved panellist scores
        scroll_canvas = tk.Canvas(right_panel, bg=WHITE, highlightthickness=0)
        sb = ttk.Scrollbar(right_panel, orient="vertical",
                            command=scroll_canvas.yview)
        scrollable = tk.Frame(scroll_canvas, bg=WHITE)
        scrollable.bind("<Configure>",
                        lambda e: scroll_canvas.configure(
                            scrollregion=scroll_canvas.bbox("all")))
        scroll_canvas.create_window((0, 0), window=scrollable, anchor="nw")
        scroll_canvas.configure(yscrollcommand=sb.set)
        scroll_canvas.pack(side="left", fill="both", expand=True,
                            padx=(15, 0))
        sb.pack(side="right", fill="y")

        scores = storage.get_panellist_scores(candidate["id"], round_num)
        if not scores:
            tk.Label(scrollable, text="—  " + t("no_scores_yet", self.lang),
                     font=BODY_FONT, fg=GREY, bg=WHITE
                     ).pack(pady=20)
        else:
            for entry in scores:
                self._make_panellist_card(scrollable, entry, candidate["id"],
                                          round_num)

            # Average box
            avg = sum(s["total"] for s in scores) / len(scores)
            weighted = avg * ROUND_WEIGHTS[round_num]
            avg_box = tk.Frame(scrollable, bg=PALE_BLUE,
                                highlightbackground=NAVY, highlightthickness=1)
            avg_box.pack(fill="x", padx=5, pady=10)
            tk.Label(avg_box, text=t("round_average", self.lang),
                     font=(FONT_FAMILY, 10, "bold"), fg=NAVY, bg=PALE_BLUE
                     ).pack(pady=(8, 2))
            tk.Label(avg_box, text=f"{avg:.2f} / 100",
                     font=(FONT_FAMILY, 16, "bold"),
                     fg=BLUE, bg=PALE_BLUE).pack()
            tk.Label(avg_box,
                     text=f"{t('weighted', self.lang)} "
                          f"({int(ROUND_WEIGHTS[round_num]*100)}%): "
                          f"{weighted:.2f}",
                     font=SMALL_FONT, fg=DARK, bg=PALE_BLUE
                     ).pack(pady=(2, 8))

    def _make_panellist_card(self, parent, entry, candidate_id, round_num):
        card = tk.Frame(parent, bg=SOFT,
                        highlightbackground=LINE, highlightthickness=1)
        card.pack(fill="x", padx=5, pady=4)

        top = tk.Frame(card, bg=SOFT)
        top.pack(fill="x", padx=10, pady=(8, 4))

        tk.Label(top, text=entry["panellist"],
                 font=(FONT_FAMILY, 11, "bold"), fg=NAVY, bg=SOFT
                 ).pack(side="left")
        tk.Label(top, text=f"{entry['total']:.1f}/100",
                 font=(FONT_FAMILY, 11, "bold"), fg=BLUE, bg=SOFT
                 ).pack(side="right")

        # Delete button
        def confirm_delete():
            if messagebox.askyesno("Confirm", t("confirm_delete", self.lang)):
                storage.delete_panellist_score(candidate_id, round_num,
                                                entry["panellist"])
                # Reload screen
                cand = next(c for c in CANDIDATES if c["id"] == candidate_id)
                self.show_scoring(cand, round_num)

        del_btn = tk.Button(card, text="✕ " + t("delete", self.lang),
                             command=confirm_delete,
                             bg=SOFT, fg=RED, activebackground=SOFT,
                             activeforeground="#922b21", relief="flat",
                             borderwidth=0, cursor="hand2",
                             font=(FONT_FAMILY, 8))
        del_btn.pack(anchor="e", padx=10, pady=(0, 6))

    # =========================================================
    # SCREEN 4: FINAL RESULTS
    # =========================================================
    def show_results(self):
        self._current_screen = (self.show_results, ())
        self.clear_container()
        self.render_header(self.container)

        # Sub-header
        sub_bar = tk.Frame(self.container, bg=NAVY, height=50)
        sub_bar.pack(fill="x")
        sub_bar.pack_propagate(False)
        tk.Button(sub_bar, text=t("back_to_home", self.lang),
                  command=self.show_home,
                  bg=NAVY, fg=WHITE, activebackground=BLUE,
                  activeforeground=WHITE, relief="flat", borderwidth=0,
                  padx=10, cursor="hand2",
                  font=(FONT_FAMILY, 10, "bold")
                  ).pack(side="left", padx=15, pady=10)
        tk.Label(sub_bar, text="📊  " + t("final_results", self.lang),
                 font=(FONT_FAMILY, 14, "bold"), fg=WHITE, bg=NAVY
                 ).pack(side="left", padx=10)

        body = tk.Frame(self.container, bg=PALE_BLUE)
        body.pack(fill="both", expand=True, padx=20, pady=15)

        # Compute all final scores and sort
        results = []
        for cand in CANDIDATES:
            res = storage.get_final_score(cand["id"], ROUND_WEIGHTS)
            results.append((cand, res))

        # Sort by final score descending (None at bottom)
        results.sort(key=lambda r: (-1 if r[1]["final"] is None
                                     else r[1]["final"]), reverse=True)

        # Scrollable list
        canvas = tk.Canvas(body, bg=PALE_BLUE, highlightthickness=0)
        sb = ttk.Scrollbar(body, orient="vertical", command=canvas.yview)
        scrollable = tk.Frame(canvas, bg=PALE_BLUE)
        scrollable.bind("<Configure>",
                        lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable, anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        for rank, (cand, res) in enumerate(results, 1):
            self._make_result_card(scrollable, rank, cand, res)

    def _make_result_card(self, parent, rank, cand, res):
        card = tk.Frame(parent, bg=WHITE,
                        highlightbackground=LINE, highlightthickness=1)
        card.pack(fill="x", pady=5, padx=5)

        # Top: rank, name, applied for, final score
        top = tk.Frame(card, bg=WHITE)
        top.pack(fill="x", padx=15, pady=(12, 8))

        # Rank circle
        rank_bg = NAVY if rank <= 3 else BLUE if rank <= 7 else GREY
        rank_frame = tk.Frame(top, bg=rank_bg, width=44, height=44)
        rank_frame.pack(side="left")
        rank_frame.pack_propagate(False)
        tk.Label(rank_frame, text=f"#{rank}",
                 font=(FONT_FAMILY, 13, "bold"), fg=WHITE, bg=rank_bg
                 ).pack(expand=True)

        info = tk.Frame(top, bg=WHITE)
        info.pack(side="left", padx=15, fill="both", expand=True)
        tk.Label(info, text=cand["name"],
                 font=(FONT_FAMILY, 13, "bold"), fg=NAVY, bg=WHITE
                 ).pack(anchor="w")
        tk.Label(info, text=f"{cand['reg']}  •  {cand['faculty']}  •  "
                            f"{t('applied_for', self.lang)}: {cand['first_choice']}",
                 font=SMALL_FONT, fg=GREY, bg=WHITE).pack(anchor="w")

        # Final score on right
        score_frame = tk.Frame(top, bg=WHITE)
        score_frame.pack(side="right")
        if res["final"] is None:
            tk.Label(score_frame, text=t("no_scores_yet", self.lang),
                     font=BODY_FONT, fg=GREY, bg=WHITE).pack(anchor="e")
        else:
            tier = tier_for_score(res["final"])
            tier_label = (f"{t('tier', self.lang)} {tier}"
                          if tier else t("not_qualified", self.lang))
            color = (NAVY if tier == 1 else BLUE if tier in (2, 3) else
                     LIGHT_BLUE if tier in (4, 5) else GREEN if tier == 6 else RED)
            tk.Label(score_frame, text=f"{res['final']:.2f}",
                     font=(FONT_FAMILY, 22, "bold"),
                     fg=color, bg=WHITE).pack(anchor="e")
            tk.Label(score_frame, text=tier_label,
                     font=(FONT_FAMILY, 10, "bold"),
                     fg=color, bg=WHITE).pack(anchor="e")

        # Breakdown row
        breakdown = tk.Frame(card, bg=PALE_BLUE)
        breakdown.pack(fill="x", padx=10, pady=(0, 10))
        for rnd_num in ROUND_WEIGHTS:
            b = res["breakdown"][rnd_num]
            box = tk.Frame(breakdown, bg=WHITE,
                            highlightbackground=ROUND_COLORS[rnd_num],
                            highlightthickness=1)
            box.pack(side="left", padx=4, pady=4, fill="x", expand=True)

            tk.Label(box,
                     text=f"R{rnd_num} ({int(b['weight']*100)}%)",
                     font=(FONT_FAMILY, 9, "bold"),
                     fg=ROUND_COLORS[rnd_num], bg=WHITE
                     ).pack(pady=(6, 0))

            if b["avg"] is None:
                tk.Label(box, text="—", font=(FONT_FAMILY, 14, "bold"),
                         fg=GREY, bg=WHITE).pack()
                tk.Label(box, text=t("no_scores_yet", self.lang),
                         font=SMALL_FONT, fg=GREY, bg=WHITE).pack(pady=(0, 6))
            else:
                tk.Label(box, text=f"{b['avg']:.1f}",
                         font=(FONT_FAMILY, 14, "bold"),
                         fg=DARK, bg=WHITE).pack()
                tk.Label(box,
                         text=f"→ {b['weighted']:.2f} {t('weighted', self.lang).lower()}",
                         font=SMALL_FONT, fg=GREY, bg=WHITE
                         ).pack(pady=(0, 6))


if __name__ == "__main__":
    app = SLTCApp()
    app.mainloop()
