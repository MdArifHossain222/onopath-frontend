import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onopath_backend.settings')
django.setup()

from core.models import Quiz, Question, Option, Chapter

target_chapter = Chapter.objects.get(id=60)
quiz_instance = Quiz.objects.get(chapter=target_chapter)

questions_data = [

    {
        "serial_number": 121,
        "text": "Choose the correctly punctuated sentence: \"When I reached the station I found that the train had already left.\"",
        "options": [
            {"text": "ক) When I reached the station, I found that the train had already left.", "is_correct": True},
            {"text": "খ) When I reached the station I found, that the train had already left.", "is_correct": False},
            {"text": "গ) When I reached, the station I found that the train had already left.", "is_correct": False},
            {"text": "ঘ) When I reached the station; I found that the train had already left.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) When I reached the station, I found that the train had already left.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>When I reached the station</strong> একটি introductory dependent clause। এটি main clause-এর আগে এসেছে, তাই clause-এর শেষে comma বসেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে <strong>found that</strong>-এর মাঝে অপ্রয়োজনীয় comma। গ)-তে <strong>reached the station</strong>-এর মধ্যে ভুল comma। ঘ)-তে dependent clause ও main clause-এর মাঝে semicolon ব্যবহার করা হয়েছে, যা এখানে উপযুক্ত নয়।"
    },

    {
        "serial_number": 122,
        "text": "Choose the correctly punctuated sentence: \"Although he was very poor he never asked anyone for help.\"",
        "options": [
            {"text": "ক) Although he was very poor, he never asked anyone for help.", "is_correct": True},
            {"text": "খ) Although he was very poor he, never asked anyone for help.", "is_correct": False},
            {"text": "গ) Although he was, very poor he never asked anyone for help.", "is_correct": False},
            {"text": "ঘ) Although he was very poor; he never asked anyone for help.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) Although he was very poor, he never asked anyone for help.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>Although he was very poor</strong> হলো introductory concessive clause। Main clause-এর আগে থাকায় এর শেষে comma বসে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে subject ও adverb-এর মাঝে ভুল comma। গ)-তে <strong>was very poor</strong>-এর মধ্যে ভুল comma। ঘ)-তে semicolon-এর পরিবর্তে comma প্রয়োজন।"
    },

    {
        "serial_number": 123,
        "text": "Choose the correctly punctuated sentence: \"If you work hard you will certainly succeed in life.\"",
        "options": [
            {"text": "ক) If you work hard, you will certainly succeed in life.", "is_correct": True},
            {"text": "খ) If you work, hard you will certainly succeed in life.", "is_correct": False},
            {"text": "গ) If you work hard you, will certainly succeed in life.", "is_correct": False},
            {"text": "ঘ) If you work hard; you will certainly succeed in life.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) If you work hard, you will certainly succeed in life.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>If you work hard</strong> একটি introductory conditional clause। Main clause-এর আগে conditional clause থাকলে তার পরে comma বসে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে <strong>work hard</strong>-এর মধ্যে ভুল comma। গ)-তে subject ও verb-এর মাঝে ভুল comma। ঘ)-তে semicolon ব্যবহার করা হয়েছে, যা introductory dependent clause-এর পরে সঠিক নয়।"
    },

    {
        "serial_number": 124,
        "text": "Choose the correctly punctuated sentence: \"Because the road was blocked we had to take another route.\"",
        "options": [
            {"text": "ক) Because the road was blocked, we had to take another route.", "is_correct": True},
            {"text": "খ) Because the road was blocked we, had to take another route.", "is_correct": False},
            {"text": "গ) Because the road, was blocked we had to take another route.", "is_correct": False},
            {"text": "ঘ) Because the road was blocked; we had to take another route.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) Because the road was blocked, we had to take another route.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>Because the road was blocked</strong> একটি introductory dependent clause। তাই এর পরে comma বসেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে subject ও verb-এর মাঝে comma। গ)-তে subject ও verb-এর মাঝে ভুল comma। ঘ)-তে semicolon ব্যবহার করা হয়েছে, যা dependent clause-এর পরে উপযুক্ত নয়।"
    },

    {
        "serial_number": 125,
        "text": "Choose the correctly punctuated sentence: \"After finishing his work the farmer went home and took some rest.\"",
        "options": [
            {"text": "ক) After finishing his work, the farmer went home and took some rest.", "is_correct": True},
            {"text": "খ) After finishing his work the farmer, went home and took some rest.", "is_correct": False},
            {"text": "গ) After finishing, his work the farmer went home and took some rest.", "is_correct": False},
            {"text": "ঘ) After finishing his work; the farmer went home and took some rest.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) After finishing his work, the farmer went home and took some rest.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>After finishing his work</strong> একটি introductory participial phrase। Main clause-এর আগে থাকায় phrase-এর শেষে comma বসেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে subject ও verb-এর মধ্যে ভুল comma। গ)-তে phrase-এর মাঝখানে comma। ঘ)-তে semicolon ব্যবহার করা হয়েছে, যা এখানে প্রয়োজনীয় নয়।"
    },

    {
        "serial_number": 126,
        "text": "Choose the correctly punctuated sentence: \"Rina who is my best friend helped me with the assignment.\"",
        "options": [
            {"text": "ক) Rina, who is my best friend, helped me with the assignment.", "is_correct": True},
            {"text": "খ) Rina who is my best friend helped me with the assignment.", "is_correct": False},
            {"text": "গ) Rina, who is my best friend helped me with the assignment.", "is_correct": False},
            {"text": "ঘ) Rina who is my best friend, helped me with the assignment.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) Rina, who is my best friend, helped me with the assignment.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>who is my best friend</strong> এখানে Rina সম্পর্কে অতিরিক্ত তথ্য দিচ্ছে। এটি non-essential relative clause, তাই দুই পাশে comma বসেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে relative clause-এর দুই পাশে comma নেই। গ)-তে দ্বিতীয় comma নেই। ঘ)-তে প্রথম comma নেই এবং দ্বিতীয়টি subject ও verb-এর মাঝে ভুলভাবে ব্যবহৃত হয়েছে।"
    },

    {
        "serial_number": 127,
        "text": "Choose the correctly punctuated sentence: \"The book that you gave me is very interesting.\"",
        "options": [
            {"text": "ক) The book that you gave me is very interesting.", "is_correct": True},
            {"text": "খ) The book, that you gave me, is very interesting.", "is_correct": False},
            {"text": "গ) The book that you gave me, is very interesting.", "is_correct": False},
            {"text": "ঘ) The book, that you gave me is very interesting.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) The book that you gave me is very interesting.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>that you gave me</strong> কোন বইটির কথা বলা হচ্ছে তা নির্দিষ্ট করছে। এটি essential relative clause, তাই এর দুই পাশে comma বসবে না।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে essential relative clause-কে ভুলভাবে comma দিয়ে আলাদা করা হয়েছে। গ) ও ঘ)-তে subject ও verb-এর মাঝে অসম্পূর্ণ comma ব্যবহৃত হয়েছে।"
    },

    {
        "serial_number": 128,
        "text": "Choose the correctly punctuated sentence: \"My father said I should always speak the truth.\"",
        "options": [
            {"text": "ক) My father said that I should always speak the truth.", "is_correct": True},
            {"text": "খ) My father said, that I should always speak the truth.", "is_correct": False},
            {"text": "গ) My father, said that I should always speak the truth.", "is_correct": False},
            {"text": "ঘ) My father said; that I should always speak the truth.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) My father said that I should always speak the truth.</strong><br><strong>সহজ ব্যাখ্যা:</strong> এটি indirect speech। এখানে <strong>that</strong> একটি subordinate clause introduce করছে। সাধারণ indirect speech-এ <strong>said that</strong>-এর মাঝে comma বসে না।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে <strong>said</strong> ও <strong>that</strong>-এর মাঝে অপ্রয়োজনীয় comma। গ)-তে subject ও verb-এর মাঝে comma। ঘ)-তে semicolon ভুলভাবে ব্যবহার করা হয়েছে।"
    },

    {
        "serial_number": 129,
        "text": "Choose the correctly punctuated sentence: \"The teacher said that honesty is the best policy and everyone should follow it.\"",
        "options": [
            {"text": "ক) The teacher said that honesty is the best policy and everyone should follow it.", "is_correct": True},
            {"text": "খ) The teacher said, that honesty is the best policy and everyone should follow it.", "is_correct": False},
            {"text": "গ) The teacher said that honesty is the best policy, and everyone should follow it.", "is_correct": False},
            {"text": "ঘ) The teacher, said that honesty is the best policy and everyone should follow it.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) The teacher said that honesty is the best policy and everyone should follow it.</strong><br><strong>সহজ ব্যাখ্যা:</strong> পুরো বক্তব্যটি indirect speech-এর মাধ্যমে প্রকাশ করা হয়েছে। <strong>said that</strong>-এর পরে সাধারণত comma বসে না। এখানে <strong>and</strong> একই reported statement-এর দুটি অংশ যুক্ত করেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে said ও that-এর মাঝে ভুল comma। গ)-তে and-এর আগে অপ্রয়োজনীয় comma। ঘ)-তে subject ও verb-এর মাঝে comma দেওয়া হয়েছে।"
    },

    {
        "serial_number": 130,
        "text": "Choose the correctly punctuated sentence: \"The man was poor but he was honest and hardworking.\"",
        "options": [
            {"text": "ক) The man was poor, but he was honest and hardworking.", "is_correct": True},
            {"text": "খ) The man was poor but, he was honest and hardworking.", "is_correct": False},
            {"text": "গ) The man was poor; but he was honest and hardworking.", "is_correct": False},
            {"text": "ঘ) The man was poor, but, he was honest and hardworking.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) The man was poor, but he was honest and hardworking.</strong><br><strong>সহজ ব্যাখ্যা:</strong> দুটি independent clause <strong>but</strong> দ্বারা যুক্ত হয়েছে। তাই but-এর আগে comma বসেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে but-এর পরে অপ্রয়োজনীয় comma। গ)-তে coordinating conjunction-এর আগে semicolon ব্যবহার করা হয়েছে। ঘ)-তে but-এর দুই পাশে অপ্রয়োজনীয় comma।"
    },

    {
        "serial_number": 131,
        "text": "Choose the correctly punctuated sentence: \"He wanted to go to Dhaka but his parents did not allow him to go.\"",
        "options": [
            {"text": "ক) He wanted to go to Dhaka, but his parents did not allow him to go.", "is_correct": True},
            {"text": "খ) He wanted to go to Dhaka but, his parents did not allow him to go.", "is_correct": False},
            {"text": "গ) He wanted to go to Dhaka; but his parents did not allow him to go.", "is_correct": False},
            {"text": "ঘ) He wanted to go, to Dhaka but his parents did not allow him to go.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) He wanted to go to Dhaka, but his parents did not allow him to go.</strong><br><strong>সহজ ব্যাখ্যা:</strong> দুটি independent clause <strong>but</strong> দিয়ে যুক্ত হয়েছে। তাই but-এর আগে comma ব্যবহার করা হয়েছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে but-এর পরে comma। গ)-তে but-এর আগে semicolon ব্যবহার করা হয়েছে। ঘ)-তে <strong>go to Dhaka</strong> phrase-এর মধ্যে ভুল comma রয়েছে।"
    },

    {
        "serial_number": 132,
        "text": "Choose the correctly punctuated sentence: \"If you do not obey your parents you may face many problems in the future.\"",
        "options": [
            {"text": "ক) If you do not obey your parents, you may face many problems in the future.", "is_correct": True},
            {"text": "খ) If you do not obey your parents you, may face many problems in the future.", "is_correct": False},
            {"text": "গ) If you do not obey, your parents you may face many problems in the future.", "is_correct": False},
            {"text": "ঘ) If you do not obey your parents; you may face many problems in the future.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) If you do not obey your parents, you may face many problems in the future.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>If you do not obey your parents</strong> একটি introductory conditional clause। তাই এর শেষে comma বসেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে subject ও modal verb-এর মাঝে ভুল comma। গ)-তে verb ও object-এর মধ্যে ভুল comma। ঘ)-তে semicolon-এর পরিবর্তে comma প্রয়োজন।"
    },

    {
        "serial_number": 133,
        "text": "Choose the correctly punctuated sentence: \"When the rain stopped the children came out of their houses and started playing.\"",
        "options": [
            {"text": "ক) When the rain stopped, the children came out of their houses and started playing.", "is_correct": True},
            {"text": "খ) When the rain stopped the children, came out of their houses and started playing.", "is_correct": False},
            {"text": "গ) When the rain, stopped the children came out of their houses and started playing.", "is_correct": False},
            {"text": "ঘ) When the rain stopped; the children came out of their houses and started playing.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) When the rain stopped, the children came out of their houses and started playing.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>When the rain stopped</strong> introductory time clause হিসেবে ব্যবহৃত হয়েছে। তাই এর পরে comma বসে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে subject ও verb-এর মধ্যে comma। গ)-তে clause-এর মাঝখানে ভুল comma। ঘ)-তে semicolon ব্যবহার করা হয়েছে, যা introductory dependent clause-এর পরে উপযুক্ত নয়।"
    },

    {
        "serial_number": 134,
        "text": "Choose the correctly punctuated sentence: \"As soon as the examination was over the students left the classroom quietly.\"",
        "options": [
            {"text": "ক) As soon as the examination was over, the students left the classroom quietly.", "is_correct": True},
            {"text": "খ) As soon as the examination was over the students, left the classroom quietly.", "is_correct": False},
            {"text": "গ) As soon as the examination, was over the students left the classroom quietly.", "is_correct": False},
            {"text": "ঘ) As soon as the examination was over; the students left the classroom quietly.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) As soon as the examination was over, the students left the classroom quietly.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>As soon as the examination was over</strong> introductory dependent time clause। তাই main clause-এর আগে এই clause-এর শেষে comma বসেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে subject ও verb-এর মধ্যে ভুল comma। গ)-তে dependent clause-এর মাঝখানে comma। ঘ)-তে semicolon ব্যবহার করা হয়েছে।"
    },

    {
        "serial_number": 135,
        "text": "Choose the correctly punctuated sentence: \"My elder brother who lives in Sylhet is coming to Dhaka tomorrow.\"",
        "options": [
            {"text": "ক) My elder brother who lives in Sylhet is coming to Dhaka tomorrow.", "is_correct": True},
            {"text": "খ) My elder brother, who lives in Sylhet, is coming to Dhaka tomorrow.", "is_correct": False},
            {"text": "গ) My elder brother who lives in Sylhet, is coming to Dhaka tomorrow.", "is_correct": False},
            {"text": "ঘ) My elder brother, who lives in Sylhet is coming to Dhaka tomorrow.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) My elder brother who lives in Sylhet is coming to Dhaka tomorrow.</strong><br><strong>সহজ ব্যাখ্যা:</strong> এখানে <strong>who lives in Sylhet</strong> কোন elder brother-এর কথা বলা হচ্ছে তা নির্দিষ্ট করছে। তাই এটি essential relative clause এবং এর দুই পাশে comma ব্যবহার করা হয়নি।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে clause-টিকে অতিরিক্ত তথ্য হিসেবে দেখানো হয়েছে, ফলে অর্থের ধরন বদলে যায়। গ)-তে শুধু দ্বিতীয় comma আছে। ঘ)-তে শুধু প্রথম comma আছে এবং punctuation অসম্পূর্ণ।"
    },

    {
        "serial_number": 136,
        "text": "Choose the correctly punctuated sentence: \"Dhaka which is the capital of Bangladesh is one of the busiest cities in the country.\"",
        "options": [
            {"text": "ক) Dhaka, which is the capital of Bangladesh, is one of the busiest cities in the country.", "is_correct": True},
            {"text": "খ) Dhaka which is the capital of Bangladesh is one of the busiest cities in the country.", "is_correct": False},
            {"text": "গ) Dhaka, which is the capital of Bangladesh is one of the busiest cities in the country.", "is_correct": False},
            {"text": "ঘ) Dhaka which is the capital of Bangladesh, is one of the busiest cities in the country.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) Dhaka, which is the capital of Bangladesh, is one of the busiest cities in the country.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>which is the capital of Bangladesh</strong> Dhaka সম্পর্কে অতিরিক্ত তথ্য। এটি non-essential relative clause, তাই দুই পাশে comma ব্যবহার করতে হবে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে clause-এর কোনো comma নেই। গ)-তে দ্বিতীয় comma নেই। ঘ)-তে প্রথম comma নেই এবং দ্বিতীয় comma subject ও verb-এর মাঝে অসম্পূর্ণভাবে বসেছে।"
    },

    {
        "serial_number": 137,
        "text": "Choose the correctly punctuated sentence: \"There are three things that every student should remember honesty discipline and hard work.\"",
        "options": [
            {"text": "ক) There are three things that every student should remember: honesty, discipline, and hard work.", "is_correct": True},
            {"text": "খ) There are three things that every student should remember, honesty discipline and hard work.", "is_correct": False},
            {"text": "গ) There are three things that every student should remember; honesty, discipline, and hard work.", "is_correct": False},
            {"text": "ঘ) There are three things that every student should remember: honesty discipline and hard work.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) There are three things that every student should remember: honesty, discipline, and hard work.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>three things</strong>-এর পরে সেই তিনটি বিষয় list আকারে দেওয়া হয়েছে। তাই list শুরু করার আগে colon এবং list-এর item-গুলোর মধ্যে comma ব্যবহার করা হয়েছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে colon-এর পরিবর্তে comma এবং list-এর item-গুলোর মধ্যে প্রয়োজনীয় comma নেই। গ)-তে semicolon ব্যবহার করা হয়েছে। ঘ)-তে list-এর item আলাদা করার comma নেই।"
    },

    {
        "serial_number": 138,
        "text": "Choose the correctly punctuated sentence: \"The teacher said that students should bring three things a pen a notebook and a ruler.\"",
        "options": [
            {"text": "ক) The teacher said that students should bring three things: a pen, a notebook, and a ruler.", "is_correct": True},
            {"text": "খ) The teacher said that students should bring three things, a pen, a notebook, and a ruler.", "is_correct": False},
            {"text": "গ) The teacher said that students should bring three things; a pen a notebook and a ruler.", "is_correct": False},
            {"text": "ঘ) The teacher said, that students should bring three things: a pen a notebook and a ruler.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) The teacher said that students should bring three things: a pen, a notebook, and a ruler.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>three things</strong>-এর পরে সেই তিনটি জিনিসের নাম দেওয়া হয়েছে, তাই colon ব্যবহার করা হয়েছে। তিনটি item comma দিয়ে আলাদা করা হয়েছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে colon-এর পরিবর্তে comma। গ)-তে semicolon এবং list-এর item-এর মাঝে প্রয়োজনীয় comma নেই। ঘ)-তে indirect speech-এর <strong>said that</strong>-এর মাঝে ভুল comma এবং list-এর punctuation অসম্পূর্ণ।"
    },

    {
        "serial_number": 139,
        "text": "Choose the correctly punctuated sentence: \"If you want to succeed in life you must remember that time and tide wait for none.\"",
        "options": [
            {"text": "ক) If you want to succeed in life, you must remember that time and tide wait for none.", "is_correct": True},
            {"text": "খ) If you want to succeed in life you, must remember that time and tide wait for none.", "is_correct": False},
            {"text": "গ) If you want to succeed, in life you must remember that time and tide wait for none.", "is_correct": False},
            {"text": "ঘ) If you want to succeed in life; you must remember that time and tide wait for none.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) If you want to succeed in life, you must remember that time and tide wait for none.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>If you want to succeed in life</strong> একটি introductory conditional clause। তাই এর পরে comma বসেছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে subject ও modal verb-এর মধ্যে ভুল comma। গ)-তে <strong>succeed in life</strong> phrase-এর মধ্যে ভুল comma। ঘ)-তে semicolon ব্যবহার করা হয়েছে, যেখানে comma প্রয়োজন।"
    },

    {
        "serial_number": 140,
        "text": "Choose the correctly punctuated sentence: \"When the head teacher entered the classroom all the students stood up and greeted him respectfully.\"",
        "options": [
            {"text": "ক) When the head teacher entered the classroom, all the students stood up and greeted him respectfully.", "is_correct": True},
            {"text": "খ) When the head teacher entered the classroom all the students, stood up and greeted him respectfully.", "is_correct": False},
            {"text": "গ) When the head teacher entered, the classroom all the students stood up and greeted him respectfully.", "is_correct": False},
            {"text": "ঘ) When the head teacher entered the classroom; all the students stood up and greeted him respectfully.", "is_correct": False}
        ],
        "explanation": "<strong>সঠিক উত্তর: ক) When the head teacher entered the classroom, all the students stood up and greeted him respectfully.</strong><br><strong>সহজ ব্যাখ্যা:</strong> <strong>When the head teacher entered the classroom</strong> হলো introductory dependent time clause। তাই clause-এর শেষে comma বসেছে। এরপর main clause শুরু হয়েছে।<br><strong>কেন অন্যগুলো ভুল:</strong> খ)-তে subject ও verb-এর মাঝে ভুল comma। গ)-তে <strong>entered the classroom</strong>-এর মধ্যে ভুল comma। ঘ)-তে dependent clause-এর পরে semicolon ব্যবহার করা হয়েছে, যা এখানে সঠিক নয়।"
    }

]

for data in questions_data:
    question = Question.objects.create(
        quiz=quiz_instance,
        serial_number=data["serial_number"],
        text=data["text"],
        explanation=data["explanation"]
    )

    for option_data in data["options"]:
        Option.objects.create(
            question=question,
            text=option_data["text"],
            is_correct=option_data["is_correct"]
        )

print("English 2nd Paper Grammar — Punctuation & Capitalization — Part-7 সম্পন্ন।")
print("Serial 121–140 সম্পন্ন।")
print("Part-7 পর্যন্ত মোট সম্পন্ন: 140 / 140 MCQs।")
print("লক করা মোট লক্ষ্য: 140 MCQs।")
print("Punctuation & Capitalization-এর Part-7 সম্পূর্ণ হয়েছে।")