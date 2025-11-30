import telebot
import sqlite3
from time import *
from telebot import types

BOT_TOKEN = "8005231515:AAG6YYOFDKYEqXGwTHVaoTXvFLlh4EnLxM8"
bot = telebot.TeleBot(BOT_TOKEN)



#система очков
conn = sqlite3.connect('projectbot.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users_points ( user_id INTEGER PRIMARY KEY, points INTEGER NOT NULL)''')
conn.commit()

def get_points(user_id: int) -> int:
    cursor.execute('SELECT points FROM users_points WHERE user_id = ? ', (user_id,))
    row = cursor.fetchone()
    return row[0] if row else 0
def add_points(user_id: int, amount: int) -> int | None:
    current = get_points(user_id)
    if current == 0:
        cursor.execute('INSERT OR REPLACE INTO users_points (user_id, points) VALUES (?, ?)', (user_id, amount))
    else:
        cursor.execute('UPDATE users_points SET points = points + ? WHERE user_id = ?',(amount, user_id))
        conn.commit()
        return get_points(user_id)
#Вопросы уровня 1
question1_lvl1 = types.InlineKeyboardButton("print()", callback_data="question1_lvl1")
question2_lvl1 = types.InlineKeyboardButton("input()", callback_data="question2_lvl1")
question3_lvl1 = types.InlineKeyboardButton("type()", callback_data="question3_lvl1")
question4_lvl1 = types.InlineKeyboardButton("ctrl + x", callback_data="question4_lvl1")
question5_lvl1 = types.InlineKeyboardButton("ctrl + c", callback_data="question5_lvl1")
question6_lvl1 = types.InlineKeyboardButton("ctrl + v", callback_data="question6_lvl1")
question7_lvl1 = types.InlineKeyboardButton("10", callback_data="question7_lvl1")
question8_lvl1 = types.InlineKeyboardButton("1", callback_data="question8_lvl1")
question9_lvl1 = types.InlineKeyboardButton("0", callback_data="question9_lvl1")
question10_lvl1 = types.InlineKeyboardButton("01", callback_data="question10_lvl1")
question11_lvl1 = types.InlineKeyboardButton("1", callback_data="question11_lvl1")
question12_lvl1 = types.InlineKeyboardButton("2", callback_data="question12_lvl1")
question13_lvl1 = types.InlineKeyboardButton("3", callback_data="question13_lvl1")
question14_lvl1 = types.InlineKeyboardButton("1", callback_data="question14_lvl1")
question15_lvl1 = types.InlineKeyboardButton("2", callback_data="question15_lvl1")
question16_lvl1 = types.InlineKeyboardButton("3", callback_data="question16_lvl1")
markup = types.InlineKeyboardMarkup()
markup.add(question1_lvl1, question2_lvl1, question3_lvl1)
markup1 = types.InlineKeyboardMarkup()
markup1.add(question4_lvl1, question5_lvl1, question6_lvl1)
markup2 = types.InlineKeyboardMarkup()
markup2.add(question7_lvl1, question8_lvl1, question9_lvl1, question10_lvl1)
markup3 = types.InlineKeyboardMarkup()
markup3.add(question11_lvl1, question12_lvl1, question13_lvl1)
markup4 = types.InlineKeyboardMarkup()
markup4.add(question14_lvl1, question15_lvl1, question16_lvl1)

