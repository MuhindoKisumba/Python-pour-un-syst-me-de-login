users = {
    "admin": "1234"
}

attempts = 3

while attempts > 0:
    username = input("Nom d'utilisateur : ")
    password = input("Mot de passe : ")

    if username in users and users[username] == password:
        print("Connexion réussie ")
        break
    else:
        attempts -= 1
        print(f"Erreur . Tentatives restantes : {attempts}")

if attempts == 0:
    print("Compte bloqué ")