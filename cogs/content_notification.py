"""
Content Notification Cog
Manages YouTube and Instagram content notifications
"""
import discord
from discord.ext import commands
from config import EMOJIS, PURPLE_EMBED_COLOR, NOTIFICATION_CHANNEL_NAME
from utils import create_embed
import re

class ContentNotification(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.group(name="notify", invoke_without_command=True)
    @commands.has_permissions(administrator=True)
    async def notify(self, ctx):
        """Content notification commands"""
        embed = create_embed(
            "Content Notification System",
            f"Available commands:\n"
            f"`{ctx.prefix}notify youtube <url> <title>` - Post YouTube content\n"
            f"`{ctx.prefix}notify instagram <url> <title>` - Post Instagram content\n\n"
            f"*Notifications will be sent to the notifications channel.*"
        )
        await ctx.send(embed=embed)

    @notify.command(name="youtube")
    @commands.has_permissions(administrator=True)
    async def youtube_notify(self, ctx, url, *, title):
        """Post a YouTube notification"""
        try:
            # Find notification channel
            notif_channel = None
            for channel in ctx.guild.text_channels:
                if NOTIFICATION_CHANNEL_NAME.lower() in channel.name.lower():
                    notif_channel = channel
                    break
            
            if not notif_channel:
                # Use first available channel
                notif_channel = ctx.channel
            
            # Validate YouTube URL
            if not self.is_valid_youtube_url(url):
                embed = create_embed(
                    "Invalid URL",
                    f"{EMOJIS['error']} Please provide a valid YouTube URL.",
                    color=0xFF0000
                )
                await ctx.send(embed=embed)
                return
            
            # Create notification embed
            embed = discord.Embed(
                title=f"{EMOJIS['youtube']} {title}",
                description=f"🔗 [Watch on YouTube]({url})",
                color=PURPLE_EMBED_COLOR
            )
            embed.set_author(name=ctx.author.name, icon_url=ctx.author.avatar.url)
            embed.set_footer(text=f"Posted by {ctx.author.name}", icon_url=self.bot.user.avatar.url)
            
            await notif_channel.send(embed=embed)
            
            # Confirm
            confirm_embed = create_embed(
                "Notification Posted",
                f"{EMOJIS['success']} YouTube notification sent to {notif_channel.mention}",
                color=0x00FF00
            )
            await ctx.send(embed=confirm_embed)
            
        except Exception as e:
            embed = create_embed(
                "Error",
                f"{EMOJIS['error']} {str(e)}",
                color=0xFF0000
            )
            await ctx.send(embed=embed)

    @notify.command(name="instagram")
    @commands.has_permissions(administrator=True)
    async def instagram_notify(self, ctx, url, *, title):
        """Post an Instagram notification"""
        try:
            # Find notification channel
            notif_channel = None
            for channel in ctx.guild.text_channels:
                if NOTIFICATION_CHANNEL_NAME.lower() in channel.name.lower():
                    notif_channel = channel
                    break
            
            if not notif_channel:
                notif_channel = ctx.channel
            
            # Validate Instagram URL
            if not self.is_valid_instagram_url(url):
                embed = create_embed(
                    "Invalid URL",
                    f"{EMOJIS['error']} Please provide a valid Instagram URL.",
                    color=0xFF0000
                )
                await ctx.send(embed=embed)
                return
            
            # Create notification embed
            embed = discord.Embed(
                title=f"{EMOJIS['instagram']} {title}",
                description=f"🔗 [View on Instagram]({url})",
                color=PURPLE_EMBED_COLOR
            )
            embed.set_author(name=ctx.author.name, icon_url=ctx.author.avatar.url)
            embed.set_footer(text=f"Posted by {ctx.author.name}", icon_url=self.bot.user.avatar.url)
            
            await notif_channel.send(embed=embed)
            
            # Confirm
            confirm_embed = create_embed(
                "Notification Posted",
                f"{EMOJIS['success']} Instagram notification sent to {notif_channel.mention}",
                color=0x00FF00
            )
            await ctx.send(embed=confirm_embed)
            
        except Exception as e:
            embed = create_embed(
                "Error",
                f"{EMOJIS['error']} {str(e)}",
                color=0xFF0000
            )
            await ctx.send(embed=embed)

    def is_valid_youtube_url(self, url):
        """Validate YouTube URL"""
        youtube_regex = r'(https?://)?(www\.)?(youtube|youtu|youtube-nocookie)\.(com|be)/'
        return re.match(youtube_regex, url) is not None

    def is_valid_instagram_url(self, url):
        """Validate Instagram URL"""
        instagram_regex = r'(https?://)?(www\.)?instagram\.com/'
        return re.match(instagram_regex, url) is not None

async def setup(bot):
    await bot.add_cog(ContentNotification(bot))
