import re

sample_email_content = """
Recommandation du Jour
Action: Short BTC/USDT BEARISH
Niveau d'entrée: $60,486
Stop Loss: $61,639
Cible: $56,186 (mouvement attendu -7.11%) Grade: C | Taille suggérée: 10%
Niveau de risque: Élevé
"""

def diagnostic_parse(text):
    print("🕵️‍♂️ Début de l'enquête sur le texte du mail...")
    action_pattern = r"Action:\s*(Short|Long|Buy|Sell)\s+([A-Z0-9]+/[A-Z0-9]+)"
    match = re.search(action_pattern, text, re.IGNORECASE)
    
    if match:
        side = match.group(1).upper()
        raw_pair = match.group(2).upper()
        clean_pair = raw_pair.replace("/", "")
        print(f"✅ Source identifiée : {side} sur {raw_pair} (Format API : {clean_pair})")
    else:
        print("❌ ÉCHEC : Impossible de trouver la ligne 'Action:' avec la paire.")
        return None

    sl_match = re.search(r"Stop\s+Loss:\s*\$([0-9,.]+)", text, re.IGNORECASE)
    target_match = re.search(r"Cible:\s*\$([0-9,.]+)", text, re.IGNORECASE)
    
    sl_price = sl_match.group(1).replace(",", "") if sl_match else "Non trouvé"
    target_price = target_match.group(1).replace(",", "") if target_match else "Non trouvé"
    
    print(f"📊 Données extraites : SL = {sl_price} | Target = {target_price}")
    return {"pair": clean_pair, "side": "SELL" if side in ["SHORT", "SELL"] else "BUY", "sl": sl_price, "tp": target_price}

diagnostic_parse(sample_email_content)
