import telebot
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

TELEGRAM_TOKEN = "8850260949:AAFi6v3p_W7jwDyDsABZZ_q9hKXSgANsbog"

SPOTIFY_CLIENT_ID = "b424ff8451354131a26524d115fac6ed"
SPOTIFY_CLIENT_SECRET = "21f42c2add464274af50d0d7b1d8497b"

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET
    )
)

bot = telebot.TeleBot(TELEGRAM_TOKEN)


def search_song(query: str, limit: int = 5) -> list[str]:
    results = sp.search(q=query, type="track", limit=limit)

    songs = []

    for item in results["tracks"]["items"]:
        songs.append(
            f"🎵 {item['name']}\n"
            f"🎤 {item['artists'][0]['name']}\n"
            f"💿 {item['album']['name']}\n"
            f"🔗 {item['external_urls']['spotify']}"
        )

    return songs


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "سلام 👋\nاسم آهنگ رو بفرست تا از Spotify برات پیدا کنم 🎧"
    )


@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        bot.send_message(message.chat.id, "🔎 در حال جستجو...")

        results = search_song(message.text)

        if not results:
            bot.send_message(message.chat.id, "❌ چیزی پیدا نشد")
            return

        for song in results:
            bot.send_message(message.chat.id, song)

    except Exception as e:
        bot.send_message(
            message.chat.id,
            f"❌ خطا رخ داد:\n{str(e)}"
        )


if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)
