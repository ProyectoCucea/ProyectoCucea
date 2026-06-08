"""
Generación y envío del código de verificación de 6 dígitos por correo.
"""
import logging
import secrets

from flask import current_app
from flask_mail import Message

logger = logging.getLogger(__name__)


def generar_codigo_verificacion():
    """Genera un código numérico aleatorio de 6 dígitos."""
    return f'{secrets.randbelow(1_000_000):06d}'


def _enmascarar_email(email):
    if not email or '@' not in email:
        return '(vacío)'
    local, domain = email.split('@', 1)
    if len(local) <= 2:
        return f'{local[0]}***@{domain}'
    return f'{local[:2]}***@{domain}'


def enviar_codigo_verificacion(mail, destinatario, codigo):
    """
    Envía el código de verificación al correo del usuario vía SMTP (Flask-Mail).
    Retorna True si el envío fue exitoso, False en caso contrario.
    """
    username = (current_app.config.get('MAIL_USERNAME') or '').strip()
    password = (current_app.config.get('MAIL_PASSWORD') or '').strip()

    if not username or not password:
        logger.error(
            '[MAIL] Credenciales SMTP no configuradas. '
            'Define MAIL_USERNAME y MAIL_PASSWORD en .env y reinicia la app.'
        )
        return False

    asunto = 'Código de verificación - CUCEA Transparencia'
    cuerpo = (
        f'Tu código de verificación es: {codigo}\n\n'
        f'Este código expira en {current_app.config.get("VERIFICATION_CODE_EXPIRY_MINUTES", 15)} minutos.\n'
        'Si no solicitaste este registro, ignora este mensaje.'
    )
    sender = current_app.config.get('MAIL_DEFAULT_SENDER') or username
    mensaje = Message(
        subject=asunto,
        recipients=[destinatario],
        body=cuerpo,
        sender=sender,
    )

    try:
        logger.info(
            '[MAIL] Enviando código a %s vía %s:%s (cuenta=%s)',
            destinatario,
            current_app.config.get('MAIL_SERVER'),
            current_app.config.get('MAIL_PORT'),
            _enmascarar_email(username),
        )
        mail.send(mensaje)
        logger.info('[MAIL] Correo enviado correctamente a %s', destinatario)
        return True
    except Exception as exc:
        logger.error(
            '[MAIL] Error al enviar correo a %s: %s',
            destinatario,
            exc,
            exc_info=True,
        )
        return False
