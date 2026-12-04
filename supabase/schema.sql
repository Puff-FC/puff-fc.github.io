-- Supabase del Diario Puff (proyecto bdqjyzqnjrfaijxvsjcg). Solo lo usa el Adviento.
-- Copia de referencia: lo que manda es lo que hay en Supabase. Si cambias algo allí, actualízalo aquí.

-- TABLAS (pendiente: pegar aquí las definiciones reales desde Supabase).
-- Columnas que usa el código:
--   respuestas(nombre text, casilla int, opcion int, creado timestamptz)  -- la app hace INSERT con nombre, casilla y opcion
--   soluciones(casilla int, correcta int)                                  -- respuesta correcta de cada casilla
--   config(clave text)                                                     -- clave que abre la vista #seguimiento
-- Las reglas de qué casillas se aceptan y hasta cuándo (incluida la repesca de Diego) también están en Supabase
-- (políticas RLS o triggers de respuestas): pendientes de copiar aquí.

-- FUNCIÓN de la vista #seguimiento (la app llama a /rest/v1/rpc/seguimiento con p_clave)
CREATE OR REPLACE FUNCTION public.seguimiento(p_clave text)
 RETURNS TABLE(nombre text, respondidas integer, aciertos integer, ultima timestamp with time zone)
 LANGUAGE sql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select r.nombre, count(*)::int,
         count(*) filter (where r.opcion = s.correcta)::int, max(r.creado)
  from respuestas r join soluciones s using (casilla)
  where exists (select 1 from config where clave = p_clave)
  group by r.nombre
  order by 3 desc, 2 desc;
$function$;
