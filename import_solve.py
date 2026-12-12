
import os
import django
from django.db import transaction

# ১. Django Environment Setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onopath_backend.settings')
django.setup()

from core.models import Chapter, Quiz, Question


# ============================================================
# GENERAL SCIENCE — CHAPTER 5: দেখতে হলে আলো চাই
# SOLVE SECTION — TYPE 6 (PART 1): মানুষের চোখ ও দৃষ্টিত্রুটি
# (হ্রস্বদৃষ্টি ও দীর্ঘদৃষ্টি)
# Serials: 21, 22
#
# text -> ১) উদ্দীপক লেখা  ২) চিত্র (SVG)  ৩) গ ও ঘ প্রশ্ন
# explanation -> Quick Learning + Master Learning + সমাধানের চিত্র
# ============================================================

solve_quiz_title = "অধ্যায় ৫: দেখতে হলে আলো চাই — সলভ ব্যাংক"

solve_quiz_description = (
    "দেখতে হলে আলো চাই অধ্যায়ের টাইপভিত্তিক গাণিতিক ও বিশ্লেষণধর্মী "
    "সৃজনশীল উদ্দীপক, শর্টকাট-বিস্তারিত গাইড ও সহজ সমাধান।"
)


# ============================================================
# SVG DIAGRAMS — STIMULUS (NO ANSWERS) & SOLUTIONS
# ============================================================

# ------------------------------------------------------------
# উদ্দীপক ২১: হ্রস্বদৃষ্টির দূরবিন্দু
# ------------------------------------------------------------

svg_stim_gs5_6_21 = """<div style="margin:12px 0;text-align:center;">
<svg viewBox="0 0 470 185" width="100%" xmlns="http://www.w3.org/2000/svg" style="display:block;max-width:100%;height:auto;background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
  <text x="235" y="22" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">চোখের দূরবিন্দু সংক্রান্ত পর্যবেক্ষণ</text>

  <rect x="28" y="40" width="198" height="100" rx="7" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
  <text x="127" y="63" font-size="11" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0369a1">চোখের তথ্য</text>
  <text x="127" y="87" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">দূরবিন্দু: ৫০ সেমি</text>
  <text x="127" y="108" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">বস্তুর দূরত্ব: ১২০ সেমি</text>
  <text x="127" y="127" font-size="9.5" font-family="sans-serif" text-anchor="middle" fill="#334155">দূরের বস্তু পর্যবেক্ষণ</text>

  <rect x="244" y="40" width="198" height="100" rx="7" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="343" y="63" font-size="11" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#b45309">বিশ্লেষণের বিষয়</text>
  <text x="343" y="87" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">দূরত্বের ব্যবধান</text>
  <text x="343" y="108" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">প্রতিবিম্বের অবস্থান</text>
  <text x="343" y="127" font-size="9.5" font-family="sans-serif" text-anchor="middle" fill="#334155">সংশোধনী লেন্স</text>

  <text x="235" y="164" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#334155">দূরের বস্তু স্পষ্ট দেখার সীমাবদ্ধতা</text>
</svg>
</div>"""


# ------------------------------------------------------------
# Serial 21 — গ-এর সমাধানের চিত্র
# ------------------------------------------------------------

svg_sol_ga_gs5_6_21 = """<div style="margin:10px 0;text-align:center;">
<svg viewBox="0 0 470 165" width="100%" xmlns="http://www.w3.org/2000/svg" style="display:block;max-width:100%;height:auto;background:#ffffff;border:1px solid #cbd5e1;border-radius:8px;">
  <text x="235" y="22" font-size="11.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">দূরত্বের ব্যবধান ও অনুপাত</text>

  <rect x="36" y="42" width="190" height="76" rx="6" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
  <text x="131" y="65" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0369a1">দূরত্বের ব্যবধান</text>
  <text x="131" y="91" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">১২০ − ৫০ = ৭০ সেমি</text>

  <rect x="244" y="42" width="190" height="76" rx="6" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="339" y="65" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#15803d">দূরত্বের অনুপাত</text>
  <text x="339" y="91" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">১২০ : ৫০ = ১২ : ৫</text>

  <text x="235" y="143" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#334155">দুটি প্রদত্ত দূরত্বের গাণিতিক তুলনা</text>
</svg>
</div>"""


# ------------------------------------------------------------
# Serial 21 — ঘ-এর সমাধানের চিত্র
# ------------------------------------------------------------

