# hellstore-bot

import discord
from discord.ext import commands

TOKEN = "TOKEN_CES_UNIJETI_KASNIJE"
CHANNEL_ID = 123456789012345678

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} je online!")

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
                await message.channel.send("Slika je poslana!")

    await bot.process_commands(message)

bot.run(TOKEN)

