# Reporte de error: separador de publicaciones

# Resumen

En el feed, las publicaciones se separan con una línea de signos `=`, que no coincide con el estilo de los encabezados de la interfaz.

# Pasos para reproducir

1. Iniciar sesión en SocializaTec.
2. Abrir la página principal con una o más publicaciones.
3. Observar la línea que aparece entre publicaciones.

# Resultado actual

La línea separadora se muestra con signos `=`, por ejemplo:

```text
====================================
```

# Resultado esperado

El separador debe usar los mismos caracteres de cuadro (`░`) que los encabezados de la interfaz, para mantener un estilo visual consistente.

## Ubicación relacionada

La salida del separador se genera en `Pila.show()` en `pila.py`. El encabezado «PUBLICACIONES RECIENTES» se muestra desde `verFeed()` en `feed.py`.

## Problema

el encabezado del feed usa un marco de cuadros, pero las publicaciones aparecen divididas por una línea de signos `=`.