svg_sol_gha_gs5_6_21 = """<div style="margin:10px 0;text-align:center;">
<svg viewBox="0 0 470 170" width="100%" xmlns="http://www.w3.org/2000/svg" style="display:block;max-width:100%;height:auto;background:#ffffff;border:1px solid #cbd5e1;border-radius:8px;">
  <text x="235" y="22" font-size="11.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">হ্রস্বদৃষ্টি ও সংশোধনী লেন্স</text>

  <rect x="36" y="42" width="190" height="82" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="131" y="65" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#b45309">দৃষ্টিত্রুটি</text>
  <text x="131" y="89" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">দূরের বস্তুর প্রতিবিম্ব</text>
  <text x="131" y="107" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">রেটিনার সামনে</text>

  <rect x="244" y="42" width="190" height="82" rx="6" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="339" y="65" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#15803d">সংশোধনী লেন্স</text>
  <text x="339" y="89" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">উপযুক্ত অবতল লেন্স</text>
  <text x="339" y="107" font-size="9.5" font-family="sans-serif" text-anchor="middle" fill="#334155">রশ্মিকে অপসারী করে</text>

  <text x="235" y="151" font-size="9.5" font-family="sans-serif" text-anchor="middle" fill="#334155">অবতল লেন্সের সাহায্যে রেটিনায় সঠিক ফোকাস</text>
</svg>
</div>"""


# ------------------------------------------------------------
# উদ্দীপক ২২: দীর্ঘদৃষ্টির নিকটবিন্দু
# ------------------------------------------------------------

svg_stim_gs5_6_22 = """<div style="margin:12px 0;text-align:center;">
<svg viewBox="0 0 470 185" width="100%" xmlns="http://www.w3.org/2000/svg" style="display:block;max-width:100%;height:auto;background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
  <text x="235" y="22" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">চোখের নিকটবিন্দু সংক্রান্ত পর্যবেক্ষণ</text>

  <rect x="28" y="40" width="198" height="100" rx="7" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
  <text x="127" y="63" font-size="11" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0369a1">স্বাভাবিক চোখ</text>
  <text x="127" y="87" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">নিকটবিন্দু: ২৫ সেমি</text>
  <text x="127" y="108" font-size="9.5" font-family="sans-serif" text-anchor="middle" fill="#334155">স্বাভাবিক নিকটদৃষ্টি</text>

  <rect x="244" y="40" width="198" height="100" rx="7" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="343" y="63" font-size="11" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#15803d">পর্যবেক্ষিত চোখ</text>
  <text x="343" y="87" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">নিকটবিন্দু: ৫০ সেমি</text>
  <text x="343" y="108" font-size="9.5" font-family="sans-serif" text-anchor="middle" fill="#334155">কাছের লেখা পড়তে অসুবিধা</text>

  <text x="235" y="164" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#334155">স্বাভাবিক ও পর্যবেক্ষিত নিকটবিন্দুর তুলনা</text>
</svg>
</div>"""


# ------------------------------------------------------------
# Serial 22 — গ-এর সমাধানের চিত্র
# ------------------------------------------------------------

svg_sol_ga_gs5_6_22 = """<div style="margin:10px 0;text-align:center;">
<svg viewBox="0 0 470 165" width="100%" xmlns="http://www.w3.org/2000/svg" style="display:block;max-width:100%;height:auto;background:#ffffff;border:1px solid #cbd5e1;border-radius:8px;">
  <text x="235" y="22" font-size="11.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">নিকটবিন্দুর সরণ ও অনুপাত</text>

  <rect x="36" y="42" width="190" height="76" rx="6" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
  <text x="131" y="65" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0369a1">নিকটবিন্দুর সরণ</text>
  <text x="131" y="91" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">৫০ − ২৫ = ২৫ সেমি</text>

  <rect x="244" y="42" width="190" height="76" rx="6" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="339" y="65" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#15803d">দূরত্বের অনুপাত</text>
  <text x="339" y="91" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">২৫ : ৫০ = ১ : ২</text>

  <text x="235" y="143" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#334155">স্বাভাবিক ও পর্যবেক্ষিত নিকটবিন্দুর তুলনা</text>
</svg>
</div>"""


# ------------------------------------------------------------
# Serial 22 — ঘ-এর সমাধানের চিত্র
# ------------------------------------------------------------

