"""
Link Filter Cog
Auto deletes YouTube links, Instagram reels, and Discord invites from regular users
"""
import discord
from discord.ext import commands
from config import EMOJIS, FILTERED_DOMAINS, WHITELISTED_ROLES, MODERATOR_LOG_CHANNEL_NAME
from utils import check_for_forbidden_links, get_forbidden_link_type, is_user_whitelisted, create_embed

class LinkFilter(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        """Check for forbidden links in messages"""
        # Ignore bot messages
        if message.author.bot:
            return
        
        # Ignore direct messages
        if not message.guild:
            return
        
        # Check if user is whitelisted
        if is_user_whitelisted(message.author, WHITELISTED_ROLES):
            return
        
        # Check for forbidden links
        if check_for_forbidden_links(message.content):
            link_type = get_forbidden_link_type(message.content)
            
            try:
                # Delete the message
                await message.delete()
                
                # Send warning to user
                embed = create_embed(
                    "Link Deleted",
                    f"{EMOJIS['delete']} Your message was deleted because it contained a **{link_type}**.\n\n"
                    f"Regular users cannot post:\n"
                    f"• YouTube links\n"
                    f"• Instagram links/reels\n"
                    f"• Discord invites\n\n"
                    f"Contact a moderator if you have questions.",
                    color=0xFF6B6B
                )
                
                try:
                    await message.author.send(embed=embed)
                except:
                    pass
                
                # Log to moderator channel
                await self.log_deleted_link(message, link_type)
                
            except Exception as e:
                print(f"❌ Error deleting message: {e}")

    async def log_deleted_link(self, message, link_type):
        """Log deleted link to moderator channel"""
        try:
            log_channel = None
            for channel in message.guild.text_channels:
                if MODERATOR_LOG_CHANNEL_NAME.lower() in channel.name.lower():
                    log_channel = channel
                    break
            
            if log_channel and log_channel.permissions_for(message.guild.me).send_messages:
                embed = create_embed(
                    "Link Deleted",
                    f"{EMOJIS['delete']} **User:** {message.author.mention}\n"
                    f"**Channel:** {message.channel.mention}\n"
                    f"**Link Type:** {link_type}\n"
                    f"**Message Content:** {message.content[:100]}...",
                    color=0xFF6B6B
                )
                await log_channel.send(embed=embed)
        except:
            pass

async def setup(bot):
    await bot.add_cog(LinkFilter(bot))
