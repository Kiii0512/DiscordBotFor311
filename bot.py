import os
import discord
from discord.ext import commands
from datetime import datetime

TOKEN = os.getenv("BOT_TOKEN")
print("BOT_TOKEN ton tai:", TOKEN is not None)
if TOKEN:
    print("Do dai token:", len(TOKEN))
    print("10 ky tu dau:", TOKEN[:10])
    print("10 ky tu cuoi:", TOKEN[-10:])
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

joined_at = None


@bot.event
async def on_ready():
    print(f"Bot da dang nhap voi ten: {bot.user}")


@bot.command()
async def join(ctx):
    global joined_at

    if ctx.author.voice is None or ctx.author.voice.channel is None:
        await ctx.send("Ban phai vao mot kenh thoai truoc da.")
        return

    channel = ctx.author.voice.channel
    voice_client = ctx.guild.voice_client

    try:
        if voice_client is None:
            await channel.connect(self_deaf=True)
            joined_at = datetime.now()
            await ctx.send(f"Da vao kenh thoai: {channel.name}")
        else:
            await voice_client.move_to(channel)
            if joined_at is None:
                joined_at = datetime.now()
            await ctx.send(f"Da chuyen sang kenh: {channel.name}")
    except Exception as e:
        await ctx.send(f"Loi khi vao kenh thoai: {e}")
        print("JOIN ERROR:", repr(e))


@bot.command()
async def leave(ctx):
    global joined_at

    voice_client = ctx.guild.voice_client
    if voice_client is None:
        await ctx.send("Bot hien chua o trong kenh thoai nao.")
        return

    await voice_client.disconnect()
    joined_at = None
    await ctx.send("Bot da roi khoi kenh thoai.")


@bot.command()
async def time(ctx):
    if joined_at is None:
        await ctx.send("Bot chua bat dau treo kenh.")
        return

    delta = datetime.now() - joined_at
    total_seconds = int(delta.total_seconds())
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60

    await ctx.send(f"Bot da treo duoc: {hours:02}:{minutes:02}:{seconds:02}")


@bot.command()
async def status(ctx):
    voice_client = ctx.guild.voice_client

    if voice_client is None or voice_client.channel is None:
        await ctx.send("Bot hien khong o trong kenh thoai nao.")
        return

    await ctx.send(f"Bot dang o kenh: {voice_client.channel.name}")


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return

    await ctx.send(f"Loi command: {error}")
    print("COMMAND ERROR:", repr(error))


if not TOKEN:
    raise ValueError("Chua tim thay BOT_TOKEN trong environment variables")

bot.run(TOKEN)