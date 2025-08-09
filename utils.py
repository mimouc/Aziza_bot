# utils.py
from telebot import types

def payment_menu():
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("💳 PayPal", callback_data="paypal"))
    kb.add(types.InlineKeyboardButton("🏦 BaridiMob", callback_data="baridimob"))
    kb.add(types.InlineKeyboardButton("💸 USDT", callback_data="usdt"))
    kb.add(types.InlineKeyboardButton("📤 إرسال إثبات الدفع", callback_data="send_proof"))
    return kb
  
