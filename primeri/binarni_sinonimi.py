"""Ista reč, isti bitovi, različiti dekoderi („binarni sinonimi“), samootkrivni ključ i akord.
Razgovor Srećko–Claude, 30. dec 2026. Kod: Claude."""
import base64, sys
from collections import Counter
rec = (sys.argv[1] if len(sys.argv) > 1 else "rastibudjilizovane klejbezable").encode()
b = "".join(f"{x:08b}" for x in rec)
print(f"reč: {rec.decode()}  ({len(rec)} znakova, {len(b)} bita)")
print("bitovi (prva 4 znaka):", " ".join(b[i:i+8] for i in range(0, 32, 8)), "…")
print("\n— šta se vidi iz samih bitova (bez ključa) —")
print(" jedinica / nula:", b.count("1"), "/", b.count("0"))
print(" prvi bit svakog bajta:", set(b[i] for i in range(0, len(b), 8)), "→ 8-bitni ASCII znakovi")
print(" drugi bit:", "".join(b[i+1] for i in range(0, len(b), 8)), "→ 1 = slovo, 0 = razmak/znak")
print("\n— isti bitovi, drugi dekoderi —")
print(" KOI8-R (+najviši bit):", bytes(x | 0x80 for x in rec).decode("koi8_r", "replace"))
print(" Base64:", base64.b64encode(rec).decode())
print(" DNK (2 bita = baza):", "".join("ACGT"[int(b[i:i+2], 2)] for i in range(0, len(b), 2))[:48], "…")
print(" jedan broj:", str(int(b, 2))[:40], "…")
cilj = "nula je pocetak, nula je kraj!".ljust(len(rec))[:len(rec)].encode()
kljuc = bytes(x ^ y for x, y in zip(rec, cilj))
print("\n— jednokratna šifra: uz ključ isti bitovi postaju bilo koja rečenica —")
print(" ključ:", kljuc.hex()[:40], "…  →", bytes(x ^ y for x, y in zip(rec, kljuc)).decode())
print("\n— akord —")
imena = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","H"]
print(" bajt mod 12, najčešći tonovi:", Counter(imena[x % 12] for x in rec).most_common(3))
de = {"a":"A","b":"B","c":"C","d":"D","e":"E","f":"F","g":"G","h":"H","s":"Es"}
print(" Bahov metod (nemački nazivi):", " ".join(de[c] for c in rec.decode() if c in de))
print("\nAresibo (1974): 1679 bita = 23 × 73, proizvod dva prosta → samo jedan pravougaonik → ključ je u broju bita.")
n = len(b); print(f" ova reč: {n} bita, delioci:", [(d, n//d) for d in range(2, int(n**.5)+1) if n % d == 0])
