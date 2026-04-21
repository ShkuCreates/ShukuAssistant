"""
Mazebids Assistant - Premium Discord Bot
Main Bot File
"""
import discord
from discord.ext import commands, tasks
import os
try:
    from config_fixed import DISCORD_TOKEN, PREFIX, EMOJIS, PURPLE_EMBED_COLOR
except ImportError:
    from config import DISCORD_TOKEN, PREFIX, EMOJIS, PURPLE_EMBED_COLOR
from utils import create_embed, get_emoji

# Create bot instance with intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guild_reactions = True
intents.guilds = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents, help_command=None)

# Status rotation list
STATUSES = [
    discord.Activity(type=discord.ActivityType.watching, name="🎭 Mazebids Community"),
    discord.Activity(type=discord.ActivityType.listening, name="💬 Your Feedback"),
    discord.Activity(type=discord.ActivityType.competing, name="🎁 Giveaways"),
    discord.Activity(type=discord.ActivityType.watching, name="🚨 Security Threats"),
    discord.Activity(type=discord.ActivityType.playing, name="🌟 Premium Features"),
]

status_index = 0

@bot.event
async def on_ready():
    """Bot is ready"""
    print(f"\n{'='*50}")
    print(f"{EMOJIS['success']} Bot is ready! Logged in as {bot.user}")
    print(f"{'='*50}\n")
    change_status.start()

@tasks.loop(minutes=5)
async def change_status():
    """Change bot status every 5 minutes"""
    global status_index
    await bot.change_presence(activity=STATUSES[status_index])
    status_index = (status_index + 1) % len(STATUSES)

@bot.event
async def on_guild_join(guild):
    """Bot joined a new server"""
    print(f"{EMOJIS['success']} Joined new guild: {guild.name}")
    
    # Find welcome channel
    for channel in guild.text_channels:
        if channel.permissions_for(guild.me).send_messages:
            embed = create_embed(
                "Welcome to Mazebids Assistant!",
                f"Thank you for inviting the **Mazebids Assistant** bot!\n\n"
                f"I'm loaded with amazing features:\n"
                f"• {EMOJIS['welcome']} Welcome Messages\n"
                f"• {EMOJIS['role']} Auto Role Assignment\n"
                f"• {EMOJIS['notification']} Content Notifications\n"
                f"• {EMOJIS['delete']} Link Filtering\n"
                f"• {EMOJIS['lock']} Auto-Lock on Threats\n"
                f"• {EMOJIS['feedback']} Feedback Auto-Reaction\n"
                f"• {EMOJIS['giveaway']} Giveaway Management\n"
                f"\nType `{PREFIX}help` for more information!"
            )
            await channel.send(embed=embed)
            break

# Load all cogs
async def load_cogs():
    """Load all cogs from the cogs folder"""
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py") and filename != "__init__.py":
            await bot.load_extension(f"cogs.{filename[:-3]}")
            print(f"✅ Loaded cog: {filename}")

async def setup_hook():
    """Setup hook to load cogs before bot is ready"""
    await load_cogs()

bot.setup_hook = setup_hook

if __name__ == "__main__":
    try:
        bot.run(DISCORD_TOKEN)
    except Exception as e:
        print(f"{EMOJIS['error']} Error starting bot: {e}")
