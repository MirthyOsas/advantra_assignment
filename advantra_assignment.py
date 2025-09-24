#users = {0: {"email": "osasere@gmail.com", "name":"osasere", "password": "osasere12"},
#         1: {"email": "edukhure@gmail.com", "name":"osas", "password":"edukhure123"}}



#email = input("enter email: ")
#name = input("enter your name: ")
#password = input("enter your password: ")


##*******REGISTER FUNCTION*******##
def register(email:str, name:str, password:str) -> dict:
    global next_user_id, users
    #email must contain @
    if "@" not in email:
        return {"status": "error", "message": "Email must contain @"}
    #password must be at least 8 characters long and contain digit
    if len(password) < 8:
        return {"status": "error", "message": "Password must be at least 8 characters"}
    else:
        for char in password:
            if char.isdigit() == True:
                break
        else:
            return {"status": "error", "message": "Password must contain a digit"}
    #Email must be unique(no duplicate)
    for user_id, user_info in users.items():
        if user_info["email"] == email:
            return {"status": "error", "message": "User email already taken"}
    else:
        new_user_id = next_user_id
        users[new_user_id] = {"email": email, "name": name, "password": password, "is_admin": False}
        #print(f"status: success, message: user registered successfully, user_id: {user_id}")
        print(users)
        next_user_id = len(users) + 1 #check for the current number of users in the register, add one to it and assign the value as id to new user
        return {"status": "success", "message": "User registered successfully", "user_id": new_user_id}
#print(register(email, name, password))


##*******LOGIN FUNCTION*******##
def login(email:str, password:str) -> dict:
    for user_id, user_info in users.items():
        if email == user_info["email"] and password == user_info["password"]:
            return {"status": "success", "message": "Login successful", "user_id": user_id}
    else:
        return {"status": "error", "message": "Invalid email or password"}
#print(login(email, password))


##*******REMOVE_USER FUNCTION*******##
#user_id = int(input("enter your ID: "))
def remove_user(user_id:int) -> dict:
    for id, user_info in users.items():
        if user_id == id:
            del users[id]
            #print(users)
            return {"status": "success", "message": "User removed successfully"}
    else:
        return {"status": "error", "message": "User not found"}
#print(remove_user(user_id))





##********LIST_USERS FUNCTION*******##
def list_users():
    user_details = []
    for id, user_info in users.items():
        user_details.append({id: {user_info['email'], user_info['name']}})
    return user_details
#print(list_users())


##********UPDATE_PASSWORD FUNCTION*******##
#id = int(input("enter your id: "))
#old_passwd = input("enter your old password: ")
#new_passwd = input("enter your new password: ")
def update_password(user_id: int, old_password:str, new_password: str):
    for id, user_info in users.items():
        if id == user_id and user_info['password'] == old_password:
            if len(new_password) < 8:
                return {"status": "error", "message": "Password must be at least 8 characters"}
            else:
                for char in new_password:
                    if char.isdigit() == True:
                        user_info['password'] = new_password
                        #print(users[id])
                        return {"status": "success", "message": "User password updated successfully"}
                else:
                    return {"status": "error", "message": "Password must contain digits"}
    else:
        return {"status": "error", "message": "Incorrect ID or old password"}

#print(update_password(id, old_passwd, new_passwd))

