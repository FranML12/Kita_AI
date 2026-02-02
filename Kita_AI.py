import discord
from discord import app_commands
from discord.ext import commands
import os
import logging
from dotenv import load_dotenv
from modules import gemini_API

load_dotenv()
BOT_TOKEN = os.getenv("DISCORD_TOKEN")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='??', intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Bot conectado como {bot.user}")
    
@bot.tree.command(name="ask", description="Talk with gemini!")
@app_commands.describe(
    prompt="Message to gemini"
)
async def ask(
    interaction: discord.Interaction,
    prompt: str
):
    await interaction.response.defer(thinking=True)
    response = gemini_API.gemini_response(prompt)
    await interaction.followup.send(response)

@bot.event
async def on_message(message):
    if message.content.startswith("??"):
        prompt = message.content[len("??"):].strip()
        if prompt:
            print(f"Prompt recibido: {prompt}")
            response = gemini_API.gemini_response(prompt)
            await message.channel.send(response)
        
    await bot.process_commands(message)


bot.run(BOT_TOKEN, log_handler=handler, log_level=logging.DEBUG)