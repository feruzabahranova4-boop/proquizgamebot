import random
import os

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ.get("TOKEN")
    TOKEN = file.read().strip()


FUTBOL_SAVOLLARI = [
    ("Neymar qaysi davlat futbolchisi?", "braziliya"),
    ("Messi qaysi davlat futbolchisi?", "argentina"),
    ("Cristiano Ronaldo qaysi davlat futbolchisi?", "portugaliya"),
    ("Mbappe qaysi davlat futbolchisi?", "fransiya"),
    ("Haaland qaysi davlat futbolchisi?", "norvegiya"),
    ("Vinicius Junior qaysi davlat futbolchisi?", "braziliya"),
    ("Luka Modric qaysi davlat futbolchisi?", "xorvatiya"),
    ("Lewandowski qaysi davlat futbolchisi?", "polsha"),
    ("Mohamed Salah qaysi davlat futbolchisi?", "misr"),
    ("Harry Kane qaysi davlat futbolchisi?", "angliya"),
    ("Kevin De Bruyne qaysi davlat futbolchisi?", "belgiya"),
    ("Sadio Mane qaysi davlat futbolchisi?", "senegal"),
    ("Son Heung-min qaysi davlat futbolchisi?", "janubiy koreya"),
    ("Karim Benzema qaysi davlat futbolchisi?", "fransiya"),
    ("Zlatan Ibrahimovic qaysi davlat futbolchisi?", "shvetsiya"),
    ("Andres Iniesta qaysi davlat futbolchisi?", "ispaniya"),
    ("Xavi qaysi davlat futbolchisi?", "ispaniya"),
    ("Ronaldinho qaysi davlat futbolchisi?", "braziliya"),
    ("Kaka qaysi davlat futbolchisi?", "braziliya"),
    ("David Beckham qaysi davlat futbolchisi?", "angliya"),
    ("Pele qaysi davlat futbolchisi?", "braziliya"),
    ("Maradona qaysi davlat futbolchisi?", "argentina"),
    ("Zidane qaysi davlat futbolchisi?", "fransiya"),
    ("Thierry Henry qaysi davlat futbolchisi?", "fransiya"),
    ("Ronaldo Nazario qaysi davlat futbolchisi?", "braziliya"),
    ("Paolo Maldini qaysi davlat futbolchisi?", "italiya"),
    ("Iker Casillas qaysi davlat futbolchisi?", "ispaniya"),
    ("Gianluigi Buffon qaysi davlat futbolchisi?", "italiya"),
    ("Erling Haaland qaysi davlat futbolchisi?", "norvegiya"),
    ("Jude Bellingham qaysi davlat futbolchisi?", "angliya"),
    ("Pedri qaysi davlat futbolchisi?", "ispaniya"),
    ("Gavi qaysi davlat futbolchisi?", "ispaniya"),
    ("Raphinha qaysi davlat futbolchisi?", "braziliya"),
    ("Lautaro Martinez qaysi davlat futbolchisi?", "argentina"),
    ("Federico Valverde qaysi davlat futbolchisi?", "urugvay"),
    ("Antoine Griezmann qaysi davlat futbolchisi?", "fransiya"),
    ("Virgil van Dijk qaysi davlat futbolchisi?", "niderlandiya"),
    ("Manuel Neuer qaysi davlat futbolchisi?", "germaniya"),
    ("Thibaut Courtois qaysi davlat futbolchisi?", "belgiya"),
    ("Alisson Becker qaysi davlat futbolchisi?", "braziliya"),

    ("Real Madrid qaysi davlat klubi?", "ispaniya"),
    ("Barcelona qaysi davlat klubi?", "ispaniya"),
    ("Manchester United qaysi davlat klubi?", "angliya"),
    ("Manchester City qaysi davlat klubi?", "angliya"),
    ("Liverpool qaysi davlat klubi?", "angliya"),
    ("Chelsea qaysi davlat klubi?", "angliya"),
    ("Arsenal qaysi davlat klubi?", "angliya"),
    ("Bayern Munich qaysi davlat klubi?", "germaniya"),
    ("Borussia Dortmund qaysi davlat klubi?", "germaniya"),
    ("PSG qaysi davlat klubi?", "fransiya"),
    ("Juventus qaysi davlat klubi?", "italiya"),
    ("AC Milan qaysi davlat klubi?", "italiya"),
    ("Inter qaysi davlat klubi?", "italiya"),
    ("Atletico Madrid qaysi davlat klubi?", "ispaniya"),
    ("Ajax qaysi davlat klubi?", "niderlandiya"),
    ("Porto qaysi davlat klubi?", "portugaliya"),
    ("Benfica qaysi davlat klubi?", "portugaliya"),
    ("Galatasaray qaysi davlat klubi?", "turkiya"),
    ("Al Hilal qaysi davlat klubi?", "saudiya arabistoni"),
    ("Flamengo qaysi davlat klubi?", "braziliya"),
    ("Napoli qaysi davlat klubi?", "italiya"),
    ("Roma qaysi davlat klubi?", "italiya"),
    ("Lazio qaysi davlat klubi?", "italiya"),
    ("Tottenham qaysi davlat klubi?", "angliya"),
    ("Newcastle United qaysi davlat klubi?", "angliya"),
    ("Sevilla qaysi davlat klubi?", "ispaniya"),
    ("Valencia qaysi davlat klubi?", "ispaniya"),
    ("Bayer Leverkusen qaysi davlat klubi?", "germaniya"),
    ("RB Leipzig qaysi davlat klubi?", "germaniya"),
    ("Monaco qaysi davlat klubi?", "fransiya"),
    ("Marseille qaysi davlat klubi?", "fransiya"),
    ("Lyon qaysi davlat klubi?", "fransiya"),
    ("Sporting CP qaysi davlat klubi?", "portugaliya"),
    ("Fenerbahce qaysi davlat klubi?", "turkiya"),
    ("Besiktas qaysi davlat klubi?", "turkiya"),
    ("River Plate qaysi davlat klubi?", "argentina"),
    ("Boca Juniors qaysi davlat klubi?", "argentina"),
    ("Santos qaysi davlat klubi?", "braziliya"),
    ("Inter Miami qaysi davlat klubi?", "aqsh"),
    ("Celtic qaysi davlat klubi?", "shotlandiya"),

    ("Neymar Barcelona klubida o'ynaganmi?", "ha"),
    ("Messi PSG klubida o'ynaganmi?", "ha"),
    ("Ronaldo Real Madrid klubida o'ynaganmi?", "ha"),
    ("Mbappe PSG klubida o'ynaganmi?", "ha"),
    ("Haaland Manchester Cityda o'ynaganmi?", "ha"),
    ("Benzema Real Madridda o'ynaganmi?", "ha"),
    ("Lewandowski Bayern Munichda o'ynaganmi?", "ha"),
    ("Suarez Liverpoolda o'ynaganmi?", "ha"),
    ("Modric Tottenhamda o'ynaganmi?", "ha"),
    ("Salah Chelsea klubida o'ynaganmi?", "ha"),
    ("Ramos PSG klubida o'ynaganmi?", "ha"),
    ("Beckham Manchester Unitedda o'ynaganmi?", "ha"),
    ("Ronaldinho Barcelona klubida o'ynaganmi?", "ha"),
    ("Kaka AC Milan klubida o'ynaganmi?", "ha"),
    ("Zlatan PSG klubida o'ynaganmi?", "ha"),
    ("Griezmann Atletico Madridda o'ynaganmi?", "ha"),
    ("Coutinho Liverpoolda o'ynaganmi?", "ha"),
    ("Hazard Chelsea klubida o'ynaganmi?", "ha"),
    ("Rooney Manchester Unitedda o'ynaganmi?", "ha"),
    ("Pirlo Juventusda o'ynaganmi?", "ha"),
    ("Cristiano Ronaldo Juventusda o'ynaganmi?", "ha"),
    ("Neymar PSG klubida o'ynaganmi?", "ha"),
    ("Messi Barcelona klubida o'ynaganmi?", "ha"),
    ("Pele Santos klubida o'ynaganmi?", "ha"),
    ("Maradona Napoli klubida o'ynaganmi?", "ha"),
    ("Zidane Real Madridda o'ynaganmi?", "ha"),
    ("Henry Arsenalda o'ynaganmi?", "ha"),
    ("Van Dijk Liverpoolda o'ynaganmi?", "ha"),
    ("De Bruyne Manchester Cityda o'ynaganmi?", "ha"),
    ("Casillas Real Madridda o'ynaganmi?", "ha"),
    ("Maldini AC Milan klubida o'ynaganmi?", "ha"),
    ("Buffon Juventusda o'ynaganmi?", "ha"),
    ("Figo Real Madridda o'ynaganmi?", "ha"),
    ("Eto'o Barcelona klubida o'ynaganmi?", "ha"),
    ("Drogba Chelsea klubida o'ynaganmi?", "ha"),
    ("Yaya Toure Manchester Cityda o'ynaganmi?", "ha"),
    ("Fabregas Arsenalda o'ynaganmi?", "ha"),
    ("Ozil Arsenalda o'ynaganmi?", "ha"),
    ("Kroos Real Madridda o'ynaganmi?", "ha"),
    ("Bale Real Madridda o'ynaganmi?", "ha"),

    ("Jahon chempionati necha yilda bir o'tkaziladi?", "4"),
    ("Futbol jamoasida maydonda nechta o'yinchi bo'ladi?", "11"),
    ("Futbol uchrashuvining asosiy vaqti necha daqiqa?", "90"),
    ("Penalti nuqtasi darvozadan necha metr uzoqda?", "11"),
    ("Braziliya nechta Jahon chempionligini qo'lga kiritgan?", "5"),
    ("2022-yil Jahon chempioni qaysi davlat?", "argentina"),
    ("2018-yil Jahon chempioni qaysi davlat?", "fransiya"),
    ("2014-yil Jahon chempioni qaysi davlat?", "germaniya"),
    ("2010-yil Jahon chempioni qaysi davlat?", "ispaniya"),
    ("2006-yil Jahon chempioni qaysi davlat?", "italiya"),
    ("2002-yil Jahon chempioni qaysi davlat?", "braziliya"),
    ("1998-yil Jahon chempioni qaysi davlat?", "fransiya"),
    ("1994-yil Jahon chempioni qaysi davlat?", "braziliya"),
    ("1990-yil Jahon chempioni qaysi davlat?", "germaniya"),
    ("1986-yil Jahon chempioni qaysi davlat?", "argentina"),
    ("Futbolda darvozani qo'riqlaydigan o'yinchi kim?", "darvozabon"),
    ("Qizil kartochka nimani anglatadi?", "chetlatish"),
    ("Sariq kartochka nimani anglatadi?", "ogohlantirish"),
    ("UEFA Chempionlar Ligasi qaysi qit'ada o'tkaziladi?", "yevropa"),
    ("Futbol maydonida hakam nechta bo'ladi?", "1"),
    ("Bitta jamoada nechta darvozabon maydonda bo'ladi?", "1"),
    ("Futbol to'pini asosan qaysi tana qismi bilan o'ynashadi?", "oyoq"),
    ("Burchak zarbasi qaysi joydan bajariladi?", "burchak"),
    ("Futbolda ofsayd qoidasi nimaga tegishli?", "hujumchi"),
    ("Jahon chempionati 2022 qaysi davlatda o'tkazilgan?", "qatar"),
    ("Jahon chempionati 2018 qaysi davlatda o'tkazilgan?", "rossiya"),
    ("Jahon chempionati 2014 qaysi davlatda o'tkazilgan?", "braziliya"),
    ("Jahon chempionati 2010 qaysi davlatda o'tkazilgan?", "janubiy afrika"),
    ("Jahon chempionati 2006 qaysi davlatda o'tkazilgan?", "germaniya"),
    ("Jahon chempionati 2002 qaysi davlatlarda o'tkazilgan?", "yaponiya va koreya"),
    ("Jahon chempionati 1998 qaysi davlatda o'tkazilgan?", "fransiya"),
    ("Jahon chempionati 1994 qaysi davlatda o'tkazilgan?", "aqsh"),
    ("Jahon chempionati 1990 qaysi davlatda o'tkazilgan?", "italiya"),
    ("Jahon chempionati 1986 qaysi davlatda o'tkazilgan?", "meksika"),
    ("UEFA tashkiloti qaysi qit'a futbolini boshqaradi?", "yevropa"),
    ("FIFA tashkiloti qaysi sport bilan shug'ullanadi?", "futbol"),
    ("Futbolda penalti zarbasi qayerdan tepishadi?", "11 metr"),
    ("Futbolda tanaffus odatda necha daqiqa?", "15"),
    ("Futbol darvozasining ikki ustuni nima deb ataladi?", "ustun"),

    ("Pele qaysi davlat futbolchisi?", "braziliya"),
    ("Maradona qaysi davlat futbolchisi?", "argentina"),
    ("Johan Cruyff qaysi davlat futbolchisi?", "niderlandiya"),
    ("Franz Beckenbauer qaysi davlat futbolchisi?", "germaniya"),
    ("Zinedine Zidane qaysi davlat futbolchisi?", "fransiya"),
    ("Thierry Henry qaysi davlat futbolchisi?", "fransiya"),
    ("Ronaldo Nazario qaysi davlat futbolchisi?", "braziliya"),
    ("Paolo Maldini qaysi davlat futbolchisi?", "italiya"),
    ("Iker Casillas qaysi davlat futbolchisi?", "ispaniya"),
    ("Gianluigi Buffon qaysi davlat futbolchisi?", "italiya"),
    ("George Best qaysi davlat futbolchisi?", "shimoliy irlandiya"),
    ("Eusebio qaysi davlat futbolchisi?", "portugaliya"),
    ("Bobby Charlton qaysi davlat futbolchisi?", "angliya"),
    ("Ferenc Puskas qaysi davlat futbolchisi?", "vengriya"),
    ("Lev Yashin qaysi davlat futbolchisi?", "sovet ittifoqi"),
    ("Ruud Gullit qaysi davlat futbolchisi?", "niderlandiya"),
    ("Marco van Basten qaysi davlat futbolchisi?", "niderlandiya"),
    ("Rivaldo qaysi davlat futbolchisi?", "braziliya"),
    ("Cafu qaysi davlat futbolchisi?", "braziliya"),
    ("Roberto Carlos qaysi davlat futbolchisi?", "braziliya"),
    ("Gerd Muller qaysi davlat futbolchisi?", "germaniya"),
    ("Lothar Matthaus qaysi davlat futbolchisi?", "germaniya"),
    ("Andrea Pirlo qaysi davlat futbolchisi?", "italiya"),
    ("Francesco Totti qaysi davlat futbolchisi?", "italiya"),
    ("Steven Gerrard qaysi davlat futbolchisi?", "angliya"),
    ("Frank Lampard qaysi davlat futbolchisi?", "angliya"),
    ("Paul Scholes qaysi davlat futbolchisi?", "angliya"),
    ("Ryan Giggs qaysi davlat futbolchisi?", "uels"),
    ("Luis Figo qaysi davlat futbolchisi?", "portugaliya"),
    ("Didier Drogba qaysi davlat futbolchisi?", "kot-d'ivuar"),
    ("Samuel Eto'o qaysi davlat futbolchisi?", "kamerun"),
    ("Yaya Toure qaysi davlat futbolchisi?", "kot-d'ivuar"),
    ("George Weah qaysi davlat futbolchisi?", "liberiya"),
    ("Hristo Stoichkov qaysi davlat futbolchisi?", "bolgariya"),
    ("Andriy Shevchenko qaysi davlat futbolchisi?", "ukraina"),
    ("Pavel Nedved qaysi davlat futbolchisi?", "chexiya"),
    ("Michael Ballack qaysi davlat futbolchisi?", "germaniya"),
    ("Arjen Robben qaysi davlat futbolchisi?", "niderlandiya"),
    ("Franck Ribery qaysi davlat futbolchisi?", "fransiya"),
    ("Wayne Rooney qaysi davlat futbolchisi?", "angliya"),
]

