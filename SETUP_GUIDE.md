"""
COMPLETE BOT SETUP GUIDE
Get Your Discord Bot Running
"""

# ============================================================================
# 🚀 STEP 1: GET YOUR DISCORD BOT TOKEN
# ============================================================================

## How to Create a Discord Bot:

1. Go to Discord Developer Portal:
   https://discord.com/developers/applications

2. Click "New Application"
   - Name: "Mazebids Assistant"
   - Create

3. Go to "Bot" section (left sidebar)
   - Click "Add Bot"

4. Under TOKEN section:
   - Click "Copy" to copy your bot token
   - ⚠️ NEVER share this token publicly!

5. Update your .env file:
   ```
   DISCORD_TOKEN=your_actual_token_here_paste_it
   PREFIX=!
   SERVER_ID=1430842081865371821
   ```

## Example .env file:
```
DISCORD_TOKEN=NzQ4NzI1MTk1MTAwNDA0MjI1.XygvJg.AbCdEfGhIjKlMnOpQrStUvWxYz
PREFIX=!
SERVER_ID=1430842081865371821
```

---

# ============================================================================
# 🔐 STEP 2: SET BOT PERMISSIONS & INTENTS
# ============================================================================

## Enable Message Content Intent:

1. In Developer Portal
2. Go to your application
3. Go to "Bot" section
4. Under "PRIVILEGED GATEWAY INTENTS":
   - Turn ON: **Message Content Intent**
   - Turn ON: **Server Members Intent**
   - Turn ON: **Guild Members Intent**
5. Save changes

## Set Bot Permissions:

1. Go to OAuth2 → URL Generator

2. Select these Scopes:
   ✅ bot
   ✅ applications.commands

3. Select these Permissions:
   ✅ Manage Guild
   ✅ Manage Roles
   ✅ Manage Channels
   ✅ Kick Members
   ✅ Ban Members
   ✅ Send Messages
   ✅ Embed Links
   ✅ Attach Files
   ✅ Read Message History
   ✅ Mention Everyone
   ✅ Use External Emojis
   ✅ Add Reactions

4. Copy the generated URL

---

# ============================================================================
# 📥 STEP 3: INVITE BOT TO SERVER
# ============================================================================

1. Copy the URL from step 2
2. Paste in browser
3. Select your Mazebids server
4. Click "Authorize"
5. Check reCAPTCHA
6. Done! Bot is now in your server

---

# ============================================================================
# 🎯 STEP 4: SETUP SERVER CHANNELS & ROLES
# ============================================================================

## Create These Channels:

1. **#👋丨welcome** - Auto welcome messages
2. **#✅丨feedbacks** - Feedback auto-reactions
3. **#🔔丨content-notifs** - Content notifications
4. **#mod-logs** - Moderation logs
5. **#📢丨announcements** - Announcements
6. **#general** - General chat
7. **#🎁丨giveaways** - Giveaway announcements

## Create These Roles:

1. **Bidders** - Auto-assigned role (most important!)
2. **Moderators** - Can post links and moderate
3. **Admin** - Full permissions
4. **Bot Manager** - Bot control (optional)

## Important: Role Hierarchy

Make sure your server looks like this:
```
[@everyone] (lowest)
  ↓
[Bidders] ← Bot assigns this automatically
  ↓
[Moderators]
  ↓
[Admin]
  ↓
[Mazebids Assistant Bot Role] ← Must be HIGHEST
```

The bot's role MUST be higher than "Bidders" role!

---

# ============================================================================
# ✅ STEP 5: RUN THE BOT
# ============================================================================

Open PowerShell/Terminal in the bot folder and run:

```bash
python main.py
```

You should see:
```
==================================================
✅ Bot is ready! Logged in as Mazebids Assistant#1234
==================================================
```

If you see errors:
- Check token in .env
- Check intents are enabled
- Check bot is in server
- Check role hierarchy

---

# ============================================================================
# 🧪 STEP 6: TEST THE BOT
# ============================================================================

## Test Auto Welcome:

1. Add a test account to your server
2. New member should see:
   - Beautiful ASCII banner
   - Detailed welcome embed
   - Automatic role assignment
   - Celebration message

## Test Giveaway:

In any channel, type:
```
!giveaway start 30s 1 Test Prize
```

You should see:
- Giveaway embed
- Reaction emoji (🎁)
- After 30s: Winner announcement

## Test Other Commands:

```bash
# List giveaways
!giveaway list

# Notification
!notify youtube https://youtube.com/watch?v=... My Video Title

# Content Instagram
!notify instagram https://instagram.com/p/... My Post Title

# Manual welcome (if needed)
!welcome @username
```

---

# ============================================================================
# 🎨 CUSTOMIZE YOUR BOT
# ============================================================================

Edit `config.py` to customize:

```python
# Change prefix
PREFIX = "!"  # or "." or "?"

# Change auto-assign role
AUTO_ASSIGN_ROLE_NAME = "Bidders"

# Change welcome channel
WELCOME_CHANNEL_NAME = "👋丨welcome"

# Change feedback channel
FEEDBACK_CHANNEL_NAME = "✅丨feedbacks"

# Change notification channel
NOTIFICATION_CHANNEL_NAME = "🔔丨content-notifs"

# Change purple color
PURPLE_EMBED_COLOR = 0x9370DB

# Customize emojis
EMOJIS = {
    "welcome": "👋",
    "giveaway": "🎁",
    # ... etc
}
```

---

# ============================================================================
# 📚 ALL BOT COMMANDS
# ============================================================================

### Giveaway Commands:
```
!giveaway start <duration> <winners> [role] <prize>
!giveaway list
!giveaway cancel <message_id>
!giveaway reroll <message_id> [count]
```

### Content Notification:
```
!notify youtube <url> <title>
!notify instagram <url> <title>
```

### Role Management:
```
!addrole <member> <role>
!removerole <member> <role>
```

### Moderation:
```
!unlock  (unlock locked channel)
```

### Welcome:
```
!welcome [@member]  (send manual welcome)
```

---

# ============================================================================
# 🆘 TROUBLESHOOTING
# ============================================================================

### Issue: "Improper token has been passed"
→ Check token in .env file is correct
→ Get new token from Developer Portal

### Issue: Bot doesn't respond to commands
→ Enable Message Content Intent
→ Check bot has Send Messages permission
→ Verify prefix (default: !)

### Issue: Can't assign roles
→ Bot's role must be HIGHEST in role list
→ Check "Bidders" role exists
→ Check bot has "Manage Roles" permission

### Issue: No welcome message
→ Check #👋丨welcome channel exists
→ Check bot can send messages there
→ Verify bot has permissions

### Issue: Giveaway won't start
→ Check duration format (30s, 5m, 1h)
→ Prize name must be provided
→ Winner count must be 1-50

---

# ============================================================================
# 🔒 SECURITY TIPS
# ============================================================================

⚠️ NEVER:
- Share your bot token
- Commit .env file to git
- Post token screenshots
- Hardcode token in code

✅ DO:
- Use .env file for sensitive data
- Keep .env in .gitignore
- Regenerate token if compromised
- Use environment variables

---

# ============================================================================
# 📞 SUPPORT
# ============================================================================

If bot doesn't work:
1. Check all steps above
2. Verify token is correct
3. Ensure bot is in server
4. Check role permissions
5. Review bot status in server

Happy botting! 🚀💜

============================================================================
