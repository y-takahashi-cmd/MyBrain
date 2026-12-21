# -*- coding: utf-8 -*-
"""
有限会社グリットワークス 報告書ファイル（2026年5月〜12月）
2. 関係図（02_関係図.pdf）3ページ
  Page1: パワーカラー相関図 + アクティビティレベル
  Page2: 思考パターン・意思決定マップ
  Page3: 適材適所 役割マッピング（5名）
杉山耕一税理士事務所版（MyBrain/create_sugiyama_profiling_diagram.py）と同じ形。
データは各カルテ「プロファイリング結果」表より（2026-12-21）。
activity_type は杉山版と同じ基準：衝動型(>10億) / 体験型(>4億) / 直感型(>2億) / 思考型(<2億)
thought_pos: 精神型=0, 過去型=1, 現在型=2, 未来型=3, 直観=4, 創造型=5
"""
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
from matplotlib.backends.backend_pdf import PdfPages

plt.rcParams['font.family'] = ['Yu Gothic', 'MS Gothic', 'Meiryo', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

def atype(v):
    if v > 1_000_000_000: return '衝動型'
    if v > 400_000_000: return '体験型'
    if v > 200_000_000: return '直感型'
    return '思考型'

MEMBERS = [
    {'id': '大関', 'nine': '創', 'power_color': '藍', 'grid': (0, 2),
     'fc': '#283593', 'ec': '#1A237E', 'tc': 'white',
     'activity': 26_489_140, 'thought_pos': 1.0, 'speed_pos': 4.0, 'thinking': 42},
    {'id': '文屋', 'nine': '空', 'power_color': '赤', 'grid': (2, 1),
     'fc': '#C62828', 'ec': '#B71C1C', 'tc': 'white',
     'activity': 483_253_680, 'thought_pos': 3.0, 'speed_pos': 6.4, 'thinking': 73},
    {'id': '林', 'nine': '空', 'power_color': '紫', 'grid': (1, 2),
     'fc': '#6A1B9A', 'ec': '#4A148C', 'tc': 'white',
     'activity': 41_275_248, 'thought_pos': 1.0, 'speed_pos': 4.8, 'thinking': 61},
    {'id': '藤井', 'nine': '空', 'power_color': '緑', 'grid': (0, 0),
     'fc': '#2E7D32', 'ec': '#1B5E20', 'tc': 'white',
     'activity': 16_780_451, 'thought_pos': 1.0, 'speed_pos': 4.6, 'thinking': 22},
    {'id': '小藪', 'nine': '匠', 'power_color': '赤', 'grid': (2, 1),
     'fc': '#C62828', 'ec': '#B71C1C', 'tc': 'white',
     'activity': 194_706_502, 'thought_pos': 1.0, 'speed_pos': 4.7, 'thinking': 46},
]
for m in MEMBERS:
    m['activity_type'] = atype(m['activity'])

AVERAGE = 240_000_000
OUTPUT = r'C:\Users\y-takahashi\MyBrain\20_Projects\企業のオンライン保健室\顧客\有限会社グリットワークス\02_報告会記録\02_関係図.pdf'

COLOR_GRID = {
    (0, 2): ('藍', '#283593', 'white'),
    (1, 2): ('紫', '#6A1B9A', 'white'),
    (2, 2): ('白', '#FAFAFA', '#333333'),
    (0, 1): ('青', '#1565C0', 'white'),
    (1, 1): ('黒', '#212121', 'white'),
    (2, 1): ('赤', '#C62828', 'white'),
    (0, 0): ('緑', '#2E7D32', 'white'),
    (1, 0): ('黄', '#F9A825', '#333333'),
    (2, 0): ('橙', '#E65100', 'white'),
}

BOX = 2.0
GAP = 0.8
OX  = 0.5
OY  = 0.5

def grid_center(col, row):
    x = OX + col * (BOX + GAP) + BOX / 2
    y = OY + row * (BOX + GAP) + BOX / 2
    return x, y

def draw_arrow(ax, g1, g2, color='#B8960C'):
    x1, y1 = grid_center(*g1)
    x2, y2 = grid_center(*g2)
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    ux, uy = dx / dist, dy / dist
    pad = BOX / 2 + 0.08
    sx, sy = x1 + ux * pad, y1 + uy * pad
    ex, ey = x2 - ux * pad, y2 - uy * pad
    ax.annotate('', xy=(ex, ey), xytext=(sx, sy),
                arrowprops=dict(arrowstyle='->', color=color,
                                lw=2, mutation_scale=13))

def member_badge(ax, x, y, m, r=0.30):
    circ = mpatches.Circle((x, y), r, facecolor=m['fc'],
                            edgecolor=m['ec'], linewidth=2, zorder=10)
    ax.add_patch(circ)
    ax.text(x, y, m['id'], ha='center', va='center', fontsize=5,
            fontweight='bold', color=m['tc'], zorder=11)

# ========================
# PAGE 1: カラー相関図 + アクティビティ
# ========================
fig1 = plt.figure(figsize=(16, 10))
fig1.patch.set_facecolor('#FFFFFF')
fig1.suptitle('有限会社グリットワークス　可能性から見る関係図（5名版）',
              fontsize=16, fontweight='bold', y=0.98)

ax_c = fig1.add_axes([0.02, 0.05, 0.50, 0.88])
ax_c.set_xlim(0, 9.5)
ax_c.set_ylim(0, 9.5)
ax_c.axis('off')

tb = mpatches.FancyBboxPatch((0.2, 8.5), 5.0, 0.8,
                              boxstyle='round,pad=0.15',
                              facecolor='#FBCECC', edgecolor='#E57373', lw=1.5)
ax_c.add_patch(tb)
ax_c.text(2.7, 8.9, 'パワーカラーからわかる話が伝わりやすい相関図',
          ha='center', va='center', fontsize=9.5, fontweight='bold')
ax_c.text(5.8, 8.9, 'あなたは、どこのポジション？\nよくベクトルをみてみましょう！',
          ha='center', va='center', fontsize=8.5)

member_grid_map = {}
for m in MEMBERS:
    member_grid_map.setdefault(m['grid'], []).append(m)

for (col, row), (label, fc, tc) in COLOR_GRID.items():
    x = OX + col * (BOX + GAP)
    y = OY + row * (BOX + GAP)
    box = FancyBboxPatch((x, y), BOX, BOX,
                         boxstyle='round,pad=0.12',
                         facecolor=fc, edgecolor='white', linewidth=2.5, zorder=3)
    ax_c.add_patch(box)
    members_here = member_grid_map.get((col, row), [])

    if len(members_here) == 0:
        ax_c.text(x + BOX/2, y + BOX/2, label,
                  ha='center', va='center', fontsize=16, fontweight='bold',
                  color=tc, zorder=4)
    elif len(members_here) == 1:
        m = members_here[0]
        ax_c.text(x + BOX/2, y + BOX*0.75, label,
                  ha='center', va='center', fontsize=13, fontweight='bold',
                  color=tc, zorder=4)
        ax_c.text(x + BOX/2, y + BOX*0.30, m['id'],
                  ha='center', va='center', fontsize=8,
                  fontweight='bold', color=tc, zorder=4)
        member_badge(ax_c, x + BOX - 0.28, y + BOX - 0.28, m, r=0.24)
    else:
        # 複数名
        n = len(members_here)
        ax_c.text(x + BOX/2, y + BOX*0.92, label,
                  ha='center', va='center', fontsize=11, fontweight='bold',
                  color=tc, zorder=4)
        slot_h = (BOX * 0.85) / n
        for idx, mi in enumerate(members_here):
            sy = y + BOX*0.85 - (idx + 0.5) * slot_h
            badge_x = x + BOX * 0.25
            ax_c.text(x + BOX * 0.60, sy, mi['id'],
                      ha='center', va='center', fontsize=6.5,
                      fontweight='bold', color=tc, zorder=4)
            member_badge(ax_c, badge_x, sy, mi, r=0.20)
            if idx < n - 1:
                ax_c.plot([x+0.15, x+BOX-0.15], [sy - slot_h/2, sy - slot_h/2],
                          color='#AAAAAA', lw=0.6, zorder=4)

# 矢印（正式な相関図の向き）
draw_arrow(ax_c, (0,2), (1,2))   # 藍→紫
draw_arrow(ax_c, (1,2), (2,2))   # 紫→白
draw_arrow(ax_c, (1,1), (0,1))   # 黒→青
draw_arrow(ax_c, (1,1), (2,1))   # 黒→赤
draw_arrow(ax_c, (0,0), (1,0))   # 緑→黄
draw_arrow(ax_c, (1,0), (2,0))   # 黄→橙
draw_arrow(ax_c, (0,0), (0,1))   # 緑→青
draw_arrow(ax_c, (0,1), (0,2))   # 青→藍
draw_arrow(ax_c, (2,0), (2,1))   # 橙→赤
draw_arrow(ax_c, (2,1), (2,2))   # 赤→白
draw_arrow(ax_c, (1,1), (1,2))   # 黒→紫（上）
draw_arrow(ax_c, (1,1), (1,0))   # 黒→黄（下）
draw_arrow(ax_c, (1,1), (0,2))   # 黒→藍（↖）
draw_arrow(ax_c, (1,1), (2,2))   # 黒→白（↗）
draw_arrow(ax_c, (1,1), (0,0))   # 黒→緑（↙）
draw_arrow(ax_c, (1,1), (2,0))   # 黒→橙（↘）

# 右: アクティビティレベル
ax_a = fig1.add_axes([0.54, 0.08, 0.43, 0.84])
ax_a.set_xlim(0, 10)
ax_a.set_ylim(0, 10)
ax_a.axis('off')

ax_a.text(5, 9.7, 'アクティビティーレベル', ha='center', va='top',
          fontsize=12, fontweight='bold', color='#B8860B')
ax_a.annotate('', xy=(5, 9.2), xytext=(5, 0.8),
              arrowprops=dict(arrowstyle='<->', color='#B8860B', lw=2.5, mutation_scale=16))
ax_a.text(5, 9.5, '営業・対面・講師', ha='center', va='center',
          fontsize=9, fontweight='bold', color='#E67E22')
ax_a.text(5, 0.4, '事務作業・スピリチュアル', ha='center', va='center',
          fontsize=9, fontweight='bold', color='#E67E22')
ax_a.text(1.2, 8.2, 'オープン\nマインド', ha='center', va='center',
          fontsize=8.5, fontweight='bold', color='#E67E22')
ax_a.text(1.2, 1.8, '心開き\nにくい', ha='center', va='center',
          fontsize=8.5, fontweight='bold', color='#E67E22')

avg_y = 4.2
ax_a.axhline(y=avg_y, xmin=0.3, xmax=0.75, color='#999999', linestyle='--', linewidth=1.2)
ax_a.text(8.8, avg_y + 0.15, f'平均\n{AVERAGE:,}', ha='center',
          va='bottom', fontsize=6.5, color='#888888')

all_vals = [m['activity'] for m in MEMBERS] + [AVERAGE]
v_min = min(all_vals) * 0.75
v_max = max(all_vals) * 1.08

def to_y(val):
    return 1.2 + (val - v_min) / (v_max - v_min) * 7.5

sorted_members = sorted(MEMBERS, key=lambda x: x['activity'])
y_positions = {}
for m in sorted_members:
    yp = to_y(m['activity'])
    for existing_yp in y_positions.values():
        if abs(yp - existing_yp) < 0.55:
            yp = existing_yp + 0.60
    y_positions[m['id']] = yp

for m in MEMBERS:
    yp = y_positions[m['id']]
    ax_a.plot([3.5, 6.5], [yp, yp], color='#CCCCCC', lw=0.8, zorder=2)
    member_badge(ax_a, 5.0, yp, m, r=0.32)
    ax_a.text(3.2, yp, f"{m['activity']:,}", ha='right', va='center',
              fontsize=6.5, color='#333333')
    ax_a.text(6.8, yp, f"{m['id']}　{m['activity_type']}",
              ha='left', va='center', fontsize=6.5, color='#333333')

# 凡例
legend_text = '　'.join([f"{m['id']}（{m['nine']}）" for m in MEMBERS])
fig1.text(0.54, 0.03, legend_text,
          fontsize=7, ha='left', va='bottom', color='#555555',
          bbox=dict(boxstyle='round', facecolor='#F5F5F5', alpha=0.8))

# ========================
# PAGE 2: 思考パターン・意思決定マップ
# ========================
fig2 = plt.figure(figsize=(16, 10))
fig2.patch.set_facecolor('#FFFFFF')
fig2.suptitle('有限会社グリットワークス　思考パターン・意思決定マップ（5名版）',
              fontsize=16, fontweight='bold', y=0.98)

ax_th = fig2.add_axes([0.06, 0.58, 0.88, 0.37])
ax_th.set_xlim(-0.5, 5.5)
ax_th.set_ylim(-3.4, 1.5)
ax_th.axis('off')
ax_th.text(-0.4, 1.3, '思考型', fontsize=13, fontweight='bold', color='#E67E22')
ax_th.annotate('', xy=(5.4, 0), xytext=(-0.4, 0),
               arrowprops=dict(arrowstyle='<->', color='#B8860B', lw=2.5, mutation_scale=16))
types = ['精神型', '過去型', '現在型', '未来型', '直観', '創造']
for i, t in enumerate(types):
    ax_th.text(i, 0.25, t, ha='center', va='bottom', fontsize=10, fontweight='bold')
    ax_th.plot(i, 0, 'k|', markersize=12, markeredgewidth=1.5)
ax_th.text(-0.4, -0.5, 'リスクマネジメント\n的存在', ha='center', va='top', fontsize=8, color='#555555')
ax_th.text(5.4, -0.5, '改革的\n存在', ha='center', va='top', fontsize=8, color='#555555')

thought_groups = {}
for m in MEMBERS:
    thought_groups.setdefault(round(m['thought_pos'], 1), []).append(m)
for pos, group in thought_groups.items():
    for i, m in enumerate(group):
        badge_y = -0.7 - i * 0.65
        member_badge(ax_th, pos, badge_y, m, r=0.28)
        ax_th.text(pos, badge_y - 0.35, m['id'],
                   ha='center', va='top', fontsize=6, fontweight='bold', color='#333333')

ax_sp = fig2.add_axes([0.06, 0.24, 0.88, 0.32])
ax_sp.set_xlim(-0.5, 10.5)
ax_sp.set_ylim(-3.2, 1.5)
ax_sp.axis('off')
ax_sp.text(-0.4, 1.3, '気持ちの決定速度（Tempo）', fontsize=13, fontweight='bold', color='#E67E22')
ax_sp.text(5, 1.3, '数値０はすべてのマインド速度にあわせられる',
           ha='center', va='center', fontsize=8.5, color='#888888')
ax_sp.annotate('', xy=(10.4, 0), xytext=(-0.4, 0),
               arrowprops=dict(arrowstyle='<->', color='#B8860B', lw=2.5, mutation_scale=16))
for i in range(11):
    ax_sp.plot(i, 0, 'k|', markersize=10, markeredgewidth=1.5)
ax_sp.axvline(x=4, ymin=0.5, ymax=0.75, color='#888888', lw=1, linestyle='--')
ax_sp.text(4, 0.5, '標準４', ha='center', va='bottom', fontsize=8.5, color='#888888', fontweight='bold')
ax_sp.text(-0.4, -0.5, 'のんびり\n決められない', ha='center', va='center', fontsize=8.5, color='#555555')
ax_sp.text(10.4, -0.5, '決断早い\nイライラしやすい', ha='center', va='center', fontsize=8.5, color='#555555')

# 近い値（差0.6未満）は重ならないよう下に積む（5名版で追加）
placed = []
for m in sorted(MEMBERS, key=lambda x: x['speed_pos']):
    pos = m['speed_pos']
    near = [lv for p, lv in placed if abs(p - pos) < 0.55]
    level = 0
    while level in near:
        level += 1
    placed.append((pos, level))
    badge_y = -0.7 - level * 0.65
    member_badge(ax_sp, pos, badge_y, m, r=0.28)
    ax_sp.text(pos + 0.35, badge_y, f"{m['id']} {pos}",
               ha='left', va='center', fontsize=7, fontweight='bold', color='#333333')

ax_sk = fig2.add_axes([0.06, 0.03, 0.88, 0.19])
ax_sk.set_xlim(10, 100)
ax_sk.set_ylim(-1.8, 1.4)
ax_sk.axis('off')
ax_sk.text(55, 1.3, 'シンキングパターン　pattern of thinking',
           ha='center', va='top', fontsize=11, fontweight='bold', color='#E67E22')
ax_sk.add_patch(mpatches.FancyBboxPatch((11, -0.25), 78, 0.5, boxstyle='round,pad=0.1',
                facecolor='#F0F4C3', edgecolor='#CDDC39', lw=1))
ax_sk.add_patch(mpatches.FancyBboxPatch((11, -0.25), 28, 0.5, boxstyle='round,pad=0.1',
                facecolor='#C8E6C9', edgecolor='none'))
ax_sk.add_patch(mpatches.FancyBboxPatch((39, -0.25), 31, 0.5, boxstyle='round,pad=0.1',
                facecolor='#FFF9C4', edgecolor='none'))
ax_sk.add_patch(mpatches.FancyBboxPatch((70, -0.25), 19, 0.5, boxstyle='round,pad=0.1',
                facecolor='#FFE0B2', edgecolor='none'))
for v in [11, 20, 30, 40, 50, 60, 70, 80, 90, 99]:
    ax_sk.plot(v, -0.25, 'k|', markersize=8)
    ax_sk.text(v, -0.5, str(v), ha='center', va='top', fontsize=7.5, color='#555555')
ax_sk.text(25, 0.0, 'フィーリングタイプ', ha='center', va='center', fontsize=9, color='#2E7D32')
ax_sk.text(54, 0.0, '両方タイプ', ha='center', va='center', fontsize=9, color='#F9A825')
ax_sk.text(84, 0.0, 'ロジカルタイプ', ha='center', va='center', fontsize=9, color='#E65100')

thinking_groups = {}
for m in MEMBERS:
    thinking_groups.setdefault(m['thinking'], []).append(m)
for sc, group in thinking_groups.items():
    for i, m in enumerate(group):
        badge_y = -1.0 - i * 0.45
        member_badge(ax_sk, sc, badge_y, m, r=0.26)
        ax_sk.text(sc, badge_y - 0.32, f"{m['id']}{sc}",
                   ha='center', va='top', fontsize=6, color='#333333')

# 凡例
legend_text = '　'.join([f"{m['id']}（{m['nine']}）" for m in MEMBERS])
fig2.text(0.5, 0.01, legend_text,
          fontsize=7, ha='center', va='bottom', color='#555555',
          bbox=dict(boxstyle='round', facecolor='#F5F5F5', alpha=0.8))

# ========================
# PAGE 3: 役割マッピング（5名・3列×2行）
# ※プロファイリング結果のみから作成（セッションの個人的な内容は入れない）
# ========================
MAPPING_MEMBERS = [
    {'full': '大関 謙吾　社長', 'role_title': '全体設計・土台づくり役',
     'sub': '藍・創（過去型）　Tempo 4.0　活動量：26M',
     'color_h': '#283593', 'color_bg': '#E8EAF6', 'color_edge': '#1A237E', 'text_color': 'white',
     'fit': ['仕組み・全体像を考える業務',
             '一人でじっくり考える企画・構想',
             'メンバーが動きやすい土台づくり'],
     'point': ['過去型→これまでの経緯を添えて相談する',
               'フィーリング42→気持ちと事実をセットで伝える',
               '陽（真面目）→意識して息抜きの時間を',
               'Tempo4.0→相手の速さに合わせられる強み']},
    {'full': '文屋 伴張', 'role_title': '目標推進・探求役',
     'sub': '赤・空（未来型）　Tempo 6.4　活動量：483M',
     'color_h': '#C62828', 'color_bg': '#FFEBEE', 'color_edge': '#B71C1C', 'text_color': 'white',
     'fit': ['目標を決めて一点集中で進める業務',
             '探求心を活かした調べもの・改善',
             '先の見通しを描く企画'],
     'point': ['未来型→「これからどうなるか」で伝える',
               'ロジカル73→理由・根拠を先に示す',
               '樹（静か）→本音は内側にためやすい',
               '空（気分の波）→調子の良い時間に大事な仕事を']},
    {'full': '林 範世', 'role_title': '経理実務・支える役',
     'sub': '紫・空（過去型）　Tempo 4.8　活動量：41M',
     'color_h': '#6A1B9A', 'color_bg': '#F3E5F5', 'color_edge': '#4A148C', 'text_color': 'white',
     'fit': ['数字・記録を扱う実務',
             '経緯をふまえた確認・見直し',
             '新しさのある仕事（マンネリに弱い）'],
     'point': ['過去型→前回の経緯から話すと伝わる',
               '両方〜ロジカル61→結論＋理由で伝える',
               '海（流されやすい）→優先順位を一緒に確認',
               'Tempo4.8（早い）→待たせすぎない']},
    {'full': '藤井 和子', 'role_title': '総務・会計の土台づくり役',
     'sub': '緑・空（過去型）　Tempo 4.6　活動量：16M',
     'color_h': '#2E7D32', 'color_bg': '#E8F5E9', 'color_edge': '#1B5E20', 'text_color': 'white',
     'fit': ['総務・会計など正確さが求められる業務',
             '落ち着いて集中する定型業務',
             '穏やかな対応で場を和ませる'],
     'point': ['フィーリング22→気持ちを受け止めてから本題へ',
               '思考型→情報→イメージ→行動の順で',
               '過去型→これまでの経緯を共有してから依頼',
               '純（素直）→気持ちが表に出やすい']},
    {'full': '小藪 麗奈', 'role_title': '専門実務・職人役',
     'sub': '赤・匠（過去型）　Tempo 4.7　活動量：194M',
     'color_h': '#C62828', 'color_bg': '#FFEBEE', 'color_edge': '#B71C1C', 'text_color': 'white',
     'fit': ['一人で深く取り組む専門的な作業',
             '自分のペースで進められる業務',
             '変化のある仕事（旅＝飽き性）'],
     'point': ['Tempo4.7（せっかち）→返事待ちで止めない',
               '両方46→気持ち＋事実のセットで伝える',
               '過去型→前例を示してから依頼',
               '匠→自分のペースを尊重すると力が出る']},
]

fig3 = plt.figure(figsize=(16, 11))
fig3.patch.set_facecolor('#F2F8FC')
header = FancyBboxPatch((0.01, 0.93), 0.98, 0.065, boxstyle='round,pad=0.005',
                        facecolor='#245180', edgecolor='none',
                        transform=fig3.transFigure, zorder=5)
fig3.add_artist(header)
fig3.text(0.5, 0.962, '適材適所　各メンバーの役割マッピング（5名）',
          ha='center', va='center', fontsize=15, fontweight='bold',
          color='white', transform=fig3.transFigure, zorder=6)
fig3.text(0.5, 0.938, 'LifeProfiling® から導く「最も力を発揮できる役割と関わり方のポイント」',
          ha='center', va='center', fontsize=8.5, color='#D6E9F5',
          transform=fig3.transFigure, zorder=6)

def draw_card(fig, left, bottom, width, height, member):
    ax = fig.add_axes([left, bottom, width, height])
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.add_patch(FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle='round,pad=0.02',
                                facecolor=member['color_bg'], edgecolor=member['color_edge'], linewidth=1.5))
    ax.add_patch(FancyBboxPatch((0.02, 0.79), 0.96, 0.19, boxstyle='round,pad=0.01',
                                facecolor=member['color_h'], edgecolor='none'))
    ax.text(0.50, 0.920, member['full'], ha='center', va='center',
            fontsize=13, fontweight='bold', color=member['text_color'])
    ax.text(0.50, 0.832, member['role_title'], ha='center', va='center',
            fontsize=10, fontweight='bold', color=member['text_color'])
    ax.text(0.50, 0.752, member['sub'], ha='center', va='center', fontsize=8, color='#555555')
    ax.plot([0.05, 0.95], [0.725, 0.725], color=member['color_edge'], linewidth=0.8, alpha=0.5)
    ax.text(0.06, 0.690, '■ 向いている仕事：', ha='left', va='center',
            fontsize=9, fontweight='bold', color=member['color_h'])
    y = 0.635
    for line in member['fit']:
        ax.text(0.08, y, f'・{line}', ha='left', va='center', fontsize=8.5, color='#333333')
        y -= 0.07
    ax.plot([0.05, 0.95], [y + 0.02, y + 0.02], color=member['color_edge'], linewidth=0.8, alpha=0.3)
    y -= 0.045
    ax.text(0.06, y, '■ 関わり方のポイント：', ha='left', va='center',
            fontsize=9, fontweight='bold', color=member['color_h'])
    y -= 0.058
    for line in member['point']:
        ax.text(0.08, y, f'・{line}', ha='left', va='center', fontsize=8.2, color='#333333')
        y -= 0.066

card_w, card_h, gap_x, gap_y = 0.31, 0.42, 0.02, 0.03
left0 = 0.02
row1 = 0.93 - 0.02 - card_h
for i, m in enumerate(MAPPING_MEMBERS[:3]):
    draw_card(fig3, left0 + i * (card_w + gap_x), row1, card_w, card_h, m)
row2 = row1 - card_h - gap_y
off = (card_w + gap_x) / 2
for i, m in enumerate(MAPPING_MEMBERS[3:]):
    draw_card(fig3, left0 + off + i * (card_w + gap_x), row2, card_w, card_h, m)

fig3.text(0.5, 0.015, '有限会社グリットワークス　│　海音〜心体の調律〜　髙橋由香　2026年12月',
          ha='center', va='center', fontsize=8, color='#777777', transform=fig3.transFigure)

with PdfPages(OUTPUT) as pdf:
    pdf.savefig(fig1, bbox_inches='tight')
    pdf.savefig(fig2, bbox_inches='tight')
    pdf.savefig(fig3, bbox_inches='tight')
plt.close('all')
print(f'保存完了: {OUTPUT}')
