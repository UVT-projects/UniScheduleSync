import os
import sys
from pathlib import Path
from icsExporter import IcsExporter
from scheduleParser import ScheduleParser

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    clear_screen()
    print("==========================================")
    print("   UniScheduleSync - Convertor Orar PDF   ")
    print("==========================================\n")

    parser = ScheduleParser()

    # 1. Alegerea fișierului PDF - Fără valoare implicită
    pdf_path = ""
    while not pdf_path:
        print("Introdu calea completă către fișierul orar PDF:")
        pdf_path = input("> ").strip()
        
        if not pdf_path:
            print("[EROARE] Trebuie să introduci o cale validă către un fișier PDF.\n")

    if not os.path.exists(pdf_path):
        print(f"\n[EROARE] Fișierul '{pdf_path}' nu a fost găsit!")
        sys.exit(1)

    # 2. Alegerea folderului de export
    print("\nIntrodu folderul unde dorești să salvezi fișierul 'orar.ics' (apasă Enter pentru folderul curent):")
    export_dir = input("> ").strip()

    if not export_dir:
        export_dir = "."
    
    export_path = Path(export_dir)
    try:
        export_path.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"\n[EROARE] Nu s-a putut crea folderul: {e}")
        sys.exit(1)

    output_file = export_path / "orar.ics"

    # 3. Procesarea
    print(f"\nSe procesează fișierul: {pdf_path}...")
    
    try:
        sessions = parser.parse(pdf_path)
        
        if not sessions:
            print("[ATENȚIE] Nu s-a putut extrage nicio sesiune de curs. Verifică dacă PDF-ul este cel corect.")
            sys.exit(1)

        print(f"Am găsit {len(sessions)} cursuri/sedințe.")
        
        IcsExporter.export(sessions, str(output_file))
        
        print("\n==========================================")
        print(f" SUCCES! Fișierul a fost generat:")
        print(f" {output_file.absolute()}")
        print("==========================================")

    except Exception as e:
        print(f"\n[EROARE CRITICĂ] A apărut o problemă în timpul conversiei: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
