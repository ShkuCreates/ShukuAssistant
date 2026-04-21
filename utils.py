"""
Utility Functions for the Bot
"""
import re
import discord
try:
    from config import EMOJIS, PURPLE_EMBED_COLOR
except:
    EMOJIS = {}
    PURPLE_EMBED_COLOR = 0x9370DB

def get_emoji(emoji_key):
    """Get formatted custom emoji from ID"""
    emoji_id = EMOJIS.get(emoji_key)
    if emoji_id and str(emoji_id).isdigit():
        return f"<:{emoji_key}:{emoji_id}>"
    return emoji_id or "⭐"  # fallback

def create_embed(title, description, color=PURPLE_EMBED_COLOR, **kwargs):
    """Create a standard embed with purple color"""
    embed = discord.Embed(
        title=f"{get_emoji('status')} {title}",
        description=description,
        color=color,
        **kwargs
    )
    return embed

def create_error_embed(title, description):
    """Create an error embed"""
    return create_embed(
        title=f"{get_emoji('error')} {title}",
        description=description,
        color=0xFF0000
    )

def create_success_embed(title, description):
    """Create a success embed"""
    return create_embed(
        title=f"{get_emoji('success')} {title}",
        description=description,
        color=0x00FF00
    )

def check_for_forbidden_links(message_content):
    """Check if message contains forbidden links"""
    forbidden_patterns = [
        r'(youtube\.com|youtu\.be)',
        r'(instagram\.com|instagr\.am)',
        r'(discord\.gg|discord\.com/invite)',
    ]
    
    for pattern in forbidden_patterns:
        if re.search(pattern, message_content, re.IGNORECASE):
            return True
    return False

def get_forbidden_link_type(message_content):
    """Get the type of forbidden link"""
    if re.search(r'(youtube\.com|youtu\.be)', message_content, re.IGNORECASE):
        return "YouTube"
    elif re.search(r'(instagram\.com|instagr\.am)', message_content, re.IGNORECASE):
        return "Instagram"
    elif re.search(r'(discord\.gg|discord\.com/invite)', message_content, re.IGNORECASE):
        return "Discord invite"
    return "forbidden link"

def is_user_whitelisted(member, whitelisted_roles):
    """Check if user has admin/mod roles"""
    if 'WHITELISTED_ROLES' in globals():
        member_roles = [role.name for role in member.roles]
        return any(role in member_roles for role in WHITELISTED_ROLES)
    return False

