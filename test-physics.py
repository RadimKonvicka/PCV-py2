import physics

vyska = 50
cas_zeme = physics.pad_earth(vyska)
print(f"Čas pádu z {vyska} m na Zemi: {cas_zeme:.2f} s")

cas_mesic = physics.pad_moon(vyska)
print(f"Čas pádu z {vyska} m na Měsíci: {cas_mesic:.2f} s")

vzdalenost = 1000
cas_svetlo = physics.pohyb_lightspeed(vzdalenost)
print(f"Čas, který světlu trvá urazit {vzdalenost} m: {cas_svetlo:.10f} s")

cas_zvuk = physics.pohyb_soundspeed(vzdalenost)
print(f"Čas, který zvuku trvá urazit {vzdalenost} m: {cas_zvuk:.2f} s")
