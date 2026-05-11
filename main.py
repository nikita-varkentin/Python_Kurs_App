import flet as ft

# Vollständige Kursdaten aus der ursprünglichen App
CHAPTERS = [
  {
    "id": 1,
    "title": "Einführung & Setup",
    "icon": "🚀",
    "sections": [
      {
        "title": "Was ist Python?",
        "content": "Python ist eine **interpretierte, hochsprachige** Programmiersprache, die 1991 von **Guido van Rossum** entwickelt wurde. Sie ist bekannt für:\n\n- **Lesbarkeit**: Code liest sich fast wie Englisch\n- **Vielseitigkeit**: Web, KI, Data Science, Automatisierung\n- **Große Community**: Millionen von Bibliotheken\n\nPython ist eine der **meistgenutzten Programmiersprachen der Welt**.",
        "code": "# Dein erstes Python-Programm!\nprint(\"Hallo, Welt!\")\n\n# Python kann auch rechnen\nprint(2 + 2)\nprint(\"Ich lerne\" + \" Python!\")",
        "output": "Hallo, Welt!\n4\nIch lerne Python!"
      },
      {
        "title": "Installation & erste Schritte",
        "content": "**Python installieren:**\n\n1. Gehe zu **python.org/downloads**\n2. Lade Python 3.x herunter\n3. Installiere mit Standard-Einstellungen\n4. Öffne das Terminal und tippe: `python --version`\n\n**Ausführen von Code:**\n- **Interaktiv**: `python` im Terminal → REPL\n- **Skript**: Datei als `mein_script.py` speichern → `python mein_script.py`\n- **IDE**: VS Code, PyCharm, Thonny (für Einsteiger)",
        "code": "# Überprüfe deine Python-Version\nimport sys\nprint(sys.version)\n\n# Einfache Eingabe\nname = input(\"Wie heißt du? \")\nprint(f\"Hallo, {name}!\")",
        "output": "3.11.0 (main, ...)\nWie heißt du? Anna\nHallo, Anna!"
      }
    ]
  },
  {
    "id": 2,
    "title": "Variablen & Datentypen",
    "icon": "📦",
    "sections": [
      {
        "title": "Variablen",
        "content": "Eine **Variable** ist ein Name, der auf einen Wert zeigt. In Python brauchst du **kein `int` oder `var`** — Python erkennt den Typ automatisch!\n\n**Regeln für Variablennamen:**\n- Klein schreiben: `mein_name` (snake_case)\n- Nur Buchstaben, Zahlen, Unterstrich\n- Kein Start mit Zahl\n- Keine Python-Keywords (`if`, `for`, ...)",
        "code": "# Variablen zuweisen\nname = \"Anna\"\nalter = 25\ngroesse = 1.70\nstudent = True\n\n# Mehrfachzuweisung\nx = y = z = 0\n\n# Tausch ohne Hilfsvariable\na, b = 10, 20\na, b = b, a\nprint(a, b)  # 20 10\n\n# Typ anzeigen\nprint(type(name))   # <class 'str'>\nprint(type(alter))  # <class 'int'>",
        "output": "20 10\n<class 'str'>\n<class 'int'>"
      },
      {
        "title": "Zahlen",
        "content": "Python hat 3 numerische Typen:\n\n| Typ | Beispiel | Beschreibung |\n|-----|----------|--------------|\n| **int** | 42 | Ganzzahl |\n| **float** | 3.14 | Dezimalzahl |\n| **complex** | 2+3j | Komplexe Zahl |\n\n**Rechenoperatoren:** `+` `-` `*` `/` `//` (ganzzahlig) `%` (Rest) `**` (Potenz)",
        "code": "# Grundrechenarten\nprint(10 + 3)   # 13\nprint(10 - 3)   # 7\nprint(10 * 3)   # 30\nprint(10 / 3)   # 3.333...\nprint(10 // 3)  # 3 (ganzzahlig)\nprint(10 % 3)   # 1 (Rest)\nprint(2 ** 10)  # 1024 (Potenz)\n\n# Nützliche Funktionen\nimport math\nprint(math.sqrt(144))    # 12.0\nprint(math.pi)           # 3.14159...\nprint(abs(-7))           # 7\nprint(round(3.14159, 2)) # 3.14",
        "output": "13\n7\n30\n3.3333333333333335\n3\n1\n1024\n12.0\n3.141592653589793\n7\n3.14"
      },
      {
        "title": "Strings (Zeichenketten)",
        "content": "Strings sind Texte — eingeschlossen in **'' oder \"\"**. Sie sind **unveränderlich (immutable)**.\n\n**Wichtige String-Methoden:**\n`.upper()` `.lower()` `.strip()` `.replace()` `.split()` `.join()` `.find()` `.startswith()`",
        "code": "# String erstellen\ntext = \"Hallo, Python!\"\n\n# Zugriff auf Zeichen (Index)\nprint(text[0])      # H\nprint(text[-1])     # !\nprint(text[0:5])    # Hallo\n\n# Methoden\nprint(text.upper())        # HALLO, PYTHON!\nprint(text.replace(\"Hallo\", \"Hi\"))\nprint(\"  leerzeichen  \".strip())\n\n# f-Strings (modern & empfohlen)\nname = \"Welt\"\nzahl = 42\nprint(f\"Hallo {name}! Antwort: {zahl:.2f}\")\n\n# String-Info\nprint(len(text))    # Länge\nprint(\"Python\" in text)  # True",
        "output": "H\n!\nHallo\nHALLO, PYTHON!\nHi, Python!\nleerzeichen\nHallo Welt! Antwort: 42.00\n14\nTrue"
      },
      {
        "title": "Boolean & None",
        "content": "**Boolean**: Nur zwei Werte: `True` oder `False`\n\n**Vergleichsoperatoren:** `==` `!=` `<` `>` `<=` `>=`\n\n**Logische Operatoren:** `and` `or` `not`\n\n**None** ist Pythons \"kein Wert\" — wie `null` in anderen Sprachen.",
        "code": "# Booleans\nprint(True and False)  # False\nprint(True or False)   # True\nprint(not True)        # False\n\n# Vergleiche\nprint(5 > 3)    # True\nprint(5 == 5)   # True\nprint(5 != 3)   # True\n\n# Wahrheitswerte (Truthy/Falsy)\nprint(bool(0))     # False\nprint(bool(\"\"))    # False\nprint(bool([]))    # False\nprint(bool(42))    # True\nprint(bool(\"Hi\"))  # True\n\n# None\nx = None\nprint(x is None)   # True",
        "output": "False\nTrue\nFalse\nTrue\nTrue\nTrue\nFalse\nFalse\nFalse\nTrue\nTrue\nTrue"
      }
    ]
  },
  {
    "id": 3,
    "title": "Kontrollstrukturen",
    "icon": "🔀",
    "sections": [
      {
        "title": "if / elif / else",
        "content": "Mit `if` triffst du **Entscheidungen**. Python nutzt **Einrückung (4 Leerzeichen)** statt geschweifter Klammern — das ist Pflicht!\n\n**Kurzform (Ternary):** `wert_wenn_wahr if bedingung else wert_wenn_falsch`",
        "code": "alter = 20\n\nif alter < 13:\n    print(\"Kind\")\nelif alter < 18:\n    print(\"Jugendlicher\")\nelif alter < 65:\n    print(\"Erwachsener\")\nelse:\n    print(\"Senior\")\n\n# Kurzform (Ternary Operator)\nstatus = \"volljährig\" if alter >= 18 else \"minderjährig\"\nprint(status)",
        "output": "Erwachsener\nvolljährig\nWerktag"
      },
      {
        "title": "Schleifen",
        "content": "Python hat `for`- und `while`-Schleifen.\n\n- `for`: Iteriert über Sequenzen.\n- `while`: Läuft solange die Bedingung wahr ist.",
        "code": "for i in range(3):\n    print(f\"Iteration {i}\")\n\nn = 0\nwhile n < 3:\n    print(f\"While {n}\")\n    n += 1",
        "output": "Iteration 0\nIteration 1\nIteration 2\nWhile 0\nWhile 1\nWhile 2"
      }
    ]
  },
  {
    "id": 4,
    "title": "Datenstrukturen",
    "icon": "🗂️",
    "sections": [
      {
        "title": "Listen & Dictionaries",
        "content": "- **Listen**: Geordnet und veränderbar `[1, 2, 3]`\n- **Dictionaries**: Schlüssel-Wert-Paare `{'key': 'value'}`",
        "code": "liste = [\"Python\", \"ist\", \"toll\"]\nprint(liste[0])\n\ndict = {\"Name\": \"Anna\", \"Alter\": 25}\nprint(dict[\"Name\"])",
        "output": "Python\nAnna"
      }
    ]
  },
  {
    "id": 5,
    "title": "Funktionen",
    "icon": "⚙️",
    "sections": [
      {
        "title": "Funktionen definieren",
        "content": "Nutze `def`, um Funktionen zu erstellen.",
        "code": "def hallo(name):\n    return f\"Hallo {name}!\"\n\nprint(hallo(\"Welt\"))",
        "output": "Hallo Welt!"
      }
    ]
  }
  # ... Weitere Kapitel können hier ergänzt werden
]

