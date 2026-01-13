import asyncio,os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from buttons import btn,Kurslar,admin_kb,mentorlar

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Hello! I'm a bot created with aiogram.")
@dp.message(F.text=="🏫 iT Live o'quv markazi haqida")
async def command_start_handler(message: Message) -> None:
    await message.answer("""Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda. 
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, -Kelajak kasblariga o'qitish -IT sohasida xizmatlarini yetkazib berish dan iborat. 
Bizning akademiyamiz axborot texnologiyalarining barcha tendensiyalari bilan yaqindan tanishtiradi. 
Shinam o‘quv binosi va zamonaviy texnologiyalarga asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro kompaniyalarida IT karyerangizni boshlaysiz.""")


@dp.message(F.text=="📚 Kurslar")
async def command_start_handler(message: Message) -> None:
    await message.answer("Bizning kurslar",reply_markup=Kurslar)


@dp.message(F.text=="🔙 Orqaga")
async def command_start_handler(message: Message) -> None:
    await message.answer("Siz orqaga qaytingiz",reply_markup=btn)


@dp.message(F.text=="🧑‍💻 Mentorlar")
async def command_start_handler(message: Message) -> None:
    await message.answer('''Isroilov Ravshan
    ''')

@dp.message(F.text=="📠 Buxg'alteria")
async def info(msg:Message):
    await msg.answer("""Buxgalteriya — bu korxona, tashkilot yoki shaxsiy biznesning moliyaviy hisobi, daromad va xarajatlarni qayd etish, soliq va moliyaviy hisobotlarni tayyorlash bilan shug‘ullanuvchi soha. Buxgalteriya mutaxassisi moliyaviy jarayonlarni nazorat qiladi, hisobotlarni to‘g‘ri yuritadi va rahbariyatni moliyaviy qarorlar qabul qilishda qo‘llab-quvvatlaydi.
Buxgalteriya kursi orqali o‘quvchilar moliyaviy tizimlarni to‘liq tushunish, soliq va hisob-kitoblarni yuritish, elektron buxgalteriya dasturlaridan foydalanish kabi amaliy ko‘nikmalarni egallaydilar.
Buxgalteriya kursi — bu moliya va hisob-kitoblarni puxta tushunish, biznes jarayonlarini boshqarish va moliyaviy mas’uliyatni olishga tayyorlovchi yo‘nalishdir. Ushbu kurs orqali siz korxona moliyaviy tizimlarini boshqarish, soliq va hisob-kitoblarni yuritish, elektron dasturlar orqali amaliy ishlarni bajarish ko‘nikmalariga ega bo‘lasiz va IT bilan birlashtirilgan moliyaviy mutaxassis sifatida professional faoliyat yurita olasiz.""")



@dp.message(F.text=="♟ Beckent")
async def info(msg:Message):
    await msg.answer("""Backend dasturlash — bu veb-sayt yoki ilovaning foydalanuvchi ko‘rmaydigan, ammo ishlashini ta’minlaydigan qismi bilan shug‘ullanuvchi IT yo‘nalishidir. Backend orqali ma’lumotlar bazasi, server, API, autentifikatsiya va ilovaning barcha mantiqiy operatsiyalari boshqariladi.
Oddiy qilib aytganda, frontend — foydalanuvchi ko‘radi, backend — sayt ishlashini ta’minlaydi.Backend dasturlash — bu veb va mobil ilovalarning yuragi bo‘lgan IT yo‘nalishidir. Ushbu kurs orqali siz foydalanuvchi ko‘rmaydigan, ammo sayt va ilovaning ishlashini ta’minlaydigan barcha tizimlarni yaratishni o‘rganasiz. Backend dasturchi sifatida siz IT’ning eng talab yuqori va murakkab sohalaridan birida ishlash imkoniyatiga ega bo‘lasiz.""")

@dp.message(F.text=="🤖Robotexnika")
async def info(msg:Message):
    await msg.answer("""Robotexnika kurslari bolalar, o‘smirlar va kattalar uchun mos bo‘lishi mumkin. Ularda siz robototexnika asoslarini, elektronika va dasturlashni, shuningdek aqlli robotlar yaratishni o‘rganasiz
    🤖 Robotexnika — bu robotlarni yaratish, dasturlash va boshqarish bilan shug‘ullanuvchi ilm-texnika sohasi. Bu soha mexanika, elektronika va dasturlash bilimlarini birlashtirib, sizga zamonaviy texnologiyalarni amaliyotda qo‘llash imkonini beradi. Robotexnika darslarida siz robotlarni loyihalash, ularni qurish va dasturlashni o‘rganasiz.""")


@dp.message(F.text=="♣️ Faundation")
async def info(msg:Message):
    await msg.answer("""Foundation (IT Foundation) — bu axborot texnologiyalari sohasiga kirish uchun mo‘ljallangan boshlang‘ich va tayyorlov kursi bo‘lib, IT’ni mutlaqo noldan boshlayotganlar uchun ishlab chiqilgan. Ushbu kurs IT sohasida muvaffaqiyatli faoliyat boshlash uchun zarur bo‘lgan asosiy bilimlar, tushunchalar va amaliy ko‘nikmalarni bosqichma-bosqich o‘rgatadi
    Foundation (IT Foundation) — bu IT sohasiga kirish uchun eng muhim va zarur bosqichdir. Ushbu kurs orqali o‘quvchi IT’ga mustahkam poydevor qo‘yadi va kelajakda professional IT mutaxassisi bo‘lish yo‘lida ishonch bilan harakat qiladi.""")


@dp.message(F.text=="♠️ Frontent")
async def info(msg:Message):
    await msg.answer("""Frontend dasturlash — bu veb-sayt va veb-ilovalarning foydalanuvchi ko‘radigan va bevosita ishlatadigan qismini yaratish bilan shug‘ullanuvchi IT yo‘nalishidir. Ya’ni, foydalanuvchi brauzer orqali ko‘radigan dizayn, tugmalar, menyular, sahifalar va interaktiv elementlarning barchasi frontend dasturchi tomonidan yaratiladi.
Frontend dasturchining asosiy vazifasi — chiroyli, qulay, tez ishlaydigan va tushunarli interfeys yaratishdir.Frontend dasturlash — bu kreativlik va texnologiyani birlashtirgan zamonaviy IT kasbidir. Ushbu yo‘nalish orqali siz veb-olamdagi foydalanuvchilar ko‘radigan barcha interfeyslarni yaratishni o‘rganasiz va IT sohasida mustahkam o‘rin egallashingiz mumkin.""")

# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
