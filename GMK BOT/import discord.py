import discord
from discord.ext import commands
import asyncio

TOKEN = "MTUxNzExOTU1NDc1MTI5OTU4NA.GeL32W.kEopAq8f-g3CdkqjfdLw8-_vXQuB3F-xx1h_Xw"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

MAX_REPEATS = 10
MIN_DELAY = 2  # seconds

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def repeat(ctx, count: int, delay: int, *, message: str):
    """
    Usage:
    !repeat 5 3 Hello everyone

    Sends:
    Hello everyone
    (wait 3 sec)
    Hello everyone
    ...
    """

    if count < 1 or count > MAX_REPEATS:
        await ctx.send(f"Count must be between 1 and {MAX_REPEATS}.")
        return

    if delay < MIN_DELAY:
        await ctx.send(f"Delay must be at least {MIN_DELAY} seconds.")
        return

    await ctx.send(
        f"Starting announcement: {count} messages, {delay}s apart."
    )

    for _ in range(count):
        await ctx.send(message)
        await asyncio.sleep(delay)

@repeat.error
async def repeat_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You need Manage Messages permission to use this command.")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("Usage: !repeat <count> <delay> <message>")

bot.run(TOKEN)