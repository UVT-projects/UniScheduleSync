# UniScheduleSync - Convertor Orar PDF în Calendar (.ics)

**UniScheduleSync** este un utilitar Python conceput pentru studentii A1S2 Informatica ID, UVT, pentru a transforma orarul din format PDF (tabelar) într-un fișier calendar standard (`.ics`). Acest fișier poate fi importat ulterior în Google Calendar, Apple Calendar, Outlook sau orice altă aplicație de calendar.

## 🚀 Funcționalități

- **Extracție Inteligentă:** Folosește coordonate geometrice pentru a identifica corect zilele și săptămânile, chiar și în tabele complexe.
- **Suport pentru Semestre:** Gestionează automat structura de 14 săptămâni de curs.
- **Tratare Vacanțe:** Include logica pentru decalajul săptămânii de Paște (S7).
- **Interfață CLI în Română:** Ghid pas cu pas pentru încărcarea fișierului și alegerea destinației de export.
- **Deduplicare:** Previne crearea de evenimente duplicate în calendar.

## 📋 Cerințe Sistem

- Python 3.8 sau mai nou
- Biblioteca `pdfplumber` (pentru procesarea fișierelor PDF)

## 🛠️ Instalare

1. Clonează acest depozit sau descarcă fișierele proiectului.
2. Creează un mediu virtual (opțional, dar recomandat):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Pe Windows: .\.venv\Scripts\activate
   ```
3. Instalează dependențele:
   ```bash
   pip install pdfplumber
   ```

## 📖 Utilizare

Pentru a porni aplicația, rulează scriptul principal:

```bash
python main.py
```

Urmează instrucțiunile afișate în terminal:
1. **Introdu calea către fișierul PDF:** Scrie locația fișierului tău de orar (ex: `orar_an1.pdf`).
2. **Introdu folderul de export:** Specifică unde dorești să fie salvat fișierul `orar.ics`. Dacă apeși Enter, se va salva în folderul curent.

## ⚙️ Configurare (config.py)

Dacă datele semestrului se schimbă, poți edita fișierul `config.py`:
- `WEEK_MONDAYS`: Lista cu datele de luni pentru fiecare din cele 14 săptămâni de curs.
- `COLUMN_X_COORDS`: Coordonatele orizontale ale coloanelor S1-S14 din PDF (pentru calibrare fină).

## 📄 Licență

Acest proiect este licențiat sub **GNU General Public License (GPL)**. Consultă fișierul `LICENSE` pentru detalii.
