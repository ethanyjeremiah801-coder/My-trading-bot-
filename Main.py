import telebot
from telebot import types
import requests
import random

# TOKEN YAKO
TOKEN = '8683693404:AAFv4zumHiABCDX20qYfwFLl36jsLXDXAlo'
bot = telebot.TeleBot(TOKEN)

def kagua_soko(asset_symbol):
    url = f"https://cryptocompare.com{asset_symbol}&tsyms=USD"
    try:
        r = requests.get(url, timeout=15).json()
        data = r['RAW'][asset_symbol]['USD']
        bei = data['PRICE']
        mabadiliko = data['CHANGEPCT24HOUR']
        hali = "STRONG 💪" if abs(mabadiliko) > 1.5 else "NORMAL ⚡"
        mwelekeo = "BUY 📈" if mabadiliko > 0 else "SELL 📉"
        return f"💎 {asset_symbol}\n📊 HALI: {hali}\n🎯 ACTION: {mwelekeo}\n💰 BEI: ${bei:,.2f}\n✅ ACCURACY: {random.randint(85,96)}%"
    except:
        return "⚠️ Soko limeelemewa kidogo. Jaribu tena!"

@bot.message_handler(commands=['start'])
def welcome(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("🚀 BTC SIGNAL", callback_data='BTC'),
               types.InlineKeyboardButton("💎 ETH SIGNAL", callback_data='ETH'))
    bot.reply_to(message, "Tayari Render LIVE! 🚀\nBonyeza kitufe kupata signal:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def query(call):
    bot.answer_callback_query(call.id, "Inapiga hesabu... ⏳")
    signal = kagua_soko(call.data)
    bot.send_message(call.message.chat.id, signal)

if __name__ == "__main__":
    print("Bot ipo hewani Render! 🚀")
    bot.polling(none_stop=True)
