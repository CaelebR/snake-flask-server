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

## questions 
What is cool about your project? 
I think my project has a cool implementation on how using a WebAssembly engin i got a C++ game running on a web app.

What AI tool(s) did you use, and for what specific tasks (e.g., prompt generation, code completion, text generation, model inference)? 
i used claud to ask it what the bet way to get a c++ game on a web app would be and in came up with the idea us using a WebAssembly engin and i also got it to help me on the how i would what i would need in the JavaScript helper file.

What did you learn by applying the code / building the project?
I learnd how to make a filter a data based when displying as well as how to paly a c++ game on a web app

What were the main technical challenges? 
How did you solve them? The main technical problem was once again getting the c++ game tyo work on a web app and to solve this i ask claude what the best way to solve this problem was and when it told me about WebAssembly i look at example of people doing this that i found online. 
