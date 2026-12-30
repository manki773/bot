import discord
from discord.ext import commands
import os

bot = commands.Bot(
    command_prefix="!",
    intents=discord.Intents.all()
)

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")

@bot.command()
async def hello(ctx):
    await ctx.reply("مرحباً! أنا مساعدك الذكي 🤖")

bot.run(os.getenv("DISCORD_TOKEN"))