#Вопросы уровня 2
question1_lvl2 = types.InlineKeyboardButton("1", callback_data="question1_lvl2")
question2_lvl2 = types.InlineKeyboardButton("2", callback_data="question2_lvl2")
question3_lvl2 = types.InlineKeyboardButton("3", callback_data="question3_lvl2")
question4_lvl2 = types.InlineKeyboardButton("1", callback_data="question4_lvl2")
question5_lvl2 = types.InlineKeyboardButton("2", callback_data="question5_lvl2")
question6_lvl2 = types.InlineKeyboardButton("3", callback_data="question6_lvl2")
question7_lvl2 = types.InlineKeyboardButton("1", callback_data="question7_lvl2")
question8_lvl2 = types.InlineKeyboardButton("2", callback_data="question8_lvl2")
question9_lvl2 = types.InlineKeyboardButton("3", callback_data="question9_lvl2")
question10_lvl2 = types.InlineKeyboardButton("1", callback_data="question10_lvl2")
question11_lvl2 = types.InlineKeyboardButton("2", callback_data="question11_lvl2")
question12_lvl2 = types.InlineKeyboardButton("3", callback_data="question12_lvl2")
question13_lvl2 = types.InlineKeyboardButton("1", callback_data="question13_lvl2")
question14_lvl2 = types.InlineKeyboardButton("2", callback_data="question14_lvl2")
question15_lvl2 = types.InlineKeyboardButton("3", callback_data="question15_lvl2")
markup5 = types.InlineKeyboardMarkup()
markup5.add(question1_lvl2, question2_lvl2, question3_lvl2)
markup6 = types.InlineKeyboardMarkup()
markup6.add(question4_lvl2, question5_lvl2, question6_lvl2)
markup7 = types.InlineKeyboardMarkup()
markup7.add(question7_lvl2, question8_lvl2, question9_lvl2)
markup8 = types.InlineKeyboardMarkup()
markup8.add(question10_lvl2, question11_lvl2, question12_lvl2)
markup9 = types.InlineKeyboardMarkup()
markup9.add(question13_lvl2, question14_lvl2, question15_lvl2)

#Вопросы уровня 3
question1_lvl3 = types.InlineKeyboardButton("1", callback_data="question1_lvl3")
question2_lvl3 = types.InlineKeyboardButton("2", callback_data="question2_lvl3")
question3_lvl3 = types.InlineKeyboardButton("3", callback_data="question3_lvl3")
question4_lvl3 = types.InlineKeyboardButton("1", callback_data="question4_lvl3")
question5_lvl3 = types.InlineKeyboardButton("2", callback_data="question5_lvl3")
question6_lvl3 = types.InlineKeyboardButton("3", callback_data="question6_lvl3")
question7_lvl3 = types.InlineKeyboardButton("1", callback_data="question7_lvl3")
question8_lvl3 = types.InlineKeyboardButton("2", callback_data="question8_lvl3")
question9_lvl3 = types.InlineKeyboardButton("3", callback_data="question9_lvl3")
question10_lvl3 = types.InlineKeyboardButton("8", callback_data="question10_lvl3")
question11_lvl3 = types.InlineKeyboardButton("2048", callback_data="question11_lvl3")
question12_lvl3 = types.InlineKeyboardButton("1024", callback_data="question12_lvl3")
question13_lvl3 = types.InlineKeyboardButton("1", callback_data="question13_lvl3")
question14_lvl3 = types.InlineKeyboardButton("2", callback_data="question14_lvl3")
question15_lvl3 = types.InlineKeyboardButton("3", callback_data="question15_lvl3")
markup10 = types.InlineKeyboardMarkup()
markup10.add(question1_lvl3, question2_lvl3, question3_lvl3)
markup11 = types.InlineKeyboardMarkup()
markup11.add(question4_lvl3, question5_lvl3, question6_lvl3)
markup12 = types.InlineKeyboardMarkup()
markup12.add(question7_lvl3, question8_lvl3, question9_lvl3)
markup13 = types.InlineKeyboardMarkup()
markup13.add(question10_lvl3, question11_lvl3, question12_lvl3)
markup14 = types.InlineKeyboardMarkup()
markup14.add(question13_lvl3, question14_lvl3, question15_lvl3)

