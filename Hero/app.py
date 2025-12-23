from flask import Flask, render_template, request, flash, redirect, url_for
from flask_mail import Mail, Message
from dotenv import load_dotenv
import os

# ✅ Carga las variables de entorno del archivo .env
load_dotenv()

app = Flask(__name__)

# ✅ Configuración de Flask-Mail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = app.config['MAIL_USERNAME']

# ✅ Llave secreta para mensajes flash y sesiones
app.secret_key = os.getenv('SECRET_KEY', 'mi_llave')

# ✅ Inicializa la extensión Mail
mail = Mail(app)

# ✅ Página de inicio
@app.route('/')
def index():
    return render_template('index.html')

# ✅ Ruta para enviar el formulario
@app.route('/send_email', methods=['POST'])
def send_email():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        correo = request.form.get('correo')
        mensaje = request.form.get('mensaje')

        if not nombre or not correo or not mensaje:
            flash('Todos los campos son obligatorios.', 'warning')
            return redirect(url_for('index'))

        try:
            # Crear el mensaje
            msg = Message(
                subject=f'Mensaje de {nombre}',
                recipients=[app.config['MAIL_USERNAME']],
                body=f'Nombre: {nombre}\nCorreo: {correo}\nMensaje: {mensaje}'
            )

            # Enviar
            mail.send(msg)
            flash('Mensaje enviado correctamente.', 'success')

        except Exception as e:
            print(f'Error al enviar email: {e}')
            flash('Ocurrió un error al enviar el mensaje. Intenta de nuevo más tarde.', 'danger')

        return redirect(url_for('index'))  # ✅ Mejor usar redirect después de POST

# ✅ Ejecutar en modo desarrollo
if __name__ == '__main__':
    app.run(debug=True)