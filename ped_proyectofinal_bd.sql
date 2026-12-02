CREATE DATABASE base_redes_sociales
USE base_redes_sociales

-- Alexei Garcia Escobar 951

CREATE TABLE usuarios (
  id_usuario INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
  edad INT NOT NULL,
  genero VARCHAR(20) NOT NULL
);

CREATE TABLE plataformas (
  id_plataforma INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
  nombre_plataforma VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE actividad_red_social (
  id_actividad INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
  id_usuario INT NOT NULL,
  id_plataforma INT NOT NULL,
  minutos_uso_diario INT,
  publicaciones_por_dia INT,
  likes_recibidos_por_dia INT,
  comentarios_recibidos_por_dia INT,
  mensajes_enviados_por_dia INT,
  emocion_dominante VARCHAR(15),

  FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario),
  FOREIGN KEY (id_plataforma) REFERENCES plataformas(id_plataforma)
);