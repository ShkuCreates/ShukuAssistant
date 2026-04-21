"""
Test Cog - Welcome Test Only
Only !testwelcome command (admin only, sends to welcome channel)
"""
import discord
from discord.ext import commands
from config import WELCOME_CHANNEL_NAME, WELCOME_BANNER_URL
from utils import create_embed, get_emoji

class Test(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="testwelcome")
    @commands.has_permissions(administrator=True)
    async def test_welcome(self, ctx, member: discord.Member = None):
        """Test welcome system - sends to welcome channel only"""
        target = member or ctx.author
        
        # Find welcome channel
        welcome_channel = None
        for channel in ctx.guild.text_channels:
            if WELCOME_CHANNEL_NAME.lower() in channel.name.lower():
                welcome_channel = channel
                break
        
        if not welcome_channel:
            embed = create_embed(
                "Welcome Channel Not Found",
                f"No channel containing '{WELCOME_CHANNEL_NAME}' found.",
                color=0xFF0000
            )
            await ctx.send(embed=embed)
            return
        
        # Send banner first
        if WELCOME_BANNER_URL:
            await welcome_channel.send(WELCOME_BANNER_URL)
        
        # "Welcome Aboard" message
        await welcome_channel.send("**✨ Welcome Aboard! ✨**")
        
        # Full welcome embed
        embed = discord.Embed(
            title=f"{get_emoji('welcome')} Welcome, {target.name}!",
            description=f"We're thrilled to have you join **{ctx.guild.name}**! 💜\n\n"
                       f"Get ready for an amazing experience with our community.",
            color=0x9370DB
        )
        embed.add_field(
            name="👤 Your Profile",
            value=f"**Name:** {target.mention}\n"
                  f"**User ID:** `{target.id}`",
            inline=False
        )
        embed.add_field(
            name="🎭 Auto Role",
            value="**Bidders** role assigned automatically!",
            inline=False
        )
        embed.set_thumbnail(url=target.avatar.url if target.avatar else None)
        embed.set_footer(text=f"Welcome to {ctx.guild.name}")
        
        await welcome_channel.send(embed=embed)
        
        embed = create_embed(
            "✅ Test Complete",
            f"Welcome test sent to {welcome_channel.mention} for {target.mention}",
            color=0x00FF00
        )
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Test(bot))

