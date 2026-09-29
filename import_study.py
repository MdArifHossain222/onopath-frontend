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
# ভৌত রাশি ও পরিমাপ — MASTER LESSON DATA (Fully Optimized & Detailed Math)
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

<strong>গুরুত্বপূর্ণ SI Prefix (উপসর্গ ও মান):</strong><br>
• Tera (টেরা) \(\rightarrow T = 10^{12}\)<br>
• Giga (গিগা) \(\rightarrow G = 10^9\)<br>
• Mega (মেগা) \(\rightarrow M = 10^6\)<br>
• Kilo (কিলো) \(\rightarrow k = 10^3\)<br>
• Centi (সেন্টি) \(\rightarrow c = 10^{-2}\)<br>
• Milli (মিলি) \(\rightarrow m = 10^{-3}\)<br>
• Micro (মাইক্রো) \(\rightarrow \mu = 10^{-6}\)<br>
• Nano (ন্যানো) \(\rightarrow n = 10^{-9}\)<br>
• Pico (পিকো) \(\rightarrow p = 10^{-12}\)
"""
    },
    {
        "order": 5,
        "title": "টপিক ৫: মাত্রা ও মাত্রিক সূত্র",
        "content": r"""
<strong>মাত্রা (Dimension):</strong> কোনো লব্ধ রাশিতে মৌলিক রাশিগুলো কোন কোন ঘাতে আছে, সেটিই ঐ রাশির মাত্রা。<br><br>
<strong>মূল প্রতীক:</strong> ভর \([M]\), দৈর্ঘ্য \([L]\), সময় \([T]\)।<br>
<strong>গুরুত্বপূর্ণ মাত্রিক সূত্র:</strong><br>
• বেগ: \([v] = [LT^{-1}]\)<br>
• ত্বরণ: \([a] = [LT^{-2}]\)<br>
• বল: \([F] = [MLT^{-2}]\)<br>
• কাজ/শক্তি: \([W] = [ML^2T^{-2}]\)<br>
• চাপ: \([P] = [ML^{-1}T^{-2}]\)
"""
    },
    {
        "order": 6,
        "title": "টপিক ৬: এককের সংকেত ও পরিমাপের মৌলিক নিয়ম",
        "content": r"""
<strong>Unit Symbol-এর গুরুত্বপূর্ণ নিয়ম:</strong><br>
* এককের সংকেতের শেষে full stop দেওয়া হয় না。<br>
* এককের সংকেত plural করা হয় না (যেমন \(5\,\mathrm{kg}\), \(5\,\mathrm{kgs}\) নয়)।<br>
* সংখ্যামান ও unit-এর মাঝে space রাখা হয়: \(5\,\mathrm{m}\), \(20\,\mathrm{kg}\)。
"""
    },
    {
        "order": 7,
        "title": "টপিক ৭: পরিমাপের যন্ত্র ও Least Count",
        "content": r"""
<strong>মূল ধারণা:</strong> কোনো যন্ত্রের সবচেয়ে ছোট যে মান নির্ভরযোগ্যভাবে পড়া যায়, তাকে তার <strong>Least Count (লঘিষ্ঠ ধ্রুবক)</strong> বলা হয়।<br>
• মিটার স্কেল, ভার্নিয়ার ক্যালিপার্স, স্ক্রু গজ ইত্যাদি বিভিন্ন কাজের জন্য ব্যবহার করা হয়।<br>
• Least Count যত ছোট, যন্ত্রের সূক্ষ্মতা তত বেশি।
"""
    },
    {
        "order": 8,
        "title": "টপিক ৮: Accuracy, Precision ও Uncertainty",
        "content": r"""
* <strong>Accuracy (সঠিকতা):</strong> পরিমাপিত মান প্রকৃত মানের কতটা কাছাকাছি।<br>
* <strong>Precision (সুকুমারতা/নির্ভুলতা):</strong> একই রাশি বারবার মাপলে মানগুলোর পারস্পরিক সামঞ্জস্য।<br>
* <strong>Uncertainty (অনিশ্চয়তা):</strong> বাস্তব পরিমাপে সর্বদা কিছু না কিছু অনিশ্চয়তা থাকে।
"""
    },
    {
        "order": 9,
        "title": "টপিক ৯: ভার্নিয়ার ক্যালিপার্স (সূত্র, চলক ও বিস্তারিত ম্যাথ)",
        "content": r"""
