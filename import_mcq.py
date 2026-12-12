
import os
import django
from django.db import transaction

# ১. Django Environment Setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onopath_backend.settings')
django.setup()

from core.models import Chapter, Quiz, Question, Option


# ============================================================
# PHYSICS — CHAPTER 4: কাজ, ক্ষমতা ও শক্তি (Work, Power and Energy)
# MCQ BATCH 6 (FINAL) — SERIAL 186 TO 200 (15 MCQs)
# TOPIC: বহুপদী সমাপ্তিসূচক (i, ii, iii) ও অভিন্ন তথ্যভিত্তিক উদ্দীপক
# ============================================================

QUIZ_TITLE = "অধ্যায় ৪: কাজ, ক্ষমতা ও শক্তি — MCQ ব্যাংক"
QUIZ_DESCRIPTION = "কাজ, ক্ষমতা ও শক্তি অধ্যায়ের পূর্ণাঙ্গ MCQ ব্যাংক।"


batch_6_mcqs = [
    {
        "serial": 186,
        "text": "কাজের ক্ষেত্রে নিচের কোন বক্তব্যগুলো সঠিক?<br>(i) কাজ একটি স্কেলার রাশি<br>(ii) বল ও সরণ পরস্পর লম্ব হলে কাজ শূন্য হয়<br>(iii) কাজের SI একক ওয়াট",
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>(i) কাজের মান আছে কিন্তু নিজস্ব দিক নেই, তাই এটি স্কেলার রাশি—সঠিক।<br>(ii) $\\theta = 90^\\circ$ হলে $W = Fs\\cos 90^\\circ = 0$—সঠিক।<br>(iii) কাজের SI একক জুল ($\\mathrm{J}$), ওয়াট ($\\mathrm{W}$) হলো ক্ষমতার একক—ভুল।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>খ) i ও iii:</strong> (iii) ভুল।<br><strong>গ) ii ও iii:</strong> (iii) ভুল।<br><strong>ঘ) i, ii ও iii:</strong> (iii) ভুল।<br><br><strong>মনে রাখবে:</strong> <strong>কাজের একক জুল, ক্ষমতার একক ওয়াট।</strong>",
        "options": [
            {"text": "ক) i ও ii", "is_correct": True},
            {"text": "খ) i ও iii", "is_correct": False},
            {"text": "গ) ii ও iii", "is_correct": False},
            {"text": "ঘ) i, ii ও iii", "is_correct": False},
        ]
    },
    {
        "serial": 187,
        "text": "কোনো বস্তুর গতিশক্তি সম্পর্কে নিচের কোন তথ্যগুলো সঠিক?<br>(i) গতিশক্তি $E_k = \\frac{1}{2}mv^2$<br>(ii) ভরবেগের সাথে গতিশক্তির সম্পর্ক $E_k = \\frac{p^2}{2m}$<br>(iii) গতিশক্তি ঋণাত্মক হতে পারে",
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>(i) গতিশক্তির সূত্র $E_k = \\frac{1}{2}mv^2$—সঠিক।<br>(ii) যেহেতু $p = mv$, তাই $E_k = \\frac{p^2}{2m}$—সঠিক।<br>(iii) ভর ধনাত্মক এবং বেগের বর্গ অঋণাত্মক হওয়ায় গতিশক্তি কখনো ঋণাত্মক হতে পারে না—ভুল।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক) i ও iii:</strong> (iii) ভুল।<br><strong>গ) ii ও iii:</strong> (iii) ভুল।<br><strong>ঘ) i, ii ও iii:</strong> (iii) ভুল।<br><br><strong>মনে রাখবে:</strong> <strong>গতিশক্তি সর্বদা অঋণাত্মক ($E_k \\ge 0$)।</strong>",
        "options": [
            {"text": "ক) i ও iii", "is_correct": False},
            {"text": "খ) i ও ii", "is_correct": True},
            {"text": "গ) ii ও iii", "is_correct": False},
            {"text": "ঘ) i, ii ও iii", "is_correct": False},
        ]
    },
    {
        "serial": 188,
        "text": "ক্ষমতা ও কর্মদক্ষতার ক্ষেত্রে নিচের কোনগুলো সঠিক?<br>(i) ক্ষমতার মাত্রা $[ML^2T^{-3}]$<br>(ii) $1\\,\\mathrm{HP} = 746\\,\\mathrm{W}$<br>(iii) বাস্তব যন্ত্রের কর্মদক্ষতা $100\\%$ এর বেশি হতে পারে",
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>(i) ক্ষমতা = কাজ/সময়। কাজের মাত্রা $[ML^2T^{-2}]$ হওয়ায় ক্ষমতার মাত্রা $[P] = [ML^2T^{-2}]/[T] = [ML^2T^{-3}]$—সঠিক।<br>(ii) প্রচলিত অশ্বক্ষমতার ক্ষেত্রে $1\\,\\mathrm{HP} \\approx 746\\,\\mathrm{W}$—সঠিক।<br>(iii) বাস্তব যন্ত্রের কর্মদক্ষতা $100\\%$-এর বেশি হতে পারে না। বাস্তব যন্ত্রে বিভিন্ন শক্তিক্ষয়ের কারণে কর্মদক্ষতা সাধারণত $100\\%$-এর কম—ভুল।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক) i ও iii:</strong> (iii) ভুল।<br><strong>খ) ii ও iii:</strong> (iii) ভুল।<br><strong>ঘ) i, ii ও iii:</strong> (iii) ভুল।<br><br><strong>মনে রাখবে:</strong> কর্মদক্ষতা $100\\%$-এর বেশি হতে পারে না; আদর্শ ক্ষতিহীন যন্ত্রের কর্মদক্ষতা $100\\%$ হতে পারে।",
        "options": [
            {"text": "ক) i ও iii", "is_correct": False},
            {"text": "খ) ii ও iii", "is_correct": False},
            {"text": "গ) i ও ii", "is_correct": True},
            {"text": "ঘ) i, ii ও iii", "is_correct": False},
        ]
    },
    {
        "serial": 189,
        "text": "নবায়নযোগ্য শক্তির উৎসের বৈশিষ্ট্য হলো—<br>(i) প্রাকৃতিক প্রক্রিয়ায় পুনরায় পূরণ হয়<br>(ii) অনেক ক্ষেত্রে জীবাশ্ম জ্বালানির তুলনায় কার্বন নিঃসরণ কম<br>(iii) কয়লা ও খনিজ তেল এর প্রধান উদাহরণ",
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>(i) সৌর, বায়ু ও জলবিদ্যুতের মতো উৎস প্রাকৃতিক প্রক্রিয়ায় পুনরায় পূরণ হয়—সঠিক।<br>(ii) অনেক নবায়নযোগ্য শক্তির উৎসে জীবাশ্ম জ্বালানির তুলনায় কার্বন নিঃসরণ কম—সঠিক।<br>(iii) কয়লা ও খনিজ তেল অনবায়নযোগ্য জীবাশ্ম জ্বালানি—ভুল।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক) i ও iii:</strong> (iii) ভুল।<br><strong>খ) ii ও iii:</strong> (iii) ভুল।<br><strong>গ) i, ii ও iii:</strong> (iii) ভুল।<br><br><strong>মনে রাখবে:</strong> কয়লা, তেল ও গ্যাস <strong>অনবায়নযোগ্য</strong>; সৌর, বায়ু ও জলবিদ্যুৎ <strong>নবায়নযোগ্য</strong> শক্তির উৎস।",
        "options": [
            {"text": "ক) i ও iii", "is_correct": False},
            {"text": "খ) ii ও iii", "is_correct": False},
            {"text": "গ) i, ii ও iii", "is_correct": False},
            {"text": "ঘ) i ও ii", "is_correct": True},
        ]
    },
    {
        "serial": 190,
        "text": "একটি বস্তুকে $h$ উচ্চতা থেকে মুক্তভাবে ছেড়ে দিলে (বায়ুর বাধা উপেক্ষা করলে)—<br>(i) নিচে নামার সাথে সাথে বিভব শক্তি কমে<br>(ii) নিচে নামার সাথে সাথে গতিশক্তি বাড়ে<br>(iii) যেকোনো উচ্চতায় মোট যান্ত্রিক শক্তি ধ্রুবক থাকে",
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>(i) উচ্চতা কমার সাথে $E_p = mgh$ কমে—সঠিক।<br>(ii) মুক্তভাবে নিচে নামার সময় বেগ বাড়ে, তাই $E_k = \\frac{1}{2}mv^2$ বাড়ে—সঠিক।<br>(iii) বায়ুর বাধা উপেক্ষা করলে মোট যান্ত্রিক শক্তি $E_k + E_p$ ধ্রুবক থাকে—সঠিক।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>খ) i ও ii:</strong> (iii) বাদ পড়েছে, অথচ এটিও সঠিক।<br><strong>গ) i ও iii:</strong> (ii) বাদ পড়েছে, অথচ এটিও সঠিক।<br><strong>ঘ) ii ও iii:</strong> (i) বাদ পড়েছে, অথচ এটিও সঠিক।<br><br><strong>মনে রাখবে:</strong> <strong>মুক্ত পতনে বিভব শক্তি কমে, গতিশক্তি বাড়ে, মোট যান্ত্রিক শক্তি ধ্রুবক থাকে।</strong>",
        "options": [
            {"text": "ক) i, ii ও iii", "is_correct": True},
            {"text": "খ) i ও ii", "is_correct": False},
            {"text": "গ) i ও iii", "is_correct": False},
            {"text": "ঘ) ii ও iii", "is_correct": False},
        ]
    },
    {
        "serial": 191,
        "text": "<strong>নিচের উদ্দীপকটি পড়ে ১৯১ ও ১৯২ নম্বর প্রশ্নের উত্তর দাও:</strong><br>$4\\,\\mathrm{kg}$ ভরের একটি বস্তুর ওপর $20\\,\\mathrm{N}$ বল প্রয়োগ করে বলের দিকে $5\\,\\mathrm{m}$ সরানো হলো।<br><br>বল দ্বারা কৃতকাজের পরিমাণ কত?",
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>বল ও সরণ একই দিকে হওয়ায় কৃতকাজ $W = Fs = 20 \\times 5 = 100\\,\\mathrm{J}$।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক)</strong> $80\\,\\mathrm{J}$ সঠিক গুণফল নয়।<br><strong>গ)</strong> $25\\,\\mathrm{J}$ হলো $20 + 5$।<br><strong>ঘ)</strong> $400\\,\\mathrm{J}$ হলো $100 \\times 4$।<br><br><strong>মনে রাখবে:</strong> বল ও সরণ একই দিকে হলে $W = Fs$।",
        "options": [
            {"text": "ক) $80\\,\\mathrm{J}$", "is_correct": False},
            {"text": "খ) $100\\,\\mathrm{J}$", "is_correct": True},
            {"text": "গ) $25\\,\\mathrm{J}$", "is_correct": False},
            {"text": "ঘ) $400\\,\\mathrm{J}$", "is_correct": False},
        ]
    },
    {
        "serial": 192,
        "text": "<strong>পূর্বের উদ্দীপকের আলোকে উত্তর দাও:</strong><br>বস্তুটি স্থির অবস্থা থেকে যাত্রা শুরু করলে এবং ঘর্ষণ বল উপেক্ষা করলে $5\\,\\mathrm{m}$ সরণের পর এর বেগ কত হবে?",
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>কাজ-শক্তি উপপাদ্য অনুযায়ী, $E_k = W = 100\\,\\mathrm{J}$। আবার $E_k = \\frac{1}{2}mv^2$।<br>সুতরাং, $100 = \\frac{1}{2} \\times 4 \\times v^2 = 2v^2$।<br>অতএব, $v^2 = 50$ এবং $v = \\sqrt{50} = 5\\sqrt{2}\\,\\mathrm{m\\,s^{-1}}$।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক)</strong> $5\\,\\mathrm{m\\,s^{-1}}$ হলে গতিশক্তি হতো $50\\,\\mathrm{J}$।<br><strong>খ)</strong> $10\\,\\mathrm{m\\,s^{-1}}$ হলে গতিশক্তি হতো $200\\,\\mathrm{J}$।<br><strong>ঘ)</strong> $50$ হলো $v^2$-এর মান, বেগের মান নয়।<br><br><strong>মনে রাখবে:</strong> $v = \\sqrt{\\frac{2E_k}{m}}$।",
        "options": [
            {"text": "ক) $5\\,\\mathrm{m\\,s^{-1}}$", "is_correct": False},
            {"text": "খ) $10\\,\\mathrm{m\\,s^{-1}}$", "is_correct": False},
            {"text": "গ) $5\\sqrt{2}\\,\\mathrm{m\\,s^{-1}}$", "is_correct": True},
            {"text": "ঘ) $50\\,\\mathrm{m\\,s^{-1}}$", "is_correct": False},
        ]
    },
    {
        "serial": 193,
        "text": "<strong>নিচের উদ্দীপকটি পড়ে ১৯৩ ও ১৯৪ নম্বর প্রশ্নের উত্তর দাও:</strong><br>একটি মোটর পাম্প $20\\,\\mathrm{s}$-এ $500\\,\\mathrm{kg}$ পানি $12\\,\\mathrm{m}$ উঁচু ছাদের ট্যাংকে তোলে। পাম্পটির মোট প্রদত্ত ক্ষমতা $4\\,\\mathrm{kW}$। ($g = 10\\,\\mathrm{m\\,s^{-2}}$)<br><br>পাম্পটির কার্যকর ক্ষমতা কত?",
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>পানির ওপর সম্পন্ন কার্যকর কাজ $W = mgh = 500 \\times 10 \\times 12 = 60000\\,\\mathrm{J}$।<br>কার্যকর ক্ষমতা $P_{\\text{কার্যকর}} = \\frac{W}{t} = \\frac{60000}{20} = 3000\\,\\mathrm{W}$ (বা $3\\,\\mathrm{kW}$)।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক)</strong> $60000\\,\\mathrm{J}$ হলো মোট কার্যকর কাজ, ক্ষমতা নয়।<br><strong>খ)</strong> $1500\\,\\mathrm{W}$ সঠিক হিসাবের অর্ধেক মান।<br><strong>গ)</strong> $4000\\,\\mathrm{W}$ হলো পাম্পটির মোট প্রদত্ত ক্ষমতা।<br><br><strong>মনে রাখবে:</strong> $P_{\\text{কার্যকর}} = \\frac{mgh}{t}$।",
        "options": [
            {"text": "ক) $60000\\,\\mathrm{W}$", "is_correct": False},
            {"text": "খ) $1500\\,\\mathrm{W}$", "is_correct": False},
            {"text": "গ) $4000\\,\\mathrm{W}$", "is_correct": False},
            {"text": "ঘ) $3000\\,\\mathrm{W}$", "is_correct": True},
        ]
    },
    {
        "serial": 194,
        "text": "<strong>পূর্বের উদ্দীপকের আলোকে উত্তর দাও:</strong><br>পাম্পটির কর্মদক্ষতা কত?",
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>কার্যকর ক্ষমতা $P_{\\text{কার্যকর}} = 3000\\,\\mathrm{W} = 3\\,\\mathrm{kW}$ এবং মোট প্রদত্ত ক্ষমতা $P_{\\text{মোট}} = 4\\,\\mathrm{kW}$।<br>সুতরাং কর্মদক্ষতা $\\eta = \\frac{P_{\\text{কার্যকর}}}{P_{\\text{মোট}}} \\times 100\\% = \\frac{3}{4} \\times 100\\% = 75\\%$।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>খ)</strong> $25\\%$ হলো অপচয়কৃত ক্ষমতার শতকরা হার।<br><strong>গ)</strong> $80\\%$ সঠিক অনুপাত নয়।<br><strong>ঘ)</strong> $133.33\\%$ কার্যকর ও মোট ক্ষমতার অনুপাত উল্টো করলে পাওয়া যায়।<br><br><strong>মনে রাখবে:</strong> $\\eta = \\frac{P_{\\text{কার্যকর}}}{P_{\\text{মোট}}} \\times 100\\%$।",
        "options": [
            {"text": "ক) $75\\%$", "is_correct": True},
            {"text": "খ) $25\\%$", "is_correct": False},
            {"text": "গ) $80\\%$", "is_correct": False},
            {"text": "ঘ) $133.33\\%$", "is_correct": False},
        ]
    },
    {
        "serial": 195,
        "text": "<strong>নিচের উদ্দীপকটি পড়ে ১৯৫ ও ১৯৬ নম্বর প্রশ্নের উত্তর দাও:</strong><br>$2\\,\\mathrm{kg}$ ভরের একটি বস্তুকে ভূমি থেকে $40\\,\\mathrm{m}$ উঁচু থেকে ছেড়ে দেওয়া হলো। ($g = 10\\,\\mathrm{m\\,s^{-2}}$)<br><br>বস্তুটির প্রাথমিক বিভব শক্তি কত?",
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>প্রাথমিক বিভব শক্তি $E_p = mgh = 2 \\times 10 \\times 40 = 800\\,\\mathrm{J}$।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক)</strong> $80\\,\\mathrm{J}$-এ একটি শূন্য কম।<br><strong>গ)</strong> $400\\,\\mathrm{J}$ সঠিক মানের অর্ধেক।<br><strong>ঘ)</strong> $1600\\,\\mathrm{J}$ সঠিক মানের দ্বিগুণ।<br><br><strong>মনে রাখবে:</strong> $E_p = mgh$।",
        "options": [
            {"text": "ক) $80\\,\\mathrm{J}$", "is_correct": False},
            {"text": "খ) $800\\,\\mathrm{J}$", "is_correct": True},
            {"text": "গ) $400\\,\\mathrm{J}$", "is_correct": False},
            {"text": "ঘ) $1600\\,\\mathrm{J}$", "is_correct": False},
        ]
    },
    {
        "serial": 196,
        "text": "<strong>পূর্বের উদ্দীপকের আলোকে উত্তর দাও:</strong><br>ভূমি থেকে $10\\,\\mathrm{m}$ উচ্চতায় পৌঁছালে (বায়ুর বাধা উপেক্ষা করলে) বস্তুটির গতিশক্তি ও বিভব শক্তির অনুপাত ($E_k : E_p$) কত হবে?",
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>$10\\,\\mathrm{m}$ উচ্চতায় বিভব শক্তি $E_p = 2 \\times 10 \\times 10 = 200\\,\\mathrm{J}$।<br>মোট যান্ত্রিক শক্তি $800\\,\\mathrm{J}$ ধ্রুবক থাকায় গতিশক্তি $E_k = 800 - 200 = 600\\,\\mathrm{J}$।<br>অতএব, $E_k : E_p = 600 : 200 = 3 : 1$।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক)</strong> $1 : 3$ হলো $E_p : E_k$; কিন্তু প্রশ্নে $E_k : E_p$ চাওয়া হয়েছে।<br><strong>খ)</strong> $1 : 1$ হয় $20\\,\\mathrm{m}$ উচ্চতায়।<br><strong>ঘ)</strong> $4 : 1$ সঠিক অনুপাত নয়।<br><br><strong>মনে রাখবে:</strong> প্রশ্নে যে অনুপাত ($E_k : E_p$ নাকি $E_p : E_k$) চাওয়া হয়েছে, ক্রম ঠিক রেখে তা লিখতে হবে।",
        "options": [
            {"text": "ক) $1 : 3$", "is_correct": False},
            {"text": "খ) $1 : 1$", "is_correct": False},
            {"text": "গ) $3 : 1$", "is_correct": True},
            {"text": "ঘ) $4 : 1$", "is_correct": False},
        ]
    },
    {
        "serial": 197,
        "text": "<strong>নিচের উদ্দীপকটি পড়ে ১৯৭ ও ১৯৮ নম্বর প্রশ্নের উত্তর দাও:</strong><br>একটি গাড়ি অনুভূমিক পথে $15\\,\\mathrm{m\\,s^{-1}}$ সমবেগে চলছে। ইঞ্জিন কর্তৃক প্রযুক্ত বল $600\\,\\mathrm{N}$।<br><br>ইঞ্জিনের কার্যকর ক্ষমতা কত?",
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>বল ও বেগ একই দিকে হওয়ায় ক্ষমতা $P = Fv = 600 \\times 15 = 9000\\,\\mathrm{W}$ (বা $9\\,\\mathrm{kW}$)।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক)</strong> $40\\,\\mathrm{W}$ হলো $\\frac{600}{15}$, যা ক্ষমতার সূত্র নয়।<br><strong>খ)</strong> $600\\,\\mathrm{W}$ হলো বলের সংখ্যামানকে ক্ষমতা হিসেবে ধরে নেওয়া।<br><strong>গ)</strong> $4500\\,\\mathrm{W}$ সঠিক মানের অর্ধেক।<br><br><strong>মনে রাখবে:</strong> বল ও বেগ একই দিকে হলে ক্ষমতা <strong>$P = Fv$</strong>।",
        "options": [
            {"text": "ক) $40\\,\\mathrm{W}$", "is_correct": False},
            {"text": "খ) $600\\,\\mathrm{W}$", "is_correct": False},
            {"text": "গ) $4500\\,\\mathrm{W}$", "is_correct": False},
            {"text": "ঘ) $9000\\,\\mathrm{W}$", "is_correct": True},
        ]
    },
    {
        "serial": 198,
        "text": "<strong>পূর্বের উদ্দীপকের আলোকে উত্তর দাও:</strong><br>গাড়িটি এই ক্ষমতা নিয়ে $2\\,\\mathrm{min}$ চললে মোট কত কাজ সম্পন্ন করবে?",
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>সময় $t = 2\\,\\mathrm{min} = 2 \\times 60 = 120\\,\\mathrm{s}$। ক্ষমতা $P = 9000\\,\\mathrm{W}$।<br>সুতরাং মোট কৃতকাজ $W = Pt = 9000 \\times 120 = 1080000\\,\\mathrm{J}$ (বা $1.08 \\times 10^6\\,\\mathrm{J}$)।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>খ)</strong> $18000\\,\\mathrm{J}$ হলো $2\\,\\mathrm{s}$-এ সম্পন্ন কাজ।<br><strong>গ)</strong> $540000\\,\\mathrm{J}$ হলো $1\\,\\mathrm{min}$-এ সম্পন্ন কাজ।<br><strong>ঘ)</strong> $108000\\,\\mathrm{J}$ সঠিক মানের দশ ভাগের এক ভাগ।<br><br><strong>মনে রাখবে:</strong> মিনিটকে অবশ্যই সেকেন্ডে ($\\times 60$) রূপান্তর করতে হবে।",
        "options": [
            {"text": "ক) $1080000\\,\\mathrm{J}$", "is_correct": True},
            {"text": "খ) $18000\\,\\mathrm{J}$", "is_correct": False},
            {"text": "গ) $540000\\,\\mathrm{J}$", "is_correct": False},
            {"text": "ঘ) $108000\\,\\mathrm{J}$", "is_correct": False},
        ]
    },
    {
        "serial": 199,
        "text": "<strong>নিচের উদ্দীপকটি পড়ে ১৯৯ ও ২০০ নম্বর প্রশ্নের উত্তর দাও:</strong><br>$10\\,\\mathrm{kg}$ ভরের একটি বস্তুর গতিশক্তি $500\\,\\mathrm{J}$।<br><br>বস্তুটির বেগ কত?",
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>গতিশক্তি $E_k = \\frac{1}{2}mv^2$।<br>অর্থাৎ, $500 = \\frac{1}{2} \\times 10 \\times v^2 = 5v^2$।<br>সুতরাং, $v^2 = 100$ এবং $v = 10\\,\\mathrm{m\\,s^{-1}}$।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক)</strong> $5\\,\\mathrm{m\\,s^{-1}}$ হলে গতিশক্তি হতো $125\\,\\mathrm{J}$।<br><strong>গ)</strong> $20\\,\\mathrm{m\\,s^{-1}}$ হলে গতিশক্তি হতো $2000\\,\\mathrm{J}$।<br><strong>ঘ)</strong> $100$ হলো $v^2$-এর সংখ্যামান; বেগের মান নয়।<br><br><strong>মনে রাখবে:</strong> $v = \\sqrt{\\frac{2E_k}{m}}$।",
        "options": [
            {"text": "ক) $5\\,\\mathrm{m\\,s^{-1}}$", "is_correct": False},
            {"text": "খ) $10\\,\\mathrm{m\\,s^{-1}}$", "is_correct": True},
            {"text": "গ) $20\\,\\mathrm{m\\,s^{-1}}$", "is_correct": False},
            {"text": "ঘ) $100\\,\\mathrm{m\\,s^{-1}}$", "is_correct": False},
        ]
    },
    {
        "serial": 200,
        "text": "<strong>পূর্বের উদ্দীপকের আলোকে উত্তর দাও:</strong><br>বস্তুটির ভরবেগ কত?",
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>ভর $m = 10\\,\\mathrm{kg}$ এবং বেগ $v = 10\\,\\mathrm{m\\,s^{-1}}$।<br>সুতরাং ভরবেগ $p = mv = 10 \\times 10 = 100\\,\\mathrm{kg\\,m\\,s^{-1}}$।<br>অথবা, $p = \\sqrt{2mE_k} = \\sqrt{2 \\times 10 \\times 500} = 100\\,\\mathrm{kg\\,m\\,s^{-1}}$।<br><br><strong>কেন অন্যগুলো ভুল:</strong><br><strong>ক)</strong> $50\\,\\mathrm{kg\\,m\\,s^{-1}}$ সঠিক মানের অর্ধেক।<br><strong>খ)</strong> $20\\,\\mathrm{kg\\,m\\,s^{-1}}$ হলো ভর ও বেগের সংখ্যামান যোগ করলে পাওয়া যায়, যা ভরবেগের সূত্র নয়।<br><strong>ঘ)</strong> $500$ হলো গতিশক্তির সংখ্যামান, ভরবেগ নয়।<br><br><strong>মনে রাখবে:</strong> ভরবেগ $p = mv$ অথবা $p = \\sqrt{2mE_k}$।",
        "options": [
            {"text": "ক) $50\\,\\mathrm{kg\\,m\\,s^{-1}}$", "is_correct": False},
            {"text": "খ) $20\\,\\mathrm{kg\\,m\\,s^{-1}}$", "is_correct": False},
            {"text": "গ) $100\\,\\mathrm{kg\\,m\\,s^{-1}}$", "is_correct": True},
            {"text": "ঘ) $500\\,\\mathrm{kg\\,m\\,s^{-1}}$", "is_correct": False},
        ]
    },
]