MANTIQIY_SAVOLLAR = [
    ("Haftada nechta kun bor?", "7"),
    ("Bir yilda nechta oy bor?", "12"),
    ("5 + 5 nechaga teng?", "10"),
    ("10 dan keyin qaysi son keladi?", "11"),
    ("Uchburchakning nechta tomoni bor?", "3"),
    ("Bir sutkada necha soat bor?", "24"),
    ("2 × 6 nechaga teng?", "12"),
    ("100 dan oldingi son qaysi?", "99"),
    ("1 + 1 nechaga teng?", "2"),
    ("10 - 4 nechaga teng?", "6"),
    ("3 × 3 nechaga teng?", "9"),
    ("20 ning yarmi nechaga teng?", "10"),
    ("Bir soatda necha daqiqa bor?", "60"),
    ("Bir daqiqada necha soniya bor?", "60"),
    ("Kvadratning nechta tomoni bor?", "4"),
    ("Olti burchakning nechta tomoni bor?", "6"),
    ("Bir qo'lda nechta barmoq bor?", "5"),
    ("Ikki qo'lda nechta barmoq bor?", "10"),
    ("15 + 5 nechaga teng?", "20"),
    ("30 - 10 nechaga teng?", "20"),
    ("4 × 4 nechaga teng?", "16"),
    ("50 ning yarmi nechaga teng?", "25"),
    ("100 + 100 nechaga teng?", "200"),
    ("9 × 2 nechaga teng?", "18"),
    ("81 ning kvadrat ildizi nechaga teng?", "9"),
    ("Bir haftada necha soat bor?", "168"),
    ("Bir yilda necha fasl bor?", "4"),
    ("Fevral oyida odatda necha kun bor?", "28"),
    ("Kabisa yilida fevralda necha kun bor?", "29"),
    ("10 ning kvadrati nechaga teng?", "100"),

    ("Qaysi biri og'ir: 1 kg temirmi yoki 1 kg paxtami?", "teng"),
    ("3 ta olmaning 2 tasini olsang, nechta olma olgan bo'lasan?", "2"),
    ("Bir daraxtda 5 ta qush bor. Yana 2 tasi keldi. Jami nechta?", "7"),
    ("2 ta ota va 2 ta o'g'il 3 ta olma oldi. Har biri bittadan oldi. Nechta odam bor?", "3"),
    ("Bir oyda kamida necha kun bo'ladi?", "28"),
    ("Qaysi son juft: 7 yoki 8?", "8"),
    ("Qaysi son toq: 12 yoki 15?", "15"),
    ("1 dan 10 gacha nechta son bor?", "10"),
    ("50 dan keyin qaysi son keladi?", "51"),
    ("100 dan keyin qaysi son keladi?", "101"),
    ("7 + 8 nechaga teng?", "15"),
    ("12 - 5 nechaga teng?", "7"),
    ("6 × 7 nechaga teng?", "42"),
    ("48 ÷ 6 nechaga teng?", "8"),
    ("144 ÷ 12 nechaga teng?", "12"),
    ("25 + 25 nechaga teng?", "50"),
    ("90 - 45 nechaga teng?", "45"),
    ("11 × 11 nechaga teng?", "121"),
    ("1000 dan 1 ayirsak nechchi qoladi?", "999"),
    ("2 ning 5-darajasi nechaga teng?", "32"),

    ("Qaysi oyda 28 kun bor?", "hammasida"),
    ("Elektr poyezd tutuni qaysi tomonga ketadi?", "tutun yo'q"),
    ("Yomg'irda nima ho'l bo'ladi?", "yer"),
    ("Suv muzlaganda nimaga aylanadi?", "muz"),
    ("Muz eriganda nimaga aylanadi?", "suv"),
    ("Kunduzi osmonda nima porlaydi?", "quyosh"),
    ("Kechasi osmonda nima ko'rinadi?", "oy"),
    ("Qaysi hayvon sut beradi?", "sigir"),
    ("Qaysi qush tuxum qo'yadi?", "tovuq"),
    ("Baliq qayerda yashaydi?", "suv"),
    ("Olovni o'chirish uchun ko'pincha nima ishlatiladi?", "suv"),
    ("Qishda ob-havo qanday bo'ladi?", "sovuq"),
    ("Yozda ob-havo qanday bo'ladi?", "issiq"),
    ("O'simlik o'sishi uchun nima kerak?", "suv"),
    ("Inson nechta ko'zga ega?", "2"),
    ("O'rgimchakning nechta oyog'i bor?", "8"),
    ("Mushukning nechta oyog'i bor?", "4"),
    ("Bir juft oyoq nechta oyoq?", "2"),
    ("Bir juft qo'l nechta qo'l?", "2"),
    ("Qaysi fasldan keyin yoz keladi?", "bahor"),

    ("20 + 30 nechaga teng?", "50"),
    ("100 - 25 nechaga teng?", "75"),
    ("8 × 8 nechaga teng?", "64"),
    ("72 ÷ 8 nechaga teng?", "9"),
    ("13 + 17 nechaga teng?", "30"),
    ("45 + 55 nechaga teng?", "100"),
    ("200 - 75 nechaga teng?", "125"),
    ("9 × 9 nechaga teng?", "81"),
    ("121 ning kvadrat ildizi nechaga teng?", "11"),
    ("144 ning kvadrat ildizi nechaga teng?", "12"),
    ("1 kilometr necha metr?", "1000"),
    ("1 metr necha santimetr?", "100"),
    ("1 kilogramm necha gramm?", "1000"),
    ("Yarim soat necha daqiqa?", "30"),
    ("Bir chorak soat necha daqiqa?", "15"),
    ("3 soat necha daqiqa?", "180"),
    ("2 kun necha soat?", "48"),
    ("5 hafta necha kun?", "35"),
    ("12 × 12 nechaga teng?", "144"),
    ("15 × 4 nechaga teng?", "60"),

    ("Ketma-ketlikni davom ettir: 2, 4, 6, 8, ?", "10"),
    ("Ketma-ketlikni davom ettir: 5, 10, 15, 20, ?", "25"),
    ("Ketma-ketlikni davom ettir: 1, 3, 5, 7, ?", "9"),
    ("Ketma-ketlikni davom ettir: 10, 20, 30, 40, ?", "50"),
    ("Ketma-ketlikni davom ettir: 3, 6, 9, 12, ?", "15"),
    ("Ketma-ketlikni davom ettir: 1, 2, 4, 8, ?", "16"),
    ("Ketma-ketlikni davom ettir: 100, 90, 80, 70, ?", "60"),
    ("Ketma-ketlikni davom ettir: 2, 5, 8, 11, ?", "14"),
    ("Ketma-ketlikni davom ettir: 4, 8, 12, 16, ?", "20"),
    ("Ketma-ketlikni davom ettir: 1, 4, 9, 16, ?", "25"),

    ("Agar bugun dushanba bo'lsa, ertaga qaysi kun?", "seshanba"),
    ("Agar bugun juma bo'lsa, ertaga qaysi kun?", "shanba"),
    ("Yakshanbadan keyin qaysi kun keladi?", "dushanba"),
    ("Chorshanbadan oldin qaysi kun?", "seshanba"),
    ("Seshanbadan 2 kun keyin qaysi kun?", "payshanba"),
    ("Jumadan 3 kun keyin qaysi kun?", "dushanba"),
    ("Yilning birinchi oyi qaysi?", "yanvar"),
    ("Yilning oxirgi oyi qaysi?", "dekabr"),
    ("Yilning o'rtasidagi 6-oy qaysi?", "iyun"),
    ("Yilning 9-oyi qaysi?", "sentabr"),

    ("5 ta odamning har birida 2 tadan qo'l bor. Jami nechta qo'l?", "10"),
    ("4 ta mushukning jami nechta oyog'i bor?", "16"),
    ("3 ta velosipedning jami nechta g'ildiragi bor?", "6"),
    ("5 ta mashinaning jami nechta g'ildiragi bor?", "20"),
    ("2 ta uchburchakning jami nechta tomoni bor?", "6"),
    ("3 ta kvadratning jami nechta tomoni bor?", "12"),
    ("Bir o'quvchida 5 ta ruchka bor. 3 o'quvchida nechta?", "15"),
    ("10 ta konfetni 2 bolaga teng bo'lsak, har biriga nechta?", "5"),
    ("24 ta olmani 4 kishiga teng taqsimlasak, har biriga nechta?", "6"),
    ("18 ta kitobni 3 javonga teng qo'ysak, har biriga nechta?", "6"),

    ("Eng kichik ikki xonali son qaysi?", "10"),
    ("Eng katta bir xonali son qaysi?", "9"),
    ("Eng kichik uch xonali son qaysi?", "100"),
    ("Eng katta ikki xonali son qaysi?", "99"),
    ("Nolga 5 qo'shsak nechchi bo'ladi?", "5"),
    ("Har qanday songa 0 qo'shilsa nima bo'ladi?", "o'zi"),
    ("Har qanday son 1 ga ko'paytirilsa nima bo'ladi?", "o'zi"),
    ("5 ni 0 ga ko'paytirsak nechchi?", "0"),
    ("100 ni 10 ga bo'lsak nechchi?", "10"),
    ("1 ni 1 ga bo'lsak nechchi?", "1"),

    ("Bir qo'lda 5 barmoq bo'lsa, 4 qo'lda nechta?", "20"),
    ("Bir haftada 7 kun bo'lsa, 3 haftada nechta?", "21"),
    ("Bir qutida 6 ta shar bor. 5 qutida nechta?", "30"),
    ("Bir soat 60 daqiqa. 4 soat necha daqiqa?", "240"),
    ("Bir kunda 24 soat. 3 kunda necha soat?", "72"),
    ("Bir yilda 12 oy. 5 yilda necha oy?", "60"),
    ("Bir juft paypoq 2 dona. 6 juftda nechta?", "12"),
    ("Bir velosipedda 2 g'ildirak. 7 velosipedda nechta?", "14"),
    ("Bir mashinada 4 g'ildirak. 8 mashinada nechta?", "32"),
    ("Bir sinfda 20 o'quvchi. 2 sinfda nechta?", "40"),

    ("Agar 10 ta shamdan 2 tasi o'chsa, nechta sham qoladi?", "10"),
    ("Daraxtda 10 ta olma bor edi. 3 tasi uzildi. Nechta qoldi?", "7"),
    ("Savatda 8 ta tuxum bor. 2 tasi olindi. Nechta qoldi?", "6"),
    ("5 ta qushdan 2 tasi uchib ketdi. Nechta qoldi?", "3"),
    ("Xonada 4 burchak bor. Har burchakda bittadan mushuk. Nechta mushuk?", "4"),
    ("Bir oilada 2 ota-ona va 3 farzand bor. Jami nechta odam?", "5"),
    ("Bir qo'lda 5 barmoq. 10 barmoq nechta qo'l?", "2"),
    ("Agar 2 ta sham yonib turgan bo'lsa, yana 3 ta yoqilsa, jami nechta yonadi?", "5"),
    ("8 ning yarmiga 2 qo'shsak nechchi bo'ladi?", "6"),
    ("10 ning yarmiga 5 qo'shsak nechchi bo'ladi?", "10"),

    ("Qaysi son 2 ga ham, 5 ga ham bo'linadi: 10 yoki 13?", "10"),
    ("Qaysi son 3 ga bo'linadi: 12 yoki 14?", "12"),
    ("Qaysi son 5 ga bo'linadi: 21 yoki 25?", "25"),
    ("Qaysi son 10 ga bo'linadi: 30 yoki 33?", "30"),
    ("7 ning ikki baravari nechaga teng?", "14"),
    ("9 ning uch baravari nechaga teng?", "27"),
    ("12 ning ikki baravari nechaga teng?", "24"),
    ("40 ning choragi nechaga teng?", "10"),
    ("100 ning choragi nechaga teng?", "25"),
    ("80 ning yarmi nechaga teng?", "40"),

    ("Uchta ketma-ket son: 1, 2, 3. Keyingi son?", "4"),
    ("10, 9, 8, 7 ketma-ketligidagi keyingi son?", "6"),
    ("2, 4, 8, 16 ketma-ketligidagi keyingi son?", "32"),
    ("1, 10, 100 ketma-ketligidagi keyingi son?", "1000"),
    ("50, 45, 40, 35 ketma-ketligidagi keyingi son?", "30"),
    ("6, 12, 18, 24 ketma-ketligidagi keyingi son?", "30"),
    ("11, 22, 33, 44 ketma-ketligidagi keyingi son?", "55"),
    ("9, 18, 27, 36 ketma-ketligidagi keyingi son?", "45"),
    ("100, 200, 300 ketma-ketligidagi keyingi son?", "400"),
    ("64, 32, 16, 8 ketma-ketligidagi keyingi son?", "4"),

    ("Bir kilogrammda necha gramm bor?", "1000"),
    ("Bir litrda necha millilitr bor?", "1000"),
    ("Bir asr necha yil?", "100"),
    ("Yarim asr necha yil?", "50"),
    ("Bir o'n yillik necha yil?", "10"),
    ("Bir ming yillik necha yil?", "1000"),
    ("Bir sutka necha daqiqa?", "1440"),
    ("Ikki sutka necha soat?", "48"),
    ("Bir soatning yarmi necha daqiqa?", "30"),
    ("Bir daqiqaning yarmi necha soniya?", "30"),

    ("Qaysi biri tezroq: piyoda yurishmi yoki mashinada yurishmi?", "mashinada"),
    ("Qaysi biri avval keladi: tongmi yoki kechmi?", "tong"),
    ("Qaysi biri katta: 100 yoki 99?", "100"),
    ("Qaysi biri kichik: 0 yoki 1?", "0"),
    ("Qaysi biri uzun: metrmi yoki kilometr?", "kilometr"),
    ("Qaysi biri og'ir: tonnami yoki kilogramm?", "tonna"),
    ("Qaysi biri sovuqroq: muzmi yoki qaynoq suv?", "muz"),
    ("Qaysi biri yorug'lik beradi: quyoshmi yoki toshmi?", "quyosh"),
    ("Qaysi biri suzadi: baliqmi yoki mushuk?", "baliq"),
    ("Qaysi biri uchadi: samolyotmi yoki avtomobil?", "samolyot"),

    ("Agar 3 ta qalamga yana 4 ta qo'shsak nechta bo'ladi?", "7"),
    ("Agar 20 ta kitobdan 5 tasi berilsa nechta qoladi?", "15"),
    ("Agar 6 ta likopchaga 2 tadan olma qo'yilsa nechta olma kerak?", "12"),
    ("Agar 9 ta odam 3 tadan guruhga bo'linsa nechta guruh?", "3"),
    ("Agar 36 ta konfet 6 kishiga bo'linsa har biriga nechta?", "6"),
    ("Agar 7 ta qutida 7 tadan shar bo'lsa jami nechta?", "49"),
    ("Agar 4 ta daftar 12 ming so'm bo'lsa, bittasi necha ming?", "3"),
    ("Agar 5 ta ruchka 25 ming so'm bo'lsa, bittasi necha ming?", "5"),
    ("Agar 3 ta kitob 30 ming so'm bo'lsa, bittasi necha ming?", "10"),
    ("Agar 2 ta chipta 40 ming so'm bo'lsa, bittasi necha ming?", "20"),

    ("Bir sonni 2 ga ko'paytirib 10 oldik. Boshlang'ich son nechchi?", "5"),
    ("Bir songa 5 qo'shib 12 oldik. Boshlang'ich son nechchi?", "7"),
    ("Bir sondan 4 ayirib 6 oldik. Boshlang'ich son nechchi?", "10"),
    ("Bir sonni 3 ga ko'paytirib 21 oldik. Boshlang'ich son nechchi?", "7"),
    ("Bir sonni 5 ga bo'lib 4 oldik. Boshlang'ich son nechchi?", "20"),
    ("Bir sonning yarmi 15. O'sha son nechchi?", "30"),
    ("Bir sonning choragi 5. O'sha son nechchi?", "20"),
    ("Bir sonning ikki baravari 18. O'sha son nechchi?", "9"),
    ("Bir sonning uch baravari 27. O'sha son nechchi?", "9"),
    ("Bir sonning 10 ga ko'paytmasi 80. O'sha son nechchi?", "8"),

    ("1, 1, 2, 3, 5, 8 ketma-ketligidagi keyingi son?", "13"),
    ("1, 2, 3, 4, 5 ketma-ketligidagi keyingi son?", "6"),
    ("3, 9, 27 ketma-ketligidagi keyingi son?", "81"),
    ("5, 25, 125 ketma-ketligidagi keyingi son?", "625"),
    ("2, 6, 18, 54 ketma-ketligidagi keyingi son?", "162"),
    ("100, 50, 25 ketma-ketligidagi keyingi son?", "12.5"),
    ("1, 4, 7, 10 ketma-ketligidagi keyingi son?", "13"),
    ("20, 18, 16, 14 ketma-ketligidagi keyingi son?", "12"),
    ("7, 14, 21, 28 ketma-ketligidagi keyingi son?", "35"),
    ("2, 3, 5, 8, 12 ketma-ketligidagi keyingi son?", "17"),
]
def keyingi_mantiqiy_savol(context):
    qolgan = context.user_data.get("mantiq_qolgan", [])

    if not qolgan:
        qolgan = MANTIQIY_SAVOLLAR.copy()
        random.shuffle(qolgan)

    savol, javob = qolgan.pop()

    context.user_data["mantiq_qolgan"] = qolgan
    context.user_data["mantiq_javob"] = javob
    context.user_data["oyin"] = "mantiq"

    return savol