<strong>১. মূল সূত্রাবলি ও চলকের ব্যাখ্যা:</strong><br>
* \(VC = 1\,\mathrm{MSD} - 1\,\mathrm{VSD} = \frac{1\,\mathrm{MSD}}{n}\)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(VC\) = ভার্নিয়ার ধ্রুবক (Vernier Constant)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(1\,\mathrm{MSD}\) = মূল স্কেলের ক্ষুদ্রতম ১ ভাগের দৈর্ঘ্য (Main Scale Division)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(1\,\mathrm{VSD}\) = ভার্নিয়ার স্কেলের ১ ভাগের দৈর্ঘ্য (Vernier Scale Division)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(n\) = ভার্নিয়ার স্কেলের মোট ভাগ সংখ্যা<br><br>
* \(VR = n_{\text{div}} \times VC\)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(VR\) = ভার্নিয়ার পাঠ (Vernier Reading)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(n_{\text{div}}\) = ভার্নিয়ার সমপাতন (কোন দাগটি মিলেছে)<br><br>
* \(OR = MSR + VR\)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(OR\) = পরিমাপকৃত বা প্রত্যক্ষ পাঠ (Observed Reading)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(MSR\) = মূল স্কেল পাঠ বা প্রধান স্কেল পাঠ (Main Scale Reading)<br><br>
* \(\text{Correct Reading} = OR + \text{Zero Correction}\)<br><br>

<strong>২. বোর্ড স্ট্যান্ডার্ড ম্যাথ ও ধাপে ধাপে বিশ্লেষণ:</strong><br>
<em>প্রশ্ন:</em> কোনো ভার্নিয়ার ক্যালিপার্সের প্রধান স্কেলের ক্ষুদ্রতম ভাগ \(1\,\mathrm{mm}\) এবং ভার্নিয়ার স্কেলের \(10\)টি ভাগ প্রধান স্কেলের \(9\)টি ভাগের সমান। বস্তুটির মূল স্কেল পাঠ \(2.5\,\mathrm{cm}\) এবং ভার্নিয়ার সমপাতন \(6\) পাওয়া গেল। শূন্য ত্রুটি ধনাত্মক \(+0.02\,\mathrm{cm}\) হলে প্রকৃত দৈর্ঘ্য কত?<br><br>
<em>বিশ্লেষণ ও সমাধান:</em><br>
* **ধাপ ১ ($VC$ নির্ণয়):** এখানে মূল স্কেলের ক্ষুদ্রতম ভাগ \(1\,\mathrm{mm} = 0.1\,\mathrm{cm}\), তাই \(1\,\mathrm{MSD} = 0.1\,\mathrm{cm}\)। ভার্নিয়ার ঘরের সংখ্যা \(n = 10\)। সুতরাং সূত্র অনুযায়ী, \(VC = \frac{0.1}{10} = 0.01\,\mathrm{cm}\)।<br>
* **ধাপ ২ ($VR$ নির্ণয়):** প্রশ্নে ভার্নিয়ার সমপাতন \(n_{\text{div}} = 6\) দেওয়া আছে। অতএব, ভার্নিয়ার পাঠ \(VR = 6 \times 0.01 = 0.06\,\mathrm{cm}\)।<br>
* **ধাপ ৩ ($OR$ নির্ণয়):** মূল স্কেল পাঠ \(MSR = 2.5\,\mathrm{cm}\)। তাহলে প্রত্যক্ষ পাঠ \(OR = 2.5 + 0.06 = 2.56\,\mathrm{cm}\)।<br>
* **ধাপ ৪ (প্রকৃত মান নির্ণয়):** শূন্য ত্রুটি \(+0.02\,\mathrm{cm}\) হওয়ায় শূন্য ত্রুটির সংশোধন বা \(\text{Zero Correction} = -0.02\,\mathrm{cm}\)।<br>
* সুতরাং, \(\text{Correct Reading} = 2.56 + (-0.02) = 2.54\,\mathrm{cm}\) (উত্তর)।
"""
    },
    {
        "order": 10,
        "title": "টপিক ১০: স্ক্রু গজ (সূত্র, চলক ও বিস্তারিত ম্যাথ)",
        "content": r"""
