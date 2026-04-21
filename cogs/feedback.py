"""
Feedback Cog
Auto reacts to messages in feedback channel
"""
import discord
from discord.ext import commands
from config import EMOJIS, FEEDBACK_CHANNEL_NAME

class Feedback(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        """Auto react to feedback channel messages"""
        # Ignore bot messages
        if message.author.bot:
            return
        
        # Check if message is in feedback channel
        if FEEDBACK_CHANNEL_NAME.lower() not in message.channel.name.lower():
            return
        
        try:
            # Add reactions
            reactions = ['💜', '👍', '💬', '✨']
            for reaction in reactions:
                await message.add_reaction(reaction)
            
            print(f"✅ Added reactions to feedback message from {message.author}")
        except Exception as e:
            print(f"❌ Error adding reactions: {e}")

async def setup(bot):
    await bot.add_cog(Feedback(bot))
