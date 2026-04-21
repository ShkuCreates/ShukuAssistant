"""
Custom Emoji Guide for Mazebids Bot
"""

# ============================================================================
# HOW TO CREATE AND USE CUSTOM EMOJIS IN YOUR DISCORD SERVER
# ============================================================================

## STEP 1: CREATE CUSTOM EMOJIS IN DISCORD

1. Go to your Discord Server Settings
2. Click "Emoji" in the left sidebar
3. Click "Upload Emoji"
4. Choose your image file (PNG, JPG, GIF - max 256KB)
5. Name your emoji (e.g., "mazebids_welcome", "mazebids_lock")
6. Click "Upload"

NOTE: You need "Manage Guild" or "Administrator" permission to create emojis

## STEP 2: HOW TO REFERENCE CUSTOM EMOJIS

Once you create custom emojis, they will have this format:
- In Discord: <:emoji_name:emoji_id>
- The emoji_id is a unique number for each emoji

### Finding Your Emoji ID:

Method 1 - Copy Format:
1. In any chat, type: \:emoji_name:
2. Send it and look at the result (it will show the emoji ID)

Method 2 - Developer Mode:
1. Enable Developer Mode (User Settings → Advanced → Developer Mode)
2. Right-click the emoji and select "Copy User ID"
3. Use the ID in the format: <:emoji_name:emoji_id>

## STEP 3: UPDATE CONFIG.PY WITH CUSTOM EMOJIS

Open config.py and update the EMOJIS dictionary:

### BEFORE (Using Standard Emojis):
```python
EMOJIS = {
    "welcome": "👋",
    "role": "🎭",
    "notification": "🔔",
    "delete": "🗑️",
    "lock": "🔒",
}
```

### AFTER (Using Custom Emojis):
```python
EMOJIS = {
    "welcome": "<:mazebids_welcome:123456789>",
    "role": "<:mazebids_role:987654321>",
    "notification": "<:mazebids_notify:456789123>",
    "delete": "<:mazebids_delete:789123456>",
    "lock": "<:mazebids_lock:321654987>",
}
```

## RECOMMENDED CUSTOM EMOJIS TO CREATE

Create these purple-themed custom emojis:

1. **mazebids_welcome** - A waving purple hand or wave
2. **mazebids_role** - A purple badge or crown
3. **mazebids_notification** - A purple bell or notification icon
4. **mazebids_delete** - A purple trash can
5. **mazebids_lock** - A purple locked padlock
6. **mazebids_unlock** - A purple open padlock
7. **mazebids_feedback** - A purple chat bubble
8. **mazebids_giveaway** - A purple gift box
9. **mazebids_youtube** - A purple play button
10. **mazebids_instagram** - A purple camera
11. **mazebids_warning** - A purple warning triangle
12. **mazebids_success** - A purple checkmark
13. **mazebids_error** - A purple X mark

## FULL UPDATED EMOJI CONFIG EXAMPLE

```python
EMOJIS = {
    "welcome": "<:mazebids_welcome:1234567890>",
    "role": "<:mazebids_role:1234567891>",
    "notification": "<:mazebids_notify:1234567892>",
    "link": "<:mazebids_link:1234567893>",
    "delete": "<:mazebids_delete:1234567894>",
    "lock": "<:mazebids_lock:1234567895>",
    "unlock": "<:mazebids_unlock:1234567896>",
    "feedback": "<:mazebids_feedback:1234567897>",
    "giveaway": "<:mazebids_giveaway:1234567898>",
    "status": "<:mazebids_status:1234567899>",
    "warning": "<:mazebids_warning:1234567900>",
    "success": "<:mazebids_success:1234567901>",
    "error": "<:mazebids_error:1234567902>",
    "youtube": "<:mazebids_youtube:1234567903>",
    "instagram": "<:mazebids_instagram:1234567904>",
    "discord": "<:mazebids_discord:1234567905>",
}
```

## STEP 4: RESTART YOUR BOT

After updating config.py with your custom emoji IDs:

```bash
python main.py
```

Your bot will now use the custom emojis throughout all embeds and messages!

## TESTING CUSTOM EMOJIS

To test if your emoji IDs are correct:
1. Run the bot
2. Create a new member join or use !notify command
3. Check if embeds show your custom emojis
4. If not, verify the emoji IDs are correct in config.py

## TROUBLESHOOTING

### Emoji shows as `:emoji_name:` instead of the image
- The emoji ID is incorrect
- The emoji may have been deleted
- Solution: Right-click emoji in Discord to get correct ID

### Bot says "emoji not found"
- Emoji was created in a different server
- Emojis can only be used in servers where they're created
- Solution: Create the emoji in your server first

### Can't find emoji ID
- Enable Developer Mode in Discord settings
- Right-click the emoji
- Select "Copy User ID"
- Use in format: <:emoji_name:id>

## WHERE CUSTOM EMOJIS ARE USED IN THE BOT

1. **Welcome Messages** - Shows "welcome" emoji
2. **Role Assignment** - Shows "role" emoji
3. **Notifications** - Shows "notification", "youtube", "instagram" emojis
4. **Link Filtering** - Shows "delete", "link" emojis
5. **Moderation** - Shows "lock", "unlock", "warning" emojis
6. **Feedback** - Shows "feedback" emoji
7. **Giveaways** - Shows "giveaway" emoji
8. **Status** - Shows "status" emoji
9. **Embeds** - All embeds use custom emoji titles

## CREATING EMOJI SETS

For a professional look, consider creating emoji sets:

**Purple/Gaming Theme Set:**
- Use shades of purple
- Use gaming/gaming-related imagery
- Use badges, crowns, shields

**Clean/Modern Theme Set:**
- Use minimalist designs
- Use simple icons
- Use consistent stroke width

**Discord-Style Theme Set:**
- Match Discord's design language
- Use similar colors (Discord's blurple: #5865F2)
- Use professional icons

## AUTOMATION TIP

You can also generate emoji IDs programmatically by:
1. Exporting emoji list from Discord
2. Parsing emoji IDs automatically
3. Storing in a separate emojis.json file

But for now, manual configuration is recommended for simplicity!

============================================================================
