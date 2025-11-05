'''
Konstanty v Pythonu


Konstanta je vlastně speciální typ proměnné, jejíž hodnota nemůže být změněna.
V Pythonu jsou konstanty obvykle deklarovány a přiřazovány v modulu, který bývá importován do souboru aplikace.
Konstanty jsou pojmenovány velkými písmeny a jednotlivá slova jsou oddělována podtržítky.
'''

EARTH_GRAVITY = 9.81  #? normální pozemské tíhové zrychlení
MOON_GRAVITY = 1.62 #? měsíční gravitace
SPEED_OF_LIGHT = 299792458 #? rychlost světla ve vakuu
SPEED_OF_SOUND = 343         #? rychlost zvuku při teplotě 20 °C v suchém vzduchu

''' 
Úkol:
1. Doplňte správně hodnoty uvedených konstant.
2. Doplňte physics.py o několik výpočtových funkcí (opatřené docstrings), v nichž využijete minimálně všechny výše uvedené konstanty.
Samozřejmě můžete své řešení rozšířit i o jiné fyzikální konstanty.
3. Vytvořte z tohoto souboru samostatný modul v Pythonu podle návodu, který si sami najdete na internetu.      
4. Vytvořte vlastní aplikaci myapp.py, do níž tento modul importujte. Demonstrujte v ní na jednoduchých příkladech využití vámi
připravených funkcí.  
'''

def pad_earth(height):
    '''jak dlouho bude padat objekt na zemi z vysky(height)'''
    return (2 * height / EARTH_GRAVITY) ** 0.5


def pad_moon(height):
    '''jak dlouho byude padat objekt na zemi z vysky'''
    return (2 * height / MOON_GRAVITY) ** 0.5


def pohyb_lightspeed(distance):
    '''jak dlouho trva svetlu urazit disctance'''
    return distance / SPEED_OF_LIGHT


def pohyb_soundspeed(distance):
    '''jak dlouho trva zvuku urazit disctance'''
    return distance / SPEED_OF_SOUND


if __name__ == "__main__":
    print(pad_earth(10))
    print(pad_moon(10))
    print(pohyb_lightspeed(10))
    print(pohyb_soundspeed(10))


