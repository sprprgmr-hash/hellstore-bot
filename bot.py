
import discord
from discord.ext import commands

TOKEN = "OVDJE_IDE_TOKEN"
CHANNEL_ID = 123456789012345678

intents = discord.Intents.default()
intents.message_content = True
intents.dm_messages = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot je online: {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if isinstance(message.channel, discord.DMChannel):
        if message.attachments:
            channel = bot.get_channel(CHANNEL_ID)
            if channel:
                for attachment in message.attachments:
                    if attachment.content_type and attachment.content_type.startswith("image/"):
                        await channel.send(
                            content=f"Slika od {message.author.display_name}",
                            file=await attachment.to_file()
                        )
                await message.channel.send("Slika je poslana u server!")
    await bot.process_commands(message)

bot.run(TOKEN)
