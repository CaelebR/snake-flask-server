# Snake Game with WebAssembly Engine and Persistent Leaderboard
snake game powered by a C++ WebAssembly engine with a Flask REST API backend and MongoDB-backed persistent leaderboard supporting full CRUD operations.

## links
bitBucket link: https://bitbucket.org/crenner322/build-something-cool-with-ai-snake-game/src/main/

Canvas link: https://canvas.uoregon.edu/courses/274753/assignments/1914799?confetti=true



## Tech Stack

- Backend Framework: Flask 3.0.3 with Flask-RESTful 0.3.10
- Python Version: Python 3.11
- Database: MongoDB 7.0
- Game Engine: C++ compiled to WebAssembly via Emscripten 3.1.39
- Frontend: HTML5 Canvas, CSS3, Vanilla JavaScript (ES6+)
- JavaScript Libraries: Native Fetch API, WebAssembly API
- Containerization: Docker 24.0+ (multi-stage build), Docker Compose 2.20+
- Python Packages: PyMongo 4.6.0, Flask-RESTful 0.3.10

## How to Run Locally

Clone the repository:

- git clone https://bitbucket.org/[your-username] [your-repo-name].git 
 cd [your-repo-name]

- Build and start all services: docker-compose up --build

- Access the application: http://localhost:8000

-Shut down services : docker-compose down

