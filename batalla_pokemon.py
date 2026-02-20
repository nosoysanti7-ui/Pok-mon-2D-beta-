#!/usr/bin/env python3
import random
pokemon1 = "Pikapato"
pokemon2 = "Bulbasaurio"
ataques = ["Lanza-papas", "Rayo de chocolate", "Golpe de almohada", "Habla-mucho"]
ataque1 = random.choice(ataques)
ataque2 = random.choice(ataques)
print(f"\033[96m{pokemon1} usa {ataque1}!\033[0m")
print(f"\033[91m{pokemon2} responde con {ataque2}!\033[0m")
print("\033[92m¡Ambos se cansan y deciden comer pizza en vez! 🍕\033[0m")