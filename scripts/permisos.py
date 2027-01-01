# Añade al AndroidManifest los permisos necesarios para los avisos programados y el dictado por voz.
p = 'android/app/src/main/AndroidManifest.xml'
s = open(p, encoding='utf-8').read()
perms = ['POST_NOTIFICATIONS', 'SCHEDULE_EXACT_ALARM', 'USE_EXACT_ALARM', 'RECEIVE_BOOT_COMPLETED', 'VIBRATE', 'RECORD_AUDIO', 'ACCESS_COARSE_LOCATION', 'ACCESS_FINE_LOCATION', 'REQUEST_INSTALL_PACKAGES']
add = ''.join('    <uses-permission android:name="android.permission.%s" />\n' % q for q in perms if q not in s)
queries = '' if '<queries>' in s else (
    '    <queries>\n'
    '        <intent><action android:name="android.speech.RecognitionService" /></intent>\n'
    '        <intent><action android:name="android.speech.action.RECOGNIZE_SPEECH" /></intent>\n'
    '    </queries>\n')
assert '<application' in s, 'No se encontró <application> en el manifiesto'
s = s.replace('<application', add + queries + '    <application', 1)
open(p, 'w', encoding='utf-8').write(s)
print('Permisos añadidos:', perms)