<strong>১. মূল সূত্রাবলি ও চলকের ব্যাখ্যা:</strong><br>
* \(Pitch = \frac{d}{N}\)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(Pitch\) = স্ক্রুর পাক বা রৈখিক দূরত্ব প্রতি ঘূর্ণনে<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(d\) = স্ক্রুটি যত দূরত্ব অতিক্রম করে<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(N\) = ঘূর্ণন সংখ্যা (Total Rotations)<br><br>
* \(LC = \frac{Pitch}{CSD}\)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(LC\) = লঘিষ্ঠ ধ্রুবক বা Least Count<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(CSD\) = বৃত্তাকার স্কেলের মোট ভাগ সংখ্যা (Circular Scale Divisions)<br><br>
* \(OR = PSR + (CSR \times LC)\)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(OR\) = পরিমাপকৃত পাঠ<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(PSR\) = প্রধান স্কেল পাঠ (Pitch Scale Reading)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(CSR\) = বৃত্তাকার স্কেল পাঠ বা সমপাতন (Circular Scale Reading)<br><br>

<strong>২. বোর্ড স্ট্যান্ডার্ড ম্যাথ ও ধাপে ধাপে বিশ্লেষণ:</strong><br>
<em>প্রশ্ন:</em> একটি স্ক্রু গজের পিচ \(0.5\,\mathrm{mm}\) এবং বৃত্তাকার স্কেলের ভাগসংখ্যা \(100\)। কোনো তারের ব্যাস মাপার সময় প্রধান স্কেল পাঠ \(2\,\mathrm{mm}\) এবং বৃত্তাকার স্কেল পাঠ \(45\) পাওয়া গেল। তারের ব্যাস কত?<br><br>
<em>বিশ্লেষণ ও সমাধান:</em><br>
* **ধাপ ১ ($LC$ বের করা):** পিচ \(Pitch = 0.5\,\mathrm{mm}\) এবং বৃত্তাকার স্কেলের ভাগ \(CSD = 100\)। সুতরাং, লঘিষ্ঠ ধ্রুবক \(LC = \frac{0.5}{100} = 0.005\,\mathrm{mm}\)।<br>
* **ধাপ ২ (পাঠ হিসাব):** প্রধান স্কেল পাঠ দেওয়া আছে \(PSR = 2\,\mathrm{mm}\) এবং বৃত্তাকার স্কেল পাঠ বা সমপাতন \(CSR = 45\)।<br>
* **ধাপ ৩ (চূড়ান্ত মান):** সূত্র \(OR = PSR + (CSR \times LC)\) অনুযায়ী, \(OR = 2 + (45 \times 0.005) = 2 + 0.225 = 2.225\,\mathrm{mm}\) (উত্তর)।
"""
    },
    {
        "order": 11,
        "title": "টপিক ১১: পরিমাপের ত্রুটি (সূত্র, চলক ও বিস্তারিত ম্যাথ)",
        "content": r"""
<strong>১. সূত্রাবলি ও চলকের ব্যাখ্যা:</strong><br>
* \(\Delta x = |x_m - x|\)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(\Delta x\) = পরম ত্রুটি (Absolute Error)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(x_m\) = পরীক্ষামূলক বা পরিমাপকৃত মান (Measured Value)<br>
  &nbsp;&nbsp;&nbsp;&nbsp;- \(x\) = প্রকৃত মান বা আদর্শ মান (True Value)<br><br>
* \(\text{Percentage Error} = \frac{\Delta x}{x} \times 100\%\)<br><br>

