"""
Mazebids Assistant - Discord Bot Setup Guide
"""

# Installation & Setup Instructions

## Prerequisites
- Python 3.8+
- pip (Python package manager)
- A Discord Server

## Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 2: Create Discord Application
1. Go to Discord Developer Portal: https://discord.com/developers/applications
2. Click "New Application" and name it "Mazebids Assistant"
3. Go to "Bot" section and click "Add Bot"
4. Under TOKEN section, click "Copy" to copy the bot token

## Step 3: Configure Environment
1. Rename `.env.example` to `.env`
2. Paste your bot token in the DISCORD_TOKEN field
3. Get your Server ID (right-click your server, Enable Developer Mode, then copy ID)
4. Add Server ID to SERVER_ID field in .env

## Step 4: Set Bot Permissions
1. In Developer Portal, go to OAuth2 → URL Generator
2. Select these scopes:
   - bot
   - applications.commands
3. Select these permissions:
   - Manage Guild
   - Manage Roles
   - Manage Channels
   - Kick Members
   - Ban Members
   - Send Messages
   - Manage Messages
   - Embed Links
   - Read Message History
   - Add Reactions
4. Copy the generated URL and visit it to invite the bot to your server

## Step 5: Configure Discord Server
Create these channels (the bot will find them by name):
- #welcome (for welcome messages)
- #feedback (for feedback auto-reactions)
- #notifications (for content notifications)
- #mod-logs (for moderation logs)

Create these roles:
- Member (for auto-assignment)
- Moderator
- Admin

## Step 6: Run the Bot
```bash
python main.py
```

You should see:
```
==================================================
✅ Bot is ready! Logged in as Mazebids Assistant#1234
==================================================
```

## Features Overview

### 1. Welcome System
- Automatically greets new members with an embed
- Auto-assigns the "Member" role

### 2. Auto Role Assignment
- New members automatically receive the "Member" role

### 3. Content Notifications
- `!notify youtube <url> <title>` - Post YouTube content
- `!notify instagram <url> <title>` - Post Instagram content

### 4. Link Filter
- Auto-deletes YouTube links, Instagram reels, Discord invites
- Admins and Moderators are whitelisted
- Sends DM warning to users

### 5. Auto-Lock on Suspicious Activity
- Detects spam/flood
- Automatically locks channels
- Notifies moderators
- Auto-unlocks after 5 minutes
- `!unlock` - Manual unlock command

### 6. Feedback Auto-Reaction
- Auto-reacts to messages in #feedback channel
- Uses purple-themed reactions: 💜 👍 💬 ✨

### 7. Giveaway System
- `!giveaway <time_in_seconds> <prize_name>` - Start a giveaway
- `!reroll <message_id>` - Reroll winner
- Users react with 🎁 to participate

### 8. Status Rotation
- Bot changes status every 5 minutes
- Shows different activities

## Customization

### Change Purple Color
Edit `config.py`:
```python
PURPLE_EMBED_COLOR = 0x9370DB  # Change this hex value
```

### Change Filtered Domains
Edit `config.py` - `FILTERED_DOMAINS` list

### Change Whitelisted Roles
Edit `config.py` - `WHITELISTED_ROLES` list

### Change Status Messages
Edit `main.py` - `STATUSES` list

### Change Emojis
Edit `config.py` - `EMOJIS` dictionary

## Commands Reference

| Command | Usage | Permission |
|---------|-------|-----------|
| `!notify youtube` | `!notify youtube <url> <title>` | Admin |
| `!notify instagram` | `!notify instagram <url> <title>` | Admin |
| `!giveaway` | `!giveaway <seconds> <prize>` | Admin |
| `!reroll` | `!reroll <message_id>` | Admin |
| `!unlock` | `!unlock` | Admin |
| `!addrole` | `!addrole <member> <role>` | Admin |
| `!removerole` | `!removerole <member> <role>` | Admin |

## Troubleshooting

### Bot doesn't respond
- Check if bot has MESSAGE_CONTENT intent enabled in Discord Developer Portal
- Make sure bot is online in your server

### Permission errors
- Ensure bot's role is higher than the roles it's trying to assign
- Check channel permissions for the bot

### Links not filtering
- Verify FILTERED_DOMAINS in config.py
- Check user roles in WHITELISTED_ROLES

## Support
For issues or feature requests, contact the server administrators.

## License
This bot is created for Mazebids Community
