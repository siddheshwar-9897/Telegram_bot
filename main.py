import telegram.ext
from dotenv import load_dotenv
import os
from googleapiclient.discovery import build
from openai import OpenAI

# Load environment variables
load_dotenv()
TOKEN = os.getenv("TOKEN")
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client (new SDK format)
client = OpenAI(api_key=OPENAI_API_KEY)

# Setup YouTube API
youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

# Setup Telegram bot
updater = telegram.ext.Updater(TOKEN, use_context=True)
dispatch = updater.dispatcher

# Function to search YouTube videos
def search_youtube_videos(query):
    request = youtube.search().list(
        q=query,
        part="snippet",
        type="video",
        maxResults=5,
        order="relevance"
    )
    response = request.execute()

    videos = []
    for item in response["items"]:
        video_id = item["id"]["videoId"]
        title = item["snippet"]["title"]
        url = f"https://www.youtube.com/watch?v={video_id}"
        videos.append((title, url))
    
    return videos

# Function to pick best title using OpenAI
def pick_best_video_title(videos, query):
    titles = "\n".join([f"{i+1}. {title}" for i, (title, url) in enumerate(videos)])
    prompt = (
        f"Given the following YouTube video titles:\n{titles}\n\n"
        f"And the user's query: \"{query}\", "
        f"which title best matches the intent?\n"
        f"Reply with only the number."
    )
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    choice_number = int(response.choices[0].message.content.strip())
    return videos[choice_number - 1]

# Handle Telegram message
def handle_message(update, context):
    query = update.message.text
    update.message.reply_text("🔍 Searching YouTube for: " + query)

    videos = search_youtube_videos(query)
    if videos:
        try:
            best_title, best_url = pick_best_video_title(videos, query)
            reply = f"✅ Best match:\n{best_title}\n📺 {best_url}"
        except Exception as e:
            reply = f"⚠️ Error using OpenAI: {str(e)}"
    else:
        reply = "❌ No results found."

    update.message.reply_text(reply)

# Add handler
dispatch.add_handler(telegram.ext.MessageHandler(
    telegram.ext.Filters.text & ~telegram.ext.Filters.command,
    handle_message
))

# Start bot
print("✅ Bot is now running... Waiting for messages on Telegram.")
updater.start_polling()
updater.idle()
