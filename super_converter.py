import yt_dlp
import os

def get_user_choice():
    print("\n--- 📺 YOUTUBE DOWNLOADER PRO ---")
    url = input("🔗 Incolla il link (Video o Playlist): ").strip()
    
    print("\n📦 COSA VUOI SCARICARE?")
    print("1) Canzone singola")
    print("2) Intera Playlist")
    tipo = input("Scelta (1 o 2): ")

    print("\n🎵 CHE FORMATO PREFERISCI?")
    print("1) Audio MP3")
    print("2) Video MP4")
    formato = input("Scelta (1 o 2): ")
    
    return url, tipo, formato

def download():
    url, tipo, formato = get_user_choice()
    
    # Cartella di destinazione
    base_path = os.path.expanduser("~/Downloads/Musica_YT")
    if not os.path.exists(base_path):
        os.makedirs(base_path)

    # Configurazione base
    ydl_opts = {
        'nocheckcertificate': True,
        'ignoreerrors': True,
        'logtostderr': False,
        'quiet': False,
        'no_warnings': False,
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'web'],
            }
        },
    }

    # Gestione Playlist vs Singolo
    if tipo == '1':
        ydl_opts['noplaylist'] = True
        print("▶️ Modalità: Video singolo")
    else:
        ydl_opts['noplaylist'] = False
        print("📚 Modalità: Playlist completa")

    # Gestione Formato MP3 vs MP4
    if formato == '1':
        # Configurazione MP3
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': f'{base_path}/%(title)s.%(ext)s',
        })
        print("🎶 Formato: MP3")
    else:
        # Configurazione MP4
        ydl_opts.update({
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'outtmpl': f'{base_path}/%(title)s.%(ext)s',
        })
        print("🎬 Formato: MP4")

    # Esecuzione
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("\n🚀 Avvio del download...")
            ydl.download([url])
            print(f"\n✅ Operazione completata! Controlla in: {base_path}")
    except Exception as e:
        print(f"\n❌ Si è verificato un errore: {e}")

if __name__ == "__main__":
    download()