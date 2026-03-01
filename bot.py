import telebot
import sqlite3

TOKEN = "7715959260:AAFUmoAWJUzgglOEj4IDuAasXBashlTTqNU"  # Replace with your Telegram bot token
bot = telebot.TeleBot(TOKEN)

DB_PATH = "tech.db"

def get_product_details(model_name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Use LIKE for case-insensitive partial matching
    cursor.execute("SELECT * FROM tech_products WHERE model LIKE ?", ('%' + model_name + '%',))
    row = cursor.fetchone()
    conn.close()
    return row

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome! Just type a product name like 'iPhone 15' or 'Galaxy S24' and I'll send you info.")

@bot.message_handler(func=lambda message: True)
def handle_product_query(message):
    text = message.text.strip()
    product = get_product_details(text)
    if product:
        _, brand, category, model, description, release_year, price_usd, rating = product
        response = (
            f"Brand: {brand}\n"
            f"Category: {category}\n"
            f"Model: {model}\n"
            f"Description: {description}\n"
            f"Release Year: {release_year}\n"
            f"Price: ${price_usd}\n"
            f"Rating: {rating}/10"
        )
        bot.reply_to(message, response)
    else:
        bot.reply_to(message, "Sorry, I couldn't find that product. Please try typing the exact model name, like 'iPhone 15'.")

print("Bot is running...")
bot.polling()