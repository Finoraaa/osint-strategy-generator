"""
interface.py
Handles CLI I/O, ASCII art, and report formatting.
"""

import sys
import os
import i18n

class CLI:
    HEADER_TEMPLATE = r"""
   _______  _____  _____ _   _ _______ 
  |  __ \ \/ / _ \|_   _| \ | |__   __|
  | |__) \  / | | | | | |  \| |  | |   
  |  ___/ / \ | | | | | | . ` |  | |   
  | |    /   \| |_| |_| |_| |\  |  | |   
  |_|   /_/\_\___/|_____|_| \_|  |_|   
     {title}
    """

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        self.clear_screen()
        title = i18n.t('header_title')
        header = self.HEADER_TEMPLATE.format(title=title)
        print("\033[1;32m" + header + "\033[0m") # Green text
        print("-" * 50)

    def get_menu_selection(self, options: dict) -> str:
        menu_question = i18n.t('menu_question')
        menu_prompt = i18n.t('menu_select_prompt')
        menu_invalid = i18n.t('menu_invalid')
        
        print(f"\n\033[1;34m[?] {menu_question}\033[0m\n")
        for key, value in options.items():
            print(f"  [{key}] {value}")
        
        while True:
            choice = input(f"\n\033[1;33m{menu_prompt}\033[0m").strip()
            if choice in options:
                return choice
            print(menu_invalid)

    def ask_context_questions(self, questions: list) -> dict:
        context_title = i18n.t('context_title')
        yes_no_prompt = i18n.t('context_yes_no_prompt')
        invalid_input = i18n.t('context_invalid_input')
        
        print("\n" + "="*50)
        print(f"  {context_title}")
        print("="*50)
        
        answers = {}
        for key, question_text in questions:
            print(f"\n[?] {question_text}")
            while True:
                val = input(f"    {yes_no_prompt}").strip().lower()
                # Support both English (y/n) and Turkish (e/h) inputs
                if val in ['y', 'n', 'yes', 'no', 'e', 'h', 'evet', 'hayır']:
                    # Normalize: Turkish 'e'/'evet' -> 'y', 'h'/'hayır' -> 'n'
                    if val in ['e', 'evet']:
                        answers[key] = 'y'
                    elif val in ['h', 'hayır']:
                        answers[key] = 'n'
                    else:
                        answers[key] = val[0]  # normalize to 'y' or 'n'
                    break
                print(f"    {invalid_input}")
        return answers

    def render_report(self, analysis):
        report_title = i18n.t('report_title')
        report_approach = i18n.t('report_approach')
        report_high_priority = i18n.t('report_high_priority')
        report_low_priority = i18n.t('report_low_priority')
        report_risks = i18n.t('report_risks')
        no_high_priority = i18n.t('report_no_high_priority')
        no_low_priority = i18n.t('report_no_low_priority')
        default_risk = i18n.t('report_default_risk')
        
        print("\n\n")
        print("##################################################")
        print(f"           {report_title}           ")
        print("##################################################")
        
        print(f"\n\033[1;36m{report_approach}\033[0m")
        print(f"> {analysis.approach}")

        print(f"\n\033[1;32m{report_high_priority}\033[0m")
        if analysis.high_priority:
            for item in analysis.high_priority:
                print(f"  [+] {item}")
        else:
            print(f"  [?] {no_high_priority}")

        print(f"\n\033[1;30m{report_low_priority}\033[0m")
        if analysis.low_priority:
            for item in analysis.low_priority:
                print(f"  [-] {item}")
        else:
            print(f"  [-] {no_low_priority}")

        print(f"\n\033[1;31m{report_risks}\033[0m")
        if analysis.risks:
            for item in analysis.risks:
                print(f"  [!] {item}")
        else:
            print(f"  [!] {default_risk}")
            
        print("\n" + "_"*50 + "\n")
