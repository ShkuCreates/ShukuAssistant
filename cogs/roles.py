"""
Roles Cog
Manage server roles
"""
import discord
from discord.ext import commands
from config import EMOJIS, PURPLE_EMBED_COLOR
from utils import create_embed

class Roles(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="addrole")
    @commands.has_permissions(administrator=True)
    async def add_role(self, ctx, member: discord.Member, *, role_name):
        """Add a role to a member"""
        try:
            role = discord.utils.get(ctx.guild.roles, name=role_name)
            
            if not role:
                embed = create_embed(
                    "Role Not Found",
                    f"{EMOJIS['error']} Role **{role_name}** not found.",
                    color=0xFF0000
                )
                await ctx.send(embed=embed)
                return
            
            if role >= ctx.guild.me.top_role:
                embed = create_embed(
                    "Permission Error",
                    f"{EMOJIS['error']} I cannot assign roles higher than my own.",
                    color=0xFF0000
                )
                await ctx.send(embed=embed)
                return
            
            await member.add_roles(role)
            
            embed = create_embed(
                "Role Added",
                f"{EMOJIS['success']} {member.mention} now has the **{role_name}** role.",
                color=0x00FF00
            )
            await ctx.send(embed=embed)
            
        except Exception as e:
            embed = create_embed(
                "Error",
                f"{EMOJIS['error']} {str(e)}",
                color=0xFF0000
            )
            await ctx.send(embed=embed)

    @commands.command(name="removerole")
    @commands.has_permissions(administrator=True)
    async def remove_role(self, ctx, member: discord.Member, *, role_name):
        """Remove a role from a member"""
        try:
            role = discord.utils.get(ctx.guild.roles, name=role_name)
            
            if not role:
                embed = create_embed(
                    "Role Not Found",
                    f"{EMOJIS['error']} Role **{role_name}** not found.",
                    color=0xFF0000
                )
                await ctx.send(embed=embed)
                return
            
            await member.remove_roles(role)
            
            embed = create_embed(
                "Role Removed",
                f"{EMOJIS['success']} {member.mention} no longer has the **{role_name}** role.",
                color=0x00FF00
            )
            await ctx.send(embed=embed)
            
        except Exception as e:
            embed = create_embed(
                "Error",
                f"{EMOJIS['error']} {str(e)}",
                color=0xFF0000
            )
            await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Roles(bot))
