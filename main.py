from aiogram import Bot, Dispatcher, types, executor
import pyqrcode as pq
from config import token

bot = Bot(token=token)
dp = Dispatcher(bot)

"""
Кнопка старт
"""


@dp.message_handler(commands=['start'])
async def starter(msg: types.Message):
    await msg.answer('Приветсвую тебя, я Qr-bot 🤖!\nПришли мне сообщение и я сделаю из него Qr-код!')
    await message.delete()


"""
Инструкция 
"""


@dp.message_handler(commands=['help'])
async def help_command(message: types.Message):
    await message.reply('Для того, чтобы получить Qr-код, вам нужно отправить сообщение')
    await message.delete()


@dp.message_handler()
async def send_text_based_qr(msg: types.Message):
    await msg.answer('Ваш текст принят на обработку!\nПожалуйста, подождите.')

    qr_code = pq.create(msg.text)
    qr_code.png('code.png', scale=25)

    with open('code.png', 'rb') as photo:
        await bot.send_photo(msg.chat.id, photo)
        await bot.send_message(msg.chat.id, 'Ваш Qr-код готов!\nВы можете прислать ещё текст для обработки.')


executor.start_polling(dp)