svg_sol_gha_gs5_6_22 = """<div style="margin:10px 0;text-align:center;">
<svg viewBox="0 0 470 170" width="100%" xmlns="http://www.w3.org/2000/svg" style="display:block;max-width:100%;height:auto;background:#ffffff;border:1px solid #cbd5e1;border-radius:8px;">
  <text x="235" y="22" font-size="11.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">দীর্ঘদৃষ্টি ও সংশোধনী লেন্স</text>

  <rect x="36" y="42" width="190" height="82" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="131" y="65" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#b45309">দৃষ্টিত্রুটি</text>
  <text x="131" y="89" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">কাছের বস্তুর প্রতিবিম্ব</text>
  <text x="131" y="107" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#0f172a">রেটিনার পেছনে</text>

  <rect x="244" y="42" width="190" height="82" rx="6" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="339" y="65" font-size="10.5" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#15803d">সংশোধনী লেন্স</text>
  <text x="339" y="89" font-size="10" font-family="sans-serif" text-anchor="middle" fill="#0f172a">উপযুক্ত উত্তল লেন্স</text>
  <text x="339" y="107" font-size="9.5" font-family="sans-serif" text-anchor="middle" fill="#334155">রশ্মিকে অভিসারী করে</text>

  <text x="235" y="151" font-size="9.5" font-family="sans-serif" text-anchor="middle" fill="#334155">উত্তল লেন্সের সাহায্যে রেটিনায় সঠিক ফোকাস</text>
</svg>
</div>"""


# ============================================================
# TYPE 6 — SOLVE DATA (PART 1: SERIALS 21, 22)
# ============================================================

