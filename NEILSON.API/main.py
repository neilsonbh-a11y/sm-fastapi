from fastapi import FastAPI,HTTPException,Response
from fastapi.responses import HTMLResponse

app = FastAPI()

user_list = []

@app.get("/")
async def get_all_users():
    if len(user_list) == 0:
        return Response(
            "Not Content",
            status_code=204
        )
    return user_list


@app.get("/user/{id}")
async def get_user_by_id(id:int):
    try :
        return user_list[id]
    except:
        raise HTTPException(404,"User Not Found")



@app.post("/users/{nome}")
async def adicionar_usuario(nome:str):
    user_list.append(nome)
    return Response(
        "Usuário adicionado com seucesso!",
        status_code=201
    )

@app.get("/home")
async def read_root():
    return HTMLResponse("<h1>Olá Mundo!</h1>")


@app.delete("/users/{id}")
async def delete_usuario(id:int):
    user_list.pop(id)
    Response(200,"usuário deletado com sucesso!")
    

@app.put("/users")
async def atualizar_usuario():
    pass 

