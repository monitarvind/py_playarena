from fastapi import FastAPI
import json

app2 = FastAPI()

data_list = "data.json"

@app2.get("/")
def welcome():
    return "Welcome to FastAPI"

def data_load():
    with open(data_list, "r") as f:
        data = json.load(f)
        return data

def data_write(input):
    #data = input
    with open("data.json", "w") as f:

        #data = f.write(json.dumps(input))
        return json.dump(input, f)


@app2.get("/data")
def data_get():

    return data_load()

@app2.post("/Add_User")
def add_user(user: dict):
    #print(user)
    data = data_load()
    #print(data)
    data.append(user)
    #print("able to add user")
    data_write(data)
    #print("able to write data")
    return f"User added successfully: {user}"