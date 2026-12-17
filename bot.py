import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
  print(f"{bot.user} 준비 완료!")


@bot.command()
async def 안녕(ctx):
  await ctx.send("반가워!")


bot.run(os.environ["DISCORD_TOKEN"])
