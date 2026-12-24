import requests

# Mit Unterstützung durch Gemini erstellt, "Reverse Engineered" über F12 Browser Tools Netzwerk Tab

def gen_variants(losnummer: str) -> list[str]:
  nummer_4_stellig = losnummer.strip().zfill(4)
  varianten = [nummer_4_stellig]
  temp = nummer_4_stellig
  while temp.startswith("0") and len(temp) > 1:
    temp = temp[1:]
    varianten.append(temp)
  return varianten

def pruefe_gewinn(losnummer: str, api_key: str):
  url = "https://nshoeikhmhdklakhqzgx.supabase.co/rest/v1/advent_winners"

  params = {
      "select": (
          "day,ticket_number,prize,advent_sponsors(name,address,phone,website_url,redemption_note)"
      ),
      "year": "eq.2026",
      "order": "day.asc",
  }

  headers = {
      "apikey": api_key,
      "Authorization": f"Bearer {api_key}",
      "User-Agent": "Mozilla/5.0",
  }

  varianten = gen_variants(losnummer)

  try:
    response = requests.get(url, params=params, headers=headers, timeout=10)
    response.raise_for_status()
    gewinner_liste = response.json()
  except requests.RequestException as e:
    print(f"API-Fehler: {e}")
    return

  treffer = [eintrag for eintrag in gewinner_liste if str(eintrag.get("ticket_number", "")).strip() in varianten]

  if not treffer:
    print("Leider kein Gewinn dabei.")
    return

  for gewinn in treffer:
    sponsor = gewinn.get("advent_sponsors") or {}
    print(f"GEWONNEN!   Türchen {gewinn['day']}")
    print(f"Gewinn:     {gewinn['prize']}")
    print(f"Sponsor:    {sponsor.get('name', 'Unbekannt')}")
    print(f"Überprüfen: https://adventskalender.rt64.de/")

if __name__ == "__main__":
  API_KEY = "sb_publishable__2S11naLOWhnOUA3qlMrvA_kIDXoP07"
  los = input("4-stellige Losnummer eingeben (z.B. 0021): ")
  pruefe_gewinn_api(los, API_KEY)
