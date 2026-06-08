"""
Configuración centralizada de Flask-Mail (SMTP Gmail y otros proveedores).
"""
import os


def apply_mail_config(app):
    """
    Mapea variables de entorno a app.config con los nombres que Flask-Mail espera.
    Debe llamarse ANTES de mail.init_app(app).
    """
    username = os.environ.get('MAIL_USERNAME', '').strip()
    password = os.environ.get('MAIL_PASSWORD', '').strip().replace(' ', '')
    sender = os.environ.get('MAIL_DEFAULT_SENDER', '').strip() or username

    app.config['MAIL_SERVER'] = os.environ.get(
        'MAIL_SERVER', app.config.get('MAIL_SERVER', 'smtp.gmail.com')
    )
    app.config['MAIL_PORT'] = int(os.environ.get(
        'MAIL_PORT', app.config.get('MAIL_PORT', 587)
    ))
    app.config['MAIL_USE_TLS'] = os.environ.get(
        'MAIL_USE_TLS', str(app.config.get('MAIL_USE_TLS', True))
    ).lower() in ('true', '1', 'yes')
    app.config['MAIL_USE_SSL'] = os.environ.get(
        'MAIL_USE_SSL', 'false'
    ).lower() in ('true', '1', 'yes')
    app.config['MAIL_USERNAME'] = username
    app.config['MAIL_PASSWORD'] = password
    app.config['MAIL_DEFAULT_SENDER'] = sender
    app.config['MAIL_SUPPRESS_SEND'] = os.environ.get(
        'MAIL_SUPPRESS_SEND', 'false'
    ).lower() in ('true', '1', 'yes')

    return {
        'username': username,
        'password_ok': bool(password),
        'sender': sender,
    }
