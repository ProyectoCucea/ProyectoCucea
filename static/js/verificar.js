/**
 * Envía el código de 6 dígitos al backend para validar el registro pendiente.
 */
(function () {
    const form = document.getElementById('form-verificar');
    if (!form) return;

    const emailInput = document.getElementById('verificar-email');
    const codigoInput = document.getElementById('codigo');
    const mensajeEl = document.getElementById('verificar-mensaje');
    const btnVerificar = document.getElementById('btn-verificar');
    const csrfToken = document.querySelector('meta[name="csrf-token"]')?.content || '';

    function mostrarMensaje(texto, esError) {
        mensajeEl.textContent = texto;
        mensajeEl.hidden = !texto;
        mensajeEl.style.color = esError ? '#c0392b' : '#27ae60';
    }

    form.addEventListener('submit', async function (e) {
        e.preventDefault();

        const email = emailInput.value.trim().toLowerCase();
        const codigo = codigoInput.value.trim();

        if (codigo.length !== 6 || !/^\d{6}$/.test(codigo)) {
            mostrarMensaje('El código debe tener exactamente 6 dígitos.', true);
            return;
        }

        btnVerificar.disabled = true;
        btnVerificar.textContent = 'Verificando...';
        mostrarMensaje('', false);

        try {
            const resp = await fetch('/api/auth/verificar', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': csrfToken,
                },
                body: JSON.stringify({ email, codigo }),
            });

            const data = await resp.json();

            if (data.ok) {
                mostrarMensaje(data.mensaje, false);
                window.location.href = data.redirect || '/';
                return;
            }

            mostrarMensaje(data.error || 'No se pudo verificar el código.', true);
        } catch (err) {
            mostrarMensaje('Error de conexión con el servidor. Intenta de nuevo.', true);
        } finally {
            btnVerificar.disabled = false;
            btnVerificar.textContent = 'Verificar código';
        }
    });

    codigoInput.addEventListener('input', function () {
        this.value = this.value.replace(/\D/g, '').slice(0, 6);
    });
})();