type_6_solves_part1 = [

    # ========================================================
    # SERIAL 21 — MYOPIA / হ্রস্বদৃষ্টি
    # ========================================================

    {
        "serial": 21,
        "type_code": "TYPE-6",

        "stimulus": (
            "একজন শিক্ষার্থীর চোখের দূরবিন্দু ৫০ সেমি। "
            "অর্থাৎ সে ৫০ সেমি দূরের কোনো বস্তুকে স্পষ্ট দেখতে পারে, "
            "কিন্তু এর চেয়ে বেশি দূরের বস্তু স্পষ্ট দেখতে অসুবিধা হয়। "
            "একটি বস্তু শিক্ষার্থীর চোখ থেকে ১২০ সেমি দূরে রাখা হলো। "
            "স্বাভাবিক চোখের দূরবিন্দু অসীমে থাকে।"
        ),

        "svg_code": svg_stim_gs5_6_21,

        "ga_question": (
            "১২০ সেমি দূরের বস্তু ও শিক্ষার্থীর দূরবিন্দুর "
            "দূরত্বের ব্যবধান কত সেমি এবং বস্তুটির দূরত্ব ও "
            "দূরবিন্দুর দূরত্বের অনুপাত কত? নির্ণয় করো।"
        ),

        "gha_question": (
            "শিক্ষার্থীর দৃষ্টিত্রুটিটি শনাক্ত করো। এ ক্ষেত্রে "
            "দূরের বস্তুর প্রতিবিম্ব কোথায় গঠিত হয় এবং "
            "কোন ধরনের লেন্স ব্যবহার করে তা সংশোধন করা যায় "
            "তা বিশ্লেষণ করো।"
        ),

        "ga_solution": (
            "<strong>Quick Learning — Quick Hints</strong><br>"
            "• বস্তুর দূরত্ব = ১২০ সেমি।<br>"
            "• চোখের দূরবিন্দু = ৫০ সেমি।<br>"
            "• ব্যবধান = বড় দূরত্ব − ছোট দূরত্ব।<br>"
            "• অনুপাত নির্ণয়ের সময় দুই দূরত্বকে একই ক্রমে লিখতে হবে।<br><br>"

            "<strong>Quick Learning — Quick Solution</strong><br>"
            "দূরত্বের ব্যবধান,<br>"
            "$=120-50=70$ সেমি।<br>"
            "বস্তুর দূরত্ব : দূরবিন্দুর দূরত্ব<br>"
            "$=120:50=12:5$।<br><br>"

            "<strong>Master Learning — Detailed Explanation</strong><br>"

            "<strong>ধাপ ১: প্রদত্ত তথ্য বুঝি।</strong><br>"
            "প্রশ্নে শিক্ষার্থীর চোখের দূরবিন্দু ৫০ সেমি বলা হয়েছে। "
            "দূরবিন্দু হলো চোখ থেকে সর্বাধিক দূরত্ব, যেখানে চোখ "
            "কোনো বস্তুকে স্বাভাবিকভাবে স্পষ্ট দেখতে পারে "
            "(বিশেষত চোখের accommodation শিথিল অবস্থায়)।<br>"
            "অতএব,<br>"
            "বস্তুর দূরত্ব = ১২০ সেমি।<br>"
            "দূরবিন্দুর দূরত্ব = ৫০ সেমি।<br><br>"

            "<strong>ধাপ ২: দূরত্বের ব্যবধান নির্ণয় করি।</strong><br>"
            "বস্তুটি চোখ থেকে ১২০ সেমি দূরে এবং চোখের দূরবিন্দু "
            "৫০ সেমি দূরে। তাই দুটি দূরত্বের গাণিতিক ব্যবধান "
            "নির্ণয় করতে বড় দূরত্ব থেকে ছোট দূরত্ব বিয়োগ করব।<br>"
            "ব্যবধান = $120-50$।<br>"
            "= $70$ সেমি।<br><br>"

            "<strong>ধাপ ৩: অনুপাত নির্ণয় করি।</strong><br>"
            "প্রশ্নে বস্তুর দূরত্ব ও দূরবিন্দুর দূরত্বের অনুপাত "
            "চাওয়া হয়েছে। তাই প্রথমে বস্তুর দূরত্ব এবং পরে "
            "দূরবিন্দুর দূরত্ব লিখব।<br>"
            "অনুপাত = $120:50$।<br>"
            "উভয় সংখ্যাকে ১০ দিয়ে ভাগ করলে পাই,<br>"
            "$=12:5$।<br><br>"

            + svg_sol_ga_gs5_6_21 +

            "<strong>চূড়ান্ত উত্তর:</strong><br>"
            "দূরত্বের গাণিতিক ব্যবধান = <strong>৭০ সেমি</strong>।<br>"
            "বস্তুর দূরত্ব : দূরবিন্দুর দূরত্ব = <strong>১২ : ৫</strong>।<br><br>"

            "<strong>বিশেষ দ্রষ্টব্য:</strong> এই ব্যবধানটি শুধু "
            "প্রশ্নে দেওয়া দুটি দূরত্বের গাণিতিক পার্থক্য। "
            "এটি মায়োপিয়া সংশোধনের লেন্সের ক্ষমতা বা ফোকাস "
            "দূরত্ব নির্ণয়ের সূত্র নয়।"
        ),

        "gha_solution": (
            "<strong>Quick Learning — Quick Hints</strong><br>"
            "• দূরের বস্তু অস্পষ্ট, কাছের বস্তু স্পষ্ট: হ্রস্বদৃষ্টি "
            "(Myopia)।<br>"
            "• দূরের বস্তুর প্রতিবিম্ব: রেটিনার সামনে।<br>"
            "• সংশোধনী লেন্স: অবতল বা অপসারী লেন্স।<br><br>"

            "<strong>Quick Learning — Quick Solution</strong><br>"
            "শিক্ষার্থীর চোখের দূরবিন্দু মাত্র ৫০ সেমি। "
            "অর্থাৎ সে কাছের বস্তু স্পষ্ট দেখতে পারে, কিন্তু "
            "দূরের বস্তু স্পষ্ট দেখতে পারে না। এটি হ্রস্বদৃষ্টি "
            "বা মায়োপিয়া। এ ক্ষেত্রে দূরের বস্তুর প্রতিবিম্ব "
            "রেটিনার সামনে গঠিত হয়। উপযুক্ত অবতল লেন্স দিয়ে "
            "এ ত্রুটি সংশোধন করা যায়।<br><br>"

            "<strong>Master Learning — Detailed Explanation</strong><br>"

            "<strong>ধাপ ১: দৃষ্টিত্রুটি শনাক্ত করি।</strong><br>"
            "স্বাভাবিক চোখের দূরবিন্দু অসীমে থাকে। অর্থাৎ স্বাভাবিক "
            "চোখ দূরের বস্তুও স্পষ্ট দেখতে পারে। কিন্তু উদ্দীপকে "
            "শিক্ষার্থীর চোখের দূরবিন্দু মাত্র ৫০ সেমি। "
            "এর অর্থ ৫০ সেমির বেশি দূরের বস্তু স্পষ্ট দেখতে "
            "তার অসুবিধা হয়।<br>"
            "এ ধরনের দৃষ্টিত্রুটিকে হ্রস্বদৃষ্টি বা মায়োপিয়া "
            "(Myopia) বলে।<br><br>"

            "<strong>ধাপ ২: প্রতিবিম্ব কোথায় গঠিত হয়?</strong><br>"
            "হ্রস্বদৃষ্টিতে দূরের বস্তু থেকে আসা প্রায় সমান্তরাল "
            "আলোকরশ্মি চোখের লেন্স ও কর্নিয়ার মধ্য দিয়ে "
            "প্রতিসৃত হওয়ার পর রেটিনায় পৌঁছানোর আগেই "
            "একত্রিত হয়। ফলে প্রতিবিম্ব রেটিনার সামনে "
            "গঠিত হয়।<br>"
            "এই কারণে দূরের বস্তু ঝাপসা দেখা যায়।<br><br>"

            "<strong>ধাপ ৩: কোন লেন্স দিয়ে সংশোধন করা হয়?</strong><br>"
            "হ্রস্বদৃষ্টি সংশোধনের জন্য উপযুক্ত ক্ষমতার অবতল "
            "লেন্স ব্যবহার করা হয়। অবতল লেন্স আগত আলোকরশ্মিকে "
            "কিছুটা অপসারী করে। ফলে চোখের নিজস্ব লেন্সের "
            "মাধ্যমে রশ্মিগুলো রেটিনার ওপর সঠিকভাবে ফোকাস "
            "করতে পারে।<br>"
            "এইভাবে দূরের বস্তু স্পষ্ট দেখা সম্ভব হয়।<br><br>"

            + svg_sol_gha_gs5_6_21 +

            "<strong>সিদ্ধান্ত:</strong><br>"
            "শিক্ষার্থীর দৃষ্টিত্রুটি হলো <strong>হ্রস্বদৃষ্টি "
            "(Myopia)</strong>। এতে দূরের বস্তুর প্রতিবিম্ব "
            "<strong>রেটিনার সামনে</strong> গঠিত হয় এবং "
            "উপযুক্ত <strong>অবতল লেন্স</strong> ব্যবহার করে "
            "এটি সংশোধন করা যায়।"
        ),
    },


    # ========================================================
    # SERIAL 22 — HYPERMETROPIA / দীর্ঘদৃষ্টি
    # ========================================================

    {
        "serial": 22,
        "type_code": "TYPE-6",

        "stimulus": (
            "একজন ব্যক্তির চোখের স্পষ্ট দেখার নিকটবিন্দু ৫০ সেমি। "
            "অর্থাৎ তিনি ৫০ সেমি বা তার বেশি দূরের বস্তু স্পষ্ট "
            "দেখতে পারেন, কিন্তু ২৫ সেমি দূরের বইয়ের লেখা "
            "স্পষ্ট পড়তে অসুবিধা হয়। স্বাভাবিক চোখের স্পষ্ট "
            "দেখার নিকটবিন্দু ২৫ সেমি ধরা হয়।"
        ),

        "svg_code": svg_stim_gs5_6_22,

        "ga_question": (
            "ব্যক্তির নিকটবিন্দু স্বাভাবিক নিকটবিন্দু থেকে "
            "কত সেমি দূরে সরে গেছে এবং স্বাভাবিক নিকটবিন্দু "
            "ও ব্যক্তির নিকটবিন্দুর দূরত্বের অনুপাত কত? "
            "নির্ণয় করো।"
        ),

        "gha_question": (
            "প্রদত্ত তথ্যের ভিত্তিতে দীর্ঘদৃষ্টির বৈশিষ্ট্য "
            "ব্যাখ্যা করো। এ ক্ষেত্রে কাছের বস্তুর প্রতিবিম্ব "
            "কোথায় গঠিত হয় এবং কোন ধরনের লেন্স ব্যবহার করে "
            "দৃষ্টিত্রুটিটি সংশোধন করা যায় তা বিশ্লেষণ করো।"
        ),

        "ga_solution": (
            "<strong>Quick Learning — Quick Hints</strong><br>"
            "• স্বাভাবিক নিকটবিন্দু = ২৫ সেমি।<br>"
            "• ব্যক্তির নিকটবিন্দু = ৫০ সেমি।<br>"
            "• নিকটবিন্দুর সরণ = ব্যক্তির নিকটবিন্দু − "
            "স্বাভাবিক নিকটবিন্দু।<br>"
            "• অনুপাতের ক্রম: স্বাভাবিক নিকটবিন্দু : ব্যক্তির "
            "নিকটবিন্দু।<br><br>"

            "<strong>Quick Learning — Quick Solution</strong><br>"
            "নিকটবিন্দুর সরণ,<br>"
            "$=50-25=25$ সেমি।<br>"
            "অনুপাত = $25:50=1:2$।<br><br>"

            "<strong>Master Learning — Detailed Explanation</strong><br>"

            "<strong>ধাপ ১: প্রদত্ত তথ্য চিহ্নিত করি।</strong><br>"
            "স্বাভাবিক চোখের নিকটবিন্দু ২৫ সেমি। "
            "অর্থাৎ স্বাভাবিক চোখ ২৫ সেমি দূরের বস্তু স্পষ্ট "
            "দেখতে পারে।<br>"
            "কিন্তু ব্যক্তির চোখের নিকটবিন্দু ৫০ সেমি। "
            "অর্থাৎ তিনি ৫০ সেমির চেয়ে কাছে থাকা বস্তু "
            "স্পষ্ট দেখতে অসুবিধা অনুভব করেন।<br><br>"

            "<strong>ধাপ ২: নিকটবিন্দুর সরণ নির্ণয় করি।</strong><br>"
            "ব্যক্তির নিকটবিন্দু স্বাভাবিক নিকটবিন্দুর তুলনায় "
            "কত দূরে সরে গেছে তা জানতে দুটি দূরত্বের "
            "পার্থক্য নির্ণয় করব।<br>"
            "নিকটবিন্দুর সরণ = $50-25$।<br>"
            "= $25$ সেমি।<br><br>"

            "<strong>ধাপ ৩: অনুপাত নির্ণয় করি।</strong><br>"
            "প্রশ্নে স্বাভাবিক নিকটবিন্দু ও ব্যক্তির নিকটবিন্দুর "
            "অনুপাত চাওয়া হয়েছে। তাই প্রথমে ২৫ এবং পরে "
            "৫০ লিখব।<br>"
            "অনুপাত = $25:50$।<br>"
            "উভয় সংখ্যাকে ২৫ দিয়ে ভাগ করলে পাই,<br>"
            "$=1:2$।<br><br>"

            + svg_sol_ga_gs5_6_22 +

            "<strong>চূড়ান্ত উত্তর:</strong><br>"
            "নিকটবিন্দুর সরণ = <strong>২৫ সেমি</strong>।<br>"
            "স্বাভাবিক নিকটবিন্দু : ব্যক্তির নিকটবিন্দু "
            "= <strong>১ : ২</strong>।"
        ),

        "gha_solution": (
            "<strong>Quick Learning — Quick Hints</strong><br>"
            "• কাছের বস্তু স্পষ্ট দেখতে অসুবিধা: দীর্ঘদৃষ্টি "
            "(Hypermetropia) হতে পারে।<br>"
            "• দীর্ঘদৃষ্টিতে কাছের বস্তুর প্রতিবিম্ব: রেটিনার পেছনে।<br>"
            "• সংশোধনী লেন্স: উত্তল বা অভিসারী লেন্স।<br>"
            "• বয়সজনিত প্রেসবায়োপিয়াতেও নিকটবিন্দু দূরে সরে "
            "যেতে পারে।<br><br>"

            "<strong>Quick Learning — Quick Solution</strong><br>"
            "ব্যক্তির নিকটবিন্দু ৫০ সেমি, যা স্বাভাবিক নিকটবিন্দু "
            "২৫ সেমির চেয়ে বেশি। তাই তিনি কাছের বস্তু স্পষ্ট "
            "দেখতে অসুবিধা অনুভব করেন। স্কুল-স্তরের দীর্ঘদৃষ্টির "
            "মডেল অনুযায়ী, এ ক্ষেত্রে কাছের বস্তুর প্রতিবিম্ব "
            "রেটিনার পেছনে গঠিত হয়। উপযুক্ত উত্তল লেন্স দিয়ে "
            "এ সমস্যা সংশোধন করা যায়।<br><br>"

            "<strong>Master Learning — Detailed Explanation</strong><br>"

            "<strong>ধাপ ১: দীর্ঘদৃষ্টির বৈশিষ্ট্য বুঝি।</strong><br>"
            "স্বাভাবিক চোখের স্পষ্ট দেখার নিকটবিন্দু প্রায় "
            "২৫ সেমি ধরা হয়। কিন্তু উদ্দীপকে ব্যক্তির নিকটবিন্দু "
            "৫০ সেমি। অর্থাৎ তিনি ২৫ সেমি দূরের বইয়ের লেখা "
            "সহজে স্পষ্ট দেখতে পারছেন না।<br>"
            "দীর্ঘদৃষ্টি বা হাইপারমেট্রোপিয়া (Hypermetropia) "
            "হলে সাধারণত কাছের বস্তু দেখতে অসুবিধা হয়, "
            "যদিও দূরের বস্তু তুলনামূলকভাবে স্পষ্ট দেখা যেতে পারে।<br><br>"

            "<strong>ধাপ ২: প্রতিবিম্ব কোথায় গঠিত হয়?</strong><br>"
            "দীর্ঘদৃষ্টিতে কাছের বস্তু থেকে আসা আলোকরশ্মি "
            "চোখের লেন্স ও কর্নিয়ার মাধ্যমে যথেষ্ট অভিসারী "
            "হতে পারে না। ফলে রশ্মিগুলো রেটিনায় পৌঁছানোর "
            "সময়ও একত্রিত হতে পারে না। তাদের মিলনবিন্দু "
            "রেটিনার পেছনে অবস্থান করে।<br>"
            "এ কারণে কাছের বস্তু অস্পষ্ট দেখা যায়।<br><br>"

            "<strong>ধাপ ৩: কোন লেন্স দিয়ে সংশোধন করা হয়?</strong><br>"
            "দীর্ঘদৃষ্টি সংশোধনের জন্য উপযুক্ত ক্ষমতার উত্তল "
            "লেন্স ব্যবহার করা হয়। উত্তল লেন্স আগত আলোকরশ্মিকে "
            "অভিসারী করে। ফলে চোখের লেন্স রশ্মিগুলোকে "
            "রেটিনার ওপর ফোকাস করতে পারে।<br>"
            "এভাবে কাছের বস্তু স্পষ্ট দেখা সম্ভব হয়।<br><br>"

            "<strong>ধাপ ৪: একটি গুরুত্বপূর্ণ বৈজ্ঞানিক সতর্কতা।</strong><br>"
            "নিকটবিন্দু ২৫ সেমি থেকে ৫০ সেমি হয়ে যাওয়া "
            "দীর্ঘদৃষ্টির সঙ্গে সামঞ্জস্যপূর্ণ হতে পারে। তবে "
            "শুধু এই তথ্য দিয়ে নিশ্চিতভাবে হাইপারমেট্রোপিয়া "
            "নির্ণয় করা যায় না। বয়সজনিত accommodation "
            "ক্ষমতা কমে যাওয়ার ফলে প্রেসবায়োপিয়া "
            "(Presbyopia) হলেও কাছের বস্তু দেখতে অসুবিধা "
            "হতে পারে। বাস্তব ক্ষেত্রে সঠিক কারণ নির্ণয়ের "
            "জন্য চোখ পরীক্ষা করা প্রয়োজন।<br><br>"

            + svg_sol_gha_gs5_6_22 +

            "<strong>সিদ্ধান্ত:</strong><br>"
            "প্রদত্ত তথ্য দীর্ঘদৃষ্টির সঙ্গে সামঞ্জস্যপূর্ণ। "
            "দীর্ঘদৃষ্টিতে কাছের বস্তুর প্রতিবিম্ব "
            "<strong>রেটিনার পেছনে</strong> গঠিত হয় এবং "
            "উপযুক্ত <strong>উত্তল লেন্স</strong> ব্যবহার করে "
            "তা সংশোধন করা যায়। তবে বাস্তব রোগনির্ণয়ে "
            "প্রেসবায়োপিয়ার সম্ভাবনাও বিবেচনা করতে হয়।"
        ),
    },
]


