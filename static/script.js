let tg = window.Telegram.WebApp;
tg.expand();

let currentLength = 5;
let userId = tg.initDataUnsafe.user ? tg.initDataUnsafe.user.id : 123456;

// Initialize user info
document.addEventListener('DOMContentLoaded', () => {
    if (tg.initDataUnsafe.user) {
        document.getElementById('user-name').innerText = tg.initDataUnsafe.user.first_name;
        document.getElementById('user-id').innerText = 'ID: ' + tg.initDataUnsafe.user.id;
        document.getElementById('profile-name').innerText = tg.initDataUnsafe.user.first_name;
        document.getElementById('profile-id').innerText = 'ID: ' + tg.initDataUnsafe.user.id;
        if (tg.initDataUnsafe.user.photo_url) {
            document.getElementById('user-photo').src = tg.initDataUnsafe.user.photo_url;
            document.getElementById('profile-photo').src = tg.initDataUnsafe.user.photo_url;
        }
    }

    loadStats();
    loadUserData();
});

function showTab(tabId) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    // Remove active and aria-selected from all nav items
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
        item.setAttribute('aria-selected', 'false');
    });

    // Show selected tab
    document.getElementById(tabId).classList.add('active');
    const navItem = document.getElementById('nav-' + tabId);
    navItem.classList.add('active');
    navItem.setAttribute('aria-selected', 'true');

    if (tabId === 'menu') {
        loadUserData();
    }
}

async function loadStats() {
    try {
        const response = await fetch('/api/stats');
        const data = await response.json();
        document.getElementById('total-users').innerText = data.total_users.toLocaleString();
        document.getElementById('total-found').innerText = data.total_found.toLocaleString();
        document.getElementById('found_today').innerText = data.found_today.toLocaleString();
        document.getElementById('active-today').innerText = data.active_today.toLocaleString();
        document.getElementById('online').innerText = data.online.toLocaleString();
    } catch (e) {
        console.error("Failed to load stats", e);
    }
}

async function loadUserData() {
    try {
        const response = await fetch('/api/user/' + userId);
        const data = await response.json();
        if (data.user) {
            document.getElementById('is-premium').innerText = data.user.is_premium ? 'Да' : 'Нет';
            document.getElementById('is-premium').className = 'value ' + (data.user.is_premium ? 'green' : 'red');
            // document.getElementById('referrals').innerText = data.user.referral_count || 0;
        }

        const historyDiv = document.getElementById('last-searches');
        if (data.searches && data.searches.length > 0) {
            historyDiv.innerHTML = data.searches.map(s => `
                <div class="info-row">
                    <span>${s.query}</span>
                    <span class="subtext">${new Date(s.created_at).toLocaleDateString()}</span>
                </div>
            `).join('');
            document.getElementById('search-count').innerText = data.searches.length;
        }
    } catch (e) {
        console.error("Failed to load user data", e);
    }
}

function setLength(l) {
    currentLength = l;
    document.getElementById('btn-5').classList.remove('active');
    document.getElementById('btn-5').setAttribute('aria-pressed', 'false');
    document.getElementById('btn-6').classList.remove('active');
    document.getElementById('btn-6').setAttribute('aria-pressed', 'false');

    const activeBtn = document.getElementById('btn-' + l);
    activeBtn.classList.add('active');
    activeBtn.setAttribute('aria-pressed', 'true');
}

async function startSearch() {
    const btn = document.querySelector('.search-btn');
    const logs = document.getElementById('logs');

    btn.disabled = true;
    const originalText = btn.innerText;
    btn.innerText = 'Searching...';

    logs.innerHTML = `[System] Starting search for ${currentLength}-char usernames...<br>`;

    try {
        const response = await fetch(`/api/search/${currentLength}?user_id=${userId}`);
        const results = await response.json();

        for (let res of results) {
            const color = res.available ? '#0f0' : '#f00';
            logs.innerHTML += `<span style="color: ${color}">[${res.status.toUpperCase()}] @${res.username}</span><br>`;
            await new Promise(r => setTimeout(r, 200));
            logs.scrollTop = logs.scrollHeight;
        }
        logs.innerHTML += `[System] Search finished.<br>`;
    } catch (e) {
        logs.innerHTML += `<span style="color: #f00">[Error] Failed to connect to server</span><br>`;
    } finally {
        btn.disabled = false;
        btn.innerText = originalText;
    }
}

function buyPremium() {
    tg.showAlert("Redirecting to bot for payment...");
    tg.close();
}

function copyRef() {
    const link = document.getElementById('ref-link').innerText;
    const btn = document.querySelector('.ref-link-box button');

    navigator.clipboard.writeText(link).then(() => {
        const originalText = btn.innerText;
        btn.innerText = 'Copied!';
        setTimeout(() => {
            btn.innerText = originalText;
        }, 2000);
    }).catch(err => {
        console.error('Failed to copy: ', err);
    });
}
