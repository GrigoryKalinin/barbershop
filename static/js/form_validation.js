document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('review-form');
    if (form) {
        form.addEventListener('submit', function(event) {
            if (!validateReviewForm()) {
                event.preventDefault();
            }
        });
    }
});

// Основная функция валидации формы
function validateReviewForm() {
    let isValid = true;
   
    // Проверка имени клиента
    const nameField = document.getElementById('id_client_name');
    if (!nameField.value.trim()) {
        showError(nameField, 'Пожалуйста, укажите ваше имя');
        isValid = false;
    } else {
        clearError(nameField);
    }
   
    // Проверка текста отзыва
    const textField = document.getElementById('id_text');
    if (!textField.value.trim()) {
        showError(textField, 'Пожалуйста, напишите текст отзыва');
        isValid = false;
    } else {
        clearError(textField);
    }
   
    // Проверка рейтинга
    const ratingField = document.getElementById('rating');
    if (!ratingField.value) {
        showError(document.querySelector('.star-rating'), 'Пожалуйста, поставьте оценку');
        isValid = false;
    } else {
        clearError(document.querySelector('.star-rating'));
    }
   
    // Проверка выбора мастера
    const masterField = document.getElementById('id_master');
    if (!masterField.value) {
        showError(masterField, 'Пожалуйста, выберите мастера');
        isValid = false;
    } else {
        clearError(masterField);
    }
   
    return isValid;
}

// Вспомогательные функции
function showError(element, message) {
    // Очищаем предыдущую ошибку
    clearError(element);
   
    // Создаем элемент с сообщением об ошибке
    const errorDiv = document.createElement('div');
    errorDiv.className = 'invalid-feedback d-block';
    errorDiv.textContent = message;
   
    // Добавляем класс is-invalid к элементу
    element.classList.add('is-invalid');
   
    // Вставляем сообщение об ошибке после элемента
    element.parentNode.appendChild(errorDiv);
}

function clearError(element) {
    // Удаляем класс is-invalid
    element.classList.remove('is-invalid');
   
    // Находим и удаляем сообщение об ошибке
    const errorDiv = element.parentNode.querySelector('.invalid-feedback');
    if (errorDiv) {
        errorDiv.remove();
    }
}