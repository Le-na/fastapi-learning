import bcrypt

# создаем строку с паролем
elena_pswrd = "Les exclusifs de chanel sycomore"
pswd_bytes = elena_pswrd.encode()

#хешируем
hashed = bcrypt.hashpw(pswd_bytes, bcrypt.gensalt())
print("хеш (байты):", hashed)
print("хеш (строка для базы):", hashed.decode())



users = {"elena": hashed}

print("верный пароль:", bcrypt.checkpw(elena_pswrd.encode(), users["elena"]))
print("неверный пароль:", bcrypt.checkpw("wrong-123".encode(), users["elena"]))