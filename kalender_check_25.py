import re
import requests
import datetime

def scan_kalender(until_day,losnummer):
    try:
        kalender_dict[until_day]
    except:
        for i in range(1,until_day+1):
            print(f"Scanning für Tag {i}")
            response = requests.get(f"https://rt64.round-table.de/adventskalender/tag2025_{i}/")
            matches = re.findall("((Gewinner Losnummer.*)|(Gewinner Nr.*))<h4>Kontakt",response.text)
            cleaned_matches = []
            for match in matches:
                cleaned_matches += re.findall("[0-9]{,4}",match[0])
            cleaned_matches = [match for match in cleaned_matches if match]
            kalender_dict[i] = cleaned_matches
    finally:
        for i in range(1,until_day+1):
            if losnummer in kalender_dict[i]:
                print(f"Match gefunden bei Tag {i} mit Losnummer {losnummer}! Herzlichen Glückwunsch!")


if __name__ == "__main__":
    current_day = datetime.datetime.now().day
    kalender_dict = dict()
    while True:
        nummer = input("Bitte Losnummer eingeben: ")
        print(f"Geprüft wird jetzt mit Losnummer {nummer}")
        scan_kalender(current_day,nummer)
        while nummer.startswith("0"):
            nummer = nummer[1:]
            print(f"Geprüft wird jetzt mit Losnummer {nummer}")
            scan_kalender(current_day,nummer)
        print("\n")
    
