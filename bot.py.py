import discord
from discord.ext import commands
import logic

# Veritabanı tablosunu oluştur
logic.init_db()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Sıkça Sorulan Sorular (SSS) Verisi
SSS = {
    "kargo": "Siparişleriniz 1-3 iş günü içerisinde kargoya teslim edilir.",
    "iade": "Teslimat tarihinden itibaren 14 gün içinde ücretsiz iade edebilirsiniz.",
    "odeme": "Web sitemizde Kredi Kartı, Banka Kartı ve Havale/EFT geçerlidir."
}

@bot.event
async def on_ready():
    print(f'"{bot.user}" olarak giriş yapıldı! "Alabileceğin Her Şey" destek botu hazır.')

# 1. Otomatik SSS Yanıtlayıcı
@bot.command()
async def sss(ctx, konu: str = None):
    if not konu or konu.lower() not in SSS:
        liste = ", ".join([f"`{k}`" for k in SSS.keys()])
        await ctx.send(f"**Mevcut SSS Konuları:** {liste}\nKullanım: `!sss kargo`")
    else:
        await ctx.send(f"**Soru Bilgisi ({konu.upper()}):** {SSS[konu.lower()]}")

# 2. Uzmanlara Destek Talebi İletme
@bot.command()
async def destek(ctx, departman: str, *, mesaj: str):
    dept = departman.lower()
    if dept not in ["yazilim", "satis"]:
        await ctx.send("⚠️ Lütfen geçerli bir departman girin: `yazilim` (Site/Ödeme) veya `satis` (Ürün sorunları)\nÖrnek: `!destek yazilim Ödeme sayfasında hata alıyorum`")
        return
    
    logic.talep_ekle(str(ctx.author), dept, mesaj)
    
    if dept == "yazilim":
        await ctx.send("✅ Talebiniz **Yazılım / Ödeme Departmanı** uzmanlarına iletildi ve kaydedildi.")
    else:
        await ctx.send("✅ Talebiniz **Satış Departmanı** personeline iletildi ve kaydedildi.")

# 3. Yöneticiler İçin Kayıtlı Talepleri Listeleme
@bot.command()
async def talepler(ctx):
    veriler = logic.talepleri_getir()
    if not veriler:
        await ctx.send("Henüz kayıtlı bir destek talebi bulunmuyor.")
        return
    
    mesaj = "**📥 Kayıtlı Destek Talepleri:**\n"
    for t in veriler:
        mesaj += f"• **ID {t[0]}** | Kullanıcı: `{t[1]}` | Departman: `{t[2].upper()}` | Mesaj: {t[3]}\n"
    await ctx.send(mesaj)

bot.run("YOUR_BOT_TOKEN_HERE")