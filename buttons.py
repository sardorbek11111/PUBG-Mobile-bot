from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

btn=ReplyKeyboardMarkup(resize_keyboard=True,keyboard=[
    [KeyboardButton(text="🏫 iT Live o'quv markazi haqida")],
    [KeyboardButton(text="📚 Kurslar"),KeyboardButton(text="🧑‍💻 Mentorlar")
     ],
    [KeyboardButton(text="📱 Telefon raqam qoldirish",request_contact=True),KeyboardButton(text="📌 Lokatsiyamiz")],
])



Kurslar=ReplyKeyboardMarkup(resize_keyboard=True,keyboard=[
    [KeyboardButton(text="🤖 Robota texnika")],
    [KeyboardButton(text="♣️ Faundation")],
    [KeyboardButton(text="♠️ Frontent")],
    [KeyboardButton(text="♟ Beckent")],
    [KeyboardButton(text="📠 Buxg'alteria")],
    [KeyboardButton(text="📊 Grafik dizayn")],
    [KeyboardButton(text="🔙 Orqaga")]
])
admin_kb=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="💬Hammaga sms yuborish"),KeyboardButton(text="🖼Hammaga rasm yuborish yuborish")],
    [KeyboardButton(text="📷Hammaga video yuborish "),KeyboardButton(text="🎶Hammaga audio yuborish ")],
    [KeyboardButton(text="🔙Orqaga")]
],resize_keyboard=True)

mentorlar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🙂Haydarov Jasur"),KeyboardButton(text="🫡Qambarov Vohidjon")],
    [KeyboardButton(text="😗Farxodov Islom"),KeyboardButton(text="😎Isroilov Ravshan")],
    [KeyboardButton(text="🤩Anorboyev Asilbek")],
    [KeyboardButton(text="🔙Orqaga")]
],resize_keyboard=True)
