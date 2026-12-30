
import os
import discord
from discord.ext import commands
from openai import AsyncOpenAI

ai = AsyncOpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")

@bot.command(name="سؤال", aliases=["ask"])
async def ask(ctx, *, question):
    async with ctx.typing():
        try:
            response = await ai.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": "أنت مساعد ذكي، أجب بوضوح واختصار وباللغة العربية."
                    },
                    {"role": "user", "content": question}
                ]
            )

            answer = response.choices[0].message.content

            for i in range(0, len(answer), 1900):
                await ctx.reply(answer[i:i+1900])

        except Exception as e:
            await ctx.reply("حدث خطأ، حاول مرة أخرى.")

bot.run(os.getenv("DISCORD_TOKEN"))
