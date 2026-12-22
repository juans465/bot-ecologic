import random 
import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
@bot.command()
async def mem(ctx):
    img = random.choice(os.listdir("Imades"))
    with open(f'Imades/{img}', 'rb') as f:

        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)
@bot.command()
async def pepe(ctx):
    await ctx.send(f'sabias que en muchos lugares la contaminacion hace que pase esto')
    imd = random.choice(os.listdir("images"))
    with open(f"images/{imd}", "rb") as f:
        picture = discord.File(f)
        await ctx.send(file=picture)

bot.run("tokenfgsd, mlwfkcxv,jl")
