-- triggers_canciones.sql
-- Triggers básicos para la tabla canciones

-- 1. Trigger antes de insertar una canción (valida duración)
CREATE OR REPLACE FUNCTION validar_duracion_cancion()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.duracion IS NULL OR NEW.duracion = '' THEN
        RAISE EXCEPTION 'La duración no puede estar vacía';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_validar_duracion
BEFORE INSERT ON cancion
FOR EACH ROW EXECUTE FUNCTION validar_duracion_cancion();

-- 2. Trigger después de actualizar una canción (registra cambios)
CREATE OR REPLACE FUNCTION registrar_actualizacion_cancion()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO log_canciones (id_cancion, fecha, accion)
    VALUES (NEW.id_cancion, NOW(), 'UPDATE');
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_registrar_actualizacion
AFTER UPDATE ON cancion
FOR EACH ROW EXECUTE FUNCTION registrar_actualizacion_cancion();

-- 3. Trigger antes de borrar una canción (backup)
CREATE OR REPLACE FUNCTION backup_cancion()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO backup_canciones SELECT OLD.*;
    RETURN OLD;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_backup_cancion
BEFORE DELETE ON cancion
FOR EACH ROW EXECUTE FUNCTION backup_cancion();

-- 4. Trigger después de insertar una reproducción (actualiza contador)
CREATE OR REPLACE FUNCTION actualizar_contador_reproducciones()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE cancion SET reproducciones = reproducciones + 1 WHERE id_cancion = NEW.id_cancion;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_actualizar_reproducciones
AFTER INSERT ON reproduccion
FOR EACH ROW EXECUTE FUNCTION actualizar_contador_reproducciones();