# ============================================================
# VALIDATION — BEFORE DATABASE WRITE
# ============================================================

expected_serials = {21, 22}

required_data_keys = {
    "serial",
    "type_code",
    "stimulus",
    "svg_code",
    "ga_question",
    "gha_question",
    "ga_solution",
    "gha_solution",
}

required_solution_headings = [
    "Quick Learning — Quick Hints",
    "Quick Learning — Quick Solution",
    "Master Learning — Detailed Explanation",
]


# ১. Data key validation
for index, item in enumerate(type_6_solves_part1, start=1):

    missing_keys = required_data_keys - set(item.keys())

    if missing_keys:
        raise ValueError(
            f"Data item {index} is missing keys: "
            f"{sorted(missing_keys)}"
        )


# ২. Serial validation
actual_serial_list = [
    item["serial"] for item in type_6_solves_part1
]

actual_serials = set(actual_serial_list)

if len(actual_serial_list) != len(actual_serials):
    raise ValueError(
        f"Duplicate serials detected: {actual_serial_list}"
    )

if actual_serials != expected_serials:
    raise ValueError(
        f"Serial validation failed. "
        f"Expected {expected_serials}, got {actual_serials}"
    )


# ৩. Required headings validation
for item in type_6_solves_part1:

    for solution_key in ("ga_solution", "gha_solution"):

        solution_text = item[solution_key]

        missing_headings = [
            heading
            for heading in required_solution_headings
            if heading not in solution_text
        ]

        if missing_headings:
            raise ValueError(
                f"Serial {item['serial']} — {solution_key} "
                f"is missing headings: {missing_headings}"
            )


