async def on_ready(bot):
    await bot.tree.sync()
    print(f"✅ Bot conectado como {bot.user}")

def setup_basic_events(bot):
    @bot.event
    async def on_ready_event():
        await on_ready(bot)