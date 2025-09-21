import requests
import time

TOKEN = "8217929280:AAGj0DVfhU3Gcc8uy8ow_zJ6YluGem5nGtA"
URL = f"https://api.telegram.org/bot{TOKEN}/"

user_data = {}  # зберігаємо стан користувачів

def send_message(chat_id, text):
    requests.get(URL + f"sendMessage?chat_id={chat_id}&text={text}")

def main():
    last_update_id = None
    print("✅ Бот запущений...")
    while True:
        updates = requests.get(URL + "getUpdates").json()

        if "result" in updates and updates["result"]:
            for update in updates["result"]:
                update_id = update["update_id"]

                if last_update_id is None or update_id > last_update_id:
                    last_update_id = update_id

                    chat_id = update["message"]["chat"]["id"]
                    text = update["message"]["text"]

                    # ініціалізація стану
                    if chat_id not in user_data:
                        user_data[chat_id] = {"step": 1, "a": None, "b": None}
                        send_message(chat_id, "Введи коефіцієнт (через крапку .)")
                        continue

                    step = user_data[chat_id]["step"]

                    if step == 1:
                        try:
                            a = float(text)
                            user_data[chat_id]["a"] = a
                            user_data[chat_id]["step"] = 2
                            send_message(chat_id, "Введи кілометраж:")
                        except:
                            send_message(chat_id, "Будь ласка, введи число у форматі: 2.5")

                    elif step == 2:
                        try:
                            b = float(text)
                            user_data[chat_id]["b"] = b

                            a = user_data[chat_id]["a"]
                            b = user_data[chat_id]["b"]

                            # Формули
                            standard = a*100 + 15.50*a*(b-2)
                            comfort  = a*115 + 18.60*a*(b-2.5)
                            business = a*140 + 22*a*(b-2.5)

                            results = (
                                f"📊 Результати:\n\n"
                                f"Стандарт: {standard:.2f} ₴\n"
                                f"  └ Подача: {a*100:.2f} ₴ | Ціна/км: {15.50*a:.2f} ₴\n\n"
                                f"Комфорт: {comfort:.2f} ₴\n"
                                f"  └ Подача: {a*115:.2f} ₴ | Ціна/км: {18.60*a:.2f} ₴\n\n"
                                f"Бізнес: {business:.2f} ₴\n"
                                f"  └ Подача: {a*140:.2f} ₴ | Ціна/км: {22*a:.2f} ₴"
                            )

                            send_message(chat_id, results)

                            # скидаємо стан і починаємо заново
                            user_data[chat_id] = {"step": 1, "a": None, "b": None}
                            send_message(chat_id, "Введи коефіцієнт (через крапку .)")
                        except:
                            send_message(chat_id, "Будь ласка, введи число у форматі: 2.5")

        time.sleep(1)

if __name__ == "__main__":
    main()
