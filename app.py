# === POKER PRO MOBILE VERSION (SINE ERRORES) ===

def obtener_rango(mano_str, pos):
    # Base de datos simplificada pero potente
    rangos = {
        "UTG": ["AA", "KK", "QQ", "JJ", "TT", "AK", "AQ"],
        "BTN": ["AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "AK", "AQ", "AJ", "AT", "KQ", "KJ", "QJ"]
    }
    try:
        cartas = mano_str.upper().split()
        v1, v2 = cartas[0][:-1], cartas[1][:-1]
        m_s = "".join(sorted([v1, v2], key=lambda x: "2345678910JQKA".index(x), reverse=True))
        if m_s in rangos.get(pos, []):
            return "✅ RANGO OK: ¡Entra en la mano!"
        return "⚠️ FOLD: Mano fuera de rango para esta posición."
    except: return "⚠️ Error en formato de mano."

def leer_num(msg):
    while True:
        try:
            return float(input(msg).lower().replace("bb", "").strip())
        except: print("❌ Pon solo el número.")

def app():
    print("--- BIENVENIDO AL SOLVER MÓVIL ---")
    pos = input("Tu posición (UTG/BTN): ").upper()
    mano = input("Tu mano (ej: AC KC): ").upper()
    
    # Primero chequeamos el rango antes de seguir
    print(obtener_rango(mano, pos))
    
    pot = leer_num("Pot Total (BB): ")
    apuesta = leer_num("Apuesta Rival (BB): ")
    
    # Cálculo rápido de Pot Odds
    odds = (apuesta / (pot + apuesta * 2)) * 100 if pot > 0 else 0
    print(f"\nMatemáticas: El precio del call es {odds:.1f}%")
    print("Si crees que ganas más de ese %, paga.")

if __name__ == "__main__":
    app()
