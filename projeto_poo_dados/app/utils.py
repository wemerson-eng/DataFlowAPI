from __future__ import annotations
import pandas as pd
from sqlalchemy.orm import Session
from .models import Video

def top_videos(df: pd.DataFrame, n: int = 3) -> pd.DataFrame:
    df = df.sort_values("duracao_seg", ascending=False)
    return df.head(n).reset_index(drop=True)

def load_videos_dataframe(session: Session) -> pd.DataFrame:
    data = [
        {"id": v.id, "titulo": v.titulo, "duracao_seg": v.duracao_seg, "uploader": v.uploader.nome}
        for v in session.query(Video).all()
    ]
    return pd.DataFrame(data)