#Команды
@bot.message_handler(commands=['start'])
def start_handler(message):
    bot.send_message(message.chat.id,"""
    ✌️Привет! Я - бот-тест по информатике.
    
В чат будут приходить вопросы, а тебе надо будет на них отвечать нажимая на кнопки!
    
 Начнем с выбора уровня:
    🟢 /lvl1 - легкий
    🟡 /lvl2 - средний
    🔴 /lvl3 - сложный
    
Для старта введи команду выбраного тобой уровня (или просто нажми на синий текст)
Удачи!🍀
    """)

@bot.message_handler(commands=['lvl1'])
def lvl_handler(message):
    bot.send_message(message.chat.id, "Вопрос №1: Какая команда используется чтобы вывести текс на консольную строку? (python)", reply_markup=markup)

@bot.message_handler(commands=['lvl2'])
def lvl_handler(message):
    user_id = message.from_user.id
    points = get_points(user_id)
    if points < 5:
        bot.send_message(message.chat.id, f'У вас недостаточно очков! Требуется очков 5, у вас {points}')
    else:
        bot.send_message(message.chat.id, "Уровень 2: Что такое алгоритм? ", reply_markup=markup5)
        bot.send_message(message.chat.id,"""
        1.Кол-во переменных
2.Последовательность программ
3.Последовательность шагов
        """)

@bot.message_handler(commands=['lvl3'])
def lvl_handler(message):
    user_id = message.from_user.id
    points = get_points(user_id)
    if points < 10:
        bot.send_message(message.chat.id, f'У вас недостаточно очков! Требуется очков 10, у вас {points}')
    else:
        bot.send_message(message.chat.id, "Уровень 3: Что такое цикл в программировании? ", reply_markup=markup10)
        bot.send_message(message.chat.id,"""
        1.Повторение кода 
2.Степень двойки от 1 до 7 
3.Библтотека
        """)


@bot.message_handler(commands=['amount'])
def amount_handler(message):
    user_id = message.from_user.id
    points = get_points(user_id)
    bot.send_message(message.chat.id, f'Привет, {message.from_user.first_name}!\nУ тебя {points} очков.')