# ============================================================
# VALIDATION — BEFORE DATABASE WRITE
# ============================================================

expected_serials = set(range(186, 201))
actual_serial_list = [item["serial"] for item in batch_6_mcqs]
actual_serials = set(actual_serial_list)

# মোট প্রশ্নসংখ্যা যাচাই
if len(batch_6_mcqs) != 15:
    raise ValueError(
        f"Question count validation failed. Expected 15, got {len(batch_6_mcqs)}"
    )

# Duplicate serial যাচাই
if len(actual_serial_list) != len(actual_serials):
    raise ValueError(f"Duplicate serials detected: {actual_serial_list}")

# Serial range যাচাই
if actual_serials != expected_serials:
    raise ValueError(
        f"Serial validation failed. Expected {expected_serials}, got {actual_serials}"
    )

# প্রতিটি প্রশ্নের গঠন ও অপশন যাচাই
for data in batch_6_mcqs:

    if not isinstance(data.get("text"), str) or not data["text"].strip():
        raise ValueError(
            f"Empty or invalid question text at serial {data['serial']}"
        )

    if not isinstance(data.get("explanation"), str) or not data["explanation"].strip():
        raise ValueError(
            f"Empty or invalid explanation at serial {data['serial']}"
        )

    options = data.get("options")

    if not isinstance(options, list) or len(options) != 4:
        raise ValueError(
            f"Serial {data['serial']} must have exactly 4 options."
        )

    correct_count = sum(
        1 for opt in options if opt.get("is_correct") is True
    )

    if correct_count != 1:
        raise ValueError(
            f"Serial {data['serial']} must have exactly 1 correct option; "
            f"found {correct_count}."
        )

    for index, opt in enumerate(options, start=1):

        if not isinstance(opt.get("text"), str) or not opt["text"].strip():
            raise ValueError(
                f"Empty or invalid option text at serial {data['serial']}, "
                f"option {index}."
            )

        if not isinstance(opt.get("is_correct"), bool):
            raise ValueError(
                f"Invalid is_correct value at serial {data['serial']}, "
                f"option {index}."
            )


