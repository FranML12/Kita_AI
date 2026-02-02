import logging
import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

from commands.ask_commands import setup_ask_commands
from events.basic_events import setup_basic_events

from events.message_events import setup_message_events

load_dotenv()
BOT_TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="??", intents=intents)

# Registrar eventos
setup_basic_events(bot)

# Registrar comandos
setup_ask_commands(bot)

# Registrar eventos de mensajes
setup_message_events(bot)

handler = logging.StreamHandler()

bot.run(
    BOT_TOKEN,
    log_handler=handler,
    # log_level=logging.DEBUG
    log_level=logging.INFO
)
