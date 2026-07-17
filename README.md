# Homia — Maqueta funcional

Prototipo navegable de la app de servicios de aseo (18 pantallas, flujos de cliente y trabajadora).

## Contenido

- `index.html` — la maqueta completa (un solo archivo, sin dependencias externas salvo las fuentes de Google).
- `serve.py` — servidor local para revisarla en el navegador.

## Cómo usarla en otro equipo

Copia esta carpeta al otro equipo. Necesita **Python 3** (viene preinstalado en macOS y Linux).

```bash
python3 serve.py           # abre http://localhost:8000
python3 serve.py 3000      # usa otro puerto si el 8000 está ocupado
```

Luego abre en el navegador: **http://localhost:8000/**

Para verla desde **otro dispositivo de la misma red** (ej. un celular), usa la IP del
equipo que sirve: `http://<IP-del-equipo>:8000/`

### Alternativa sin el script

Como `index.html` es autónomo, también puedes **abrirlo directamente** con doble clic
(`file://`), o servir la carpeta con cualquier servidor estático:

```bash
python3 -m http.server 8000     # equivalente mínimo
npx serve .                     # si tienes Node
```

## Flujos para probar

- **Cliente:** Comenzar → *Necesito una limpieza* → configurar limpieza (el precio se
  recalcula en vivo) → Continuar a la dirección → Confirmar dirección → esperar a que
  Laura acepte (~3 s) → Confirmar y pagar → el seguimiento avanza solo a la evidencia.
- **Trabajadora:** Comenzar → *Quiero ofrecer mis servicios* → Crear mi perfil →
  tocar la solicitud entrante → Aceptar servicio → Finalizar y enviar evidencia.

El panel lateral permite saltar directamente a cualquiera de las 18 pantallas.
