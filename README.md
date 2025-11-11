
# Sistema de Gestión de Autos – Programación II (Flask + Bootstrap + SQLAlchemy)

Proyecto desarrollado como parte del **parcial integrador de la asignatura Programación II**,  
en el *Centro Politécnico Malvinas Argentinas*.

Este sistema web permite **registrar, visualizar, editar y eliminar vehículos** mediante una interfaz moderna y responsive.  
Implementa autenticación segura con Flask, persistencia de datos con SQLite y un diseño basado en Bootstrap 5.

---

## Tecnologías utilizadas

- **Python 3.11+**
- **Flask 3.0+**
- **Flask-SQLAlchemy 3.1+**
- **Werkzeug 3.0+** (hash de contraseñas)
- **Bootstrap 5.3** (frontend responsive)
- **SQLite** (base de datos embebida)

---

## Instalación y configuración

### 1. Clonar el repositorio o descomprimir el proyecto

Si lo descargaste como ZIP, simplemente descomprimilo.  
Si usás Git:

```bash
git clone https://github.com/usuario/sistema-autos.git
cd sistema-autos
````

---

### 2. Crear y activar entorno virtual

#### 🔹 En Windows (PowerShell o CMD):

```bash
python -m venv venv
venv\Scripts\activate
```

#### 🔹 En Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Instalar dependencias

Con el entorno virtual activado:

```bash
pip install -r requirements.txt
```

Si no tenés el archivo `requirements.txt`, podés instalar manualmente:

```bash
pip install flask flask_sqlalchemy werkzeug
```

---

### 4. Ejecutar la aplicación

Dentro del entorno virtual, ejecutá:

```bash
python app.py
```

Si todo está correcto, deberías ver algo como:

```
* Running on http://127.0.0.1:5000 (Press CTRL+C to quit)
```

Luego abrí tu navegador y accedé a:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

### 5. Usuarios disponibles

Por defecto, el sistema incluye dos usuarios:

| Usuario       | Contraseña | Rol            |
| ------------- | ---------- | -------------- |
| `politecnico` | `malvinas` | predeterminado |
| `franco`      | `autos123` | personalizado  |

---

## 🧩 Estructura del proyecto

```
📦 sistema-autos/
 ┣ 📜 app.py
 ┣ 📜 models.py
 ┣ 📂 templates/
 ┃ ┣ base.html
 ┃ ┣ index.html
 ┃ ┣ formulario.html
 ┃ ┣ listado.html
 ┃ ┗ acerca.html
 ┣ 📂 static/
 ┃ ┣ 📂 img/
 ┃ ┃ ┣ logo_azul.png
 ┃ ┃ ┗ Politecnico.jpg
 ┗ 📂 instance/
    ┗ basedatos.db   ← Se genera automáticamente al iniciar la app
```



## 💡 Notas adicionales

* Si querés reiniciar la base de datos, eliminá el archivo `instance/basedatos.db` y ejecutá nuevamente `python app.py`.
* Asegurate de activar siempre el entorno virtual antes de correr el proyecto.
* El puerto por defecto es `5000`, pero podés cambiarlo en el `app.run()`:

  ```python
  app.run(debug=True, port=8080)
  ```

---

## 👨‍💻 Autor

**Franco Ignacio Velázquez**
*Centro Politécnico Malvinas Argentinas — Tecnicatura en Ciencia de Datos e Inteligencia Artificial*
📅 Año lectivo: 2025

---

## 📜 Licencia

Este proyecto fue desarrollado con fines académicos y educativos.
Libre para uso, modificación y aprendizaje bajo la licencia MIT.



