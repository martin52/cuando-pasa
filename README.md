# Cuándo Pasa

Página para consultar los horarios y las tarifas de los trenes Sarmiento, Mitre, San Martín, Roca, Belgrano Norte, Belgrano Sur, Tren de la Costa y Urquiza (Buenos Aires) por estación de partida y de destino, también con combinaciones entre líneas. Se puede instalar en el celular y funciona sin conexión.

Los horarios son los programados, tomados de los PDF oficiales de [Trenes Argentinos](https://www.argentina.gob.ar/transporte/trenes-argentinos), [Ferrovías](https://ferrovias.com.ar/horarios/) y [Metrovías](https://metrovias.com.ar/index.php/horarios-del-servicio-linea-urquiza/). No muestra demoras ni cancelaciones. Es una página independiente, no un sitio oficial.

Las novedades del servicio se leen de las páginas oficiales de Trenes Argentinos y Ferrovías: una tarea de GitHub Actions (`.github/novedades.py`) guarda una copia varias veces por día (cuando GitHub le da turno) en la rama `novedades`, y la página la muestra con la hora de lectura.
