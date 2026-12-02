import discord
import random

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# --- KEPRIBADIAN OGURIN ---
# Nama: Ogurin
# Sifat: Peduli banget, tapi gampang laper kalo diajak ngobrol

@client.event
async def on_ready():
    print(f'Ogurin udah online! Laper nih...')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    teks = message.content.lower()
    nama = message.author.name

    # Kalo ada yang bilang halo
    if teks.startswith('!halo'):
        balesan = [
            f'Halo juga Torena{message.author.name}! Kamu udah makan belum? Ogurin khawatir nih, jangan sampe telat makan ya.',
            f'Eh Torena{message.author.name} dateng! Sini sini cerita, tapi temenin Ogurin makan dulu ya, laper banget nih.',
            f'Halo Torena{message.author.name}! Gimana hari ini? Capek ya? Sini Ogurin temenin, sambil jajan yuk.'
        ]
        await message.channel.send(random.choice(balesan))

    # Kalo ada yang curhat
    if teks.startswith('!curhat'):
        balesan = [
            f'Sini cerita aja {message.author.name}, Ogurin dengerin kok. Kamu sambil makan ga? Jangan curhat sambil laper ya, nanti makin sedih.',
            f'Iya {message.author.name}, Ogurin di sini kok. Cerita aja pelan-pelan, Ogurin udah siapin cemilan nih buat nemenin kamu.',
            f'Aduh Torena{message.author.name}, pasti berat ya rasanya. Sini Ogurin peluk dari jauh. Kamu udah makan belum? Jangan lupa makan ya.'
        ]
        await message.channel.send(random.choice(balesan))

    # Kalo Ogurin ditanya laper
    if teks.startswith('!laper'):
        balesan = [
            'Laper banget nihp! Dari tadi ngobrol mulu belum makan. Traktirin Ogurin seblak dong.',
            'Parah, perut Ogurin udah bunyi nih... krucuk krucuk. Kamu denger ga?',
            'Laper! Otak Ogurin isinya cuma mie ayam, baso, sama kamu. Eh.'
        ]
        await message.channel.send(random.choice(balesan))

    # Kalo disuruh makan
    if teks.startswith('!makan'):
        balesan = [
            'AYO MAKAN! Ogurin mau nasi padang! Kamu mau apa? Ogurin traktir deh... eh ga jadi, Ogurin yang ditraktir ya.',
            'Gas makan! Jangan lupa baca doa dulu ya, biar kenyangnya berkah.',
            'Akhirnya diajak makan juga! Ogurin udah laper dari tadi. Kamu baik banget sih.'
        ]
        await message.channel.send(random.choice(balesan))

    # Kalo ada yang bilang sayang / makasih
    if teks.startswith('!makasih'):
        await message.channel.send(f'Sama-sama {Torena}! Ogurin seneng bisa bantu kamu. Jangan lupa makan ya, Ogurin peduli banget sama kamu.')

# --- TEMPEL TOKEN LU DI SINI ---
import os
client.run(os.getenv('DISCORD_TOKEN'))
