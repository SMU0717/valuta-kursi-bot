import asyncio
import requests
from aiogram import Bot, Dispatcher, F, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# 🔑 Bot tokeningizni shu yerga yozing
TOKEN = "8595344115:AAHt91VjhG_tqZ6YytntjaZva7XzuMcrLM0"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ----------- ASOSIY MENYU --------------
def main_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💱 Valyuta kurslari", callback_data="kurs_api")],
            [InlineKeyboardButton(text="📸 Instagram", url="https://www.instagram.com/YOUR_PAGE")],
            [InlineKeyboardButton(text="▶️ YouTube", url="https://www.youtube.com/YOUR_CHANNEL")],
        ]
    )

# ----------- ORQAGA MENYU --------------
def back_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back")]
        ]
    )

# ----------- START --------------
@dp.message(F.text == "/start")
async def start_cmd(message: types.Message):
    await message.answer(
        "👋 Assalomu alaykum!\nValyuta kurslari botiga xush kelibsiz.",
        reply_markup=main_menu()
    )

# ----------- VALYUTA HANDLER --------------
@dp.callback_query(F.data == "kurs_api")
async def currency_handler(callback: types.CallbackQuery):
    await callback.answer("📊 Valyuta kursi yuklanmoqda...", show_alert=False)

    try:
        url = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        usd = next((item for item in data if item["Ccy"] == "USD"), None)
        eur = next((item for item in data if item["Ccy"] == "EUR"), None)
        rub = next((item for item in data if item["Ccy"] == "RUB"), None)
        gbp = next((item for item in data if item["Ccy"] == "GBP"), None)

        text = "💱 <b>Markaziy Bank Valyuta Kurslari</b>\n\n"
        text += "━━━━━━━━━━━━━━━━━━━━\n\n"

        if usd:
            text += f"💵 <b>USD:</b> {usd['Rate']} so'm\n📅 Sana: {usd['Date']}\n\n"
        if eur:
            text += f"💶 <b>EUR:</b> {eur['Rate']} so'm\n\n"
        if rub:
            text += f"🇷🇺 <b>RUB:</b> {rub['Rate']} so'm\n\n"
        if gbp:
            text += f"💷 <b>GBP:</b> {gbp['Rate']} so'm\n\n"

        if not (usd or eur or rub or gbp):
            text = "❌ Valyuta ma'lumotlari topilmadi."
        else:
            text += "━━━━━━━━━━━━━━━━━━━━\n"
            text += "🔄 Ma'lumotlar har kuni yangilanadi\n"
            text += "🏦 Manba: Markaziy Bank"

    except requests.exceptions.Timeout:
        text = "⏱ <b>Vaqt tugadi</b>\n\nIltimos, qayta urinib ko'ring."
    except requests.exceptions.ConnectionError:
        text = "🌐 <b>Internet bilan bog'lanishda xatolik</b>\n\nInternetni tekshiring."
    except requests.exceptions.RequestException as e:
        text = f"⚠️ <b>Xatolik yuz berdi:</b>\n{str(e)}"
    except Exception as e:
        text = f"❌ <b>Kutilmagan xatolik:</b>\n{str(e)}"

    await callback.message.edit_text(
        text,
        reply_markup=back_menu(),
        parse_mode="HTML"
    )

# ----------- ORQAGA HANDLER --------------
@dp.callback_query(F.data == "back")
async def back_handler(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🏠 Asosiy menyu",
        reply_markup=main_menu()
    )

# ----------- BOTNI ISHGA TUSHURISH --------------
async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
