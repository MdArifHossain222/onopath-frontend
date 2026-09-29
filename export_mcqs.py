import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onopath_backend.settings')
django.setup()

from core.models import Chapter, Question

def export_mcqs_in_batches():
    print("\n=== ব্যাচভিত্তিক MCQ অডিট ও রিভিউ এক্সপোর্ট টুল ===")
    
    print("উপলব্ধ চ্যাপ্টারসমূহ:")
    for ch in Chapter.objects.all():
        print(f"ID: {ch.id} --> নাম: {ch.title}")
    
    print("-" * 50)
    
    user_input = input("রিভিউ করার জন্য চ্যাপ্টারের **আইডি (ID)** লিখুন: ").strip()
    
    try:
        chapter_id = int(user_input)
        chapter = Chapter.objects.get(id=chapter_id)
    except ValueError:
        print("❌ ভুল ইনপুট! দয়া করে একটি সঠিক সংখ্যা দিন।")
        return
    except Chapter.DoesNotExist:
        print(f"❌ এই আইডি (ID: {user_input}) দিয়ে কোনো চ্যাপ্টার পাওয়া যায়নি।")
        return

    # সব প্রশ্ন সিরিয়াল অনুযায়ী ফেচ করা
    mcqs = list(Question.objects.filter(quiz__chapter=chapter, question_type='mcq').order_by('serial_number'))
    total_mcqs = len(mcqs)
    
    print(f"\n'{chapter.title}' চ্যাপ্টারে মোট {total_mcqs} টি এমসিকিউ পাওয়া গেছে।")
    
    if total_mcqs == 0:
        print("এই চ্যাপ্টারে কোনো এমসিকিউ ডেটাবেজে পাওয়া যায়নি।")
        return

    # প্রতি ব্যাচে কয়টি করে এমসিকিউ চাচ্ছেন তার সাইজ নেওয়া
    batch_input = input("প্রতিটি ফাইলে কয়টি করে এমসিকিউ চাচ্ছেন? (যেমন: 50 বা 60, ডিফল্ট 50): ").strip()
    batch_size = int(batch_input) if batch_input.isdigit() and int(batch_input) > 0 else 50

    # ব্যাচ বা পার্ট অনুযায়ী ফাইল তৈরি করা
    part_num = 1
    for i in range(0, total_mcqs, batch_size):
        batch_mcqs = mcqs[i : i + batch_size]
        file_name = f"chapter_{chapter.id}_part_{part_num}.txt"
        
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(f"### CHAPTER ID: {chapter.id} | TITLE: {chapter.title} | PART {part_num} ###\n\n")
            f.write(f"নির্দেশিকা: নিচের প্রশ্নগুলো ({i+1} থেকে {i+len(batch_mcqs)} পর্যন্ত) গভীরভাবে যাচাই করুন। LaTeX সিনট্যাক্স, ম্যাথ ক্যালকুলেশন এবং সঠিক উত্তর ঠিক আছে কিনা চেক করুন।\n\n")
            f.write("="*70 + "\n\n")
            
            for m in batch_mcqs:
                f.write(f"প্রশ্ন সিরিয়াল: {m.serial_number} (Database ID: {m.id})\n")
                f.write(f"মূল প্রশ্ন: {m.text}\n")
                f.write("অপশনসমূহ:\n")
                
                for idx, opt in enumerate(m.options.all()):
                    marker = " [✔ সঠিক উত্তর]" if opt.is_correct else ""
                    opt_label = chr(97 + idx) # a, b, c, d
                    f.write(f"   ({opt_label}) {opt.text}{marker}\n")
                
                f.write(f"ব্যাখ্যা: {m.explanation}\n")
                f.write("-" * 70 + "\n")
                
        print(f"✅ তৈরি হলো: {file_name} (প্রশ্ন {i+1} থেকে {i+len(batch_mcqs)})")
        part_num += 1

    print(f"\n🎉 চ্যাপ্টারের সব এমসিকিউ সফলভাবে ছোট ছোট ব্যাচে ভাগ করে এক্সপোর্ট করা সম্পন্ন হয়েছে!")

if __name__ == "__main__":
    export_mcqs_in_batches()