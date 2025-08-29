# Reproductornew Bot

**Loyiha nomi:** Reproductornew  
**Bot nik nomi:** @Reproduktornew_bot  
**Admin Telegram ID:** 6458216578  
**Telegram profil linki:** @order_give  

## Loyihaning vazifalari

Reproductornew — bu shaxsiy Telegram bot bo‘lib, faqat admin tomonidan ishlatiladi. Bot quyidagi vazifalarni bajaradi:

1. **Admin ro'yxatdan o'tkazish:**  
   - Telegram login va @username kiritish  
   - Telegram ID, email, hisob login va parolini kiritish  
   - Hisob URL manzilini qo‘lda kiritish  
   - Kiritilgan ma’lumotlarni tasdiqlash va bazaga saqlash  

2. **Kabinet boshqaruvi:**  
   - Ro'yxatdan o'tgan adminlar "Kabinet" va "Davom etish" tugmalariga ega bo‘ladi  
   - Hisobni o‘chirish va qaytish imkoniyatlari  

3. **Casino o'yinlari bilan integratsiya:**  
   - Aviator va Lucky Jet o‘yinlarini tanlash  
   - Brauzer orqali hisobga ulanib, HTML sahifa tahlili  
   - Puppeteer va Playwright yordamida raundlar statistikasi  
   - Qisqa vaqtli push xabarlar orqali samarali koeffitsentlar haqida xabar berish  
   - O'yinni to'xtatish tugmasi orqali ishlashni pauza qilish  

4. **Foydalanuvchi cheklovi:**  
   - Foydalanuvchilar va begona IDlar botga kira olmaydi  
   - Xabar: "Kechirasiz! Ushbu botdan faqat adminlar va loggerlar foydalana oladi.⚠️"  

## Loyihaning fayl tuzilishi

reproductornew_bot/
│── main.py                # Asosiy Python bot fayli
│── config.py              # Token, DB va sozlamalar
│── requirements.txt       # Python kutubxonalar ro‘yxati
│── package.json           # Node.js modullar uchun
│── scraper.js             # Puppeteer/Playwright scraper kodi
│── parser.py              # HTML parser va tahlilchi
│── handlers.py            # Bot handlerlari
│── utils.py               # Yordamchi funksiyalar
│── production_engine.py   # Statistik tahlil moduli
│── database/
│   ├── db.py              # MySQL ulanish va ORM funksiyalari
│   └── migrations.sql     # Jadval yaratish va migratsiyalar
│── modules/
│   ├── register.py        # Ro‘yxatdan o‘tish jarayoni
│   ├── cabinet.py         # Kabinet boshqaruvi
│   ├── games.py           # O‘yinlarni boshqarish
│   └── notifier.py        # Push xabarlar va logika
│── web/
│   ├── aviator.html       # Aviator o‘yini interfeysi
│   ├── luckyjet.html      # LuckyJet o‘yini interfeysi
│   ├── aviator.js         # Aviator o‘yini JS kodi
│   ├── luckyjet.js        # LuckyJet o‘yini JS kodi
│   └── test_casino.php    # Test fayli, barcha fayllarni tekshirish
│── logs/
│   ├── bot.log            # Bot loglari
│   └── scraper.log        # Scraper loglari
│── sessions/
│   └── session.json       # Admin sessiyasi va vaqtinchalik ma’lumotlar
└── README.md              # Loyihani ishlatish bo‘yicha qo‘llanma
