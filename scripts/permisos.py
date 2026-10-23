# Añade al AndroidManifest los permisos necesarios para los avisos programados.
p = 'android/app/src/main/AndroidManifest.xml'
s = open(p, encoding='utf-8').read()
perms = ['POST_NOTIFICATIONS', 'SCHEDULE_EXACT_ALARM', 'USE_EXACT_ALARM', 'RECEIVE_BOOT_COMPLETED', 'VIBRATE']
add = ''.join('    <uses-permission android:name="android.permission.%s" />\n' % q for q in perms if q not in s)
assert '<application' in s, 'No se encontró <application> en el manifiesto'
s = s.replace('<application', add + '    <application', 1)
open(p, 'w', encoding='utf-8').write(s)
print('Permisos añadidos:', perms)
