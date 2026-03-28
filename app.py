import tkinter as tk
from tkinter import messagebox

# قاعدة بيانات أسئلة الصف الثامن (قواعد)
qa_database = {
    "What is Present Perfect?": "الفعل المضارع التام يستخدم للحديث عن حدث بدأ في الماضي وله تأثير على الحاضر. مثال: I have finished my homework.",
    "What is Past Perfect?": "الفعل الماضي التام يستخدم لوصف حدث حصل قبل حدث آخر في الماضي. مثال: She had left when I arrived.",
    "What is Future Perfect?": "الفعل المستقبل التام يستخدم للتعبير عن حدث سيكتمل قبل وقت معين في المستقبل. مثال: By tomorrow, I will have finished the book.",
    "What is Passive Voice?": "الصيغة المبنية للمجهول تُظهر الفعل بدون ذكر الفاعل. مثال: The letter was written by Ali.",
    "How to form Conditional Sentences Type 1?": "If + Present Simple, will + verb. مثال: If it rains, I will stay home.",
    "How to form Conditional Sentences Type 2?": "If + Past Simple, would + verb. مثال: If I won the lottery, I would travel.",
    "How to form Conditional Sentences Type 3?": "If + Past Perfect, would have + past participle. مثال: If I had studied, I would have passed.",
    "What is Reported Speech?": "تحويل الكلام المباشر إلى غير مباشر. مثال: He said, 'I am tired.' → He said he was tired.",
    "How to use Modals (can, could, should)?": "لتعبير عن القدرة، الاحتمال، النصيحة. مثال: You should eat more vegetables.",
    "What is Relative Clause?": "جملة تصف الاسم وتبدأ بwho, which, that. مثال: The boy who is running is my brother.",
    "What is Gerund?": "الـ gerund هو الفعل + ing ويعمل كاسم. مثال: Swimming is fun.",
    "What is Infinitive?": "الـ infinitive هو to + verb ويستخدم كاسم أو هدف. مثال: I want to eat.",
    "How to use Phrasal Verbs?": "أفعال مركبة مع حرف جر أو ظرف لتغيير المعنى. مثال: Look after, Give up, Take off.",
}

# اللون الذهبي المطفي
gold_color = "#bfa15a"

# حفظ الاقتراحات
def save_suggestion(text):
    if text.strip() == "":
        return
    try:
        with open("suggestions.txt", "a", encoding="utf-8") as f:
            f.write(text + "\n----------------\n")
    except Exception as e:
        messagebox.showerror("خطأ", f"حدث خطأ أثناء حفظ الاقتراح: {e}")

# شاشة الجواب
def show_answer_screen(answer):
    for widget in root.winfo_children():
        widget.destroy()
    tk.Label(root, text="✅ الجواب:", font=("Arial", 16), fg=gold_color, bg="#121212").pack(pady=10)
    tk.Label(root, text=answer, wraplength=500, justify="left", fg="white", bg="#121212").pack(pady=10)
    tk.Button(root, text="رجوع", command=main_screen, bg=gold_color, fg="#121212").pack(pady=10)

# شاشة الاقتراحات
def show_suggestion_screen():
    for widget in root.winfo_children():
        widget.destroy()
    tk.Label(root, text="💡 اقتراحات المستخدم", font=("Arial", 16), fg=gold_color, bg="#121212").pack(pady=10)
    
    try:
        with open("suggestions.txt", "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        with open("suggestions.txt", "w", encoding="utf-8") as f:
            pass
        text = "لا توجد اقتراحات بعد."

    tk.Label(root, text=text, justify="left", wraplength=500, fg="white", bg="#121212").pack(pady=10)
    
    # إدخال اقتراح جديد
    new_suggestion = tk.Entry(root, width=50, bg="#121212", fg="white", insertbackground="white", highlightthickness=2, highlightbackground=gold_color)
    new_suggestion.pack(pady=5)
    
    def add_suggestion():
        save_suggestion(new_suggestion.get())
        show_suggestion_screen()

    tk.Button(root, text="أرسل اقتراحك", command=add_suggestion, bg=gold_color, fg="#121212").pack(pady=5)
    tk.Button(root, text="رجوع", command=main_screen, bg=gold_color, fg="#121212").pack(pady=5)

# شاشة عرض جميع الأسئلة
def show_available_questions():
    for widget in root.winfo_children():
        widget.destroy()
    tk.Label(root, text="📋 الأسئلة المتاحة", font=("Arial", 16), fg=gold_color, bg="#121212").pack(pady=10)
    
    for q in qa_database.keys():
        tk.Label(root, text=q, justify="left", wraplength=500, fg="white", bg="#121212").pack(anchor="w", padx=10, pady=2)
    
    tk.Button(root, text="رجوع", command=main_screen, bg=gold_color, fg="#121212").pack(pady=10)

# عند الضغط على اسأل
def ask_question():
    question = entry_question.get()
    if question.strip() == "":
        messagebox.showwarning("تنبيه", "اكتب سؤال أولاً")
        return
    answer = qa_database.get(question, "لا يوجد جواب جاهز لهذه السؤال. حاول سؤال آخر أو اكتب اقتراحك.")
    show_answer_screen(answer)

# الشاشة الرئيسية
def main_screen():
    for widget in root.winfo_children():
        widget.destroy()
    root.configure(bg="#121212")
    tk.Label(root, text="📘 أسئلة قواعد الصف الثامن", font=("Arial", 16), fg=gold_color, bg="#121212").pack(pady=10)
    
    global entry_question
    entry_question = tk.Entry(root, width=50, bg="#121212", fg="white", insertbackground="white", highlightthickness=2, highlightbackground=gold_color)
    entry_question.pack(pady=5)
    
    tk.Button(root, text="اسأل", command=ask_question, bg=gold_color, fg="#121212").pack(pady=10)
    tk.Button(root, text="عرض الاقتراحات", command=show_suggestion_screen, bg=gold_color, fg="#121212").pack(pady=5)
    tk.Button(root, text="اعرض قائمة الأسئلة", command=show_available_questions, bg=gold_color, fg="#121212").pack(pady=5)

# تشغيل البرنامج
root = tk.Tk()
root.title("English Grammar - Grade 8")
root.geometry("650x500")
root.configure(bg="#121212")
main_screen()
root.mainloop()

