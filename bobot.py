tooped = "9265855579:AAHGIqp3M_XFEwBm2F_GPT1vu0N3PuEQqg0"
from aiogram.fsm.context import FSMContext
from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, KeyboardButton, CallbackQuery
from aiogram.utils.keyboard import ReplyKeyboardBuilder
import asyncio
from aiogram.fsm.state import State, StatesGroup
from keyboards import kkeyboardstuffs
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s | %(filename)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("bot_logging.log", "w", encoding="utf-8")
    ]
)

logger = logging.getLogger(__name__)
dp = Dispatcher()
triggerlist = ["five", "seven", "pebbles", "moon", "looks", 'survivor', 'rain', 'monk', 'saint', 'spear', 'master', 'hunter', 'rivulet', 'artificial', 'artificer', 'pebble', 'grenade',
'lizard', 'mouse', 'rodent', 'gluttonous', 'godlike', 'suns', 'significant', 'harassment', 'unparalelled', 'innocence', 'chasing', 'wind', 'world', 'cycle', 'shelter', 'hibernate', 'iterate', 'outskirts',
'industrial', 'complex', 'drainage', 'system', 'chimney', 'canopy', 'farm', 'arrays', 'exterior', 'wall', 'the', 'underhang', 'leg', 'sky', 'islands', 'garbage', 'wastes', 'shoreline', 'to', 'shaded', 'citadel', 'subterranean',
'depths', 'to', 'rubicon', 'blue', 'fruit', 'bluefruit', 'bat', 'fly', 'batfly', 'lily', 'lilypuck', 'water', 'nut', 'spear', 'pebble', 'explosive', 'grenade', 'singularity', 'rarefaction', 'cell', 'neuron',
'popcorn', 'plant', 'melon', 'graffiti', 'bomb', 'boomerang']
variable = 0
class AwesomeState(StatesGroup):
    addstate = State()
    removestate = State()
    justinbieberstate = State()


@dp.message(Command("start"))
async def start_command_func(message: Message, state: AwesomeState):
    logging.info("I@M ALIVE!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    await message.answer(f"Hello, \"{message.from_user.username}\"", reply_markup=kkeyboardstuffs()) 
    await state.set_state(AwesomeState.justinbieberstate)

@dp.message(F.text=="Delete Reference")
async def deletereference(message: Message, state: FSMContext):
    await message.answer("what reference would you like to delete?")
    await state.set_state(AwesomeState.removestate)
@dp.message(F.text=="Add New Reference")
async def addreference(message: Message, state: FSMContext):
    await message.answer("what reference would you like to add?")
    await state.set_state(AwesomeState.addstate)

@dp.message(AwesomeState.addstate)
async def deleter(message: Message, state: AwesomeState):
    triggerlist.append(message.text)
    await message.answer("done ::3")
    await state.set_state(AwesomeState.justinbieberstate)

@dp.message(AwesomeState.removestate)
async def deleter(message: Message, state: AwesomeState):
    wordsg = message.text.split()
    wordsgs = message.text
    variable = 0
    if wordsgs in triggerlist:
        triggerlist.remove(wordsgs)
        await message.answer("done :D")
        await state.set_state(AwesomeState.justinbieberstate)
    else:
        await message.answer("How fortunate for you!... It's not on the list already.")
        await state.set_state(AwesomeState.justinbieberstate)
    


@dp.message(AwesomeState.justinbieberstate)
async def reference(message: Message):
        words1 = message.text.split()
        for word in words1:
            if word in triggerlist:
                await message.answer(f"'{word}'? was that a rain world reference?")
        await message.answer("please continue.", reply_markup=kkeyboardstuffs())
        
    



async def main():
    bot = Bot(tooped, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    asyncio.run(main())

