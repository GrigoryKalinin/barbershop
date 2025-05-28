document.addEventListener('DOMContentLoaded', function() {
    const masterSelect = document.querySelector('[name="master"]');
    const servicesContainer = document.querySelector('#services-container');

    if (masterSelect && servicesContainer) {
        // Скрываем контейнер услуг при загрузке
        servicesContainer.style.display = 'none';

        // Получаем master_id из URL
        const urlParams = new URLSearchParams(window.location.search);
        const masterIdFromUrl = urlParams.get('master_id');

        // Если есть master_id в URL и значение совпадает с выбранным мастером
        if (masterIdFromUrl && masterSelect.value === masterIdFromUrl) {
            loadServices(masterIdFromUrl, servicesContainer);
        }

        masterSelect.addEventListener('change', function() {
            const masterId = this.value;
            if (masterId) {
                loadServices(masterId, servicesContainer);
            } else {
                servicesContainer.style.display = 'none';
            }
        });
    }
});

// Выносим логику загрузки услуг в отдельную функцию
function loadServices(masterId, container) {
    container.innerHTML = 'Загрузка...';
    container.style.display = 'block';
    
    fetch(`/api/services/${masterId}/`)
        .then(response => response.json())
        .then(services => {
            container.innerHTML = '';
            
            if (services.length > 0) {
                services.forEach(service => {
                    const div = document.createElement('div');
                    div.className = 'form-check mb-2';
                    
                    const input = document.createElement('input');
                    input.type = 'checkbox';
                    input.className = 'form-check-input';
                    input.name = 'services';
                    input.value = service.id;
                    input.id = `service_${service.id}`;
                    
                    const label = document.createElement('label');
                    label.className = 'form-check-label';
                    label.htmlFor = `service_${service.id}`;
                    label.textContent = `${service.name} (${service.duration} мин, ${service.price} руб)`;
                    
                    div.appendChild(input);
                    div.appendChild(label);
                    container.appendChild(div);
                });
            } else {
                container.innerHTML = 'У мастера нет доступных услуг';
            }
        })
        .catch(error => {
            console.error('Ошибка загрузки услуг:', error);
            container.innerHTML = 'Ошибка загрузки услуг';
        });
}