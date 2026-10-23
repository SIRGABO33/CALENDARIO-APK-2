# Calendario para Android

Este paquete contiene el código fuente de la app Calendario y un flujo de GitHub Actions que compila el APK de Android.

## Qué incluye
- Calendario mensual y anual.
- Anotaciones y recordatorios.
- Avisos locales de Android, con opción para probar una notificación.
- Configuración para compilar `app-debug.apk` automáticamente en GitHub Actions.

## Cómo obtener el APK
1. Crea un repositorio **privado** en GitHub llamado `calendario-android`.
2. Sube **todo el contenido** de esta carpeta, incluidas las carpetas ocultas `.github`, `assets`, `keystore`, `scripts` y `www`.
3. Abre la pestaña **Actions**, elige **Construir APK** y pulsa **Run workflow**.
4. Cuando termine correctamente, abre **Releases**, entra en la última versión `Calendario alfa` y descarga `app-debug.apk` desde **Assets**.
5. Abre el APK en tu teléfono Android y permite la instalación cuando Android lo solicite.

La primera compilación puede tardar entre 8 y 15 minutos. Consulta `GUIA-APK.txt` para instrucciones más detalladas y consejos de configuración de notificaciones.

## Importante
- Este paquete es el **proyecto fuente**, no un APK ya compilado.
- Mantén el repositorio como **privado**: incluye una clave de firma de uso personal.
- Para que los avisos lleguen puntualmente, concede permisos de notificación y de alarmas exactas si Android lo solicita. En algunos móviles también conviene permitir batería “Sin restricciones”.
