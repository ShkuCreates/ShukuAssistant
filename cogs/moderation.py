"""
Moderation Cog
Auto-locks channels on suspicious behavior
"""
import discord
from discord.ext import commands
from config import EMOJIS, SPAM_MESSAGE_THRESHOLD, SPAM_TIME_WINDOW, MODERATOR_LOG_CHANNEL_NAME
from utils import create_embed
from collections import defaultdict
from datetime import datetime, timedelta
import asyncio

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.user_messages = defaultdict(list)  # Track messages per user
        self.locked_channels = set()

    @commands.Cog.listener()
    async def on_message(self, message):
        """Check for spam and suspicious behavior"""
        if message.author.bot or not message.guild:
            return
        
        # Track user messages
        current_time = datetime.now()
        user_id = message.author.id
        
        # Clean old messages
        self.user_messages[user_id] = [
            msg_time for msg_time in self.user_messages[user_id]
            if (current_time - msg_time).total_seconds() < SPAM_TIME_WINDOW
        ]
        
        # Add current message
        self.user_messages[user_id].append(current_time)
        
        # Check for spam
        if len(self.user_messages[user_id]) > SPAM_MESSAGE_THRESHOLD:
            await self.handle_spam_detected(message)

    async def handle_spam_detected(self, message):
        """Handle spam detection"""
        if message.channel.id in self.locked_channels:
            return
        
        try:
            # Lock the channel
            self.locked_channels.add(message.channel.id)
            
            # Change channel permissions
            overwrite = discord.PermissionOverwrite(send_messages=False)
            await message.channel.set_permissions(message.guild.default_role, overwrite=overwrite)
            
            # Send warning embed
            embed = create_embed(
                "Channel Locked - Suspicious Activity",
                f"{EMOJIS['lock']} This channel has been **locked** due to suspicious behavior.\n\n"
                f"**User:** {message.author.mention}\n"
                f"**Reason:** Spam/Flood detection\n"
                f"**Action:** A moderator has been notified.\n\n"
                f"*Waiting for moderator approval to unlock...*",
                color=0xFF6B6B
            )
            
            await message.channel.send(embed=embed)
            
            # Log to moderator channel
            await self.log_to_moderators(message, "Channel locked due to spam")
            
            # Auto unlock after 5 minutes if not manually handled
            await asyncio.sleep(300)
            await self.unlock_channel(message.channel)
            
        except Exception as e:
            print(f"❌ Error handling spam: {e}")

    async def unlock_channel(self, channel):
        """Unlock a channel"""
        try:
            if channel.id in self.locked_channels:
                self.locked_channels.remove(channel.id)
                
                # Reset permissions
                overwrite = discord.PermissionOverwrite(send_messages=None)
                await channel.set_permissions(channel.guild.default_role, overwrite=overwrite)
                
                embed = create_embed(
                    "Channel Unlocked",
                    f"{EMOJIS['unlock']} The channel has been automatically unlocked.",
                    color=0x00FF00
                )
                
                try:
                    await channel.send(embed=embed)
                except:
                    pass
                
        except Exception as e:
            print(f"❌ Error unlocking channel: {e}")

    async def log_to_moderators(self, message, reason):
        """Log incident to moderator channel"""
        try:
            log_channel = None
            for channel in message.guild.text_channels:
                if MODERATOR_LOG_CHANNEL_NAME.lower() in channel.name.lower():
                    log_channel = channel
                    break
            
            if log_channel and log_channel.permissions_for(message.guild.me).send_messages:
                embed = create_embed(
                    "Suspicious Activity Detected",
                    f"{EMOJIS['warning']} **User:** {message.author.mention}\n"
                    f"**Channel:** {message.channel.mention}\n"
                    f"**Reason:** {reason}\n"
                    f"**Action Taken:** Channel locked",
                    color=0xFF6B6B
                )
                await log_channel.send(embed=embed)
        except:
            pass

    @commands.command(name="unlock")
    @commands.has_permissions(administrator=True)
    async def unlock_channel_cmd(self, ctx):
        """Unlock a locked channel"""
        try:
            overwrite = discord.PermissionOverwrite(send_messages=None)
            await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
            
            if ctx.channel.id in self.locked_channels:
                self.locked_channels.remove(ctx.channel.id)
            
            embed = create_embed(
                "Channel Unlocked",
                f"{EMOJIS['unlock']} Channel has been unlocked by {ctx.author.mention}",
                color=0x00FF00
            )
            await ctx.send(embed=embed)
        except Exception as e:
            embed = create_embed(
                "Error",
                f"{EMOJIS['error']} Failed to unlock: {str(e)}",
                color=0xFF0000
            )
            await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Moderation(bot))
