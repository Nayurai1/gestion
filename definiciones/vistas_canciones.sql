-- vistas_canciones.sql
-- Vistas básicas para la tabla canciones

-- 1. Vista de canciones populares
CREATE OR REPLACE VIEW vista_canciones_populares AS
SELECT titulo_cancion, nombre_artista, reproducciones
FROM cancion
WHERE reproducciones > 100;

-- 2. Vista de canciones por país del artista
CREATE OR REPLACE VIEW vista_canciones_por_pais AS
SELECT c.titulo_cancion, a.pais_artista
FROM cancion c
JOIN artista a ON c.nombre_artista = a.nombre_artista;