#Выполнение команд и разветвления
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    user_id = call.from_user.id
    points = get_points(user_id)
    user_id = call.from_user.id
    data = call.data
    if call.data == "question1_lvl1":
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Данный ответ правильный!")
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id,"Какое сочитание горячих клавиш используется чтобы вырезать выделенный текст?",reply_markup=markup1)
    elif call.data == "question2_lvl1":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question3_lvl1":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question5_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question4_lvl1":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id,"C какого числа начинается отсчет в программировании?",reply_markup=markup2)
    elif call.data == "question6_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question7_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question8_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question9_lvl1":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое CPU",reply_markup=markup3)
        bot.send_message(call.message.chat.id, """
1.Центральный процессор
2.Система охлаждения
3.Корпус материнской платы
        """)
    elif call.data == "question10_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question11_lvl1":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое флешка?",reply_markup=markup4)
        bot.send_message(call.message.chat.id, """
1.Основная память компьютера
2.Внешняя система ввода данных
3.Внешнее хранение данных
                """)
    elif call.data == "question12_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question13_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question14_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question15_lvl1":
        bot.answer_callback_query(call.id, "Неправильно!")
        bot.send_message(call.message.chat.id, "Ответ неверный! Попробуй еще раз!")
        try:
            amount = int(data.split('_')[-1])
        except Exception:
            amount = -1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question16_lvl1":
        bot.answer_callback_query(call.id, "Правильно!")
        try:
            amount = int(data.split('_')[2])
        except Exception:
            amount = 2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        sleep(2)
        if new_total >= 5:
            bot.send_message(call.message.chat.id, "Ответ верный! Отправь /lvl2 чтобы перейти на следующий уровень!")
        else:
            bot.send_message(call.message.chat.id,
                             "Ответ верный! У вас не хватает очков, требуется очков: 5, перепройдите уровень еще раз! Чтобы проверить количество очков отправте /amount ")
    if call.data == "question1_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question2_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question3_lvl2":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое переменная?", reply_markup=markup6)
        bot.send_message(call.message.chat.id,"""
        1.Отдых в школе 
2.Именованная ячейка 
3.Разветвления
        """)
    if call.data == "question4_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question5_lvl2":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое булев тип?", reply_markup=markup7)
        bot.send_message(call.message.chat.id,"""
        1.Истина/ложь 
2.Алгоритм сложения 
3.Алгоритм умножения переменных
        """)
    elif call.data == "question6_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question7_lvl2":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое браузер?", reply_markup=markup8)
        bot.send_message(call.message.chat.id,"""
        1.Инкогнито 
2.Система безопасности
3.Программа для просмотра веб-страниц
        """)
    elif call.data == "question8_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question9_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question10_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question11_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question12_lvl2":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое IP-адрес?", reply_markup=markup9)
        bot.send_message(call.message.chat.id,"""
1.Угроза 
2.Сетевой идентификатор 
3.Идентификатор компьютера"
                         """)
    if call.data == "question13_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question14_lvl2":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        if points < 10:
            bot.send_message(call.message.chat.id,"Ответ верный! У вас не хватает очков, перепройдите уровень еще раз! Чтобы проверить количество очков отправте /amount ")
        else:
            bot.send_message(call.message.chat.id, "Ответ верный! Отправь /lvl3 чтобы перейти на следующий уровень!")
        try:
            amount = int(data.split('_')[1])
        except Exception:
            amount = 1
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
    elif call.data == "question15_lvl2":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-2])
        except Exception:
            amount = -2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question1_lvl3":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[2])
        except Exception:
            amount = 2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое условный оператор (if)", reply_markup=markup11)
        bot.send_message(call.message.chat.id,"""
1.Тип цикла 
2.Ветка выполнения 
3.Кодирование файлов
                    """)
    elif call.data == "question2_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question3_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question4_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question5_lvl3":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[2])
        except Exception:
            amount = 2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое двоичный код?", reply_markup=markup12)
        bot.send_message(call.message.chat.id,"""
1.Единица и двойка 
2.Тип данных внесенных на компьютер 
3.Ноль или единица
                    """)
    elif call.data == "question6_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question7_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question8_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question9_lvl3":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[2])
        except Exception:
            amount = 2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Сколько бит в байте?", reply_markup=markup13)
    if call.data == "question10_lvl3":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[2])
        except Exception:
            amount = 2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
        bot.send_message(call.message.chat.id, "Что такое кибербезопасность?", reply_markup=markup14)
        bot.send_message(call.message.chat.id,"""
1.Супер безопасность 
2.Урок в школе 
3.Защита данных
        """)
    elif call.data == "question11_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question12_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    if call.data == "question13_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question14_lvl3":
        bot.answer_callback_query(call.id, "Неравильно!")
        bot.send_message(call.message.chat.id, "Данный ответ не правильный, попробуйде еще раз!")
        try:
            amount = int(data.split('_')[-3])
        except Exception:
            amount = -3
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
    elif call.data == "question15_lvl3":
        bot.answer_callback_query(call.id, "Правильно!")
        bot.send_message(call.message.chat.id, "Ответ верный!")
        try:
            amount = int(data.split('_')[2])
        except Exception:
            amount = 2
        new_total = add_points(user_id, amount)
        bot.answer_callback_query(call.id, text=f'+{amount} ✔ Сейчас у тебя {new_total} очков', show_alert=False)
        bot.send_message(call.message.chat.id, f'Поздравляю! Ты прошел Тест набрав {new_total} очков!')
        bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)
bot.polling(none_stop=True)

"""
p.s Данный проект занимает 
670 строчек 2 файла и часть 
моей души:)

Было испралено много ошибок 
и опечаток)

Я долго делал данный 
проект и наедюсь что он
будет годным и полезеым 
для всех!
"""