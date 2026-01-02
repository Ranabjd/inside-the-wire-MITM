import socket
import hashlib

# Adresse IP locale (localhost)
HOST = '127.0.0.1'
# Port de communication
PORT = 6000

# Liste pour stocker les IDs des messages déjà reçus
# Sert à détecter les messages rejoués
received_ids = []

def calcul_hash(message):
    """
    Calcule le hash MD5 d'un message.
    Sert à vérifier l'intégrité (message modifié ou non).
    """
    return hashlib.md5(message.encode()).hexdigest()

# Création du socket TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Association du socket à l'adresse et au port
server.bind((HOST, PORT))

# Le serveur écoute les connexions entrantes
server.listen()

print("🔐 Serveur démarré - en attente de connexion...")

# Acceptation de la connexion du client
conn, addr = server.accept()
print(f"✅ Connexion établie avec {addr}")

# Boucle pour recevoir plusieurs messages
while True:
    data = conn.recv(1024).decode()

    # Si aucun message, on arrête
    if not data:
        break

    print(f"\n📩 Message reçu brut : {data}")

    try:
        # Découpage du message : ID | message | hash
        msg_id, message, recv_hash = data.split("|")
        msg_id = int(msg_id)

        # 1️⃣ Détection d’un message rejoué
        if msg_id in received_ids:
            print("🚨 ALERTE : Message rejoué détecté (possible MITM)")
            continue

        # 2️⃣ Détection d’un problème d’ordre des messages
        if received_ids and msg_id != received_ids[-1] + 1:
            print("⚠️ ALERTE : Incohérence dans l'ordre des messages")

        # 3️⃣ Vérification de l’intégrité du message (hash)
        expected_hash = calcul_hash(message)
        if expected_hash != recv_hash:
            print("🚨 ALERTE : Message modifié détecté (possible MITM)")
            continue

        # Si tout est correct, on enregistre l’ID
        received_ids.append(msg_id)
        print("✅ Message valide et authentique")

    except Exception:
        # Erreur si le format du message est incorrect
        print("❌ Erreur : format de message invalide")

# Fermeture de la connexion
conn.close()
print("🔒 Connexion fermée")
