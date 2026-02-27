import discord
from discord.ext import commands

class CustomBot(commands.Bot):
    def __init__(self, config):
        super().__init__(command_prefix=config.PREFIX, description=config.DESCRIPTION, intents=discord.Intents.all())
        self.config = config
