#include <deque>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <emscripten/bind.h>

using namespace emscripten;

struct vec {
    int x;
    int y;
};

class Engine {
public:
    int cellSize = 30;
    int cellCount = 25;

    std::deque<vec> body;
    vec dir {1, 0};
    vec food {0, 0};
    bool running = false;
    int score = 0;

    Engine() {
        std::srand((unsigned)std::time(nullptr));
        reset();
    }

    void reset() {
        body.clear();
        body.push_back({6,9});
        body.push_back({5,9});
        body.push_back({4,9});
        dir = {1,0};
        score = 0;
        running = false;
        place_food();
    }

    void place_food() {
        while (true) {
            int x = std::rand() % cellCount;
            int y = std::rand() % cellCount;
            bool ok = true;

            for (auto &s : body) {
                if (s.x == x && s.y == y) {
                    ok = false;
                    break;
                }
            }
            if (ok) {
                food = {x, y};
                return;
            }
        }
    }

    void setDirection(int dx, int dy) {
        if (dx == -dir.x && dy == -dir.y) return;
        dir = {dx, dy};
        running = true;
    }

    void step() {
        if (!running) return;

        vec head { body.front().x + dir.x, body.front().y + dir.y };

        if (head.x < 0 || head.x >= cellCount || head.y < 0 || head.y >= cellCount) {
            reset();
            return;
        }

        for (auto &p : body) {
            if (p.x == head.x && p.y == head.y) {
                reset();
                return;
            }
        }

        body.push_front(head);

        if (head.x == food.x && head.y == food.y) {
            score++;
            place_food();
        } else {
            body.pop_back();
        }
    }

    int getScore() const { return score; }
    int getCellCount() const { return cellCount; }
    int getBodyLength() const { return body.size(); }

    std::vector<int> getBodyX() {
        std::vector<int> xs;
        xs.reserve(body.size());
        for (auto &p : body) xs.push_back(p.x);
        return xs;
    }

    std::vector<int> getBodyY() {
        std::vector<int> ys;
        ys.reserve(body.size());
        for (auto &p : body) ys.push_back(p.y);
        return ys;
    }

    std::vector<int> getFood() {
        return {food.x, food.y};
    }
};


EMSCRIPTEN_BINDINGS(snake_engine) {
    register_vector<int>("VectorInt");

    class_<Engine>("Engine")
        .constructor<>()
        .function("reset", &Engine::reset)
        .function("setDirection", &Engine::setDirection)
        .function("step", &Engine::step)
        .function("getScore", &Engine::getScore)
        .function("getCellCount", &Engine::getCellCount)
        .function("getBodyLength", &Engine::getBodyLength)
        .function("getBodyX", &Engine::getBodyX)
        .function("getBodyY", &Engine::getBodyY)
        .function("getFood", &Engine::getFood)
        ;
}

