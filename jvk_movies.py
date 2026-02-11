import asyncio
from telethon import TelegramClient, events

# === FILL YOUR 5 VALUES ===
api_id = 26465414                    # my.telegram.org → NUMBER only
api_hash = 'a9e2cb28f899902577cfbc33b9261ef7'   # my.telegram.org → in quotes
phone = '+919360269235'              # YOUR full WhatsApp number
source_channel = -1002370377580      # @userinfobot → Channel
dest_group = -1002838564394          # @userinfobot → Group

# NO PROXY - Direct Windows connection
client = TelegramClient('mysession', api_id, api_hash)

MOVIE_DATA = {
    "anaconda": {"poster": "🐍", "cert": "A", "year": "2025", "langs": "Tam+Tel+Hin+Eng", "rating": "6.8/10"},
    "sarvam maya": {"poster": "🪄", "cert": "U/A", "year": "2025", "langs": "Mal+Tam+Tel+Hin", "rating": "8.0/10"},
    "action": {"poster": "⚔️", "cert": "A", "year": "2025", "langs": "Multi", "rating": "7.2/10"},
}

def get_movie_info(query):
    query_lower = query.lower()
    for key in MOVIE_DATA:
        if key in query_lower:
            data = MOVIE_DATA[key]
            return f"""{data['poster']} **{query.upper()} ({data['year']})**
⭐ **IMDb:** {data['rating']}
🎭 **Certification:** {data['cert']}
🌐 **Languages:** {data['langs']}
📺 **Status:** Available Now! 🎬"""
    return None

@client.on(events.NewMessage(chats=dest_group))
async def handler(event):
    user_request = event.message.message.strip()
    
    # Poster detection
    if event.message.photo or (event.message.document and 'image' in (event.message.document.mime_type or '')):
        await event.reply("🎬 **MOVIE POSTER DETECTED!** ✨\n📸 Perfect!\n\n💬 *Type movie name:* `Sarvam Maya` or `Anaconda`\n🔍 I'll show poster + info → Send file! 🚀")
        return
    
    if not user_request:
        return
    
    # Movie info first
    movie_info = get_movie_info(user_request)
    if movie_info:
        await event.reply(movie_info)
    
    print(f"🔍 Searching: {user_request}")
    
    # Forward file
    async for msg in client.iter_messages(source_channel, search=user_request):
        if msg.document or msg.video:
            file_name = "Movie file"
            if msg.document:
                for attr in msg.document.attributes:
                    if hasattr(attr, 'file_name') and attr.file_name:
                        file_name = attr.file_name
                        break
            
            try:
                await client.forward_messages(dest_group, msg)
                await event.reply(f"✅ **Found it my friend!** 🎉✨\n**{file_name}** delivered! 📦🎥\n\n⭐ *Enjoy your movie!* 🍿\n💖 Thanks for using JVK MOVIES 🐰")
                return
            except:
                await event.reply("❌ Sorry, file will be uploaded soon!")
                return
    
    await event.reply(f"❌ *Sorry!* my friend File '{user_request}' not found 😢\n📂 my team Will be uploaded soon! ⏳✨\n💖 Keep checking back! 🐰")

async def main():
    await client.start(phone)
    print("🚀 JVK MOVIES BOT LIVE! 🎬📂")
    print(f"📥 Group: {dest_group} | 🔍 Channel: {source_channel}")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())
