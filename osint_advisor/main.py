"""
main.py
Application entry point.
"""

import os
from interface import CLI
from engine import DecisionEngine
import knowledge
import i18n

def select_language() -> str:
    """
    Prompt user to select language. This happens FIRST before any other output.
    Returns 'en' or 'tr'.
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("=" * 50)
    print("  LANGUAGE SELECTION / DİL SEÇİMİ")
    print("=" * 50)
    print("\n  1) English")
    print("  2) Türkçe")
    print()
    
    while True:
        choice = input(">>> Select Option [1-2]: ").strip()
        if choice == "1":
            return "en"
        elif choice == "2":
            return "tr"
        else:
            print("Invalid selection. Please try again. / Geçersiz seçim. Lütfen tekrar deneyin.")

def main():
    # STEP 0: Language selection FIRST (before any other output)
    lang = select_language()
    i18n.set_language(lang)
    
    # Initialize components
    ui = CLI()
    engine = DecisionEngine()

    # 1. Start Interface
    ui.print_header()

    # 2. Get User Category
    menu_options = i18n.get_menu_options()
    category_id = ui.get_menu_selection(menu_options)

    # 3. Get Context
    # Retrieve specific questions for that category
    questions = i18n.get_context_questions(category_id)
    
    context_answers = {}
    if questions:
        context_answers = ui.ask_context_questions(questions)
    
    # 4. Process Logic
    # Pass the category and the answers to the engine
    analysis_result = engine.analyze(category_id, context_answers)

    # 5. Output Results
    ui.render_report(analysis_result)

if __name__ == "__main__":
    main()
