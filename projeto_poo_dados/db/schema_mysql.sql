-- Modelo ER simplificado (MySQL)
CREATE TABLE usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(100) NOT NULL,
  perfil VARCHAR(50) NOT NULL
);

CREATE TABLE videos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  titulo VARCHAR(200) NOT NULL,
  duracao_seg INT NOT NULL,
  uploader_id INT,
  FOREIGN KEY (uploader_id) REFERENCES usuarios(id)
);

CREATE TABLE glossario (
  id INT AUTO_INCREMENT PRIMARY KEY,
  titulo VARCHAR(200) NOT NULL,
  termo VARCHAR(100) UNIQUE,
  definicao TEXT,
  autor_id INT,
  FOREIGN KEY (autor_id) REFERENCES usuarios(id)
);

CREATE TABLE arquivos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  titulo VARCHAR(200) NOT NULL,
  caminho VARCHAR(255) NOT NULL,
  tipo VARCHAR(50) NOT NULL,
  dono_id INT,
  FOREIGN KEY (dono_id) REFERENCES usuarios(id)
);
