import discord
from discord.ext import commands


intents = discord.Intents.default()
intents.message_content = True  # Enable the message content intent

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Ya andamos felices {bot.user}')
    
@bot.command()
async def ping(ctx):
    await ctx.send('pong')
    
@bot.command()
async def guarda_imagen(ctx):
    
    if ctx.message.attachments:
        
        for archivo in ctx.message.attachments:
            
            nombre_archivo = archivo.filename
            
            url_archivo = archivo.url
            
            
            await archivo.save(f'./{nombre_archivo}')
            
            await ctx.send(f'La imagen ha sido guardada como : {nombre_archivo}')
            
    else:
        
        await ctx.send('Olvidaste subir la imagen')
from model import get_class
@bot.command()
async def analizar_imagen(ctx):
    
    if ctx.message.attachments:
        
        for archivo in ctx.message.attachments:
            
            nombre_archivo = archivo.filename
            
            url_archivo = archivo.url
            
            await archivo.save(f'./{nombre_archivo}')

            result = get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=nombre_archivo)
            
            await ctx.send(f'La imagen ha sido guardada como : {nombre_archivo}')
            await ctx.send(result) 
    else:
        
        await ctx.send('Olvidaste subir la imagen')

token = ''

bot.run(token)
    