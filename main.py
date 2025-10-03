from dotenv import load_dotenv
import os
import discord
load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')
    if message.content.startswith('$hi'):
        await message.channel.send('Hi!')

DISCORD_BOT_TOKEN=client.run('MTQyMzczMzQwMzExNDgwMzM2NA.G0vx3b.7db-goIrn_dP5hqqeEpdm5pCpq2JMpiJGRh2k0')

os.getenv('DISCORD_BOT_TOKEN')
