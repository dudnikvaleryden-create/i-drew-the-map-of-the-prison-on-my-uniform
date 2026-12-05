from aiogram.fsm.context import FSMContext
from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
import asyncio

def kkeyboardstuffs():
    data = ["Delete Reference", "Add New Reference"]
    builder = ReplyKeyboardBuilder()
    for i in data:
        builder.add(KeyboardButton(text=i))
        builder.adjust(2)
    return builder.as_markup()
        
    