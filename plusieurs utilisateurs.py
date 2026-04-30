# Base de données simple (dictionnaire)
users = {
    "admin": "1234",
    "abdie": "password",
    "user1": "pass123"
}

username = input("Nom d'utilisateur : ")
password = input("Mot de passe : ")

# Vérification
if username in users and users[username] == password:
    print(f"Bienvenue {username} ")
else:
    print("Identifiants incorrects ")