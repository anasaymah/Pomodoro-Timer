import time
print("⏳ Welcome to the Pomodoro Timer!")
# نطلب من المستخدم يدخل الوقت بالدقايق
mins = input("Enter the number of minutes:")
# نحول الوقت الي رقم صحيح
mins = int(mins)
# نحسب اجمالي عدد الثواني
total_seconds = mins * 60
# جمله while
while total_seconds > 0:
    #نحسب الدقايق المتبقيه
    mins = total_seconds // 60
    # نحسب الثواني المتبقيه
    secs = total_seconds % 60
    # 03:20
    clock = f"{mins:02d}:{secs:02d}"
    # طباعه علي نفس السطر
    print(f"\r Time Remaining : {clock}", end="")
    # sleep
    time.sleep(1)
    total_seconds -= 1
    # the end
print("\n Time is Finished, Take a break ")