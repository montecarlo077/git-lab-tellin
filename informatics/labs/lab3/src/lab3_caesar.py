"""Лабораторная 3: шифр Цезаря для латиницы и кириллицы."""

def shift_char(ch, k):
    for lo, hi in (("a", "z"), ("а", "я")):
        lo_o, hi_o = ord(lo), ord(hi)
        if lo_o <= ord(ch.lower()) <= hi_o:
            base = lo_o if ch.islower() else lo_o - 32
            span = hi_o - lo_o + 1
            return chr((ord(ch) - base + k) % span + base)
    return ch


def caesar(text, k):
    return "".join(shift_char(c, k) for c in text)


if __name__ == "__main__":
    message = "Привет, Arzamas!"
    encrypted = caesar(message, 7)
    decrypted = caesar(encrypted, -7)
    print("Исходный:   ", message)
    print("Шифр +7:    ", encrypted)
    print("Расшифровка:", decrypted)
    assert decrypted == message, "Ошибка: расшифровка не совпала"
    print("Проверка пройдена")
