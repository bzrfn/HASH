# HashLab

Pequeña aplicación Flask para generar y comparar hashes de archivos (MD5, SHA-1, SHA-256, SHA-512, BLAKE2b, SHA3-256).

## Ejecutar localmente

```bash
pip install -r requirements.txt
export FLASK_APP=app.py  # o set FLASK_APP=app.py en Windows
python app.py
```

## Despliegue en Vercel

- Framework: Flask
- Directorio raíz: `./`
- Comando de instalación: `pip install -r requirements.txt`
- `vercel.json` ya está configurado para usar `app.py` como entrada.
