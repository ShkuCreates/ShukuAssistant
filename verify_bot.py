"""
Bot Verification & Syntax Check
Run this to verify bot is ready
"""

import sys

print("=" * 60)
print("🤖 Mazebids Bot - Verification Check")
print("=" * 60)

# Check Python version
print(f"\n✅ Python Version: {sys.version}")

# Check imports
try:
    import discord
    print(f"✅ discord.py: {discord.__version__}")
except ImportError:
    print("❌ discord.py not installed")
    sys.exit(1)

try:
    from dotenv import load_dotenv
    print("✅ python-dotenv: installed")
except ImportError:
    print("❌ python-dotenv not installed")
    sys.exit(1)

try:
    import aiohttp
    print("✅ aiohttp: installed")
except ImportError:
    print("❌ aiohttp not installed")
    sys.exit(1)

# Check config
try:
    from config import DISCORD_TOKEN, PREFIX, AUTO_ASSIGN_ROLE_NAME, EMOJIS
    print("✅ config.py: loaded")
    print(f"   - Prefix: {PREFIX}")
    print(f"   - Auto-role: {AUTO_ASSIGN_ROLE_NAME}")
    print(f"   - Emojis configured: {len(EMOJIS)}")
except ImportError as e:
    print(f"❌ config.py error: {e}")
    sys.exit(1)

# Check token
if not DISCORD_TOKEN:
    print("❌ DISCORD_TOKEN: NOT SET in .env file")
    print("   → Update .env with your bot token")
    print("   → Get token from: https://discord.com/developers/applications")
elif str(DISCORD_TOKEN or '').startswith("your_bot_token_here") or len(str(DISCORD_TOKEN or '')) < 59:
    print("❌ DISCORD_TOKEN: Possible invalid/placeholder (Discord tokens ~70 chars)")
    print("   → Verify at https://discord.com/developers/applications -> Bot -> Token -> 'Copy' (Regenerate if reset)")
else:
    print("✅ DISCORD_TOKEN: Looks valid!")

# Check cogs
try:
    import os
    cogs = [f[:-3] for f in os.listdir("./cogs") if f.endswith(".py") and f != "__init__.py"]
    print(f"\n✅ Cogs found: {len(cogs)}")
    for cog in cogs:
        print(f"   - {cog}")
except Exception as e:
    print(f"❌ Cogs error: {e}")

# Check utilities
try:
    from utils import check_for_forbidden_links, create_embed
    print("✅ utils.py: loaded")
except ImportError as e:
    print(f"❌ utils.py error: {e}")

print("\n" + "=" * 60)
if DISCORD_TOKEN and DISCORD_TOKEN != "your_bot_token_here":
    print("✅ Bot is ready to launch!")
    print("   Run: python main.py")
else:
    print("⚠️  Bot needs token before launch")
    print("   1. Update .env with real token")
    print("   2. Run: python main.py")
print("=" * 60)
