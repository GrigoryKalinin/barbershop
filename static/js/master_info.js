document.addEventListener('DOMContentLoaded', function() {
    const masterSelect = document.getElementById('id_master');
    if (masterSelect) {
        masterSelect.addEventListener('change', function() {
            const masterId = this.value;
            if (masterId) {
                fetch(`/api/master-info/?master_id=${masterId}`, {
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest'
                    }
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        displayMasterInfo(data.master);
                    } else {
                        console.error('Ошибка:', data.error);
                    }
                })
                .catch(error => console.error('Ошибка загрузки данных:', error));
            } else {
                // Если мастер не выбран, очищаем информацию
                clearMasterInfo();
            }
        });
    }
});

function displayMasterInfo(master) {
    let infoDiv = document.getElementById('master-info');
    if (!infoDiv) {
        // Создаем контейнер для информации о мастере, если его нет
        const container = document.getElementById('id_master').parentNode;
        const newInfoDiv = document.createElement('div');
        newInfoDiv.id = 'master-info';
        container.appendChild(newInfoDiv);
        infoDiv = newInfoDiv;
    }
    
    // Очищаем предыдущую информацию
    infoDiv.innerHTML = '';
    
    // Создаем элементы с информацией о мастере
    const card = document.createElement('div');
    card.className = 'card mt-3';
    
    const cardBody = document.createElement('div');
    cardBody.className = 'card-body';
    
    const experience = document.createElement('p');
    experience.className = 'card-text';
    experience.textContent = `Опыт работы: ${master.experience} лет`;
    
    cardBody.appendChild(experience);

    // Добавляем список услуг
    if (master.services && master.services.length > 0) {
        const servicesTitle = document.createElement('h6');
        servicesTitle.className = 'mt-3';
        servicesTitle.textContent = 'Услуги:';
        cardBody.appendChild(servicesTitle);
        
        const servicesList = document.createElement('ul');
        servicesList.className = 'list-group list-group-flush';
        
        master.services.forEach(service => {
            const serviceItem = document.createElement('li');
            serviceItem.className = 'list-group-item';
            serviceItem.textContent = `${service.name} - ${service.price} руб.`;
            servicesList.appendChild(serviceItem);
        });
        
        cardBody.appendChild(servicesList);
    }
    
    card.appendChild(cardBody);
    infoDiv.appendChild(card);
}

function clearMasterInfo() {
    const infoDiv = document.getElementById('master-info');
    if (infoDiv) {
        infoDiv.innerHTML = '';
    }
}