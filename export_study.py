import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onopath_backend.settings')
django.setup()

from core.models import Chapter, Lesson

# ============================================================
# টার্গেট চ্যাপ্টার
# ============================================================
target_chapter = Chapter.objects.get(id=2)

# ============================================================
# ভৌত রাশি ও পরিমাপ — MASTER LESSON DATA
# ============================================================

study_notes_master_data = [
    {
        "order": 1,
        "title": "টপিক ১: পদার্থবিজ্ঞান ও এর পরিসর",
        "content": r"""
<strong>এক লাইনে মনে রাখো:</strong><br>
পদার্থবিজ্ঞান হলো পদার্থ, শক্তি এবং তাদের পারস্পরিক ক্রিয়া ও প্রকৃতির নিয়মকে পর্যবেক্ষণ, পরীক্ষা ও যুক্তির মাধ্যমে বোঝার বিজ্ঞান。<br><br>

* <strong>মূল উদ্দেশ্য:</strong> প্রকৃতির নিয়ম জানা, সেগুলো ব্যাখ্যা করা এবং প্রয়োজনে প্রযুক্তি ও মানবকল্যাণে ব্যবহার করা。<br>
* <strong>পরিসর:</strong> গতি, বল, শক্তি, তাপ, শব্দ, আলো, বিদ্যুৎ, চৌম্বকত্ব থেকে শুরু করে পরমাণু, নিউক্লিয়াস ও মহাবিশ্ব পর্যন্ত。<br>
* <strong>বৈজ্ঞানিক পদ্ধতির মূল ধাপ:</strong> পর্যবেক্ষণ → প্রশ্ন/সমস্যা → ধারণা/অনুমান → পরীক্ষা → ফলাফল বিশ্লেষণ → বৈজ্ঞানিক ব্যাখ্যা。<br>
* <strong>মনে রাখো:</strong> পদার্থবিজ্ঞানে শুধু “কী ঘটছে” জানা যথেষ্ট নয়; “কেন” এবং “কীভাবে” ঘটছে সেটাই মূল অনুসন্ধান।
"""
    },
    {
        "order": 2,
        "title": "টপিক ২: ভৌত রাশি ও পরিমাপ",
        "content": r"""
<strong>ভৌত রাশি:</strong> যে রাশি পরিমাপ করা যায় এবং সংখ্যামান ও এককের মাধ্যমে প্রকাশ করা যায়, তাকে ভৌত রাশি বলে。<br><br>

* <strong>মূল সম্পর্ক:</strong>
\[
\text{ভৌত রাশি} = \text{সংখ্যামান} \times \text{একক}
\]
যেমন: \(5\,\mathrm{m}\), এখানে 5 = সংখ্যামান এবং m = একক。<br><br>

* <strong>পরিমাপ কেন প্রয়োজন?</strong> প্রকৃতির কোনো ঘটনা বা বস্তুকে বৈজ্ঞানিকভাবে প্রকাশ ও তুলনা করতে পরিমাপ প্রয়োজন。<br>
* <strong>Golden Rule:</strong> দুটি রাশি তুলনা বা হিসাব করার আগে প্রয়োজন হলে তাদের একই এককে রূপান্তর করো。<br>
* <strong>এককের পরিবর্তন:</strong> একক বড় হলে সংখ্যামান ছোট হয়; একক ছোট হলে সংখ্যামান বড় হয়。<br>
* <strong>উদাহরণ:</strong> \(1\,\mathrm{m}=100\,\mathrm{cm}\)。
"""
    },
    {
        "order": 3,
        "title": "টপিক ৩: মৌলিক ও লব্ধ রাশি",
        "content": r"""
<strong>মৌলিক রাশি:</strong> যেসব রাশি অন্য কোনো রাশির সাহায্যে সংজ্ঞায়িত না হয়ে স্বাধীনভাবে নির্ধারিত, সেগুলো মৌলিক রাশি。<br>
<strong>লব্ধ রাশি:</strong> মৌলিক রাশির সাহায্যে গঠিত রাশিকে লব্ধ রাশি বলে。<br><br>

<strong>৭টি মৌলিক রাশি ও SI একক:</strong><br>
• দৈর্ঘ্য → মিটার \((m)\)<br>
• ভর → কিলোগ্রাম \((kg)\)<br>
• সময় → সেকেন্ড \((s)\)<br>
• তড়িৎ প্রবাহ → অ্যাম্পিয়ার \((A)\)<br>
• তাপমাত্রা → কেলভিন \((K)\)<br>
• পদার্থের পরিমাণ → মোল \((mol)\)<br>
• দীপন তীব্রতা → ক্যান্ডেলা \((cd)\)<br><br>

<strong>লব্ধ রাশির উদাহরণ:</strong><br>
• বেগ: \(v=\frac{s}{t}\)<br>
• ত্বরণ: \(a=\frac{\Delta v}{\Delta t}\)<br>
• বল: \(F=ma\)<br>
• কাজ: \(W=Fs\)<br>
• ঘনত্ব: \(\rho=\frac{m}{V}\)
"""
    },
    {
        "order": 4,
        "title": "টপিক ৪: SI একক, উপসর্গ ও বৈজ্ঞানিক সংকেত",
        "content": r"""
<strong>SI:</strong> আন্তর্জাতিকভাবে স্বীকৃত একক পদ্ধতি। মৌলিক রাশির ৭টি SI একক হলো—\(m, kg, s, A, K, mol, cd\)。<br><br>

<strong>গুরুত্বপূর্ণ SI Prefix:</strong><br>
• kilo \((k) = 10^3\)<br>
• mega \((M) = 10^6\)<br>
• giga \((G) = 10^9\)<br>
• centi \((c) = 10^{-2}\)<br>
• milli \((m) = 10^{-3}\)<br>
• micro \((\mu) = 10^{-6}\)<br>
• nano \((n) = 10^{-9}\)
"""
    },
    {
        "order": 5,
        "title": "টপিক ৫: মাত্রা ও মাত্রিক সূত্র",
        "content": r"""
<strong>মাত্রা (Dimension):</strong> কোনো লব্ধ রাশিতে মৌলিক রাশিগুলো কোন কোন ঘাতে আছে, সেটিই ঐ রাশির মাত্রা。<br><br>
<strong>মূল প্রতীক:</strong> ভর \([M]\), দৈর্ঘ্য \([L]\), সময় \([T]\)।<br>
<strong>গুরুত্বপূর্ণ মাত্রিক সূত্র:</strong><br>
• বেগ: \([v]=[LT^{-1}]\)<br>
• ত্বরণ: \([a]=[LT^{-2}]\)<br>
• বল: \([F]=[MLT^{-2}]\)<br>
• কাজ/শক্তি: \([W]=[ML^2T^{-2}]\)<br>
• চাপ: \([P]=[ML^{-1}T^{-2}]\)
"""
    },
    {
        "order": 6,
        "title": "টপিক ৬: এককের সংকেত ও পরিমাপের মৌলিক নিয়ম",
        "content": r"""
<strong>Unit Symbol-এর গুরুত্বপূর্ণ নিয়ম:</strong><br>
* এককের সংকেতের শেষে full stop দেওয়া হয় না。<br>
* এককের সংকেত plural করা হয় না (যেমন \(5\,kg\), \(5\,kgs\) নয়)।<br>
* সংখ্যামান ও unit-এর মাঝে space রাখা হয়: \(5\,m\), \(20\,kg\)。
"""
    },
    {
        "order": 7,
        "title": "টপিক ৭: পরিমাপের যন্ত্র ও Least Count",
        "content": r"""
<strong>মূল ধারণা:</strong> কোনো যন্ত্রের সবচেয়ে ছোট যে মান নির্ভরযোগ্যভাবে পড়া যায়, তাকে তার <strong>Least Count</strong> বলা হয়।<br>
• মিটার স্কেল, ভার্নিয়ার ক্যালিপার্স, স্ক্রু গজ ইত্যাদি বিভিন্ন কাজের জন্য ব্যবহার করা হয়।<br>
• Least Count যত ছোট, যন্ত্রের সূক্ষ্মতা তত বেশি।
"""
    },
    {
        "order": 8,
        "title": "টপিক ৮: Accuracy, Precision ও Uncertainty",
        "content": r"""
* <strong>Accuracy:</strong> পরিমাপিত মান প্রকৃত মানের কতটা কাছাকাছি।<br>
* <strong>Precision:</strong> একই রাশি বারবার মাপলে মানগুলোর পারস্পরিক সামঞ্জস্য।<br>
* <strong>Uncertainty:</strong> বাস্তব পরিমাপে সর্বদা কিছু না কিছু অনিশ্চয়তা থাকে।
"""
    },
    {
        "order": 9,
        "title": "টপিক ৯: ভার্নিয়ার ক্যালিপার্স",
        "content": r"""
<strong>মূল সূত্রাবলি:</strong><br>
* \(VC = 1\,MSD - 1\,VSD = \frac{1\,MSD}{n}\)<br>
* \(VR = n \text{ (Div)} \times VC\)<br>
* \(\text{Observed Reading (OR)} = MSR + VR\)<br>
* \(\text{Correct Reading} = OR + \text{Zero Correction}\)
"""
    },
    {
        "order": 10,
        "title": "টপিক ১০: স্ক্রু গজ",
        "content": r"""
<strong>মূল সূত্রাবলি:</strong><br>
* \(LC = \frac{\text{Pitch}}{\text{Circular Scale Divisions}}\)<br>
* \(\text{OR} = PSR + (CSR \times LC)\)<br>
* \(\text{Correct Reading} = OR + \text{Zero Correction}\)
"""
    },
    {
        "order": 11,
        "title": "টপিক ১১: পরিমাপের ত্রুটি",
        "content": r"""
* <strong>পরম ত্রুটি:</strong> \(\Delta x = |x_m - x|\)<br>
* <strong>আপেক্ষিক ত্রুটি:</strong> \(\frac{\Delta x}{x}\)<br>
* <strong>শতকরা ত্রুটি:</strong> \(\frac{\Delta x}{x} \times 100\%\)
"""
    },
    {
        "order": 12,
        "title": "টপিক ১২: ত্রুটির সমন্বয় — যোগ, বিয়োগ, গুণ, ভাগ ও ঘাত",
        "content": r"""
* <strong>যোগ বা বিয়োগ:</strong> পরম ত্রুটিগুলো সর্বদা যোগ হয় \((\Delta z = \Delta x + \Delta y)\)।<br>
* <strong>গুণ বা ভাগ:</strong> আপেক্ষিক ত্রুটিগুলো যোগ হয়।<br>
* <strong>ঘাতযুক্ত রাশি:</strong> \(y = x^n\) হলে আপেক্ষিক ত্রুটি \(n\) গুণ হয়।
"""
    },
    {
        "order": 13,
        "title": "টপিক ১৩: Significant Figures বা তাৎপর্যপূর্ণ অঙ্ক",
        "content": r"""
<strong>Significant Figures:</strong> নির্ভরযোগ্যভাবে জানা অঙ্ক এবং প্রথম অনিশ্চিত অঙ্ককে একত্রে তাৎপর্যপূর্ণ অঙ্ক বলে। এটি পরিমাপের precision প্রকাশ করে।
"""
    },
    {
        "order": 14,
        "title": "টপিক ১৪: এক নজরে পুরো অধ্যায় — Master Revision Map",
        "content": r"""
<strong>৫–১০ মিনিটের মাস্টার রিভিশন:</strong><br>
Physics → Physical Quantity → Fundamental & Derived → SI & Prefix → Dimension → Measurement & Least Count → Vernier & Screw Gauge → Accuracy, Precision & Error → Significant Figures.
"""
    }
]

# ============================================================
# DATABASE UPDATE / CREATE (Using Lesson Model)
# ============================================================

for data in study_notes_master_data:
    lesson, created = Lesson.objects.update_or_create(
        chapter=target_chapter,
        order=data["order"],
        defaults={
            "title": data["title"],
            "content": data["content"]
        }
    )
    status = "Created" if created else "Updated"
    print(f"{status}: Lesson {data['order']} - {data['title']}")

print("\n============================================================")
print("Chapter 2: All Lessons successfully updated in Database!")
print("Total Lessons:", len(study_notes_master_data))
print("============================================================")