# ============================================================
# DATABASE INSERT / UPDATE LOOP (TRANSACTION ATOMIC)
# ============================================================

with transaction.atomic():

    target_chapter = Chapter.objects.get(id=4)

    # নির্দিষ্ট শিরোনামের Quiz নির্বাচন বা তৈরি
    quiz_instance, quiz_created = Quiz.objects.get_or_create(
        chapter=target_chapter,
        title=QUIZ_TITLE,
        defaults={
            "description": QUIZ_DESCRIPTION
        }
    )

    for data in batch_6_mcqs:

        question_obj, created = Question.objects.update_or_create(
            quiz=quiz_instance,
            serial_number=data["serial"],
            defaults={
                "text": data["text"],
                "question_type": "mcq",
                "explanation": data["explanation"],
                "order_number": data["serial"],
                "loop_serial": data["serial"],
            }
        )

        # পুরোনো অপশন সরিয়ে নতুন অপশন সংরক্ষণ
        Option.objects.filter(question=question_obj).delete()

        for opt in data["options"]:
            Option.objects.create(
                question=question_obj,
                text=opt["text"],
                is_correct=opt["is_correct"]
            )

        print(
            f"Chapter 4 MCQ Batch 6 — Serial {data['serial']} — "
            f"{'Created' if created else 'Updated'} successfully."
        )


print("\n================================================")
print("Physics Chapter 4 — MCQ Batch 6 (Serial 186–200)")
print("Total Questions: 15")
print("Validation: Passed")
print("Inserted / Updated Cleanly!")
print("================================================")
