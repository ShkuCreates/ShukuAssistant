"""
ADVANCED FEATURES GUIDE
Auto Roles & Advanced Giveaways
"""

# ============================================================================
# AUTO ROLE ASSIGNMENT SYSTEM
# ============================================================================

## What is Auto Role Assignment?

When a new member joins your Discord server, they AUTOMATICALLY receive a specified role 
WITHOUT needing to do anything. This role is assigned instantly when they join.

## How Auto Role Works:

1. **Member Joins** → Bot detects new member joining
2. **Welcome Embed Sent** → Beautiful welcome message displayed
3. **Role Assigned** → Member instantly gets the configured role
4. **DM Sent** → Member receives welcome DM notification

## Setup Auto Role:

1. **Create a Role** (if you don't have one):
   - Server Settings → Roles
   - Create a role (e.g., "Member", "Bidders", "Verified")
   - Make sure bot's role is HIGHER than this role

2. **Update config.py**:
   ```python
   AUTO_ASSIGN_ROLE_NAME = "Bidders"  # Change to your role name
   ```

3. **Bot Role Position**:
   - Go to Server Settings → Roles
   - Drag bot's role ABOVE the role you want to assign
   - Bot can only assign roles LOWER than its own role

## Example Welcome Flow:

User joins → Shows:
```
👋 Welcome to Mazebids!

Hey @User, welcome to our amazing community! 💜

👤 Account Info
Username: User#1234
ID: 987654321
Account Created: Apr 21, 2026

🌟 Member Statistics  
You are member: #45
Total Members: 50

📋 Getting Started
✅ You've been assigned the Bidders role
📖 Check the rules channel
💬 Say hello in general chat
🎉 Enjoy the community!
```

AND receives a private DM with confirmation.

---

# ============================================================================
# ADVANCED GIVEAWAY SYSTEM
# ============================================================================

## Features:

✅ Multiple winners (1-50)
✅ Role requirements (only specific roles can join)
✅ Easy duration format (30s, 5m, 1h)
✅ Active giveaway list
✅ Cancel giveaways
✅ Reroll winners
✅ Automatic winner selection
✅ Winner notifications via DM
✅ Beautiful embeds with timers

## Commands:

### 1. START A GIVEAWAY

```bash
!giveaway start <duration> <winners> [role] <prize>
```

**Duration formats:**
- `30s` = 30 seconds
- `5m` = 5 minutes  
- `1h` = 1 hour

**Examples:**

```bash
# Simple giveaway - 1 winner
!giveaway start 1h 1 Nintendo Switch

# Multiple winners
!giveaway start 30m 3 $100 Gift Card

# Role-restricted giveaway (only Moderators can join)
!giveaway start 2h 2 Moderator Premium Subscription

# Complex example - 5 winners, Verified role only
!giveaway start 1h 5 Verified Exclusive Discord Nitro
```

**What Happens:**
1. Bot creates a beautiful giveaway embed
2. Users react with 🎁 to enter
3. Timer counts down
4. At end, bot picks random winner(s)
5. Winners get DM notification
6. Announcement sent to channel

### 2. LIST ACTIVE GIVEAWAYS

```bash
!giveaway list
```

Shows all currently active giveaways with:
- Prize name
- Number of winners
- Time remaining
- Channel location

### 3. CANCEL A GIVEAWAY

```bash
!giveaway cancel <message_id>
```

To get message ID:
- Enable Developer Mode (User Settings → Advanced → Developer Mode)
- Right-click giveaway message → "Copy Message ID"

### 4. REROLL WINNERS

```bash
!giveaway reroll <message_id> [count]
```

**Examples:**

```bash
# Reroll 1 winner (default)
!giveaway reroll 1234567890

# Reroll 3 winners
!giveaway reroll 1234567890 3
```

This will:
1. Pick new random winner(s)
2. Announce in channel
3. Send DM to new winner(s)
4. Respect role requirements

---

## GIVEAWAY EXAMPLE FLOW:

### Admin Starts Giveaway:
```
!giveaway start 30m 2 iPhone 15
```

### Bot Creates Embed:
```
🎁 GIVEAWAY EVENT

Prize
iPhone 15

Winners
🏆 2 Winner(s)

Time Remaining
⏰ in 29 minutes

How to Participate
React with 🎁 below to enter!
```

### Users React with 🎁:
- User1 reacts ✅
- User2 reacts ✅
- User3 reacts ✅
- Total: 3 participants

### 30 Minutes Pass...

### Bot Announces Winners:
```
🎁 GIVEAWAY ENDED!

Prize
iPhone 15

🏆 2 Winners
1. @User1
2. @User3

Total Participants
3
```

### Winners Get DM:
```
🎉 You Won!

Congratulations! You won iPhone 15 in a giveaway on Mazebids!
```

---

## ADVANCED GIVEAWAY WITH ROLES:

### Example 1: Moderator-only Giveaway

```bash
!giveaway start 1h 1 Moderator Exclusive Meeting Access
```

**What happens:**
- Only users with "Moderator" role can participate
- Other users' reactions are ignored
- When rerolled, only moderators are selected

### Example 2: Multiple Prizes

Run multiple giveaways:
```bash
!giveaway start 30m 1 $50 Gift Card
!giveaway start 30m 1 $100 Gift Card
!giveaway start 30m 1 $200 Gift Card
```

Check with:
```bash
!giveaway list
```

Output:
```
🎁 Active Giveaways

$50 Gift Card
Winners: 1
Time Left: 25m 30s
Channel: #giveaways

$100 Gift Card
Winners: 1
Time Left: 25m 45s
Channel: #giveaways

$200 Gift Card
Winners: 1
Time Left: 26m 10s
Channel: #giveaways
```

---

## TIPS & TRICKS:

### 1. Test Giveaway
Start a short test giveaway:
```bash
!giveaway start 30s 1 Test Prize
```

### 2. Emergency Cancel
If something goes wrong:
```bash
!giveaway cancel <message_id>
```

### 3. Reroll on Demand
If you want new winners:
```bash
!giveaway reroll <message_id> 2
```

### 4. Role-Locked Events
```bash
!giveaway start 1h 5 VIP Premium Subscription
```
Only VIP members can participate!

### 5. High-Value Giveaway
```bash
!giveaway start 2h 1 $1000 Grand Prize
```

---

## GIVEAWAY SETTINGS (config.py):

```python
# Giveaway Settings
GIVEAWAY_REACTION = "🎁"  # Reaction emoji (can change to custom emoji)
```

Change to custom emoji:
```python
GIVEAWAY_REACTION = "<:custom_emoji:123456789>"  # Use custom emoji ID
```

---

## AUTO ROLE + GIVEAWAY EXAMPLE:

**Scenario:** New Moderator Role + VIP Giveaway

1. **Setup:**
   - New user joins → Gets "Member" role (auto role)
   - Member upgrades to "VIP" manually
   - Can now participate in VIP giveaways

2. **Event:**
   ```bash
   !giveaway start 1h 2 VIP Premium Package
   ```
   - Only VIP members can enter
   - 2 winners selected
   - Winners get exclusive benefits

---

## COMMON ISSUES & FIXES:

### Issue: Giveaway won't start
- Check role exists in server
- Ensure bot has permissions
- Verify message format

### Issue: No one can participate
- Role doesn't exist
- Bot's role isn't high enough
- Users don't have required role

### Issue: Winners not receiving DM
- They might have DMs disabled
- Bot can't DM them
- This is OK - they know they won from channel message

### Issue: Can't reroll
- Message ID wrong
- Message was deleted
- Giveaway already ended

---

## BEST PRACTICES:

1. **Always create a #giveaways channel** for organized giveaways
2. **Announce giveaways** in #announcements before starting
3. **Set realistic durations** (30m-2h is typical)
4. **Use role requirements** for exclusive events
5. **Reroll with reason** if needed
6. **Keep winners public** for transparency
7. **Test features** before major events

---

## CUSTOMIZATION:

You can customize:
- ✅ Giveaway emoji reaction
- ✅ Auto-assign role name
- ✅ Welcome channel name
- ✅ Purple embed colors
- ✅ All emojis used

Edit `config.py` to change any of these!

============================================================================
