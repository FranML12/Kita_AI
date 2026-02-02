from ai import gemini_client

def setup_message_events(bot):

    @bot.event
    async def on_message(message):
        if message.author.bot:
            return

        if message.content.startswith("??"):
            prompt = message.content[len("??"):].strip()
            if prompt:
                response = gemini_client.gemini_response(prompt)
                await message.channel.send(response)

        await bot.process_commands(message)
