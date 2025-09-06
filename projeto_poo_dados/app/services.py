from __future__ import annotations
from sqlalchemy.orm import Session
from .models import Usuario, Video, TermoGlossario, Arquivo

class UsuarioService:
    def __init__(self, db: Session):
        self.db = db

    def ensure_default(self) -> Usuario:
        user = self.db.query(Usuario).filter_by(nome="Wemerson").first()
        if not user:
            user = Usuario(nome="Wemerson", perfil="engenheiro de dados")
            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)
        return user


class VideoService:
    def __init__(self, db: Session):
        self.db = db

    def criar(self, titulo: str, duracao_seg: int, uploader: Usuario) -> Video:
        video = Video(titulo=titulo, duracao_seg=duracao_seg, uploader=uploader)
        self.db.add(video)
        self.db.commit()
        self.db.refresh(video)
        return video


class GlossarioService:
    def __init__(self, db: Session):
        self.db = db

    def adicionar_termo(self, termo: str, definicao: str, autor: Usuario) -> TermoGlossario:
        item = TermoGlossario(titulo=termo, termo=termo, definicao=definicao, autor=autor)
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item


class ArquivoService:
    def __init__(self, db: Session):
        self.db = db

    def criar(self, titulo: str, caminho: str, tipo: str, dono: Usuario) -> Arquivo:
        arq = Arquivo(titulo=titulo, caminho=caminho, tipo=tipo, dono=dono)
        self.db.add(arq)
        self.db.commit()
        self.db.refresh(arq)
        return arq
