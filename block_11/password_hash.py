"""
хеш: односторонний отпечаток пароля.
Пароль можно превратить в хеш, а хеш обратно в пароль — нельзя.
:)
bcrypt - работает с байтиами, а не со строками
encode() превращает строку в байты

ХЕШИРУЕМ: hashpw = "hash password"; gensalt() = сгенерировать СОЛЬ
соль — случайная приправа: один и тот же пароль при каждом запуске даёт РАЗНЫЕ хеши

ПРОВЕРКА: клиент прислал пароль — сверяем НЕ пароль с паролем,                     │
а пароль с ХЕШЕМ; checkpw возвращает True / False
"""
import bcrypt   # библиотека для хеширования паролей

# пароль пользователя - это обычная строка
password = "fufu-era-2026"
password_bytes = password.encode()

# ХЕШИРУЕМ
hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
print("хеш (байты):", hashed)
print("хеш (строка для базы):", hashed.decode())

#ПРОВЕРКА
print("верный пароль:", bcrypt.checkpw(password.encode(), hashed))
print("неверный пароль:", bcrypt.checkpw("wrong-123".encode(), hashed))

