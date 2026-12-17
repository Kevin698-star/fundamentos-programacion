import os
from pytube import YouTube

def descargar_mp3(url):
    try:
        # Carpeta Descargas (universal)
        carpeta_descargas = os.path.join(os.path.expanduser("~"), "Downloads")

        yt = YouTube(url)
        stream = yt.streams.filter(only_audio=True).first()
        archivo_temp = stream.download(output_path=carpeta_descargas)

        # Renombrar extensión a .mp3
        base, _ = os.path.splitext(archivo_temp)
        archivo_mp3 = base + ".mp3"
        os.rename(archivo_temp, archivo_mp3)

        print(f"✅ Descarga completada: {archivo_mp3}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    link = input("👉 Ingresa el link del video de YouTube: ")
    descargar_mp3(link)
