// Remove this line:
// import createEngineModule from './engine.js';

const CELL_SIZE = 22;
const TICK_MS = 150;

let Module, engine;
let canvas, ctx;
let cellCount;
let lastScore = 0;

async function boot() {
    try {
        // Load the script dynamically
        await loadScript('/static/engine.js');
        
        // Now createEngineModule is available globally
        Module = await createEngineModule();
        engine = new Module.Engine();

        cellCount = engine.getCellCount();

        canvas = document.getElementById('game');
        canvas.width = CELL_SIZE * cellCount;
        canvas.height = CELL_SIZE * cellCount;
        ctx = canvas.getContext('2d');

        setupControls();
        startLoop();
        updateScoreUI(0);
        loadLeaderboard();
        
        console.log('Game engine loaded successfully!');
    } catch (error) {
        console.error('Failed to load game engine:', error);
        alert('Failed to load game engine. Check console for details.');
    }
}

// Helper function to load script dynamically
function loadScript(src) {
    return new Promise((resolve, reject) => {
        const script = document.createElement('script');
        script.src = src;
        script.onload = resolve;
        script.onerror = reject;
        document.head.appendChild(script);
    });
}

function vecToArray(vecHandle) {
    const arr = [];
    for (let i = 0; i < vecHandle.size(); i++) {
        arr.push(vecHandle.get(i));
    }
    return arr;
}

function draw() {
    const foodHandle = engine.getFood();
    const xsHandle = engine.getBodyX();
    const ysHandle = engine.getBodyY();

    const food = vecToArray(foodHandle);
    const xs = vecToArray(xsHandle);
    const ys = vecToArray(ysHandle);

    ctx.fillStyle = 'black';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.strokeStyle = '#39ff14';
    ctx.lineWidth = 4;
    ctx.strokeRect(0, 0, canvas.width, canvas.height);

    ctx.fillStyle = '#ff4d4d';
    ctx.fillRect(food[0] * CELL_SIZE, food[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE);

    ctx.fillStyle = '#39ff14';
    for (let i = 0; i < xs.length; i++) {
        ctx.fillRect(xs[i] * CELL_SIZE, ys[i] * CELL_SIZE, CELL_SIZE, CELL_SIZE);
    }

    updateScoreUI();
}

let tickTimer = null;

function startLoop() {
    if (tickTimer) clearInterval(tickTimer);
    tickTimer = setInterval(() => {
        const currentScore = engine.getScore();

        engine.step();

        if (engine.getScore() === 0 && currentScore > 0) {
            lastScore = currentScore;
            updateScoreUI();
        }

        draw();
    }, TICK_MS);
}

function setupControls() {
    window.addEventListener('keydown', e => {
        if (!engine.running && ['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(e.key)) {
            lastScore = 0;
            updateScoreUI();
        }
        if (e.key === 'ArrowUp') engine.setDirection(0, -1);
        if (e.key === 'ArrowDown') engine.setDirection(0, 1);
        if (e.key === 'ArrowLeft') engine.setDirection(-1, 0);
        if (e.key === 'ArrowRight') engine.setDirection(1, 0);
        if (e.key === 'r' || e.key === 'R') {
            engine.reset();
            lastScore = 0;
            updateScoreUI();
        }
    });

    document.getElementById('submitScoreBtn').addEventListener('click', submitScore);
}

async function submitScore() {
    const score = lastScore > 0 ? lastScore : engine.getScore();

    if (score === 0) {
        alert('Play the game first! Score: 0');
        return;
    }

    const username = prompt('Enter your name (or leave blank for "anon"):', 'anon') || 'anon';

    try {
        const response = await fetch('/api/scores', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                user: username,
                score: score
            })
        });

        if (response.ok) {
            alert(`Score submitted: ${score}`);
            lastScore = 0;
            loadLeaderboard();
        } else {
            const error = await response.json();
            alert(`Error: ${error.error || 'Failed to submit score'}`);
        }
    } catch (error) {
        alert('Network error: Could not submit score');
        console.error(error);
    }
}

async function loadLeaderboard() {
    try {
        const response = await fetch('/api/scores');
        if (response.ok) {
            const data = await response.json();
            displayLeaderboard(data.scores);
        }
    } catch (error) {
        console.error('Failed to load leaderboard:', error);
    }
}

function displayLeaderboard(scores) {
    const leaderboardDiv = document.getElementById('leaderboard');

    if (!scores || scores.length === 0) {
        leaderboardDiv.innerHTML = '<h3>Top 10 Scores</h3><div>No scores yet!</div>';
        return;
    }

    let html = '<h3>Top 10 Scores</h3><ol>';
    scores.forEach(entry => {
        html += `<li><strong>${escapeHtml(entry.user)}</strong>: ${entry.score}</li>`;
    });
    html += '</ol>';

    leaderboardDiv.innerHTML = html;
}

function updateScoreUI(score = null) {
    if (score !== null) {
        document.getElementById('score').textContent = score;
        return;
    }
    const scoreToShow = engine.getScore() > 0 ? engine.getScore() : lastScore;
    document.getElementById('score').textContent = scoreToShow;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

boot();