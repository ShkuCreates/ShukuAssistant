"""
Advanced Giveaway Cog - Enhanced with Role Filter & Winner DMs
"""
import discord
from discord.ext import commands
import asyncio
import random
from config import EMOJIS, PURPLE_EMBED_COLOR, GIVEAWAY_ROLE_NAME
from utils import create_embed, get_emoji
from datetime import datetime, timedelta

class Giveaway(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.giveaways = {}

    @commands.group(name="giveaway", invoke_without_command=True)
    @commands.has_permissions(administrator=True)
    async def giveaway_group(self, ctx):
        embed = create_embed(
            "Giveaway Commands 🎁",
            f"`{ctx.prefix}giveaway start <time> <winners> <prize>` - Start\n"
            f"`{ctx.prefix}giveaway list` - Active giveaways\n"
            f"`{ctx.prefix}giveaway reroll <msg_id>` - Reroll\n"
            f"**Only {GIVEAWAY_ROLE_NAME} role can participate!**",
            color=PURPLE_EMBED_COLOR
        )
        await ctx.send(embed=embed)

    @giveaway_group.command(name="start")
    @commands.has_permissions(administrator=True)
    async def start_giveaway(self, ctx, duration: str, winners: int, role: discord.Role = None, *, prize: str):
        time_seconds = self.parse_duration(duration)
        if not time_seconds:
            await ctx.send("❌ Invalid duration! Use: 1h, 30m, 60s")
            return

        # Default role if none specified
        if not role:
            role_name = "Everyone"
        else:
            role_name = role.name

        end_time = datetime.now() + timedelta(seconds=time_seconds)

        embed = discord.Embed(
            title=f"{get_emoji('giveaway')} **{prize.upper()}** GIVEAWAY",
            color=PURPLE_EMBED_COLOR
        )
        embed.add_field(name="🏆 Prize", value=prize, inline=False)
        embed.add_field(name="👑 Winners", value=str(winners), inline=True)
        embed.add_field(name="⏰ Ends", value=f"<t:{int(end_time.timestamp())}:R>", inline=True)
        embed.add_field(name=f"🎫 **{role_name} Role Required**", value=get_emoji('giveaway'), inline=False)
        embed.set_footer(text=f"Hosted by {ctx.author} | React to enter!", icon_url=ctx.author.avatar.url)

        msg = await ctx.send(embed=embed)
        giveaway_emoji = get_emoji('giveaway')
        await msg.add_reaction(giveaway_emoji)

        self.giveaways[msg.id] = {
            "prize": prize,
            "end_time": end_time,
            "winners": winners,
            "channel": ctx.channel,
            "host": ctx.author,
            "role": role  # Store role object
        }

        await ctx.send(f"✅ **{prize}** giveaway ends <t:{int(end_time.timestamp())}:R> (**{role_name}** only)")

        await asyncio.sleep(time_seconds)
        await self.end_giveaway(msg.id)

    async def end_giveaway(self, msg_id):
        giveaway = self.giveaways.get(msg_id)
        if not giveaway:
            return

        try:
            msg = await giveaway["channel"].fetch_message(msg_id)
            
            # Filter eligible users with giveaway role (specific role or everyone)
            eligible_users = []
            async for u in msg.reactions[0].users():
                if not u.bot:
                    if giveaway.get("role"):
                        # Specific role required
                        if any(r == giveaway["role"] for r in u.roles):
                            eligible_users.append(u)
                    else:
                        # Everyone can participate
                        eligible_users.append(u)

            if len(eligible_users) < giveaway["winners"]:
                role_text = giveaway.get("role", discord.Object(id=0)).name if giveaway.get("role") else "anyone"
                embed = discord.Embed(
                    title="❌ Giveaway Ended - Not Enough Participants",
                    description=f"Needed {giveaway['winners']} **{role_text}** members but only {len(eligible_users)} reacted.",
                    color=0xFF0000
                )
                await giveaway["channel"].send(embed=embed)
                del self.giveaways[msg_id]
                return

            winners = random.sample(eligible_users, giveaway["winners"])

            # Public announcement
            embed = discord.Embed(
                title=f"{get_emoji('giveaway')} **WINNERS ANNOUNCED!** 🎉",
                description=f"Congratulations to our winners!",
                color=PURPLE_EMBED_COLOR
            )
            embed.add_field(name="🏆 Prize", value=giveaway["prize"], inline=False)
            embed.add_field(name="🎊 Winners", value="\n".join([f"{i+1}. {w.mention}" for i, w in enumerate(winners)]), inline=False)
            embed.set_footer(text=f"Hosted by {giveaway['host']} | {len(eligible_users)} participated")
            await giveaway["channel"].send(embed=embed)

            # Send DM to each winner
            for winner in winners:
                try:
                    dm_embed = discord.Embed(
                        title=f"🎉 **CONGRATULATIONS {winner.name.upper()}!** 🎉",
                        description="**You WON the giveaway!** 🏆",
                        color=0xFFD700  # Gold
                    )
                    dm_embed.add_field(
                        name="🏆 Your Prize", 
                        value=giveaway["prize"], 
                        inline=False
                    )
                    dm_embed.add_field(
                        name="👑 Server", 
                        value=giveaway["channel"].guild.name, 
                        inline=True
                    )
                    dm_embed.add_field(
                        name="📅 Ended", 
                        value=f"<t:{int(giveaway['end_time'].timestamp())}:F>", 
                        inline=True
                    )
                    dm_embed.add_field(
                        name="📞 Contact Host", 
                        value=f"<@{giveaway['host'].id}> to claim!", 
                        inline=False
                    )
                    dm_embed.set_thumbnail(url=giveaway["channel"].guild.icon.url if giveaway["channel"].guild.icon else None)
                    dm_embed.set_footer(text="Mazebids Assistant • Premium Features")
                    
                    await winner.send(embed=dm_embed)
                    print(f"✅ DM sent to winner {winner}")
                except Exception as dm_error:
                    print(f"❌ Could not DM {winner}: {dm_error}")

            del self.giveaways[msg_id]
        except Exception as e:
            print(f"Giveaway end error: {e}")

    @giveaway_group.command(name="reroll")
    @commands.has_permissions(administrator=True)
    async def reroll(self, ctx, msg_id: int):
        giveaway = self.giveaways.get(msg_id)
        if not giveaway:
            await ctx.send("❌ Giveaway not found!")
            return

        try:
            msg = await giveaway["channel"].fetch_message(msg_id)
            
            # Reroll only eligible users
            eligible_users = []
            async for u in msg.reactions[0].users():
                if not u.bot and any(role.name.lower() == GIVEAWAY_ROLE_NAME.lower() for role in u.roles):
                    eligible_users.append(u)
            
            if len(eligible_users) < giveaway["winners"]:
                await ctx.send(f"❌ Not enough **{GIVEAWAY_ROLE_NAME}** participants for reroll!")
                return

            winners = random.sample(eligible_users, giveaway["winners"])

            embed = discord.Embed(
                title=f"🎲 **REROLL WINNERS** 🎲",
                color=PURPLE_EMBED_COLOR
            )
            embed.add_field(name="🏆 Prize", value=giveaway["prize"], inline=False)
            embed.add_field(name="🎊 New Winners", value="\n".join([f"{i+1}. {w.mention}" for i, w in enumerate(winners)]), inline=False)
            await ctx.send(embed=embed)

            # DM reroll winners too
            for winner in winners:
                try:
                    dm_embed = discord.Embed(
                        title="🎲 REROLL WINNER! 🎉",
                        description=f"**You were selected in the reroll!** 🏆",
                        color=0xFFD700
                    )
                    dm_embed.add_field(name="🏆 Prize", value=giveaway["prize"], inline=False)
                    dm_embed.add_field(name="👑 Server", value=giveaway["channel"].guild.name, inline=True)
                    await winner.send(embed=dm_embed)
                except:
                    pass

        except Exception as e:
            await ctx.send(f"❌ Reroll error: {e}")

    @giveaway_group.command(name="list")
    async def list_active(self, ctx):
        if not self.giveaways:
            await ctx.send("❌ No active giveaways!")
            return

        embed = create_embed("🎁 Active Giveaways", f"{len(self.giveaways)} running")
        for msg_id, data in self.giveaways.items():
            time_left = data["end_time"] - datetime.now()
            embed.add_field(
                name=data["prize"][:50] + "..." if len(data["prize"]) > 50 else data["prize"],
                value=f"{data['winners']} winners | Ends {time_left}",
                inline=False
            )
        await ctx.send(embed=embed)

    def parse_duration(self, duration):
        nums = ''.join(filter(str.isdigit, duration))
        unit = duration[-1].lower()
        try:
            n = int(nums)
            if unit == 'h': return n * 3600
            if unit == 'm': return n * 60
            if unit == 's': return n
        except:
            pass
        return 0

async def setup(bot):
    await bot.add_cog(Giveaway(bot))