# ৪. Empty content validation
for item in type_6_solves_part1:

    for key in (
        "type_code",
        "stimulus",
        "svg_code",
        "ga_question",
        "gha_question",
        "ga_solution",
        "gha_solution",
    ):

        if not str(item[key]).strip():
            raise ValueError(
                f"Serial {item['serial']} has empty content "
                f"in '{key}'"
            )


# ৫. Question model field validation
model_field_names = {
    field.name for field in Question._meta.fields
}

required_model_fields = {
    "text",
    "serial_number",
    "quiz",
}

missing_model_fields = (
    required_model_fields - model_field_names
)

if missing_model_fields:
    raise ValueError(
        "Question model is missing required fields: "
        f"{sorted(missing_model_fields)}"
    )


# ৬. question_type choices validation
if "question_type" in model_field_names:

    question_type_field = Question._meta.get_field(
        "question_type"
    )

    valid_question_types = {
        str(value)
        for value, _label in question_type_field.choices
        if value not in ("", None)
    }

    if (
        valid_question_types
        and "solve" not in valid_question_types
    ):
        raise ValueError(
            "Question.question_type does not allow 'solve'. "
            f"Available choices: {valid_question_types}"
        )


# ============================================================
# DATABASE INSERT / UPDATE LOOP (TRANSACTION ATOMIC)
# ============================================================

