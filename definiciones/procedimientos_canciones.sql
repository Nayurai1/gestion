-- procedimientos_canciones.sql
-- Procedimientos almacenados para lógica compleja de canciones

-- 1. Reporte de canciones más reproducidas
CREATE OR REPLACE PROCEDURE reporte_canciones_mas_reproducidas(IN limite INT)
LANGUAGE plpgsql AS $$
BEGIN
    -- Ejemplo: Selecciona las canciones con más reproducciones
    SELECT titulo_cancion, nombre_artista, reproducciones
    FROM cancion
    ORDER BY reproducciones DESC
    LIMIT limite;
END;
$$;

-- 2. Validación de datos antes de insertar una canción
CREATE OR REPLACE PROCEDURE validar_e_insertar_cancion(
    IN titulo VARCHAR,
    IN artista VARCHAR,
    IN album VARCHAR,
    IN genero VARCHAR,
    IN duracion INTERVAL
)
LANGUAGE plpgsql AS $$
BEGIN
    IF LENGTH(titulo) < 2 THEN
        RAISE EXCEPTION 'El título de la canción es demasiado corto';
    END IF;
    -- Insertar si pasa la validación
    INSERT INTO cancion (titulo_cancion, nombre_artista, titulo_album, genero_cancion, duracion)
    VALUES (titulo, artista, album, genero, duracion);
END;
$$;

-- 3. Transacción para agregar canción y actualizar estadísticas
CREATE OR REPLACE PROCEDURE agregar_cancion_y_actualizar(
    IN titulo VARCHAR,
    IN artista VARCHAR,
    IN album VARCHAR,
    IN genero VARCHAR,
    IN duracion INTERVAL
)
LANGUAGE plpgsql AS $$
BEGIN
    -- Inicia transacción implícita
    INSERT INTO cancion (titulo_cancion, nombre_artista, titulo_album, genero_cancion, duracion)
    VALUES (titulo, artista, album, genero, duracion);
    UPDATE artista SET total_canciones = total_canciones + 1 WHERE nombre_artista = artista;
END;
$$;

-- 4. Actualización masiva de géneros
CREATE OR REPLACE PROCEDURE actualizar_genero_canciones(
    IN genero_antiguo VARCHAR,
    IN genero_nuevo VARCHAR
)
LANGUAGE plpgsql AS $$
BEGIN
    UPDATE cancion SET genero_cancion = genero_nuevo WHERE genero_cancion = genero_antiguo;
END;
$$;
