"""Builds ru/index.html and uz/index.html from index.html.

Edit the English text in index.html, update it here, then run: python3 translate.py
It stops with a message if any text is missing a translation.
"""
import os, re, sys

# English | Russian | Uzbek
TEXT = """
Tashkent, Uzbekistan | Ташкент, Узбекистан | Toshkent, O‘zbekiston
Work | Работы | Ishlar
Skills | Навыки | Ko‘nikmalar
Experience | Опыт | Tajriba
Contact me | Связаться | Bog‘lanish
Mobile developer in Flutter, Swift and Kotlin | Мобильный разработчик: Flutter, Swift и Kotlin | Mobil dasturchi: Flutter, Swift va Kotlin
I build apps for iPhone and Android, from the first screen to the store listing, and the backend behind them when a project needs one. | Делаю приложения для iPhone и Android: от первого экрана до публикации в магазине, а если нужно, то и бэкенд. | iPhone va Android uchun ilovalar yarataman: birinchi ekrandan do‘konga joylashgacha, kerak bo‘lsa, backendini ham.
Download my résumé | Скачать резюме (EN) | Rezyumeni yuklash (EN)
Download résumé | Скачать резюме (EN) | Rezyumeni yuklash (EN)
A focus app that blocks the apps, categories and sites that steal your attention. | Приложение для концентрации: блокирует приложения, категории и сайты, которые отвлекают. | Diqqatni jamlash ilovasi: chalg‘ituvchi ilovalar, toifalar va saytlarni bloklaydi.
Built in SwiftUI on Apple’s Screen Time APIs. Blocks start and end on schedule even when the app is closed, and nothing leaves the phone. An Android version in Kotlin and Jetpack Compose is in progress. | Написано на SwiftUI с использованием Screen Time API от Apple. Блокировка включается и выключается по расписанию, даже если приложение закрыто, а данные не покидают телефон. Версия для Android на Kotlin и Jetpack Compose в разработке. | SwiftUI’da, Apple’ning Screen Time API’lari asosida yozilgan. Bloklash ilova yopiq bo‘lsa ham jadval bo‘yicha yoqiladi va o‘chadi, ma’lumotlar esa telefondan chiqmaydi. Kotlin va Jetpack Compose’dagi Android versiyasi ishlab chiqilmoqda.
Platform | Платформа | Platforma
Status | Статус | Holati
Built with | Технологии | Texnologiya
Languages | Языки | Tillar
On the App Store | В App Store | App Store’da
View on the App Store | Открыть в App Store | App Store’da ko‘rish
A taxi app. The passenger orders in one tap, the driver accepts, and both follow the ride live. | Приложение такси. Пассажир заказывает в одно касание, водитель принимает заказ, и оба следят за поездкой в реальном времени. | Taksi ilovasi. Yo‘lovchi bir bosishda buyurtma beradi, haydovchi qabul qiladi va ikkalasi safarni jonli kuzatadi.
Two Flutter apps, one for passengers and one for drivers, stay in step over sockets. The car moves on the passenger’s map, and the driver’s taximeter sends the fare to both phones. I also built the backend and the admin panel. | Два приложения на Flutter, для пассажира и для водителя, синхронизируются через сокеты. Машина движется на карте пассажира, а таксометр водителя передаёт стоимость на оба телефона. Бэкенд и админ-панель тоже моя работа. | Flutter’dagi ikki ilova, yo‘lovchi va haydovchi uchun, soketlar orqali bir-biriga bog‘langan. Mashina yo‘lovchi xaritasida harakatlanadi, haydovchining taksometri esa narxni ikkala telefonga yuboradi. Backend va admin panelni ham o‘zim yaratganman.
On Google Play, 1K+ downloads | В Google Play, более 1000 скачиваний | Google Play’da, 1000+ yuklab olish
Market | Рынок | Bozor
Uzbekistan | Узбекистан | O‘zbekiston
View on Google Play | Открыть в Google Play | Google Play’da ko‘rish
Source code | Исходный код | Manba kodi
A learning app where children ask an AI character anything and get answers made for their age. | Обучающее приложение: дети задают ИИ-персонажу любые вопросы и получают ответы для своего возраста. | Ta’lim ilovasi: bolalar AI qahramonga istalgan savolni berib, yoshiga mos javob oladi.
Client work for HuntedHive in Australia, where I was a Flutter developer. Children can type or talk to their character and return to earlier chats, while parents set the prompts and safety controls. | Заказной проект для HuntedHive из Австралии, моя роль: Flutter-разработчик. Дети пишут персонажу или говорят с ним голосом и возвращаются к прошлым чатам, а родители настраивают подсказки и безопасность. | Avstraliyadagi HuntedHive uchun buyurtma loyiha, unda Flutter dasturchi bo‘lib ishlaganman. Bolalar qahramonga yozadi yoki u bilan gaplashadi va oldingi suhbatlarga qaytadi, ota-onalar esa ko‘rsatmalar va xavfsizlikni sozlaydi.
iPhone and iPad, iOS 13+ | iPhone и iPad, iOS 13+ | iPhone va iPad, iOS 13+
Flutter, AI chat, voice chat, text to speech | Flutter, ИИ-чат, голосовой чат, озвучивание текста | Flutter, AI chat, ovozli chat, matnni ovozga aylantirish
Client | Клиент | Mijoz
A calm, colourful day planner that turns your to‑dos into a stack of cards. | Спокойный и яркий планировщик дня, который превращает дела в стопку карточек. | Ishlaringizni kartochkalar to‘plamiga aylantiradigan sokin va rang-barang kun rejalashtirgichi.
A native app for Mac and iPhone with a focus timer, habits and quick entry from anywhere on the Mac. Lists sync through your own iCloud, so there is no account to create. | Нативное приложение для Mac и iPhone с таймером концентрации, привычками и быстрым вводом из любого места на Mac. Списки синхронизируются через ваш iCloud, поэтому создавать аккаунт не нужно. | Mac va iPhone uchun nativ ilova: diqqat taymeri, odatlar va Mac’ning istalgan joyidan tez yozib qo‘yish. Ro‘yxatlar o‘zingizning iCloud orqali sinxronlanadi, shuning uchun hisob ochish shart emas.
iPhone and Mac | iPhone и Mac | iPhone va Mac
Coming soon | Скоро выйдет | Tez orada
Swift, iCloud sync, widgets, Siri and Shortcuts | Swift, синхронизация iCloud, виджеты, Siri и Команды | Swift, iCloud sinxronlash, vidjetlar, Siri va Shortcuts
Price | Цена | Narxi
One purchase, no subscription | Разовая покупка, без подписки | Bir martalik xarid, obunasiz
Visit task24.app | Перейти на task24.app | task24.app saytiga o‘tish
One codebase for iPhone and Android, for products that need both quickly. | Один код для iPhone и Android, когда обе версии нужны быстро. | iPhone va Android uchun yagona kod: ikkalasi ham tez kerak bo‘lganda.
Native iPhone and Mac apps that use what the system offers. | Нативные приложения для iPhone и Mac, которые используют возможности системы. | Tizim imkoniyatlaridan foydalanadigan nativ iPhone va Mac ilovalari.
Native Android with a modern, declarative interface. | Нативный Android с современным декларативным интерфейсом. | Zamonaviy, deklarativ interfeysli nativ Android.
I also write the server side: Node.js, TypeScript, NestJS, PostgreSQL and Docker, with React for admin panels. | Серверную часть тоже пишу: Node.js, TypeScript, NestJS, PostgreSQL и Docker, а для админ-панелей React. | Server qismini ham yozaman: Node.js, TypeScript, NestJS, PostgreSQL va Docker, admin panellar uchun esa React.
2025 to now | с 2025 года | 2025 – hozir
2024 to 2025 | 2024–2025 | 2024–2025
2023 to 2025 | 2023–2025 | 2023–2025
2022 to 2023 | 2022–2023 | 2022–2023
Freelance developer | Разработчик-фрилансер | Frilans dasturchi
Remote | Удалённо | Masofaviy
Mobile and web apps for clients, taken from nothing to production. | Мобильные и веб-приложения для клиентов: с нуля до запуска. | Mijozlar uchun mobil va veb ilovalar: noldan ishga tushirishgacha.
Flutter developer | Flutter-разработчик | Flutter dasturchi
HuntedHive, Australia | HuntedHive, Австралия | HuntedHive, Avstraliya
Worked on | Работа над | 
, working in English with an international team. | в международной команде, на английском языке. | ilovasi ustida xalqaro jamoada, ingliz tilida ishladim.
Full-stack developer | Full-stack разработчик | Full-stack dasturchi
Progress Solution Technologies, Tashkent | Progress Solution Technologies, Ташкент | Progress Solution Technologies, Toshkent
Worked on the mobile, web and backend sides of the | Мобильная, веб- и серверная части учебной платформы | 
learning platform. | . | ta’lim platformasining mobil, veb va backend qismlarida ishladim.
Frontend developer | Frontend-разработчик | Frontend dasturchi
Sugurtabozor.uz, Tashkent | Sugurtabozor.uz, Ташкент | Sugurtabozor.uz, Toshkent
Built the frontend of an insurance marketplace startup. | Фронтенд стартапа, маркетплейса страховых услуг. | Sug‘urta bozori startapining frontend qismini yaratdim.
BSc Business Information Systems | Бакалавр, бизнес-информационные системы | Biznes axborot tizimlari, bakalavr
Westminster International University in Tashkent | Международный Вестминстерский университет в Ташкенте | Toshkentdagi Xalqaro Vestminster universiteti
English at C1 level, Uzbek native. | Английский на уровне C1, узбекский родной. | Ingliz tili C1 darajada, o‘zbek tili ona tilim.
Have an app to build? | Нужно приложение? | Ilova kerakmi?
Tell me what it should do and who it is for. Telegram is the fastest way to reach me. | Расскажите, что оно должно делать и для кого. Быстрее всего я отвечаю в Telegram. | U nima qilishi va kim uchunligini yozing. Telegram’da eng tez javob beraman.
App Store page | Страница в App Store | App Store sahifam
Back to top | Наверх | Yuqoriga
Main | Основное меню | Asosiy menyu
Language | Язык | Til
Close-ups from my apps | Крупные планы моих приложений | Ilovalarimdan yaqin kadrlar
Map with a taxi driving to the passenger | Карта, на которой такси едет к пассажиру | Yo‘lovchi tomon kelayotgan taksi xaritada
Focus timer at 24:57 | Таймер концентрации, 24:57 | Diqqat taymeri, 24:57
Coloured project cards | Цветные карточки проектов | Rangli loyiha kartochkalari
Cartoon caterpillar in glasses and a lab coat | Мультяшная гусеница в очках и халате | Ko‘zoynak va xalat kiygan multfilm qurti
Shohjahon Ibrohimov, mobile developer | Shohjahon Ibrohimov, мобильный разработчик | Shohjahon Ibrohimov, mobil dasturchi
Mobile apps in Flutter, Swift and Kotlin. | Мобильные приложения на Flutter, Swift и Kotlin. | Flutter, Swift va Kotlin’da mobil ilovalar.
Shohjahon Ibrohimov builds mobile apps in Flutter, Swift and Kotlin. See Stillio, OPKET, Curious Caterpillars and Task24. | Shohjahon Ibrohimov, мобильный разработчик: Flutter, Swift и Kotlin. Приложения Stillio, OPKET, Curious Caterpillars и Task24. | Shohjahon Ibrohimov, mobil dasturchi: Flutter, Swift va Kotlin. Ilovalar: Stillio, OPKET, Curious Caterpillars va Task24.
home:Home,block:Block,session:Session,stats:Statistics | home:Главная,block:Блок,session:Сеанс,stats:Статистика | home:Asosiy,block:Bloklash,session:Seans,stats:Statistika
Passenger,Driver | Пассажир,Водитель | Yo‘lovchi,Haydovchi
home+driver-home:Ready,search+driver-offer:Order,arriving+driver-route:Pickup,done+driver-meter:Finish | home+driver-home:Готовы,search+driver-offer:Заказ,arriving+driver-route:Подача,done+driver-meter:Финиш | home+driver-home:Tayyor,search+driver-offer:Buyurtma,arriving+driver-route:Kutish,done+driver-meter:Yakun
welcome:Welcome,ask:Ask,answer:Answer | welcome:Начало,ask:Вопрос,answer:Ответ | welcome:Kirish,ask:Savol,answer:Javob
home:Home,today:Today,project:Project,upcoming:Upcoming | home:Главная,today:Сегодня,project:Проект,upcoming:Планы | home:Asosiy,today:Bugun,project:Loyiha,upcoming:Rejalar
"""
# Names and technical lists stay the same in every language
SAME = re.compile(r'^(EN|RU|UZ|\W*|\d+|UTC\+5|Shohjahon|\.dev|Shohjahon Ibrohimov|Stillio|OPKET|Curious Caterpillars|Task24|Flutter|Swift|Kotlin|Android|GitHub|'
                  r'Profi University|Hunted Hive Pty Ltd|iPhone, iOS 17\+|Telegram @ibroheemov|© \d+ Shohjahon Ibrohimov|2026|'
                  r'SwiftUI, .*|Dart, .*|Jetpack Compose, .*|Flutter, BLoC, .*)$')