with transaction.atomic():

    # Chapter lookup
    target_chapter = Chapter.objects.get(id=31)

    # Quiz creation / lookup
    quiz_instance, quiz_created = Quiz.objects.get_or_create(
        chapter=target_chapter,
        title=solve_quiz_title,
        defaults={
            "description": solve_quiz_description,
        }
    )

    for data in type_6_solves_part1:

        serial_val = int(data["serial"])
        type_code_val = str(data["type_code"])
        stimulus_val = str(data["stimulus"])
        svg_val = str(data["svg_code"])
        ga_q_val = str(data["ga_question"])
        gha_q_val = str(data["gha_question"])
        ga_sol_val = str(data["ga_solution"])
        gha_sol_val = str(data["gha_solution"])


        # ----------------------------------------------------
        # QUESTION TEXT
        # ১) উদ্দীপকের লেখা
        # ২) SVG চিত্র
        # ৩) গ ও ঘ প্রশ্ন
        # ----------------------------------------------------

        question_with_diagram = (
            "<strong>[" + type_code_val + "] উদ্দীপক:</strong><br>"
            + stimulus_val
            + "<br>"
            + svg_val
            + "<br><strong>গ.</strong> "
            + ga_q_val
            + "<br><strong>ঘ.</strong> "
            + gha_q_val
        )


        # ----------------------------------------------------
        # EXPLANATION
        # গ-এর সমাধান + ঘ-এর সমাধান
        # ----------------------------------------------------

        detailed_solution_html = (
            "<strong>গ-এর সমাধান:</strong><br>"
            + ga_sol_val
            + "<hr>"
            + "<strong>ঘ-এর সমাধান:</strong><br>"
            + gha_sol_val
        )


        # ----------------------------------------------------
        # DEFAULTS PAYLOAD
        # ----------------------------------------------------

        defaults_payload = {
            "text": question_with_diagram,
        }

        if "question_type" in model_field_names:
            defaults_payload["question_type"] = "solve"

        if "explanation" in model_field_names:
            defaults_payload["explanation"] = detailed_solution_html

        if "order_number" in model_field_names:
            defaults_payload["order_number"] = serial_val

        if "loop_serial" in model_field_names:
            defaults_payload["loop_serial"] = serial_val

        # আলাদা SVG field থাকলে খালি রাখা হচ্ছে,
        # যাতে একই SVG দুইবার render না হয়।
        if "diagram_svg" in model_field_names:
            defaults_payload["diagram_svg"] = ""

        if "svg_code" in model_field_names:
            defaults_payload["svg_code"] = ""


        # ----------------------------------------------------
        # UPDATE OR CREATE
        # ----------------------------------------------------

        question_obj, created = Question.objects.update_or_create(
            quiz=quiz_instance,
            serial_number=serial_val,
            defaults=defaults_payload,
        )

        status_text = "Created" if created else "Updated"

        print(
            f"General Science Ch 5 — Solve Type 6 — "
            f"Serial {serial_val:02d} — "
            f"{status_text} successfully."
        )


# ============================================================
# COMPLETION MESSAGE
# ============================================================

print("\n================================================")
print(
    "General Science Ch 5 — Solve Type 6 "
    "Part 1 (21–22) Inserted Cleanly!"
)
print("================================================")
