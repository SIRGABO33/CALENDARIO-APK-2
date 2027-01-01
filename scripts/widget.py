# Crea el widget de Android (se ejecuta después de "npx cap add android").
import os
M = 'android/app/src/main/'
PKG = M + 'java/com/calendario/alfa/'
def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text)

w(M + 'res/xml/cal_widget_info.xml', '''<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:minWidth="250dp" android:minHeight="320dp" android:targetCellWidth="4" android:targetCellHeight="5"
    android:resizeMode="horizontal|vertical" android:updatePeriodMillis="1800000"
    android:initialLayout="@layout/cal_widget" android:widgetCategory="home_screen"/>''')

w(M + 'res/layout/cal_widget.xml', '''<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/raiz" android:layout_width="match_parent" android:layout_height="match_parent"
    android:orientation="vertical" android:background="#FAFAFA" android:padding="10dp">
  <TextClock android:layout_width="match_parent" android:layout_height="wrap_content" android:gravity="center"
      android:format24Hour="HH:mm" android:format12Hour="HH:mm" android:textSize="32sp" android:textStyle="bold" android:textColor="#111111"/>
  <ImageView android:id="@+id/mes" android:layout_width="match_parent" android:layout_height="wrap_content" android:adjustViewBounds="true"/>
  <TextView android:id="@+id/lista" android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1"
      android:textSize="13sp" android:textColor="#222222" android:paddingTop="6dp"/>
</LinearLayout>''')

w(PKG + 'CalWidget.java', '''package com.calendario.alfa;

import android.app.PendingIntent;
import android.appwidget.*;
import android.content.*;
import android.graphics.*;
import android.widget.RemoteViews;
import java.util.*;
import org.json.*;

public class CalWidget extends AppWidgetProvider {
  static final String[] MES = {"Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"};

  @Override public void onUpdate(Context c, AppWidgetManager am, int[] ids) {
    for (int id : ids) am.updateAppWidget(id, vista(c));
  }

  static void refrescar(Context c) {
    AppWidgetManager am = AppWidgetManager.getInstance(c);
    for (int id : am.getAppWidgetIds(new ComponentName(c, CalWidget.class))) am.updateAppWidget(id, vista(c));
  }

  static RemoteViews vista(Context c) {
    Calendar hoy = Calendar.getInstance();
    int y = hoy.get(Calendar.YEAR), m = hoy.get(Calendar.MONTH), td = hoy.get(Calendar.DAY_OF_MONTH);
    Set<Integer> marcados = new HashSet<>();
    StringBuilder txt = new StringBuilder();
    try {
      String json = c.getSharedPreferences("CapacitorStorage", Context.MODE_PRIVATE).getString("widget", "{}");
      JSONArray a = new JSONObject(json).optJSONArray(y + "-" + m);
      if (a == null) txt.append("Abre la app para cargar tus anotaciones");
      else {
        int n = 0;
        for (int i = 0; i < a.length(); i++) {
          JSONArray e = a.getJSONArray(i);
          marcados.add(e.getInt(0));
          if (e.getInt(0) < td) continue;
          if (n++ < 6) txt.append(e.getInt(0)).append(" · ").append(e.getString(1)).append("\\n");
        }
        if (n > 6) txt.append("+ ").append(n - 6).append(" más en la app");
        if (n == 0) txt.append("Sin anotaciones pendientes este mes");
      }
    } catch (JSONException e) { txt.append("Abre la app para actualizar"); }

    Calendar p = new GregorianCalendar(y, m, 1);
    int off = (p.get(Calendar.DAY_OF_WEEK) + 5) % 7, dias = p.getActualMaximum(Calendar.DAY_OF_MONTH);
    int filas = (off + dias + 6) / 7, W = 700, H = 60, alto = 110 + filas * H;
    Bitmap b = Bitmap.createBitmap(W, alto, Bitmap.Config.ARGB_8888);
    Canvas g = new Canvas(b);
    Paint t = new Paint(Paint.ANTI_ALIAS_FLAG);
    t.setTextAlign(Paint.Align.CENTER);
    t.setColor(0xFFEF4444);
    g.drawRoundRect(0, 0, W, 60, 20, 20, t);
    t.setColor(Color.WHITE); t.setTextSize(36); t.setFakeBoldText(true);
    g.drawText(MES[m] + " " + y, W / 2, 43, t);
    t.setTextSize(28); t.setColor(0xFF71717A);
    for (int i = 0; i < 7; i++) g.drawText("LMXJVSD".substring(i, i + 1), i * 100 + 50, 96, t);
    t.setFakeBoldText(false); t.setTextSize(30);
    for (int d = 1; d <= dias; d++) {
      int k = off + d - 1, x = (k % 7) * 100 + 50, yy = 110 + (k / 7) * H;
      if (d == td) { t.setColor(0xFFEF4444); g.drawCircle(x, yy + 27, 28, t); }
      t.setColor(d == td ? Color.WHITE : 0xFF111111);
      g.drawText(String.valueOf(d), x, yy + 37, t);
      if (marcados.contains(d)) { t.setColor(0xFF4F46E5); g.drawCircle(x, yy + 52, 5, t); }
    }

    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.cal_widget);
    v.setImageViewBitmap(R.id.mes, b);
    v.setTextViewText(R.id.lista, txt.toString());
    Intent in = new Intent(c, MainActivity.class);
    v.setOnClickPendingIntent(R.id.raiz, PendingIntent.getActivity(c, 0, in, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT));
    return v;
  }
}
''')

w(PKG + 'MainActivity.java', '''package com.calendario.alfa;

import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
  @Override public void onStop() {
    super.onStop();
    CalWidget.refrescar(this);
  }
}
''')

man = M + 'AndroidManifest.xml'
s = open(man, encoding='utf-8').read()
s = s.replace('</application>', '''    <receiver android:name=".CalWidget" android:exported="true" android:label="My Calendar">
            <intent-filter><action android:name="android.appwidget.action.APPWIDGET_UPDATE" /></intent-filter>
            <meta-data android:name="android.appwidget.provider" android:resource="@xml/cal_widget_info" />
        </receiver>
    </application>''')
open(man, 'w', encoding='utf-8').write(s)
print('Widget añadido')
