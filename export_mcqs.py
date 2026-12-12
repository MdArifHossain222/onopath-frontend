import os
import django
import json

# Django Environment Setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onopath_backend.settings')
django.setup()

from core.models import Chapter, Question

chapter_id = 4
try:
    chapter = Chapter.objects.get(id=chapter_id)
    chapter_name = chapter.title
    
    # Chapter ID 25-এর সাথে সম্পর্কিত সব প্রশ্ন ফিল্টার করা
    questions = Question.objects.filter(quiz__chapter=chapter).order_by('serial_number')
    
    print(f"--- Chapter: {chapter_name} (ID: {chapter_id}) ---")
    print(f"Total Questions Found: {questions.count()}\n")

    data = []
    for q in questions:
        options_list = q.options.all()
        
        q_data = {
            "id": q.id,
            "serial_number": q.serial_number,
            "text": q.text,
            "question_type": q.question_type,
            "explanation": getattr(q, 'explanation', ''),
            "options": [{"text": opt.text, "is_correct": opt.is_correct} for opt in options_list]
        }
        data.append(q_data)

    # JSON ফাইলে এক্সপোর্ট করা
    output_filename = f'chapter_{chapter_id}_mcqs.json'
    with open(output_filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
        
    print(f"Successfully exported {len(data)} MCQs to {output_filename}")

except Chapter.DoesNotExist:
    print(f"Chapter with ID {chapter_id} not found!")