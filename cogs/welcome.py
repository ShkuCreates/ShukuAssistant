"""
Welcome System Cog
- Sends beautiful welcome embed with custom banner
- Auto-assigns roles
- Tracks member statistics
- Personal welcome message
"""
import discord
from discord.ext import commands
from config import (
    EMOJIS, PURPLE_EMBED_COLOR,
    WELCOME_CHANNEL_NAME, AUTO_ASSIGN_ROLE_NAME, WELCOME_BANNER_URL
)
from utils import get_emoji
from utils import create_embed

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Send welcome embed when a member joins"""
        # Find welcome channel
        welcome_channel = None
        for channel in member.guild.text_channels:
            if WELCOME_CHANNEL_NAME.lower() in channel.name.lower():
                welcome_channel = channel
                break
        
        if not welcome_channel:
            # Use first available channel
            for channel in member.guild.text_channels:
                if channel.permissions_for(member.guild.me).send_messages:
                    welcome_channel = channel
                    break
        
        if welcome_channel:
            # Send Custom Banner (either text or image URL)
            if WELCOME_BANNER_URL:
                await welcome_channel.send(WELCOME_BANNER_URL)
            else:
                await welcome_channel.send(WELCOME_BANNER)
            
            # Create main welcome embed
            embed = discord.Embed(
                title=f"{EMOJIS['welcome']} Welcome, {member.name}!",
                description=f"We're thrilled to have you join **{member.guild.name}**! 💜\n\n"
                           f"Get ready for an amazing experience with our community.",
                color=PURPLE_EMBED_COLOR
            )
            
            # Account Information
            embed.add_field(
                name="👤 Your Profile",
                value=f"**Name:** {member.mention}\n"
                      f"**Username:** `{member.name}#{member.discriminator if member.discriminator != '0' else 'NEW'}`\n"
                      f"**User ID:** `{member.id}`\n"
                      f"**Account Age:** <t:{int(member.created_at.timestamp())}:R>",
                inline=False
            )
            
            # Role Assignment
            embed.add_field(
                name="🎭 Role Assigned",
                value=f"You've been automatically assigned the **{AUTO_ASSIGN_ROLE_NAME}** role!\n"
                      f"This gives you access to our community channels.",
                inline=False
            )
            
            # Server Statistics
            embed.add_field(
                name="📊 Server Stats",
                value=f"**Total Members:** {member.guild.member_count}\n"
                      f"**Your Position:** #{member.guild.member_count}\n"
                      f"**Server Created:** <t:{int(member.guild.created_at.timestamp())}:d>",
                inline=False
            )
            
            # Getting Started Guide
            getting_started = (
                f"✅ Read the **#rules** channel\n"
                f"💬 Introduce yourself in **#introductions**\n"
                f"🌟 Check out **#announcements** for updates\n"
                f"🎮 Have fun and make friends!\n"
                f"📞 Need help? Ask moderators!"
            )
            embed.add_field(
                name="🚀 Getting Started",
                value=getting_started,
                inline=False
            )
            
            # Call to Action
            embed.add_field(
                name="💜 Let's Connect",
                value="Don't be shy! Say hello in chat and feel free to participate in our channels. "
                      "We're a friendly community eager to meet you!",
                inline=False
            )
            
            # Set thumbnail and footer
            embed.set_thumbnail(url=member.avatar.url)
            embed.set_footer(
                text=f"Welcome to {member.guild.name} • Joined",
                icon_url=member.guild.icon.url if member.guild.icon else None
            )
            
            try:
                await welcome_channel.send(embed=embed)
                print(f"✅ Welcome message sent to {member.name}")
            except Exception as e:
                print(f"❌ Could not send welcome message: {e}")
            
            # Send celebratory message
            celebration = f"🎉 Everyone, please welcome **{member.mention}** to the server! 🎉"
            try:
                await welcome_channel.send(celebration)
            except:
                pass
        
        # Auto assign role
        await self.assign_role(member)

    async def assign_role(self, member):
        """Auto assign roles to the member"""
        try:
            # Find the role to assign
            target_role = None
            for role in member.guild.roles:
                if role.name.lower() == AUTO_ASSIGN_ROLE_NAME.lower():
                    target_role = role
                    break
            
            if not target_role:
                print(f"❌ Role '{AUTO_ASSIGN_ROLE_NAME}' not found in {member.guild.name}")
                return
            
            # Check if bot has permission
            if target_role >= member.guild.me.top_role:
                print(f"❌ Cannot assign {AUTO_ASSIGN_ROLE_NAME} - Bot's role is too low")
                return
            
            # Assign the role
            await member.add_roles(target_role)
            print(f"✅ Assigned '{AUTO_ASSIGN_ROLE_NAME}' role to {member.name} in {member.guild.name}")
            
            # Try to send DM confirmation
            try:
                dm_embed = discord.Embed(
                    title=f"👋 Welcome to {member.guild.name}!",
                    description=f"Hi {member.name}! Thanks for joining us! 💜",
                    color=PURPLE_EMBED_COLOR
                )
                dm_embed.add_field(
                    name="🎭 Auto-Assigned Role",
                    value=f"You've been assigned the **{AUTO_ASSIGN_ROLE_NAME}** role.\n"
                          f"This gives you access to all community channels!",
                    inline=False
                )
                dm_embed.add_field(
                    name="📋 Next Steps",
                    value=f"1. Read the rules\n"
                          f"2. Introduce yourself\n"
                          f"3. Check announcements\n"
                          f"4. Have fun!",
                    inline=False
                )
                dm_embed.set_footer(text=f"Welcome aboard! 🚀")
                
                await member.send(embed=dm_embed)
            except:
                pass
            
        except Exception as e:
            print(f"❌ Error assigning role to {member.name}: {e}")

    @commands.command(name="welcome")
    @commands.has_permissions(administrator=True)
    async def send_welcome_manually(self, ctx, member: discord.Member = None):
        """Manually send welcome message to a member"""
        target = member or ctx.author
        
        # Send Custom Banner (either text or image URL)
        if WELCOME_BANNER_URL:
            await ctx.send(WELCOME_BANNER_URL)
        else:
            await ctx.send(WELCOME_BANNER)
        
        # Create main welcome embed
        embed = discord.Embed(
            title=f"{EMOJIS['welcome']} Welcome, {target.name}!",
            description=f"We're thrilled to have you in **{ctx.guild.name}**! 💜\n\n"
                       f"Get ready for an amazing experience with our community.",
            color=PURPLE_EMBED_COLOR
        )
        
        # Account Information
        embed.add_field(
            name="👤 Your Profile",
            value=f"**Name:** {target.mention}\n"
                  f"**Username:** `{target.name}#{target.discriminator if target.discriminator != '0' else 'NEW'}`\n"
                  f"**User ID:** `{target.id}`\n"
                  f"**Account Age:** <t:{int(target.created_at.timestamp())}:R>",
            inline=False
        )
        
        # Role Information
        embed.add_field(
            name="🎭 Roles",
            value=f"**Current Roles:** {', '.join([r.mention for r in target.roles[1:]]) if len(target.roles) > 1 else 'None'}\n"
                  f"**Auto-Assigned Role:** {AUTO_ASSIGN_ROLE_NAME}",
            inline=False
        )
        
        # Server Statistics
        embed.add_field(
            name="📊 Server Stats",
            value=f"**Total Members:** {ctx.guild.member_count}\n"
                  f"**Member Position:** #{ctx.guild.member_count}\n"
                  f"**Server Created:** <t:{int(ctx.guild.created_at.timestamp())}:d>",
            inline=False
        )
        
        # Getting Started Guide
        getting_started = (
            f"✅ Read the **#rules** channel\n"
            f"💬 Introduce yourself in **#introductions**\n"
            f"🌟 Check out **#announcements** for updates\n"
            f"🎮 Have fun and make friends!\n"
            f"📞 Need help? Ask moderators!"
        )
        embed.add_field(
            name="🚀 Getting Started",
            value=getting_started,
            inline=False
        )
        
        # Call to Action
        embed.add_field(
            name="💜 Let's Connect",
            value="Don't be shy! Say hello in chat and feel free to participate in our channels. "
                  "We're a friendly community eager to meet you!",
            inline=False
        )
        
        # Set thumbnail and footer
        embed.set_thumbnail(url=target.avatar.url)
        embed.set_footer(
            text=f"Welcome to {ctx.guild.name} • Sent by {ctx.author.name}",
            icon_url=ctx.guild.icon.url if ctx.guild.icon else None
        )
        
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Welcome(bot))
