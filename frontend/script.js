let currentUser = null;
let token = null;
let games = [];

async function login() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    try {
        const response = await fetch('http://127.0.0.1:8000/auth/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: new URLSearchParams({ username, password })
        });

        if (response.ok) {
            const data = await response.json();
            currentUser = data.user;
            token = data.access_token;

            // Скрываем экран авторизации
            document.getElementById('auth-screen').style.display = 'none';
            document.getElementById('main-screen').style.display = 'block';

            // Показываем информацию о пользователе
            document.getElementById('header-title').textContent = `GameStore — ${currentUser.full_name}`;
            document.getElementById('user-info').innerHTML = `<strong>Роль:</strong> ${currentUser.role.toUpperCase()}`;

            // Адаптация интерфейса под роль
            if (currentUser.role === 'admin') {
                document.getElementById('admin-panel').style.display = 'block';
            } else if (currentUser.role === 'manager') {
                // Можно добавить панель менеджера позже
            }

            loadGames();
        } else {
            const error = await response.json();
            alert(error.detail || 'Ошибка входа');
        }
    } catch (e) {
        alert('Не удалось подключиться к серверу');
    }
}

function guestMode() {
    currentUser = { role: 'guest', full_name: 'Гость' };
    document.getElementById('auth-screen').style.display = 'none';
    document.getElementById('main-screen').style.display = 'block';
    document.getElementById('user-info').textContent = 'Гость (только просмотр)';
    loadGames();
}

async function loadGames() {
    const response = await fetch('http://127.0.0.1:8000/games');
    if (response.ok) {
        games = await response.json();
        renderGames(games);
    }
}

function renderGames(gamesList) {
    const grid = document.getElementById('games-grid');
    grid.innerHTML = '';

    gamesList.forEach(game => {
        const card = document.createElement('div');
        card.className = 'game-card';

        const today = new Date();
        const releaseDate = new Date(game.release_date);
        const daysOld = (today - releaseDate) / (1000 * 60 * 60 * 24);

        if (daysOld < 30) card.classList.add('new');
        if (daysOld > 730 && game.stock > 5) card.classList.add('old');

        card.innerHTML = `
            <img src="${game.image_path || '/static/images/placeholder.jpg'}" alt="${game.title}">
            <h3>${game.title}</h3>
            <p><strong>Жанр:</strong> ${game.genre?.name || '—'}</p>
            <p><strong>Цена:</strong> ${game.price} ₽</p>
            <p><strong>Рейтинг:</strong> ${game.rating}</p>
            <p><strong>В наличии:</strong> ${game.stock}</p>
            ${game.is_digital ? '<span class="digital">Digital</span>' : ''}
        `;
        grid.appendChild(card);
    });
}

function filterGames() {
    let filtered = [...games];
    const search = document.getElementById('search').value.toLowerCase();
    const genre = document.getElementById('genre-filter').value;
    const inStock = document.getElementById('in-stock').checked;

    if (search) {
        filtered = filtered.filter(g => 
            g.title.toLowerCase().includes(search) || 
            (g.description && g.description.toLowerCase().includes(search))
        );
    }

    if (genre) {
        filtered = filtered.filter(g => g.genre && g.genre.name === genre);
    }

    if (inStock) {
        filtered = filtered.filter(g => g.stock > 0);
    }

    renderGames(filtered);
}

function logout() {
    location.reload();
}