<strong>২. বোর্ড স্ট্যান্ডার্ড ম্যাথ ও ধাপে ধাপে বিশ্লেষণ:</strong><br>
<em>প্রশ্ন:</em> একটি দণ্ডের প্রকৃত দৈর্ঘ্য \(5.0\,\mathrm{m}\) হলেও পরীক্ষামূলকভাবে মেপে পাওয়া গেল \(5.02\,\mathrm{m}\)। পরম ত্রুটি ও শতকরা ত্রুটি কত?<br><br>
<em>বিশ্লেষণ ও সমাধান:</em><br>
* প্রকৃত মান \(x = 5.0\) এবং পরিমাপকৃত মান \(x_m = 5.02\)।<br>
* পরম ত্রুটি \(\Delta x = |5.02 - 5.0| = 0.02\,\mathrm{m}\)।<br>
* শতকরা ত্রুটি = \(\frac{0.02}{5.0} \times 100\% = 0.4\%\) (উত্তর)।
"""
    },
    {
        "order": 12,
        "title": "টপিক ১২: ত্রুটির সমন্বয় — যোগ, বিয়োগ, গুণ, ভাগ ও ঘাত",
        "content": r"""
<strong>১. নিয়মাবলি ও সূত্র:</strong><br>
* <strong>যোগ/বিয়োগ:</strong> \(z = x \pm y\) হলে সর্বোচ্চ পরম ত্রুটি: \(\Delta z = \Delta x + \Delta y\)<br>
* <strong>গুণ/ভাগ:</strong> \(z = xy\) বা \(\frac{x}{y}\) হলে আপেক্ষিক ত্রুটি: \(\frac{\Delta z}{z} = \frac{\Delta x}{x} + \frac{\Delta y}{y}\)<br>
* <strong>ঘাতযুক্ত রাশি:</strong> \(y = x^n\) হলে সর্বোচ্চ শতকরা ত্রুটি: \(\frac{\Delta y}{y} \times 100\% = n \times \left(\frac{\Delta x}{x} \times 100\%\right)\)<br><br>

<strong>২. বোর্ড স্ট্যান্ডার্ড ক্রিটিক্যাল ম্যাথ ও বিশ্লেষণ:</strong><br>
<em>প্রশ্ন:</em> গোলকের ব্যাসার্ধ পরিমাপে শতকরা ত্রুটি \(2\%\) হলে, তার আয়তন নির্ণয়ে সর্বোচ্চ শতকরা ত্রুটি কত?<br><br>
<em>বিশ্লেষণ ও সমাধান:</em><br>
* গোলকের আয়তনের সূত্র \(V = \frac{4}{3}\pi r^3\)। এখানে ধ্রুবক অংশ ত্রুটির হিসাবে বাদ যায়।<br>
* ব্যাসার্ধের পাওয়ার বা ঘাত হলো \(3\)। তাই ঘাতের নিয়ম অনুযায়ী আপেক্ষিক বা শতকরা ত্রুটি ৩ গুণ হবে।<br>
* সুতরাং, সর্বোচ্চ শতকরা ত্রুটি = \(3 \times 2\% = 6\%\) (উত্তর)।
"""
    },
    {
        "order": 13,
        "title": "টপিক ১৩: Significant Figures বা তাৎপর্যপূর্ণ অঙ্ক",
        "content": r"""
<strong>Significant Figures:</strong> নির্ভরযোগ্যভাবে জানা অঙ্ক এবং প্রথম অনিশ্চিত অঙ্ককে একত্রে তাৎপর্যপূর্ণ অঙ্ক বলে। এটি পরিমাপের precision প্রকাশ করে।<br>
* মাঝের শূন্য সবসময় Significant।<br>
* শুরুর দিকের শূন্য Significant নয় (যেমন \(0.0045\)-এ sig fig হলো ২)।
"""
    },
    {
        "order": 14,
        "title": "টপিক ১৪: এক নজরে পুরো অধ্যায় — Master Revision Map",
        "content": r"""
<strong>৫–১০ মিনিটের মাস্টার রিভিশন:</strong><br>
Physics → Physical Quantity → Fundamental & Derived → SI & Prefix → Dimension → Measurement & Least Count → Vernier & Screw Gauge → Accuracy, Precision & Error → Significant Figures.<br><br>
<strong>মূল মন্ত্র:</strong> কী মাপব → কোন যন্ত্রে মাপব → কত সূক্ষ্মভাবে মাপব → ত্রুটি কত → ফলাফল প্রকাশ।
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
print("Chapter 2: All Lessons successfully updated with clean LaTeX & Detailed Math!")
print("Total Lessons:", len(study_notes_master_data))
print("============================================================")