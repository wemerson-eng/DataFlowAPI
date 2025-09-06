from __future__ import annotations
from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, Text
from .database import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    perfil: Mapped[str] = mapped_column(String(50), nullable=False, default="analista")

    videos: Mapped[list["Video"]] = relationship(back_populates="uploader")
    arquivos: Mapped[list["Arquivo"]] = relationship(back_populates="dono")
    termos: Mapped[list["TermoGlossario"]] = relationship(back_populates="autor")

    def autenticar(self) -> bool:
        return True

    def __repr__(self) -> str:
        return f"<Usuario id={self.id} nome={self.nome!r} perfil={self.perfil!r}>"


class Conteudo(Base):
    __abstract__ = True

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column(String(200), nullable=False)

    def preview(self) -> str:
        return f"{self.__class__.__name__}: {self.titulo}"

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} id={self.id} titulo={self.titulo!r}>"


class Video(Conteudo):
    __tablename__ = "videos"

    duracao_seg: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    uploader_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))

    uploader: Mapped["Usuario"] = relationship(back_populates="videos")

    def __repr__(self) -> str:
        return f"<Video id={self.id} titulo={self.titulo!r} duracao={self.duracao_seg}s>"


class TermoGlossario(Conteudo):
    __tablename__ = "glossario"

    termo: Mapped[str] = mapped_column(String(100), index=True, unique=True)
    definicao: Mapped[str] = mapped_column(Text)
    autor_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))

    autor: Mapped["Usuario"] = relationship(back_populates="termos")

    def __repr__(self) -> str:
        return f"<TermoGlossario id={self.id} termo={self.termo!r}>"


class Arquivo(Conteudo):
    __tablename__ = "arquivos"

    caminho: Mapped[str] = mapped_column(String(255), nullable=False)
    tipo: Mapped[str] = mapped_column(String(50), nullable=False, default="link")
    dono_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))

    dono: Mapped["Usuario"] = relationship(back_populates="arquivos")

    def __repr__(self) -> str:
        return f"<Arquivo id={self.id} titulo={self.titulo!r} tipo={self.tipo} caminho={self.caminho!r}>"
