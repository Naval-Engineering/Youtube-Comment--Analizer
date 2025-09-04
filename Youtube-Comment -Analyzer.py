import os
import pandas as pd
from googleapiclient.discovery import build

API_KEY = "TU_API_KEY_DE_YOUTUBE"   # <-- coloca aquí tu clave
VIDEO_ID = "COLOCA_ID_DEL_VIDEO"    # ejemplo: "LEtvwyb7DPw"

def get_youtube():
    return build("youtube", "v3", developerKey=API_KEY)

def get_comments(youtube, video_id):
    comments = []
    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=100,
        textFormat="plainText"
    )
    response = request.execute()

    while response:
        for item in response.get("items", []):
            c = item["snippet"]["topLevelComment"]["snippet"]
            author = c.get("authorDisplayName", "")
            text = c.get("textDisplay", "")
            comments.append([author, text])

        token = response.get("nextPageToken")
        if token:
            response = youtube.commentThreads().list(
                part="snippet",
                videoId=video_id,
                pageToken=token,
                maxResults=100,
                textFormat="plainText"
            ).execute()
        else:
            break
    return comments

def save_to_excel(rows, filename="comentarios.xlsx"):
    df = pd.DataFrame(rows, columns=["Autor", "Comentario"])
    df.to_excel(filename, index=False)
    print(f"Archivo guardado: {filename}")

if __name__ == "__main__":
    if API_KEY.startswith("TU_API_KEY"):
        raise SystemExit("⚠️ Debes colocar tu API_KEY antes de ejecutar.")
    if VIDEO_ID.startswith("COLOCA_ID"):
        raise SystemExit("⚠️ Debes colocar el VIDEO_ID antes de ejecutar.")

    yt = get_youtube()
    rows = get_comments(yt, VIDEO_ID)
    save_to_excel(rows)