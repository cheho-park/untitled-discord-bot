from bot.core.bot import CustomBot
from bot.config.base import BaseConfig

def create_bot():
    return CustomBot(config=BaseConfig())