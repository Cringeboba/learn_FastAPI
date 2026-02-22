from fastapi import FastAPI, APIRouter

# Имитация внешних файлов (users.py, tasks.py)
def get_users_router():
    r = APIRouter(prefix="/users")
    @r.get("/")
    def users(): return ["u1"]
    return r

def get_tasks_router():
    r = APIRouter(prefix="/tasks")
    @r.get("/")
    def tasks(): return ["t1"]
    return r


# Ваш код (аналог main.py)
app = FastAPI()
# Получите роутеры и подключите их

app.include_router(get_tasks_router())
app.include_router(get_users_router())