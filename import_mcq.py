import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onopath_backend.settings')
django.setup()

from core.models import Quiz, Question, Option, Chapter

target_chapter = Chapter.objects.get(id=2)
quiz_instance = Quiz.objects.get(chapter=target_chapter)

# অধ্যায় ২: ভৌত রাশি ও পরিমাপ (প্রশ্ন ৩১ থেকে ৬০)
questions_data = [
    {
        "serial": 31,
        "text": "কোনো রাশির প্রকৃত মান 5.0 cm এবং পরিমাপকৃত মান 5.2 cm হলে, পরম ত্রুটি (Absolute error) কত?",
        "options": [
            {"text": "ক) 0.2 cm", "is_correct": True},
            {"text": "খ) 10.2 cm", "is_correct": False},
            {"text": "গ) 0.02 cm", "is_correct": False},
            {"text": "ঘ) 5.1 cm", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>পরম ত্রুটি = |পরিমাপকৃত মান - প্রকৃত মান| = |5.2 - 5.0| = 0.2 cm।"
    },
    {
        "serial": 32,
        "text": "শতকরা ত্রুটি (Percentage error) নির্ণয়ের সঠিক সূত্র কোনটি?",
        "options": [
            {"text": "ক) \\(\\frac{\\text{প্রকৃত মান}}{\\text{পরম ত্রুটি}} \\times 100\\%\\)", "is_correct": False},
            {"text": "খ) \\(\\frac{\\text{পরম ত্রুটি}}{\\text{প্রকৃত মান}} \\times 100\\%\\)", "is_correct": True},
            {"text": "গ) \\(\\text{পরম ত্রুটি} \\times \\text{প্রকৃত মান} \\times 100\\%\\)", "is_correct": False},
            {"text": "ঘ) \\(\\frac{\\text{পরিমাপকৃত মান}}{\\text{ত্রুটি}} \\times 10\\%\\)", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>শতকরা ত্রুটি = \\(\\left(\\frac{\\text{পরম ত্রুটি}}{\\text{প্রকৃত মান}}\\right) \\times 100\\%\\)"
    },
    {
        "serial": 33,
        "text": "সংখ্যা \\(0.00450\\)-এ সার্থক অঙ্কের (Significant figures) সংখ্যা কয়টি?",
        "options": [
            {"text": "ক) ৫টি", "is_correct": False},
            {"text": "খ) ২টি", "is_correct": False},
            {"text": "গ) ৩টি", "is_correct": True},
            {"text": "ঘ) ৪টি", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>দশমিক বিন্দুর পরের এবং প্রথম অশূন্য অঙ্কের (এখানে 4) আগের শূন্যগুলো সার্থক অঙ্ক নয়। তবে শেষের শূন্য সার্থক। তাই এখানে সার্থক অঙ্ক হলো 4, 5 এবং 0 অর্থাৎ মোট **৩টি**।"
    },
    {
        "serial": 34,
        "text": "সংখ্যা \\(3.050 \\times 10^4\\)-এ সার্থক অঙ্ক কয়টি?",
        "options": [
            {"text": "ক) ১টি", "is_correct": False},
            {"text": "খ) ২টি", "is_correct": False},
            {"text": "গ) ৩টি", "is_correct": False},
            {"text": "ঘ) ৪টি", "is_correct": True}
        ],
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>দুইটি অশূন্য অঙ্কের মাঝখানের শূন্য এবং দশমাংশের সর্বডানের শূন্য সার্থক অঙ্ক। এখানে 3, 0, 5 ও 0—সব মিলিয়ে মোট **৪টি** সার্থক অঙ্ক রয়েছে।"
    },
    {
        "serial": 35,
        "text": "কোনো সংখ্যাকে \\(M \\times 10^n\\) আকারে প্রকাশ করার শর্তে 'M'-এর মান কত হতে হবে?",
        "options": [
            {"text": "ক) \\(1 \\le M < 10\\)", "is_correct": True},
            {"text": "খ) \\(0 < M \\le 100\\)", "is_correct": False},
            {"text": "গ) \\(-10 < M < 10\\)", "is_correct": False},
            {"text": "ঘ) \\(M > 10\\)", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>বৈজ্ঞানিক বা আদর্শ রূপের শর্তানুযায়ী \\(M\\)-এর মান ১ বা তার বেশি কিন্তু ১০ থেকে ছোট হতে হবে (অর্থাৎ \\(1 \\le M < 10\\)) এবং \\(n\\) একটি পূর্ণসংখ্যা।"
    },
    {
        "serial": 36,
        "text": "\\(0.000056\\)-এর বৈজ্ঞানিক বা আদর্শ রূপ নিচের কোনটি?",
        "options": [
            {"text": "ক) \\(56 \\times 10^{-6}\\)", "is_correct": False},
            {"text": "খ) \\(5.6 \\times 10^{-5}\\)", "is_correct": True},
            {"text": "গ) \\(0.56 \\times 10^{-4}\\)", "is_correct": False},
            {"text": "ঘ) \\(5.6 \\times 10^{5}\\)", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>দশমিক বিন্দুকে ৫ ঘর ডানে সরালে \\(5.6 \\times 10^{-5}\\) পাওয়া যায়।"
    },
    {
        "serial": 37,
        "text": "\\(4500000\\)-কে বৈজ্ঞানিক আকারে প্রকাশ করলে নিচের কোনটি হবে?",
        "options": [
            {"text": "ক) \\(45 \\times 10^5\\)", "is_correct": False},
            {"text": "খ) \\(4.5 \\times 10^5\\)", "is_correct": False},
            {"text": "গ) \\(4.5 \\times 10^6\\)", "is_correct": True},
            {"text": "ঘ) \\(0.45 \\times 10^7\\)", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>\\(4.5 \\times 10^6\\) হলো এর সঠিক বৈজ্ঞানিক রূপ।"
    },
    {
        "serial": 38,
        "text": "পরিমাপের ক্ষেত্রে ত্রুটি ঘটার প্রধান কারণ কোনটি?",
        "options": [
            {"text": "ক) শুধু যন্ত্রের অনুপযুক্ততা", "is_correct": False},
            {"text": "খ) পরীক্ষকের দৃষ্টিশক্তি দুর্বল হওয়া", "is_correct": False},
            {"text": "গ) প্রাকৃতিক দুর্যোগ", "is_correct": False},
            {"text": "ঘ) যন্ত্রের ত্রুটি, পরিবেশগত প্রভাব ও পরীক্ষকের অসাবধানতা", "is_correct": True}
        ],
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>যন্ত্রের ত্রুটি, পরিবেশের প্রভাব (যেমন তাপমাত্রা পরিবর্তন) এবং পরীক্ষকের ব্যক্তিগত অসাবধানতার কারণে পরিমাপে ত্রুটি ঘটে।"
    },
    {
        "serial": 39,
        "text": "সংখ্যা \\(5000\\)-এ যদি সার্থক অঙ্ক ৩টি বোঝাতে হয়, তবে এটিকে কীভাবে লিখতে হবে?",
        "options": [
            {"text": "ক) \\(5.00 \\times 10^3\\)", "is_correct": True},
            {"text": "খ) \\(50 \\times 10^2\\)", "is_correct": False},
            {"text": "গ) \\(5000\\)", "is_correct": False},
            {"text": "ঘ) \\(0.500 \\times 10^4\\)", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>স্পষ্টভাবে সার্থক অঙ্ক বোঝাতে একে বৈজ্ঞানিক রূপ \\(5.00 \\times 10^3\\)-এ লিখতে হবে, যেখানে ৩টি সার্থক অঙ্ক স্পষ্ট।"
    },
    {
        "serial": 40,
        "text": "দুটি রাশির গুণফল বা ভাগের ক্ষেত্রে চূড়ান্ত ফলাফলে সার্থক অঙ্কের সংখ্যা কয়টি রাখা উচিত?",
        "options": [
            {"text": "ক) সর্বোচ্চ সার্থক অঙ্ক বিশিষ্ট রাশির সমান", "is_correct": False},
            {"text": "খ) সর্বনিম্ন সার্থক অঙ্ক বিশিষ্ট রাশির সমান", "is_correct": True},
            {"text": "গ) সবসময় নির্দিষ্ট ৫টি", "is_correct": False},
            {"text": "ঘ) সার্থক অঙ্কের কোনো নিয়মের প্রয়োজন নেই", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>গুণ বা ভাগের সময় যে রাশিতে সর্বনিম্ন সার্থক অঙ্ক থাকে, চূড়ান্ত ফলাফলেও ঠিক সেই কয়টি সার্থক অঙ্ক রাখতে হয়।"
    },
    {
        "serial": 41,
        "text": "একটি আয়তাকার বস্তুর দৈর্ঘ্য \\(5.2 \\text{ cm}\\) এবং প্রস্থ \\(3.1 \\text{ cm}\\) পরিমাপ করা হলো। ক্ষেত্রফলের গণনায় কতটি সার্থক অঙ্ক থাকা উচিত?",
        "options": [
            {"text": "ক) ১টি", "is_correct": False},
            {"text": "খ) ৩টি", "is_correct": False},
            {"text": "গ) ২টি", "is_correct": True},
            {"text": "ঘ) ৪টি", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>এখানে দৈর্ঘ্য ও প্রস্থ উভয়েরই সার্থক অঙ্ক ২টি (5.2 এবং 3.1)। তাই গুণফলের ক্ষেত্রফলেও সার্থক অঙ্ক **২টি** হওয়া উচিত।"
    },
    {
        "serial": 42,
        "text": "দৈর্ঘ্য পরিমাপের ক্ষেত্রে স্লাইড ক্যালিপার্সের সাহায্যে সর্বোচ্চ কত নিখুঁত মান পাওয়া সম্ভব?",
        "options": [
            {"text": "ক) 1.0 cm", "is_correct": False},
            {"text": "খ) 0.1 cm", "is_correct": False},
            {"text": "গ) 0.001 cm", "is_correct": False},
            {"text": "ঘ) 0.01 cm", "is_correct": True}
        ],
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>সাধারণ স্লাইড ক্যালিপার্সের লঘিষ্ঠ ধ্রুবক \\(0.01 \\text{ cm}\\) বা \\(0.1 \\text{ mm}\\) হওয়ায় এটি এই মাত্রার নিখুঁত মান দিতে পারে।"
    },
    {
        "serial": 43,
        "text": "যাদৃচ্ছিক ত্রুটি (Random error) দূর করার সবচেয়ে কার্যকর উপায় কোনটি?",
        "options": [
            {"text": "ক) বারবার পরিমাপ নিয়ে গড় মান নির্ণয় করা", "is_correct": True},
            {"text": "খ) যন্ত্র পরিবর্তন করা", "is_correct": False},
            {"text": "গ) তাপমাত্রা বাড়ানো", "is_correct": False},
            {"text": "ঘ) একবার নিখুঁতভাবে মাপা", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>যাদৃচ্ছিক বা অনির্দিষ্ট ত্রুটি কমাতে একই পরিমাপ বারবার নিয়ে সেগুলোর **গড় মান (Average value)** বের করতে হয়।"
    },
    {
        "serial": 44,
        "text": "সংখ্যা \\(10.050\\)-এ সার্থক অঙ্কের সংখ্যা কত?",
        "options": [
            {"text": "ক) ৩টি", "is_correct": False},
            {"text": "খ) ৫টি", "is_correct": True},
            {"text": "গ) ৪টি", "is_correct": False},
            {"text": "ঘ) ২টি", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>দুইটি অশূন্য অঙ্কের মাঝখানের শূন্য এবং দশমিকের পরের শেষ শূন্য—সবগুলোই সার্থক। এখানে সার্থক অঙ্ক হলো 1, 0, 0, 5 এবং 0 অর্থাৎ মোট **৫টি**।"
    },
    {
        "serial": 45,
        "text": "পরিমাপের ক্ষেত্রে ত্রুটি সম্পর্কিত নিচের কোন বক্তব্যটি সঠিক?<br>i. শূন্য ত্রুটি একটি যান্ত্রিক ত্রুটি<br>ii. লম্বন ত্রুটি পরীক্ষকের অসাবধানতার কারণে ঘটে<br>iii. পরম ত্রুটির কোনো একক থাকে না<br>নিচের কোনটি সঠিক?",
        "options": [
            {"text": "ক) i ও iii", "is_correct": False},
            {"text": "খ) ii ও iii", "is_correct": False},
            {"text": "গ) i ও ii", "is_correct": True},
            {"text": "ঘ) i, ii ও iii", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>শূন্য ত্রুটি যন্ত্রের গঠনগত যান্ত্রিক ত্রুটি এবং লম্বন ত্রুটি চোখের ভুল অবস্থানের কারণে ঘটে। তবে পরম ত্রুটির নির্দিষ্ট একক থাকে (যেমন সেন্টিমিটার বা মিটার), তাই ৩ নম্বর বিবৃতিটি ভুল। সুতরাং সঠিক হলো i ও ii।"
    },
    {
        "serial": 46,
        "text": "একটি বস্তুর ভর 50 kg এবং আয়তন \\(2 \\text{ m}^3\\) হলে, এর ঘনত্ব কত?",
        "options": [
            {"text": "ক) 25 kg/m³", "is_correct": True},
            {"text": "খ) 100 kg/m³", "is_correct": False},
            {"text": "গ) 50 kg/m³", "is_correct": False},
            {"text": "ঘ) 12.5 kg/m³", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>ঘনত্ব \\(\\rho = \\frac{\\text{ভর}}{\\text{আয়তন}} = \\frac{50}{2} = 25 \\text{ kg/m}^3\\)"
    },
    {
        "serial": 47,
        "text": "বিশুদ্ধ পানির ঘনত্ব কত?",
        "options": [
            {"text": "ক) 100 kg/m³", "is_correct": False},
            {"text": "খ) 1000 kg/m³", "is_correct": True},
            {"text": "গ) 10 kg/m³", "is_correct": False},
            {"text": "ঘ) 980 kg/m³", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>\\(4^\\circ \\text{C}\\) তাপমাত্রায় বিশুদ্ধ পানির সর্বোচ্চ ঘনত্ব \\(1000 \\text{ kg/m}^3\\) (বা \\(1 \\text{ g/cm}^3\\))।"
    },
    {
        "serial": 48,
        "text": "কোনো গোলকের ব্যাসার্ধ r হলে এর আয়তন V নির্ণয়ের সঠিক সূত্র কোনটি?",
        "options": [
            {"text": "ক) \\(V = 4\\pi r^2\\)", "is_correct": False},
            {"text": "খ) \\(V = \\frac{1}{3}\\pi r^3\\)", "is_correct": False},
            {"text": "গ) \\(V = \\frac{4}{3}\\pi r^3\\)", "is_correct": True},
            {"text": "ঘ) \\(V = 2\\pi r^3\\)", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>গোলকের আয়তনের সূত্র হলো \\(V = \\frac{4}{3}\\pi r^3\\)।"
    },
    {
        "serial": 49,
        "text": "একটি সিলিন্ডারের ব্যাসার্ধ r এবং উচ্চতা h হলে, এর আয়তনের সূত্র কোনটি?",
        "options": [
            {"text": "ক) \\(2\\pi rh\\)", "is_correct": False},
            {"text": "খ) \\(\\frac{1}{3}\\pi r^2 h\\)", "is_correct": False},
            {"text": "গ) \\(4\\pi r^2 h\\)", "is_correct": False},
            {"text": "ঘ) \\(\\pi r^2 h\\)", "is_correct": True}
        ],
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>সিলিন্ডারের আয়তন = ভূমির ক্ষেত্রফল × উচ্চতা = \\(\\pi r^2 h\\)।"
    },
    {
        "serial": 50,
        "text": "পরিমাপের ক্ষেত্রে 'লঘিষ্ঠ ধ্রুবক' (Least count) যত কম হয়, যন্ত্রটি দিয়ে পরিমাপ তত কী হয়?",
        "options": [
            {"text": "ক) বেশি সূক্ষ্ম ও নিখুঁত হয়", "is_correct": True},
            {"text": "খ) বেশি ত্রুটিপূর্ণ হয়", "is_correct": False},
            {"text": "গ) কম নিখুঁত হয়", "is_correct": False},
            {"text": "ঘ) কোনো প্রভাব ফেলে না", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>লঘিষ্ঠ ধ্রুবক যত কম হয়, যন্ত্রের সাহায্যে তত সূক্ষ্ম বা নিখুঁত পরিমাপ পাওয়া যায়।"
    },
    {
        "serial": 51,
        "text": "কোনো বস্তুর ভর m এবং এর উপাদানের ঘনত্ব \\(\\rho\\) হলে, বস্তুটির আয়তন V নির্ণয়ের সূত্র কোনটি?",
        "options": [
            {"text": "ক) \\(V = m \\times \\rho\\)", "is_correct": False},
            {"text": "খ) \\(V = \\frac{m}{\\rho}\\)", "is_correct": True},
            {"text": "গ) \\(V = \\frac{\\rho}{m}\\)", "is_correct": False},
            {"text": "ঘ) \\(V = m - \\rho\\)", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>আমরা জানি, \\(\\rho = \\frac{m}{V}\\), সুতরাং আয়তন \\(V = \\frac{m}{\\rho}\\)।"
    },
    {
        "serial": 52,
        "text": "আন্তর্জাতিক একক পদ্ধতি (SI)-তে সময়ের একক কী?",
        "options": [
            {"text": "ক) মিনিট", "is_correct": False},
            {"text": "খ) ঘণ্টা", "is_correct": False},
            {"text": "গ) সেকেন্ড", "is_correct": True},
            {"text": "ঘ) দিন", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>সময়ের এসআই একক হলো সেকেন্ড (s)।"
    },
    {
        "serial": 53,
        "text": "নিচের কোনটি লব্ধ রাশির উদাহরণ?",
        "options": [
            {"text": "ক) দৈর্ঘ্য", "is_correct": False},
            {"text": "খ) ভর", "is_correct": False},
            {"text": "গ) তাপমাত্রা", "is_correct": False},
            {"text": "ঘ) ত্বরণ", "is_correct": True}
        ],
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>ত্বরণ হলো একটি লব্ধ রাশি, কারণ এটি বেগ ও সময়ের ওপর নির্ভরশীল। অন্যদিকে দৈর্ঘ্য, ভর ও সময় হলো মৌলিক রাশি।"
    },
    {
        "serial": 54,
        "text": "একটি আদর্শ পরিমাপের ক্ষেত্রে নিচের কোন শর্তটি অপরিহার্য?<br>i. পরিমাপের একটি সুবিধাজনক একক থাকতে হবে<br>ii. এককের মান সকলের কাছে স্পষ্ট ও নির্দিষ্ট হতে হবে<br>iii. পরিমাপটি সবসময় নিখুঁত ও ত্রুটিমুক্ত হতে হবে<br>নিচের কোনটি সঠিক?",
        "options": [
            {"text": "ক) i ও ii", "is_correct": True},
            {"text": "খ) i ও iii", "is_correct": False},
            {"text": "গ) ii ও iii", "is_correct": False},
            {"text": "ঘ) i, ii ও iii", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>একটি গ্রহণযোগ্য পরিমাপের জন্য সুবিধাজনক একক থাকা এবং তার মান সর্বজনস্বীকৃত ও নির্দিষ্ট হওয়া আবশ্যক। তবে শতভাগ ত্রুটিমুক্ত পরিমাপ প্রায় অসম্ভব, তাই সাধারণ কাঠামোর বিচারে i ও ii সঠিক।"
    },
    {
        "serial": 55,
        "text": "\\(5.67 \\times 10^{-4}\\)-এ সার্থক অঙ্কের সংখ্যা কয়টি?",
        "options": [
            {"text": "ক) ৪টি", "is_correct": False},
            {"text": "খ) ৩টি", "is_correct": True},
            {"text": "গ) ২টি", "is_correct": False},
            {"text": "ঘ) ৫টি", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>এখানে 5, 6 এবং 7—এই তিনটি অঙ্কই সার্থক অঙ্ক। বৈজ্ঞানিক রূপের ঘাত অংশটি সার্থক অঙ্ক নির্ধারণে ভূমিকা রাখে না।"
    },
    {
        "serial": 56,
        "text": "ত্বরণের মাত্রা সমীকরণ নিচের কোনটি?",
        "options": [
            {"text": "ক) \\([LT^{-1}]\\)", "is_correct": False},
            {"text": "খ) \\([MLT^{-2}]\\)", "is_correct": False},
            {"text": "গ) \\([LT^{-2}]\\)", "is_correct": True},
            {"text": "ঘ) \\([ML^2T^{-2}]\\)", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: গ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>ত্বরণ = বেগ / সময় = \\(\\frac{[LT^{-1}]}{[T]} = [LT^{-2}]\\)"
    },
    {
        "serial": 57,
        "text": "মেট্রিক পদ্ধতিতে ভরের মূল একক কোনটি?",
        "options": [
            {"text": "ক) গ্রাম", "is_correct": False},
            {"text": "খ) মিলিগ্রাম", "is_correct": False},
            {"text": "গ) টন", "is_correct": False},
            {"text": "ঘ) কিলোগ্রাম", "is_correct": True}
        ],
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>এসআই বা মেট্রিক পদ্ধতিতে ভরের মূল বা প্রমিত একক হলো কিলোগ্রাম (kg)।"
    },
    {
        "serial": 58,
        "text": "একটি নিরেট লোহার গোলকের ব্যাসার্ধ \\(r = 2 \\text{ cm}\\) হলে এর আয়তন কত হবে? (\\(\\pi \\approx 3.1416\\))",
        "options": [
            {"text": "ক) 33.51 cm³", "is_correct": True},
            {"text": "খ) 12.56 cm³", "is_correct": False},
            {"text": "গ) 25.13 cm³", "is_correct": False},
            {"text": "ঘ) 50.26 cm³", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>\\(V = \\frac{4}{3}\\pi r^3 = \\frac{4}{3} \\times 3.1416 \\times (2)^3 = \\frac{4 \\times 3.1416 \\times 8}{3} \\approx 33.51 \\text{ cm}^3\\)"
    },
    {
        "serial": 59,
        "text": "কোনো রাশি পরিমাপের সময় পরীক্ষকের চোখের ভুল অবস্থানের কারণে যে ত্রুটির সৃষ্টি হয়, তাকে কী বলে?",
        "options": [
            {"text": "ক) যান্ত্রিক ত্রুটি", "is_correct": False},
            {"text": "খ) লম্বন ত্রুটি", "is_correct": True},
            {"text": "গ) শূন্য ত্রুটি", "is_correct": False},
            {"text": "ঘ) যাদৃচ্ছিক ত্রুটি", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: খ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>স্কেলের পাঠ নেওয়ার সময় চোখের দৃষ্টি সঠিকভাবে লম্বভাবে না রেখে বাঁকাভাবে রাখলে যে ত্রুটি হয়, তাকে **লম্বন ত্রুটি (Parallax error)** বলে।"
    },
    {
        "serial": 60,
        "text": "পদার্থবিজ্ঞানে পরিমাপের গুরুত্ব অপরিসীম। নিচে কোন ক্ষেত্রগুলোতে পরিমাপ সরাসরি জড়িত?<br>i. বৈজ্ঞানিক তত্ত্ব বা সূত্র পরীক্ষা ও যাচাইকরণে<br>ii. দৈনন্দিন কেনাকাটা ও বাণিজ্যিকভাবে পণ্য আদান-প্রদানে<br>iii. নিখুঁত প্রকৌশল ও চিকিৎসাবিজ্ঞানের নানাবিধ যন্ত্র ব্যবহারে<br>নিচের কোনটি সঠিক?",
        "options": [
            {"text": "ক) i ও ii", "is_correct": False},
            {"text": "খ) i ও iii", "is_correct": False},
            {"text": "গ) ii ও iii", "is_correct": False},
            {"text": "ঘ) i, ii ও iii", "is_correct": True}
        ],
        "explanation": "<strong>সঠিক উত্তর: ঘ</strong><br><strong>সহজ ব্যাখ্যা:</strong><br>বিজ্ঞান, বাণিজ্য, প্রকৌশল এবং চিকিৎসাবিজ্ঞান—প্রতিটি ক্ষেত্রেই সঠিক পরিমাপ অপরিহার্য। প্রদত্ত তিনটি বিবৃতিই সঠিক।"
    }
]

for data in questions_data:
    question, created = Question.objects.update_or_create(
        quiz=quiz_instance,
        serial_number=data["serial"],
        defaults={
            "text": data["text"],
            "explanation": data["explanation"]
        }
    )

    question.options.all().delete()
    for option_data in data["options"]:
        Option.objects.create(
            question=question,
            text=option_data["text"],
            is_correct=option_data["is_correct"]
        )

print("Chapter 2: Questions 31 to 60 updated successfully!")