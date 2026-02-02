import discord
from discord import app_commands
from ai import gemini_client

def setup_ask_commands(bot):

    @bot.tree.command(name="ask", description="Talk with Gemini!")
    @app_commands.describe(prompt="Message to Gemini")
    async def ask(
        interaction: discord.Interaction,
        prompt: str
    ):
        await interaction.response.defer(thinking=True)
        response = gemini_client.gemini_response(prompt)
        await interaction.followup.send(response)