def main(page: ft.Page):
    page.title = "Python Komplettkurs"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 400
    page.window_height = 800
    page.bgcolor = "#020817"
    page.padding = 0
    
    # State
    state = {
        "ch": 0,
        "sec": 0
    }

    # UI Elements
    app_bar_title = ft.Text("Python Kurs", weight=ft.FontWeight.BOLD, size=16)
    progress_bar = ft.ProgressBar(value=0, bgcolor="#1e293b", color="#3b82f6", height=4)
    content_area = ft.Column(expand=True, scroll=ft.ScrollMode.ADAPTIVE, spacing=15)

    def update_ui():
        ch = CHAPTERS[state["ch"]]
        sec = ch["sections"][state["sec"]]
        
        # Header
        app_bar_title.value = f"{ch['icon']} {sec['title']}"
        
        # Progress
        total_secs = sum(len(c["sections"]) for c in CHAPTERS)
        current_idx = sum(len(CHAPTERS[i]["sections"]) for i in range(state["ch"])) + state["sec"] + 1
        progress_bar.value = current_idx / total_secs
        
        # Content
        content_area.controls.clear()
        
        # Theory Card
        content_area.controls.append(
            ft.Container(
                content=ft.Column([
                    ft.Row([ft.Icon(ft.icons.BOOK_OUTLINED, color="#3b82f6", size=20), ft.Text(sec["title"], size=16, weight="bold")]),
                    ft.Markdown(
                        sec["content"], 
                        selectable=True, 
                        extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
                        on_tap_link=lambda e: page.launch_url(e.data)
                    ),
                ], spacing=10),
                padding=20, bgcolor="#0f1629", border_radius=15, border=ft.border.all(1, "#1e293b")
            )
        )
        
        # Code Card
        content_area.controls.append(
            ft.Container(
                content=ft.Column([
                    ft.Row([ft.Icon(ft.icons.TERMINAL, color="#22c55e", size=20), ft.Text("beispiel.py", size=12, color="#64748b")]),
                    ft.Container(
                        content=ft.Text(sec["code"], font_family="monospace", size=13, color="#e2e8f0"),
                        padding=15, bgcolor="#010409", border_radius=10
                    ),
                    ft.Divider(color="#1e293b", height=20),
                    ft.Row([ft.Icon(ft.icons.PLAY_ARROW_ROUNDED, color="#22c55e", size=16), ft.Text("AUSGABE", size=10, weight="bold", color="#64748b")]),
                    ft.Text(sec["output"], color="#22c55e", font_family="monospace", size=13),
                ], spacing=10),
                padding=20, bgcolor="#0f1629", border_radius=15, border=ft.border.all(1, "#1e293b")
            )
        )
        
        # Bottom Navigation Buttons
        is_last = state["ch"] == len(CHAPTERS)-1 and state["sec"] == len(ch["sections"])-1
        is_first = state["ch"] == 0 and state["sec"] == 0
        
        content_area.controls.append(
            ft.Row([
                ft.ElevatedButton(
                    "Zurück", 
                    icon=ft.icons.ARROW_BACK, 
                    on_click=prev_step, 
                    visible=not is_first,
                    style=ft.ButtonStyle(color="#94a3b8", bgcolor="#1e293b")
                ),
                ft.ElevatedButton(
                    "Weiter" if not is_last else "Fertig", 
                    icon=ft.icons.ARROW_FORWARD if not is_last else ft.icons.CHECK, 
                    on_click=next_step,
                    style=ft.ButtonStyle(color="white", bgcolor=ft.colors.BLUE_600)
                ),
            ], alignment=ft.MainAxisAlignment.CENTER, spacing=20)
        )
        
        page.update()

    def next_step(e):
        ch = CHAPTERS[state["ch"]]
        if state["sec"] < len(ch["sections"]) - 1:
            state["sec"] += 1
        elif state["ch"] < len(CHAPTERS) - 1:
            state["ch"] += 1
            state["sec"] = 0
        update_ui()

    def prev_step(e):
        if state["sec"] > 0:
            state["sec"] -= 1
        elif state["ch"] > 0:
            state["ch"] -= 1
            state["sec"] = len(CHAPTERS[state["ch"]]["sections"]) - 1
        update_ui()

    def on_nav_change(e):
        state["ch"] = e.control.selected_index
        state["sec"] = 0
        page.drawer.open = False
        update_ui()

    # Sidebar Navigation
    drawer_items = [ft.Container(height=20)]
    for ch in CHAPTERS:
        drawer_items.append(
            ft.NavigationDrawerDestination(
                icon_content=ft.Text(ch["icon"], size=20),
                label=ch["title"],
            )
        )

    page.drawer = ft.NavigationDrawer(
        controls=drawer_items,
        on_change=on_nav_change,
        bgcolor="#0a0f1e"
    )

    page.app_bar = ft.AppBar(
        leading=ft.IconButton(ft.icons.MENU, icon_color="#3b82f6", on_click=lambda _: page.show_drawer(page.drawer)),
        title=app_bar_title,
        bgcolor="#0a0f1e",
        center_title=False,
    )

    page.add(
        progress_bar,
        ft.Container(content=content_area, padding=20, expand=True)
    )

    update_ui()

if __name__ == "__main__":
    # Startet die App lokal (für Test in der Flet App)
    ft.app(target=main, view=None, port=5000)
