"""Main file to run the code"""

import os
import datetime
import asyncio
import discord
from dotenv import load_dotenv
from discord.ext import commands
from logic import control, start_on_old_list
from parsing import ConsoleColors
from telegram import Bot


load_dotenv("token.env")

TOKEN = os.getenv("TOKEN")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

STOP_FLAG = False
AMOUNT_PROJECT = 10
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="%", intents=intents)
telegram_bot = Bot(token=TELEGRAM_TOKEN)


async def send_to_discord_and_telegram(message, ctx):
    """Send message to Discord and Telegram."""
    await ctx.send(message)
    await telegram_bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)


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
            if msg is not None:
                amount_pr = len(msg)
                for count in range(amount_pr):
                    message = msg[count]
                    await send_to_discord_and_telegram(message, ctx)
                    # await ctx.send(message)
            else:
                print(
                    ConsoleColors.Success
                    + f"Msg none. {datetime.datetime.now().time()}"
                    + ConsoleColors.Reset
                )
        except Exception as e:
            print(
                ConsoleColors.Success
                + f"Error occurred while parsing. {datetime.datetime.now().time()} : "
                + ConsoleColors.Reset
                + ConsoleColors.Error
                + f"{e}"
                + ConsoleColors.Reset
            )
        await asyncio.sleep(220)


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
