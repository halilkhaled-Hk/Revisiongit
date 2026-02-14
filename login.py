def login(username, password):
    if username == "admin" and password == "1234":
        print("Connexion reussie !")
        return True
    else:
        print("Identifiants incorrects.")
        return False


def logout(username):
    print(username + " deconnecte avec succes.")
    return True
