"""
TEST COMMAND & CUSTOM BANNER GUIDE
"""

# ============================================================================
# 🧪 TEST COMMAND - HOW TO USE
# ============================================================================

## Main Test Command:

Run this command to test ALL features at once:
```bash
!test
```

This will:
1. ✅ Test Welcome System
2. ✅ Test Custom Emojis
3. ✅ Test Color System
4. ✅ Test Giveaway System
5. ✅ Test Content Notifications
6. ✅ Test Link Filter
7. ✅ Test Moderation System
8. ✅ Test Feedback System
9. ✅ Test Role Management
10. ✅ Test Status Rotation

Each test will show results and any errors encountered.

---

## Individual Test Commands:

### Test Welcome System:
```bash
!testwelcome          # Test for yourself
!testwelcome @user    # Test for specific user
```

### Test Giveaway System:
```bash
!testgiveaway
```
This creates a test giveaway with 🎁 reaction.

### Test Error Messages:
```bash
!testerror
```
Shows an error embed example.

### Test Success Messages:
```bash
!testsuccess
```
Shows a success embed example.

---

# ============================================================================
# 🖼️ CUSTOM BANNER - HOW TO SET UP
# ============================================================================

## Option 1: Using Text Banner (Default)

The default banner is a text-based ASCII art banner:
```
╔════════════════════════════════════════════════════════════╗
║                    ✨ WELCOME ABOARD ✨                      ║
║                  Mazebids Community Server                   ║
╚════════════════════════════════════════════════════════════╝
```

To customize this text banner:
1. Open `config.py`
2. Find `WELCOME_BANNER` section
3. Edit the text between the ``` markers
4. Save and restart bot

### Example Custom Text Banner:
```python
WELCOME_BANNER = """```
╔═══════════════════════════════════════════════════════════════════╗
║                   🎭 MAZEBIDS COMMUNITY 🎭                        ║
║           Welcome to the Premier Bidding Community                ║
║                    Your Adventure Starts Here                     ║
╚═══════════════════════════════════════════════════════════════════╝
```"""
```

---

## Option 2: Using Image Banner URL (Recommended)

Create a custom banner image and upload it to Discord:

### Step 1: Create Banner Image
- Size: 1200x400 pixels (or similar ratio)
- Format: PNG or JPG
- Design: Make it beautiful with your server colors/theme

### Step 2: Upload to Discord
1. Go to any channel in your server
2. Upload the image
3. Right-click the image → Copy Link
4. Keep the link handy

### Step 3: Add URL to Config
1. Open `config.py`
2. Find this section:
```python
# Welcome Banner Image URL
WELCOME_BANNER_URL = None  # Set to your banner image URL
```

3. Replace `None` with your URL:
```python
WELCOME_BANNER_URL = "https://cdn.discordapp.com/attachments/..."
```

4. Save and restart bot

### Example:
```python
WELCOME_BANNER_URL = "https://cdn.discordapp.com/attachments/123456789/987654321/banner.png"
```

---

## Option 3: Using Both (Advanced)

You can use BOTH text and image banners!

When `WELCOME_BANNER_URL` is set, it will use the image. If not set, it falls back to text.

To use both:
1. Set `WELCOME_BANNER_URL` to your image
2. Keep `WELCOME_BANNER` text as backup

---

# ============================================================================
# WELCOME BANNER PLACEMENT
# ============================================================================

When a new member joins, they will see:
1. **First:** Banner (image or text)
2. **Then:** Beautiful welcome embed
3. **Finally:** Celebration message

Example flow:
```
[BANNER IMAGE/TEXT APPEARS]
       ↓
[WELCOME EMBED WITH INFO]
       ↓
"🎉 Everyone, please welcome @User to the server! 🎉"
```

---

# ============================================================================
# TEST RESULTS INTERPRETATION
# ============================================================================

### All Tests Pass ✅
```
✅ Passed: 10
❌ Failed: 0
📊 Total Tests: 10
🎉 All tests passed! Bot is ready to use.
```
→ Your bot is fully functional!

### Some Tests Fail ❌
```
✅ Passed: 9
❌ Failed: 1
📊 Total Tests: 10
⚠️ 1 test(s) failed. Check configuration.
```
→ Check the specific test that failed and review config

---

# ============================================================================
# TROUBLESHOOTING TESTS
# ============================================================================

### Issue: "Welcome System: FAIL"
→ Check welcome channel exists
→ Check bot permissions
→ Check channel is accessible

### Issue: "Link Filter: FAIL"
→ Verify FILTERED_DOMAINS in config
→ Check bot can see messages
→ Verify permissions

### Issue: "Giveaway System: FAIL"
→ Check giveaway cog is loaded
→ Verify giveaway emoji is set

### Issue: "Status Rotation: FAIL"
→ Check bot has status permissions
→ Verify bot is online
→ Check intents are enabled

---

# ============================================================================
# TEST SEQUENCE FLOW
# ============================================================================

When you run `!test`:

1. Initial Message → "Testing..." status
2. Welcome Test → Shows welcome embed
3. Emoji Test → Lists all emojis
4. Color Test → Shows purple color
5. Giveaway Test → Shows giveaway setup
6. Notification Test → Shows notification commands
7. Link Filter Test → Shows filtered domains
8. Moderation Test → Shows mod features
9. Feedback Test → Shows feedback system
10. Role Test → Shows role commands
11. Status Test → Shows current status
12. Final Report → Summary of all tests

---

# ============================================================================
# BANNER IMAGE RECOMMENDATIONS
# ============================================================================

### Best Practices:
- **Size:** 1200x400 or 1600x400 pixels
- **Format:** PNG (transparent background works great)
- **Colors:** Use purple (#9370DB) theme to match bot
- **Text:** Include server name and welcome message
- **Style:** Professional, clean, modern

### Tools to Create Banner:
- Canva (free, easy to use)
- Photoshop
- GIMP (free)
- Figma (free)
- Paint.NET (free)

### Design Tips:
1. Use gradient effects
2. Add server/community theme
3. Include emojis 💜
4. Use bold fonts
5. Center important text
6. Add decorative borders

### Where to Host Banner:
1. Upload to Discord (easiest)
2. Discord CDN (automatic)
3. Imgur
4. Cloudinary

---

# ============================================================================
# QUICK START SUMMARY
# ============================================================================

✅ **To use default text banner:**
- No setup needed!
- Bot uses ASCII art banner
- Can customize in `WELCOME_BANNER` in config.py

✅ **To use custom image banner:**
1. Create banner image
2. Upload to Discord
3. Copy image link
4. Paste in `WELCOME_BANNER_URL` in config.py
5. Restart bot

✅ **To test everything:**
```bash
!test
```

✅ **To test individual features:**
```bash
!testwelcome
!testgiveaway
!testerror
!testsuccess
```

---

# ============================================================================
# CONFIGURATION REFERENCE
# ============================================================================

Open `config.py` and find:

```python
# Welcome Banner - Text version
WELCOME_BANNER = """```
YOUR BANNER TEXT HERE
```"""

# Welcome Banner - Image URL
WELCOME_BANNER_URL = None  # or "https://..."
```

**Priority:**
- If WELCOME_BANNER_URL is set → Use image
- If WELCOME_BANNER_URL is None → Use text

---

🎉 Your bot is now fully customizable!

============================================================================
