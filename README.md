#  Système de Connexion Simple en Python

##  Description
Ce projet est un script Python simple qui simule un **système de connexion utilisateur** avec :
- Vérification du nom d'utilisateur et du mot de passe
- Limitation du nombre de tentatives
- Blocage après plusieurs échecs

---

##  Fonctionnalités

-  Authentification avec identifiant et mot de passe
-  Gestion des tentatives (3 essais maximum)
-  Message d'erreur en cas d'échec
-  Blocage du compte après 3 tentatives incorrectes
-  Confirmation de connexion réussie

---

##  Fonctionnement

1. Un utilisateur est défini dans un dictionnaire :
   ```python
   users = {
       "admin": "1234"
   }
   ```

2. Le programme demande :
   - Nom d'utilisateur
   - Mot de passe

3. Vérification :
   - Si les identifiants sont corrects → accès autorisé
   - Sinon → diminution du nombre de tentatives

4. Après 3 échecs :
   - Le compte est bloqué

---

##  Exemple d'exécution

```
Nom d'utilisateur : admin
Mot de passe : 1234
Connexion réussie
```

Ou en cas d'erreur :

```
Nom d'utilisateur : admin
Mot de passe : 0000
Erreur. Tentatives restantes : 2
```

---

##  Structure du code

- `users` → Stocke les identifiants
- `attempts` → Nombre de tentatives restantes
- `while` → Boucle de connexion
- `if` → Vérification des identifiants

---

##  Prérequis

- Python 3.x

---

##  Limites

-  Les mots de passe sont stockés en clair (non sécurisé)
-  Gestion d’un seul utilisateur
-  Pas de base de données

---

##  Améliorations possibles

-  Hash des mots de passe (avec `hashlib`)
-  Stockage dans un fichier ou une base de données
-  Gestion de plusieurs utilisateurs
-  Interface graphique (Tkinter)
-  Version web (Flask / Django)

---

##  Licence

Projet libre — à utiliser et modifier selon tes besoins.
