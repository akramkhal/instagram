function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}


function updateLikeButton(button, isLiked) {
    let icon = button.querySelector('i');
    button.dataset.liked = isLiked;
    if (isLiked) {
        icon.className = 'bi bi-heart-fill';
        button.classList.remove('text-dark');
        button.classList.add('text-danger');
        button.title = 'Не нравится';
    } else {
        icon.className = 'bi bi-heart';
        button.classList.remove('text-danger');
        button.classList.add('text-dark');
        button.title = 'Нравится';
    }
}


function onLikeClick(event) {
    let button = event.currentTarget;
    let method = button.dataset.liked === 'true' ? 'DELETE' : 'POST';

    let xhr = new XMLHttpRequest();
    xhr.onload = function () {
        if (this.status !== 200) {
            console.log('Ошибка:', this.status, this.response);
            return;
        }
        let data = JSON.parse(this.response);
        updateLikeButton(button, data.is_liked);
        let counters = document.querySelectorAll(`.likes-count[data-post="${button.dataset.post}"]`);
        for (let counter of counters) {
            counter.textContent = data.likes_count;
        }
    };
    xhr.open(method, button.dataset.url);
    xhr.setRequestHeader('X-CSRFToken', getCookie('csrftoken'));
    xhr.send();
}


window.addEventListener('load', function () {
    let buttons = document.querySelectorAll('.like-button');
    for (let button of buttons) {
        button.addEventListener('click', onLikeClick);
    }
});
