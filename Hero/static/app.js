// Código para el botón tipo hamburguesa en dispositivos móviles
document.addEventListener('DOMContentLoaded', () => {
    const burger = document.querySelector('.burger');
    const navLinks = document.querySelector('.nav-Links');

    burger.addEventListener('click', () => {
        navLinks.classList.toggle('active');
    });
});

// Código para hacer funcionar el formulario
document.getElementById('contact-form').addEventListener('submit', function(event) {
    event.preventDefault(); // Corregido "preventdefault" → "preventDefault"

    const submitButton = this.querySelector('button[type="submit"]');
    submitButton.classList.add('loading'); // Corregido nombre mal escrito

    const formData = new FormData(this);

    fetch('/send_email', {
        method: 'POST',
        body: formData
    })
    .then(response => response.text()) // Corregido "responde.text" → "response.text"
    .then(data => { 
        showFlashMessage('Mensaje enviado correctamente.', 'success');
        this.reset(); // Corregido: reemplazar "requestFullscreen" por "reset"
        submitButton.classList.remove('loading');
    })
    .catch(error => {
        showFlashMessage('Hubo un error al enviar el mensaje.', 'danger');
        submitButton.classList.remove('loading');
    });
});

function showFlashMessage(message, category) {
    const flashContainer = document.getElementById('flash-messages');
    const flashMessage = document.createElement('div'); // Corregido: era FlashMessage (mayúsculas) mal usado
    flashMessage.className = `alert ${category}`;
    flashMessage.textContent = message;

    flashContainer.appendChild(flashMessage);
    
    setTimeout(() => {
        flashMessage.remove();
    }, 5000);
}