ATTRS = 'alt|aria-label|content|data-pair|data-screens'
SITE = 'https://ibroheemov.github.io/'

rows = [[c.strip() for c in line.split(' | ')] if line.count(' | ') == 2 else sys.exit(f'Need 3 columns: {line}')
        for line in (l + ' ' if l.endswith('|') else l for l in TEXT.strip().split('\n'))]
root = os.path.dirname(os.path.abspath(__file__))
page = open(f'{root}/index.html', encoding='utf-8').read()

for col, lang in ((1, 'ru'), (2, 'uz')):
    words = {r[0]: r[col] for r in rows}
    missing, used = [], set()

    def tr(text, strict=True):
        key = text.strip()
        if key in words:
            used.add(key)
            lead = ' ' if text[:1] == ' ' and words[key][:1] != '.' else ''
            if key[:1] == ',' and words[key][:1] not in ',.':
                lead = ' '
            return lead + words[key] + (' ' if text[-1:] == ' ' and words[key] else '')
        if strict and not SAME.match(key.replace('&nbsp;', ' ')):
            missing.append(key)
        return text

    head, body = page.split('<body', 1)
    head = re.sub(r'<script>.*?</script>\n', '', head, flags=re.S)  # language detection belongs to the front page only
    out = head + '<body' + re.sub(r'(?<=>)([^<>]+)(?=<)', lambda m: tr(m[1]) if m[1].strip() else m[1], body)
    out = re.sub(rf'\b({ATTRS})="([^"]+)"', lambda m: f'{m[1]}="{tr(m[2], m[1] not in ("content",) and m[2] not in ("English", "Русский", "O‘zbekcha"))}"', out)
    out = re.sub(r'\b(href|src)="(?!https?:|#|\.\./)([^"]*)"', r'\1="../\2"', out)
    out = out.replace('<html lang="en">', f'<html lang="{lang}">')
    out = out.replace(f'rel="canonical" href="{SITE}"', f'rel="canonical" href="{SITE}{lang}/"').replace(f'og:url" content="{SITE}"', f'og:url" content="{SITE}{lang}/"')
    out = out.replace(' aria-current="true"', '').replace(f'data-lang="{lang}"', f'data-lang="{lang}" aria-current="true"')
    if lang == 'ru':  # Archivo has no Cyrillic letters
        out = out.replace('family=Archivo:wdth,wght@100..125,400..800', 'family=Archivo:wdth,wght@100..125,400..800&family=Roboto+Flex:wdth,wght@100..125,400..800')
    if missing:
        sys.exit(f'{lang}: no translation for:\n  ' + '\n  '.join(missing))
    unused = set(words) - used
    if unused:
        sys.exit(f'{lang}: English text not found in index.html:\n  ' + '\n  '.join(sorted(unused)))
    os.makedirs(f'{root}/{lang}', exist_ok=True)
    open(f'{root}/{lang}/index.html', 'w', encoding='utf-8').write(out)
    print(lang, 'ok', len(used), 'texts')
