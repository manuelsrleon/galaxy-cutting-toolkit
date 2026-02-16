# Galaxy Cutting Toolkit
Author: manuelsrleon

Galaxy Cutting Toolkit es un conjunto de herramientas para cortar de forma uniforme y rápida conjuntos grandes de imágenes en carpetas separadas para datos de entrenamiento.

## Instrucciones de uso

1. Usar `execute_profile_1.sh [carpeta_origen] [carpeta_destino]` para cortar las imágenes con los ajustes que mejor resultado me han dado con el galaxycutter en galaxy-zoo, clases 0 y 7 (margen 0.2, umbral 30)

2. Usar `compare.sh [carpeta_origen] [carpeta_destino]` (necesario tener instalado gwenview, o modificar script para usar otro visor de imágenes) para aceptar o rechazar las imágenes. Cierra la ventana con el ratón o Alt+F4 para pasar a la siguiente imagen. Cada 2 imágenes debes escribir [A] para aprobar o [R] para rechazar la imagen procesada. Se puede pasar (aprobar) con cualquier tecla
3. Usar `fix_bad_with_*.sh` [carpeta_origen] [carpeta_destino] para recortar manualmente las imágenes que se hayan rechazado con la herramienta escogida.

Para parar el script, Ctrl+C si fuese necesario.
## Mejoras futuras
- Utilizar un mejor método de visualización y aprobación/rechazo de imágenes. Actualmente el proceso de revisión es poco ergonómico. Una aplicación de visualización sencilla con tkinter facilitaría mucho el uso.
- Implementar un menú sencillo que aglutine las herramientas
