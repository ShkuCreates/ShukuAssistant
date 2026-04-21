"""
Bot Configuration File
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Bot Configuration
DISCORD_TOKEN = "MTQ5NjAzNjA3MDEwODk1ODc1MA.G8OuUL.FEVbJAhgTWrZBWwOzM710hBDemqW-CUsjhGXcc"
PREFIX = os.getenv("PREFIX", ".")

# Handle SERVER_ID safely
try:
    SERVER_ID = int(os.getenv("1430842081865371821", "0"))
except ValueError:
    SERVER_ID = 0

# Color Theme - Premium Purple
PURPLE_EMBED_COLOR = 0x9370DB  # Medium Purple
DARK_PURPLE = 0x663399  # Dark Purple
LIGHT_PURPLE = 0xDDA0DD  # Plum Purple

# Custom Emoji Configuration (Purple themed)
EMOJIS = {
    "welcome": "1496056219029475388",
    "role": "🎭",
    "notification": "1496056792042705026",
    "link": "1496058636819107992",
    "delete": "🗑️",
    "lock": "🔒",
    "unlock": "🔓",
    "feedback": "1496059504045850704",
    "giveaway": "1496059788310614037",
    "status": "🌟",
    "warning": "⚠️",
    "success": "✅",
    "error": "❌",
    "youtube": "▶️",
    "instagram": "📸",
    "discord": "💜",
}

# Channel Configuration
WELCOME_CHANNEL_NAME = "👋丨welcome"
FEEDBACK_CHANNEL_NAME = "✅丨feedbacks"
NOTIFICATION_CHANNEL_NAME = "🔔丨content-notifs"
MODERATOR_LOG_CHANNEL_NAME = "mod-logs"

# Role Configuration
AUTO_ASSIGN_ROLE_NAME = "Bidders"
GIVEAWAY_ROLE_NAME = "Bidders"

# Suspicious Behavior Threshold
SPAM_MESSAGE_THRESHOLD = 10  # Messages per 10 seconds
SPAM_TIME_WINDOW = 10  # seconds

# Link Filter Settings
FILTERED_DOMAINS = [
    "youtube.com",
    "youtu.be",
    "instagram.com",
    "instagr.am",
    "discord.gg",
    "discord.com/invite",
]

# Whitelisted Users (roles that can post links)
WHITELISTED_ROLES = ["Admin", "Moderators", "Bot Manager"]

# Giveaway Settings
GIVEAWAY_REACTION = "1496059788310614037"

# Welcome Banner Image URL - Add your custom banner URL here
# Example: WELCOME_BANNER_URL = "https://cdn.discordapp.com/attachments/..."
WELCOME_BANNER_URL = "https://media.discordapp.net/attachments/1495155538886135889/1496060550482755684/Banner_imp.png?ex=69e88276&is=69e730f6&hm=78db868867f282c3de8b1c752d6d018bb5abf20eddbeb21a57a935a3c7fd0165&=&format=webp&quality=lossless&width=1318&height=453" # Set to your banner image URL

# You can customize the banner text above or use banner URL image instead
