import time
import random
from datetime import datetime

def generate_fake_price():
    base = 43000
    fluctuation = random.uniform(-0.05, 0.05)
    fake_price = base * (1 + fluctuation)
    return round(fake_price, 2)

def analyze_fake_market():
    price = generate_fake_price()
    ma20 = price * random.uniform(0.98, 1.02)
    ma50 = price * random.uniform(0.95, 1.05)
    rsi = random.randint(20, 80)
    
    if ma20 > ma50 and rsi < 70:
        decision = "🟢 اشترِ"
        reason = "المتوسط القصير أعلى من الطويل + RSI غير مشبع"
    elif ma20 < ma50 and rsi > 30:
        decision = "🔴 بع"
        reason = "المتوسط القصير أقل من الطويل + RSI غير مشبع"
    else:
        decision = "⏸️ انتظر"
        reason = f"RSI: {rsi} — لا إشارة واضحة"
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {decision} | السعر: {price} | {reason}")

print("🤖 بدء تشغيل البوت التحليلي...")
print("سيتم تحديث القرارات كل 5 دقائق (300 ثانية)")
print("-" * 50)

while True:
    analyze_fake_market()
    time.sleep(300)

