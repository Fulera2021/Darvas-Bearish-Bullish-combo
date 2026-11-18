"""
Generate a high-resolution downloadable PNG image of the
Darvas Bearish + Bullish Combo Strategy Tree Diagram.
Saves output to: graphics/Strategy_Tree_Diagram.png
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

def draw_box(ax, x, y, w, h, bg_color, border_color, border_w=2.0, radius=16, zorder=3):
    box = FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=bg_color, edgecolor=border_color, linewidth=border_w, zorder=zorder
    )
    ax.add_patch(box)
    return box

def draw_badge(ax, x, y, w, h, bg_color, border_color, text, text_color, fontsize=11, zorder=5):
    pill = FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle=f"round,pad=0,rounding_size={h/2}",
        facecolor=bg_color, edgecolor=border_color, linewidth=1.5, zorder=zorder
    )
    ax.add_patch(pill)
    ax.text(
        x, y, text, color=text_color, fontsize=fontsize, fontweight="bold",
        fontfamily="Segoe UI", ha="center", va="center", zorder=zorder + 1
    )

def draw_arrow(ax, x1, y1, x2, y2, color="#64748B", lw=2.2, zorder=2):
    arrow = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>,head_length=8,head_width=5",
        color=color, linewidth=lw, zorder=zorder
    )
    ax.add_patch(arrow)

def draw_orthogonal_branch(ax, x_start, y_start, x_end, y_end, y_mid, color="#64748B", lw=2.5, zorder=2):
    # Vertical down from start to y_mid
    ax.plot([x_start, x_start], [y_start, y_mid], color=color, linewidth=lw, zorder=zorder)
    # Horizontal from x_start to x_end at y_mid
    ax.plot([x_start, x_end], [y_mid, y_mid], color=color, linewidth=lw, zorder=zorder)
    # Vertical arrow down from y_mid to y_end
    draw_arrow(ax, x_end, y_mid, x_end, y_end, color=color, lw=lw, zorder=zorder)

def create_tree_diagram():
    os.makedirs("graphics", exist_ok=True)
    out_path = os.path.join("graphics", "Strategy_Tree_Diagram.png")

    # High-res 2200 x 1600 canvas (100 dpi -> 2200x1600 px)
    W, H = 2200, 1600
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    # 1. Background gradient & subtle ambient glows
    fig.patch.set_facecolor("#070B14")
    ax.set_facecolor("#070B14")

    y_vals = np.linspace(0, H, 200)
    for i in range(len(y_vals) - 1):
        ratio = y_vals[i] / float(H)
        r = int(7 + 8 * (1 - ratio))
        g = int(11 + 12 * (1 - ratio))
        b = int(20 + 22 * (1 - ratio))
        ax.axhspan(y_vals[i], y_vals[i + 1], color=f"#{r:02x}{g:02x}{b:02x}", zorder=0)

    # Ambient glows for left (Bearish - Blue) and right (Bullish - Emerald)
    ax.add_patch(patches.Circle((550, 650), 500, color="#0EA5E9", alpha=0.045, zorder=1))
    ax.add_patch(patches.Circle((1650, 650), 500, color="#10B981", alpha=0.045, zorder=1))
    ax.add_patch(patches.Circle((1100, 1400), 400, color="#F59E0B", alpha=0.04, zorder=1))

    # -------------------------------------------------------------------------
    # HEADER
    # -------------------------------------------------------------------------
    ax.text(
        W / 2, 1545, "DARVAS BEARISH + BULLISH COMBO STRATEGY",
        color="#F8FAFC", fontsize=28, fontweight="bold",
        fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )
    ax.text(
        W / 2, 1502, "Complete End-to-End Execution Tree  •  4-Tranche Capital Allocation  •  Entry Ranking & Dual Exit Rules",
        color="#94A3B8", fontsize=14, fontweight="normal",
        fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )

    # -------------------------------------------------------------------------
    # ROOT NODE: CAPITAL ARCHITECTURE (4 TRANCHES)
    # -------------------------------------------------------------------------
    root_x, root_y, root_w, root_h = 1100, 1390, 1080, 115
    draw_box(ax, root_x, root_y, root_w, root_h, "#1C160B", "#F59E0B", border_w=2.2, radius=18)
    draw_badge(ax, root_x, root_y + root_h / 2, 340, 30, "#78350F", "#F59E0B", "PORTFOLIO CAPITAL ARCHITECTURE", "#FEF08A", fontsize=11)

    ax.text(
        root_x, root_y + 16, "Invest in 4 Equal Tranches (Slots) per Stock",
        color="#FFFFFF", fontsize=18, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )
    # Two mini pills inside root for 3 Bearish + 1 Bullish
    draw_badge(ax, root_x - 245, root_y - 26, 430, 36, "#0C2D48", "#38BDF8", "3 Tranches (75%)  →  Bearish Dip Buys", "#7DD3FC", fontsize=12.5)
    draw_badge(ax, root_x + 245, root_y - 26, 430, 36, "#063729", "#10B981", "1 Tranche (25%)   →  Bullish Trend Buy", "#6EE7B7", fontsize=12.5)

    # -------------------------------------------------------------------------
    # STEP 1: ADD STOCKS TO SCANNER
    # -------------------------------------------------------------------------
    s1_x, s1_y, s1_w, s1_h = 1100, 1205, 960, 100
    draw_arrow(ax, root_x, root_y - root_h / 2, s1_x, s1_y + s1_h / 2 + 12, color="#F59E0B", lw=2.5)

    draw_box(ax, s1_x, s1_y, s1_w, s1_h, "#111B2E", "#475569", border_w=2.0, radius=16)
    draw_badge(ax, s1_x, s1_y + s1_h / 2, 290, 28, "#1E293B", "#64748B", "STEP 1: UNIVERSE SETUP", "#E2E8F0", fontsize=11)

    ax.text(
        s1_x, s1_y + 12, "Add Stocks to the Google Sheets Scanner (Column A)",
        color="#F8FAFC", fontsize=16.5, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )
    ax.text(
        s1_x, s1_y - 20, "• Enter NSE tickers (e.g., Nifty 50 / F&O universe)    • Engine continuously tracks Rolling 20-Week High & 20-Week Low",
        color="#CBD5E1", fontsize=12.5, fontweight="normal", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )

    # -------------------------------------------------------------------------
    # STEP 2: WEEKLY SCAN (BRANCHING HUB)
    # -------------------------------------------------------------------------
    s2_x, s2_y, s2_w, s2_h = 1100, 1035, 860, 86
    draw_arrow(ax, s1_x, s1_y - s1_h / 2, s2_x, s2_y + s2_h / 2 + 12, color="#94A3B8", lw=2.5)

    draw_box(ax, s2_x, s2_y, s2_w, s2_h, "#171430", "#8B5CF6", border_w=2.2, radius=16)
    draw_badge(ax, s2_x, s2_y + s2_h / 2, 360, 28, "#2E1065", "#A855F7", "STEP 2: WEEKLY SCAN (POST-FRIDAY CLOSE)", "#E9D5FF", fontsize=11)

    ax.text(
        s2_x, s2_y + 8, "Weekly Scan Evaluates Completed Weekly Candles",
        color="#FFFFFF", fontsize=16, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )
    ax.text(
        s2_x, s2_y - 20, "Classifies and flags Bearish Dip Buys and Bullish Breakout Buys",
        color="#C4B5FD", fontsize=12.5, fontweight="normal", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )

    # -------------------------------------------------------------------------
    # LEFT & RIGHT BRANCH COORDINATES
    # -------------------------------------------------------------------------
    left_x = 555
    right_x = 1645
    col_w = 950

    # Orthogonal split from Step 2 to Bearish (Left) and Bullish (Right)
    y_split = 950
    draw_orthogonal_branch(ax, s2_x - 120, s2_y - s2_h / 2, left_x, 902, y_split, color="#38BDF8", lw=2.8)
    draw_orthogonal_branch(ax, s2_x + 120, s2_y - s2_h / 2, right_x, 902, y_split, color="#10B981", lw=2.8)

    # Branch labels on horizontal connector
    draw_badge(ax, 810, y_split, 250, 28, "#082F49", "#0284C7", "BRANCH A: BEARISH ENGINE", "#7DD3FC", fontsize=10.5, zorder=6)
    draw_badge(ax, 1390, y_split, 250, 28, "#064E3B", "#059669", "BRANCH B: BULLISH ENGINE", "#6EE7B7", fontsize=10.5, zorder=6)

    # =========================================================================
    # LEVEL 2B: WHAT IS A BEARISH BUY vs WHAT IS A BULLISH BUY
    # =========================================================================
    b2_y, b2_h = 775, 220

    # --- LEFT: Bearish Definition ---
    draw_box(ax, left_x, b2_y, col_w, b2_h, "#0B1D33", "#0284C7", border_w=2.2, radius=18)
    draw_badge(ax, left_x, b2_y + b2_h / 2, 420, 32, "#082F49", "#38BDF8", "STEP 2A: WHAT IS A BEARISH BUY? (DIP-HARVESTER)", "#7DD3FC", fontsize=11.5)

    ax.text(
        left_x, b2_y + 62, "Captures Quick Bounces When a Stock is in a Correction",
        color="#38BDF8", fontsize=15, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )
    bear_def_lines = (
        "1. Radar Activation (Setup):\n"
        "    • Stock drops to or below its Rolling 20-Week Low  →  Bearish Tracking Radar turns ON.\n\n"
        "2. Weekly Buy Signal (Trigger):\n"
        "    • While radar is ON, Last Week's Close > Previous Week's High (Close[Wt] > High[Wt-1]).\n"
        "    • Confirms the stock has staged a weekly swing reversal off the dip."
    )
    ax.text(
        left_x - col_w / 2 + 35, b2_y - 16, bear_def_lines,
        color="#E2E8F0", fontsize=12.5, fontweight="normal", fontfamily="Segoe UI",
        ha="left", va="center", zorder=4, linespacing=1.42
    )

    # --- RIGHT: Bullish Definition ---
    draw_box(ax, right_x, b2_y, col_w, b2_h, "#07231C", "#10B981", border_w=2.2, radius=18)
    draw_badge(ax, right_x, b2_y + b2_h / 2, 440, 32, "#064E3B", "#10B981", "STEP 2B: WHAT IS A BULLISH BUY? (TREND-RIDER)", "#6EE7B7", fontsize=11.5)

    ax.text(
        right_x, b2_y + 62, "Rides Major Multi-Month / Multi-Year Structural Uptrends",
        color="#34D399", fontsize=15, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )
    bull_def_lines = (
        "1. Regime Shift (Setup):\n"
        "    • Correction ends; stock breaks out above its 5-month Darvas consolidation box.\n"
        "    • Bearish Tracking Radar automatically turns OFF.\n\n"
        "2. Weekly Buy Signal (Trigger):\n"
        "    • Last Week's Close > Rolling 20-Week High  AND  Last Week's Close > Previous Week's High."
    )
    ax.text(
        right_x - col_w / 2 + 35, b2_y - 16, bull_def_lines,
        color="#E2E8F0", fontsize=12.5, fontweight="normal", fontfamily="Segoe UI",
        ha="left", va="center", zorder=4, linespacing=1.42
    )

    # =========================================================================
    # LEVEL 3: RANKING & BUYING EXECUTION (STEP 3)
    # =========================================================================
    b3_y, b3_h = 465, 260
    draw_arrow(ax, left_x, b2_y - b2_h / 2, left_x, b3_y + b3_h / 2 + 16, color="#38BDF8", lw=2.8)
    draw_arrow(ax, right_x, b2_y - b2_h / 2, right_x, b3_y + b3_h / 2 + 16, color="#10B981", lw=2.8)

    # --- LEFT: Step 3A Bearish Ranking & Buying ---
    draw_box(ax, left_x, b3_y, col_w, b3_h, "#0B1D33", "#0284C7", border_w=2.2, radius=18)
    draw_badge(ax, left_x, b3_y + b3_h / 2, 450, 32, "#082F49", "#38BDF8", "STEP 3A: RANK & BUY TOP BEARISH STOCK", "#7DD3FC", fontsize=11.5)

    ax.text(
        left_x, b3_y + 82, "Action: Buy the TOP Suggested Bearish Buy (Uses 1 of 3 Bearish Tranches)",
        color="#FFFFFF", fontsize=14.5, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )

    # Formula highlight box inside Step 3A
    draw_box(ax, left_x, b3_y + 22, col_w - 60, 56, "#081526", "#1E3A8A", border_w=1.4, radius=10, zorder=4)
    ax.text(
        left_x, b3_y + 33, "HOW BEARISH BUYS ARE RANKED:  Sorted by Breakout % (Rise) — ASCENDING (Least Risen First)",
        color="#7DD3FC", fontsize=11.5, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=5
    )
    ax.text(
        left_x, b3_y + 10, "Breakout % Rise  =  ( Last Week's Close  −  Previous Week's High )  ÷  Previous Week's High",
        color="#FDE047", fontsize=12, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=5
    )

    bear_buy_lines = (
        "• Why Least Risen First? A stock that just barely crossed Previous Week's High is least overextended,\n"
        "   giving the tightest entry & highest probability of hitting the +5% bounce target.\n"
        "• Order Execution: Place GTT Buy at Entry Ceiling = Friday Close × 1.005 (+0.5% limit buffer).\n"
        "• Guardrail: Deploy at most 1 Bearish Tranche per week (up to 3 Bearish Tranches max per stock)."
    )
    ax.text(
        left_x - col_w / 2 + 35, b3_y - 64, bear_buy_lines,
        color="#CBD5E1", fontsize=12, fontweight="normal", fontfamily="Segoe UI",
        ha="left", va="center", zorder=4, linespacing=1.42
    )

    # --- RIGHT: Step 3B Bullish Buying ---
    draw_box(ax, right_x, b3_y, col_w, b3_h, "#07231C", "#10B981", border_w=2.2, radius=18)
    draw_badge(ax, right_x, b3_y + b3_h / 2, 430, 32, "#064E3B", "#10B981", "STEP 3B: BUY ALL BULLISH BREAKOUT STOCKS", "#6EE7B7", fontsize=11.5)

    ax.text(
        right_x, b3_y + 82, "Action: Buy ALL Suggested Bullish Buys (Uses the 1 Bullish Tranche)",
        color="#FFFFFF", fontsize=14.5, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )

    # Highlight box inside Step 3B
    draw_box(ax, right_x, b3_y + 22, col_w - 60, 56, "#051813", "#065F46", border_w=1.4, radius=10, zorder=4)
    ax.text(
        right_x, b3_y + 33, "CAPITAL ALLOCATION RULE:  1 Dedicated Tranche out of 4 Reserved for Bullish Trend",
        color="#6EE7B7", fontsize=11.5, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=5
    )
    ax.text(
        right_x, b3_y + 10, "Buy Every Triggered Bullish Stock (Provided Its 1 Bullish Slot is Not Already Active)",
        color="#FDE047", fontsize=12, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=5
    )

    bull_buy_lines = (
        "• Why Buy All Bullish Breakouts? Fresh 20-Week High breakouts mark major institutional trend starts;\n"
        "   missing even one multi-bagger trend costs significant portfolio alpha.\n"
        "• Order Execution: Place GTT Buy at Entry Ceiling = Friday Close × 1.005 (+0.5% limit buffer).\n"
        "• Display Order: Listed at top of Scanner sorted by Breakout % Rise ascending."
    )
    ax.text(
        right_x - col_w / 2 + 35, b3_y - 64, bull_buy_lines,
        color="#CBD5E1", fontsize=12, fontweight="normal", fontfamily="Segoe UI",
        ha="left", va="center", zorder=4, linespacing=1.42
    )

    # =========================================================================
    # LEVEL 4: SELLING & EXIT RULES (STEP 4)
    # =========================================================================
    b4_y, b4_h = 165, 215
    draw_arrow(ax, left_x, b3_y - b3_h / 2, left_x, b4_y + b4_h / 2 + 16, color="#38BDF8", lw=2.8)
    draw_arrow(ax, right_x, b3_y - b3_h / 2, right_x, b4_y + b4_h / 2 + 16, color="#10B981", lw=2.8)

    # --- LEFT: Step 4A Bearish Selling ---
    draw_box(ax, left_x, b4_y, col_w, b4_h, "#0B1D33", "#38BDF8", border_w=2.4, radius=18)
    draw_badge(ax, left_x, b4_y + b4_h / 2, 440, 32, "#0284C7", "#7DD3FC", "STEP 4A: SELL BEARISH BUY AT FIXED +5% TARGET", "#FFFFFF", fontsize=11.5)

    ax.text(
        left_x, b4_y + 58, "Target Price  =  Buy Price × 1.05   (Strict +5.0% Profit Exit)",
        color="#FDE047", fontsize=16, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )
    bear_sell_lines = (
        "• Fast Cash Turnover: Sells the instant Daily High reaches +5.0% above Buy Price.\n"
        "• Immediate Slot Recycling: Booked capital + profit returns to pool; the Bearish Tranche slot\n"
        "   immediately frees up to harvest the next weekly bounce.\n"
        "• No Panic Stop-Loss: Patiently holds blue-chip pullbacks until the +5% bounce occurs."
    )
    ax.text(
        left_x - col_w / 2 + 35, b4_y - 22, bear_sell_lines,
        color="#E2E8F0", fontsize=12.5, fontweight="normal", fontfamily="Segoe UI",
        ha="left", va="center", zorder=4, linespacing=1.42
    )

    # --- RIGHT: Step 4B Bullish Selling ---
    draw_box(ax, right_x, b4_y, col_w, b4_h, "#07231C", "#10B981", border_w=2.4, radius=18)
    draw_badge(ax, right_x, b4_y + b4_h / 2, 470, 32, "#059669", "#6EE7B7", "STEP 4B: TRAIL BULLISH BUY UNTIL 2 CONDITIONS MET", "#FFFFFF", fontsize=11.5)

    ax.text(
        right_x, b4_y + 58, "Never Capped at 5% — Trail Trend Until BOTH Conditions Are Met:",
        color="#6EE7B7", fontsize=15.5, fontweight="bold", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )
    bull_sell_lines = (
        "1. Condition 1 (Trend Breakdown): Stock touches or closes below Rolling 20-Week Low.\n"
        "2. Condition 2 (15% p.a. Hurdle): Simple Annualized Return ≥ 15% per annum for days held:\n"
        "       Required Return %  ≥  15%  ×  ( Calendar Days Held ÷ 365.25 )\n"
        "• Once exited, Bearish Tracking Radar turns back ON to repeat the full cycle!"
    )
    ax.text(
        right_x - col_w / 2 + 35, b4_y - 22, bull_sell_lines,
        color="#E2E8F0", fontsize=12.5, fontweight="normal", fontfamily="Segoe UI",
        ha="left", va="center", zorder=4, linespacing=1.42
    )

    # Footer watermark
    ax.text(
        W / 2, 24, "Darvas Bearish + Bullish Combo Systematic Strategy  •  4-Tranche Architecture (3 Bearish + 1 Bullish)",
        color="#64748B", fontsize=11.5, fontweight="normal", fontfamily="Segoe UI", ha="center", va="center", zorder=4
    )

    plt.savefig(out_path, dpi=100, facecolor=fig.get_facecolor(), edgecolor="none")
    plt.close()
    print(f"Saved: {out_path}")

if __name__ == "__main__":
    create_tree_diagram()
