"""Main file to run the code"""

import os
import datetime
import asyncio
import discord
from dotenv import load_dotenv
from discord.ext import commands
from logic import control, start_on_old_list
from parsing import ConsoleColors



# Load environment variables from token.env
load_dotenv("token.env")

# Access the token variable
TOKEN = os.getenv("TOKEN")


STOP_FLAG = False
AMOUNT_PROJECT = 10
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)


@bot.event
async def on_ready():
    """on_ready."""
    print(f"We have logged in as {bot.user}")


@bot.command()
async def start(ctx):
    """start."""
    await ctx.send("I'm starting!")
    global STOP_FLAG
    STOP_FLAG = False
    await start_on_old_list()
    while not STOP_FLAG:
        try:
            msg = await control(AMOUNT_PROJECT)
            amount_pr = len(msg)
            for count in range(amount_pr):
                message = msg[count]
                await ctx.send(message)
        except Exception:
            print(
                ConsoleColors.Success
                + f"No new projects or error occurred while parsing. {datetime.datetime.now().time()} : "
                + ConsoleColors.Reset
                + ConsoleColors.Error
                + f"{Exception}"
                + ConsoleColors.Reset
            )
        await asyncio.sleep(120)


@bot.command()
async def stop(ctx):
    """stop."""
    global STOP_FLAG
    STOP_FLAG = True
    await ctx.send("Work stopped!")


@bot.event
async def on_message(message):
    """on_message."""
    if message.author == bot.user:
        return
    if message.content.startswith("!status"):
        await message.channel.send("I'm good!")
    await bot.process_commands(message)


bot.run(TOKEN)
