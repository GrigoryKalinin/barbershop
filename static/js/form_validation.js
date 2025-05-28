document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(event) {
            if (!validateForm(form)) {
                event.preventDefault();
            }
        });
    });
});

function validateForm(form) {
    let isValid = true;

    // Проверка имени клиента
    const nameField = form.querySelector('[name="client_name"]');
    if (nameField && !nameField.value.trim()) {
        showError(nameField, 'Пожалуйста, укажите ваше имя');
        isValid = false;
    } else if (nameField) {
        clearError(nameField);
    }

    // Проверка телефона
    const phoneField = form.querySelector('[name="phone"]');
    if (phoneField && (!phoneField.value.trim() || phoneField.value.includes('_'))) {
        showError(phoneField, 'Пожалуйста, введите корректный номер телефона');
        isValid = false;
    } else if (phoneField) {
        clearError(phoneField);
    }

    // Проверка текста отзыва 
    const textField = form.querySelector('[name="text"]');
    if (textField && !textField.value.trim()) {
        showError(textField, 'Пожалуйста, напишите текст отзыва');
        isValid = false;
    } else if (textField) {
        clearError(textField);
    }

    // Проверка рейтинга
    const ratingField = form.querySelector('[name="rating"]');
    if (ratingField && !ratingField.value) {
        showError(form.querySelector('.star-rating'), 'Пожалуйста, поставьте оценку');
        isValid = false;
    } else if (ratingField) {
        clearError(form.querySelector('.star-rating'));
    }

    // Проверка выбора мастера
    const masterField = form.querySelector('[name="master"]');
    if (masterField && !masterField.value) {
        showError(masterField, 'Пожалуйста, выберите мастера');
        isValid = false;
    } else if (masterField) {
        clearError(masterField);
    }

    // Проверка выбора услуги
    const servicesContainer = form.querySelector('#services-container');
    if (servicesContainer) {
        const checkedServices = servicesContainer.querySelectorAll('input[type="checkbox"][name="services"]:checked');
        if (checkedServices.length === 0) {
            showError(servicesContainer, 'Пожалуйста, выберите хотя бы одну услугу');
            isValid = false;
        } else {
            clearError(servicesContainer);
        }
    }

    return isValid;
}

function showError(element, message) {
    clearError(element);
    
    const errorDiv = document.createElement('div');
    errorDiv.className = 'invalid-feedback d-block';
    errorDiv.textContent = message;

    if (element.id === 'services-container') {
        element.classList.add('is-invalid');
        element.parentNode.appendChild(errorDiv);
    } else {
        element.classList.add('is-invalid');
        element.parentNode.appendChild(errorDiv);
    }
}

function clearError(element) {
    element.classList.remove('is-invalid');
    const errorDiv = element.parentNode.querySelector('.invalid-feedback');
    if (errorDiv) {
        errorDiv.remove();
    }
}