def keyingi_futbol_savoli(context):
    qolgan = context.user_data.get("futbol_qolgan", [])

    if not qolgan:
        qolgan = FUTBOL_SAVOLLARI.copy()
        random.shuffle(qolgan)

    savol, javob = qolgan.pop()
    context.user_data["futbol_qolgan"] = qolgan
    context.user_data["futbol_javob"] = javob
    context.user_data["oyin"] = "futbol"

    return savol

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tugmalar = [
        ["⚽ Futbol viktorinasi"],
        ["🎯 Sirli raqam"],
        ["🧠 Mantiqiy savollar"],
        ["🏆 Mening ballarim"]
    ]

    menyu = ReplyKeyboardMarkup(tugmalar, resize_keyboard=True)

    context.user_data.setdefault("ball", 0)
    context.user_data["oyin"] = None
    context.user_data["futbol_qolgan"] = []
    context.user_data["mantiq_qolgan"] = []
    await update.message.reply_text(
        "🎮 Pro Quiz Game'ga xush kelibsiz!",
        reply_markup=menyu
    )
async def javob(update: Update, context: ContextTypes.DEFAULT_TYPE):
    matn = update.message.text.strip()
    oyin = context.user_data.get("oyin")
    print("O'YIN:", oyin, "| JAVOB:", matn)
    # MENYU
    if matn == "⚽ Futbol viktorinasi":
        savol = keyingi_futbol_savoli(context)
        await update.message.reply_text("⚽ " + savol)
        return

    elif matn == "🎯 Sirli raqam":
        context.user_data["sirli"] = random.randint(1, 10)
        context.user_data["oyin"] = "raqam"
        await update.message.reply_text("🎯 1 dan 10 gacha son top!")
        return

    elif matn == "🧠 Mantiqiy savollar":
        savol = keyingi_mantiqiy_savol(context)
        await update.message.reply_text("🧠 " + savol)
        return

    elif matn == "🏆 Mening ballarim":
        ball = context.user_data.get("ball", 0)
        await update.message.reply_text(f"🏆 Ballaringiz: {ball}")
        return

    # FUTBOL JAVOBI
    if oyin == "futbol":
        togri = context.user_data["futbol_javob"]

        if matn.lower() == togri.lower():
            context.user_data["ball"] += 10
            await update.message.reply_text("To'g'ri! +10 ball 🎉")
        else:
            await update.message.reply_text(
                f"Noto'g'ri! To'g'ri javob: {togri.title()}"
            )

        savol = keyingi_futbol_savoli(context)
        await update.message.reply_text("⚽ Keyingi savol:\n" + savol)
        return

    # SIRLI RAQAM
    elif oyin == "raqam":
        try:
            taxmin = int(matn)
            sirli = context.user_data.get("sirli")

            if not 1 <= taxmin <= 10:
                await update.message.reply_text("1 dan 10 gacha son kiriting!")
            elif taxmin == sirli:
                context.user_data["ball"] += 10
                context.user_data["oyin"] = None
                await update.message.reply_text("🎉 To'g'ri! +10 ball!")
            elif taxmin < sirli:
                await update.message.reply_text("⬆️ Kattaroq son ayting!")
            else:
                await update.message.reply_text("⬇️ Kichikroq son ayting!")
        except ValueError:
            await update.message.reply_text("Faqat son kiriting!")
        return

    # MANTIQIY JAVOB
    elif oyin == "mantiq":
        togri = context.user_data["mantiq_javob"]

        if matn.lower() == togri.lower():
            context.user_data["ball"] += 10
            await update.message.reply_text("To'g'ri! +10 ball 🎉")
        else:
            await update.message.reply_text(
                f"Noto'g'ri! To'g'ri javob: {togri}"
            )

        savol = keyingi_mantiqiy_savol(context)
        await update.message.reply_text("🧠 Keyingi savol:\n" + savol)
        return

    await update.message.reply_text("Menyudan o'yin tanlang!")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, javob))

print("Pro Quiz Game ishga tushdi!")
print("Pro Quiz Game ishga tushdi!")

app.run_webhook(
    listen="0.0.0.0",
    port=int(os.environ.get("PORT", 10000)),
    url_path=TOKEN,
    webhook_url=os.environ["RENDER_EXTERNAL_URL"] + "/" + TOKEN
)
