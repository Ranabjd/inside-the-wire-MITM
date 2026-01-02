import socket
import hashlib

# Adresse IP du serveur
HOST = '127.0.0.1'
# Port du serveur
PORT = 6000

def calcul_hash(message):
    """
    Calcule le hash MD5 du message
    """
    return hashlib.md5(message.encode()).hexdigest()

# Création du socket TCP
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connexion au serveur
client.connect((HOST, PORT))
print("✅ Connecté au serveur")
print("✏️ Tape un message (exit pour quitter)")

# Identifiant du message (sert à détecter le rejeu et l'ordre)
msg_id = 1

while True:
    # Lecture du message depuis le clavier
    message = input("Message > ")

    # Condition de sortie
    if message.lower() == "exit":
        break

    # Calcul du hash du message
    hash_msg = calcul_hash(message)

    # Construction du message final :
    # ID | message | hash
    full_message = f"{msg_id}|{message}|{hash_msg}"

    print(f"📤 Envoi : {full_message}")

    # Envoi du message au serveur
    client.send(full_message.encode())

    # Incrémentation de l’ID pour le prochain message
    msg_id += 1

# Fermeture de la connexion
client.close()
print("🔌 Connexion fermée")
