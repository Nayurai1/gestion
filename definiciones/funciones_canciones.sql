-- funciones_canciones.sql
-- Funciones básicas para la tabla canciones

-- 1. Función para contar canciones
CREATE OR REPLACE FUNCTION contar_canciones()
RETURNS INT AS $$
DECLARE
    total INT;
BEGIN
    SELECT COUNT(*) INTO total FROM cancion;
    RETURN total;
END;
$$ LANGUAGE plpgsql;

-- 2. Función para obtener duración promedio
CREATE OR REPLACE FUNCTION duracion_promedio()
RETURNS INTERVAL AS $$
DECLARE
    promedio INTERVAL;
BEGIN
    SELECT AVG(duracion) INTO promedio FROM cancion;
    RETURN promedio;
END;
$$ LANGUAGE plpgsql;

-- 3. Función para buscar canciones por género
CREATE OR REPLACE FUNCTION buscar_canciones_por_genero(genero VARCHAR)
RETURNS TABLE(id_cancion INT, titulo_cancion VARCHAR) AS $$
BEGIN
    RETURN QUERY SELECT id_cancion, titulo_cancion FROM cancion WHERE genero_cancion = genero;
END;
$$ LANGUAGE plpgsql;

-- 4. Función para validar si una canción existe
CREATE OR REPLACE FUNCTION existe_cancion(titulo VARCHAR)
RETURNS BOOLEAN AS $$
DECLARE
    existe BOOLEAN;
BEGIN
    SELECT EXISTS(SELECT 1 FROM cancion WHERE titulo_cancion = titulo) INTO existe;
    RETURN existe;
END;
$$ LANGUAGE plpgsql;
