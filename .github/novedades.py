"""Lee páginas oficiales y las guarda en un JSON que la web puede leer.

Uso: novedades.py anterior.json salida.json
Por cada página queda {"t": cuándo se leyó, "h": el HTML}; la web lo interpreta.
Si una lectura falla, se conserva la última buena y se anota "falla".
Para sumar otra página alcanza con agregarla a PAGINAS.
"""
import json, re, sys, time, urllib.request

# clave: (dirección, texto que tiene que estar para dar la lectura por buena)
PAGINAS = {
    'ta': ('https://www.argentina.gob.ar/transporte/trenes-argentinos/modificaciones-en-el-servicio-y-novedades', '<details'),
    'bn': ('https://ferrovias.com.ar/', 'elementor-heading-title'),
}


def bajar(url):
    pedido = urllib.request.Request(url, headers={'User-Agent': 'cuando-pasa (consulta de novedades)'})
    with urllib.request.urlopen(pedido, timeout=40) as r:
        return r.read().decode('utf-8', 'replace')


def limpiar(html):
    """Saca lo que no es contenido, para que la copia pese menos."""
    html = re.sub(r'(?is)<(script|style|svg|noscript)\b.*?</\1\s*>|<!--.*?-->', '', html)
    return re.sub(r'\s+', ' ', html)


def main():
    try:
        with open(sys.argv[1], encoding='utf8') as f:
            datos = json.load(f)
    except (OSError, ValueError):
        datos = {}
    salida = {}
    for clave, (url, marca) in PAGINAS.items():
        for intento in range(3):
            if intento:
                time.sleep(10)
            try:
                html = limpiar(bajar(url))
                if marca not in html:
                    raise ValueError('la página no trae lo esperado')
                salida[clave] = {'t': int(time.time() * 1000), 'h': html}
                break
            except (OSError, ValueError) as e:
                error = e
        else:
            print(f'::warning::No se pudo leer {url}: {error}')
            salida[clave] = {**datos.get(clave, {}), 'falla': int(time.time() * 1000)}
    with open(sys.argv[2], 'w', encoding='utf8') as f:
        json.dump(salida, f, ensure_ascii=False)


main()
