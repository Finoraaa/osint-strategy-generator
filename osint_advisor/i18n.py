"""
i18n.py
Internationalization support for EN/TR languages.
Centralized dictionary-based approach for easy expansion.
"""

from typing import Dict

# Supported languages
SUPPORTED_LANGUAGES = ['en', 'tr']
DEFAULT_LANGUAGE = 'en'

# Global language state
_current_language: str = DEFAULT_LANGUAGE

# Translation dictionaries
TRANSLATIONS: Dict[str, Dict[str, str]] = {
    'en': {
        # Header
        'header_title': 'OSINT STRATEGY GENERATOR v1.0',
        
        # Menu
        'menu_question': 'What type of information do you currently have?',
        'menu_select_prompt': '>>> Select Option [1-5]: ',
        'menu_invalid': 'Invalid selection. Please try again.',
        
        # Menu Options
        'menu_option_1': 'Photo / Image',
        'menu_option_2': 'Username / Handle',
        'menu_option_3': 'Email Address',
        'menu_option_4': 'Domain / URL',
        'menu_option_5': 'Nothing / Unknown',
        
        # Context Questions
        'context_title': 'ESTABLISHING CONTEXT',
        'context_yes_no_prompt': '(y/n) > ',
        'context_invalid_input': 'Invalid input. Please enter \'y\' or \'n\'.',
        
        # Context Questions - Photo/Image
        'q1_source_social': 'Was this image retrieved from a major social media platform (FB, Insta, X)? (y/n)',
        'q1_is_original': 'Do you possess the original raw file (e.g., from a camera/phone)? (y/n)',
        'q1_has_landmarks': 'Are there visible physical landmarks or unique text in the background? (y/n)',
        
        # Context Questions - Username
        'q2_is_generic': 'Is the username a common dictionary word or generic name (e.g., \'john_smith\')? (y/n)',
        'q2_cross_platform': 'Has this handle been observed on more than one platform already? (y/n)',
        
        # Context Questions - Email
        'q3_is_corporate': 'Is this a corporate/business email address? (y/n)',
        'q3_is_leaked': 'Does the email appear in known breach compilations? (y/n)',
        
        # Context Questions - Domain
        'q4_has_website': 'Does the domain resolve to an active website? (y/n)',
        'q4_whois_privacy': 'Is WHOIS privacy protection enabled? (y/n)',
        
        # Context Questions - Nothing
        'q5_has_target_name': 'Do you at least have a real name or location? (y/n)',
        
        # Report
        'report_title': 'INTELLIGENCE STRATEGY REPORT',
        'report_approach': 'RECOMMENDED APPROACH:',
        'report_high_priority': 'HIGH PRIORITY ACTIONS (High Yield):',
        'report_low_priority': 'LOW PRIORITY / WASTE OF TIME (Low Yield):',
        'report_risks': 'RISK ASSESSMENT & NOTES:',
        'report_no_high_priority': 'No specific high priority actions identified.',
        'report_no_low_priority': 'None detected.',
        'report_default_risk': 'Standard operational security applies.',
        
        # Engine defaults
        'default_approach': 'Standard Enumeration',
        'default_high_priority': 'General Data Pivot',
    },
    'tr': {
        # Header
        'header_title': 'OSINT STRATEJİ ÜRETİCİSİ v1.0',
        
        # Menu
        'menu_question': 'Şu anda hangi tür bilgiye sahipsiniz?',
        'menu_select_prompt': '>>> Seçenek Seçin [1-5]: ',
        'menu_invalid': 'Geçersiz seçim. Lütfen tekrar deneyin.',
        
        # Menu Options
        'menu_option_1': 'Fotoğraf / Görüntü',
        'menu_option_2': 'Kullanıcı Adı / Takma Ad',
        'menu_option_3': 'E-posta Adresi',
        'menu_option_4': 'Alan Adı / URL',
        'menu_option_5': 'Hiçbir Şey / Bilinmeyen',
        
        # Context Questions
        'context_title': 'BAĞLAM BELİRLEME',
        'context_yes_no_prompt': '(e/h) > ',
        'context_invalid_input': 'Geçersiz giriş. Lütfen \'e\' veya \'h\' girin.',
        
        # Context Questions - Photo/Image
        'q1_source_social': 'Bu görüntü büyük bir sosyal medya platformundan (FB, Insta, X) alındı mı? (e/h)',
        'q1_is_original': 'Orijinal ham dosyaya sahip misiniz (örn. kamera/telefondan)? (e/h)',
        'q1_has_landmarks': 'Arka planda görünür fiziksel işaretler veya benzersiz metin var mı? (e/h)',
        
        # Context Questions - Username
        'q2_is_generic': 'Kullanıcı adı yaygın bir sözlük kelimesi veya genel bir isim mi (örn. \'john_smith\')? (e/h)',
        'q2_cross_platform': 'Bu takma ad daha önce birden fazla platformda gözlemlendi mi? (e/h)',
        
        # Context Questions - Email
        'q3_is_corporate': 'Bu kurumsal/iş e-posta adresi mi? (e/h)',
        'q3_is_leaked': 'E-posta bilinen veri ihlali derlemelerinde görünüyor mu? (e/h)',
        
        # Context Questions - Domain
        'q4_has_website': 'Alan adı aktif bir web sitesine çözümleniyor mu? (e/h)',
        'q4_whois_privacy': 'WHOIS gizlilik koruması etkin mi? (e/h)',
        
        # Context Questions - Nothing
        'q5_has_target_name': 'En azından gerçek bir isim veya konum var mı? (e/h)',
        
        # Report
        'report_title': 'İSTİHBARAT STRATEJİ RAPORU',
        'report_approach': 'ÖNERİLEN YAKLAŞIM:',
        'report_high_priority': 'YÜKSEK ÖNCELİKLİ EYLEMLER (Yüksek Verim):',
        'report_low_priority': 'DÜŞÜK ÖNCELİK / ZAMAN KAYBI (Düşük Verim):',
        'report_risks': 'RİSK DEĞERLENDİRMESİ & NOTLAR:',
        'report_no_high_priority': 'Belirli yüksek öncelikli eylem tespit edilmedi.',
        'report_no_low_priority': 'Tespit edilmedi.',
        'report_default_risk': 'Standart operasyonel güvenlik geçerlidir.',
        
        # Engine defaults
        'default_approach': 'Standart Numaralandırma',
        'default_high_priority': 'Genel Veri Pivot',
    }
}

# Rule-based translations (for dynamic content from knowledge.py)
RULE_TRANSLATIONS: Dict[str, Dict[str, Dict[str, str]]] = {
    'en': {
        'menu_options': {
            '1': 'Photo / Image',
            '2': 'Username / Handle',
            '3': 'Email Address',
            '4': 'Domain / URL',
            '5': 'Nothing / Unknown'
        },
        'context_questions': {
            '1': [
                ('source_social', 'Was this image retrieved from a major social media platform (FB, Insta, X)? (y/n)'),
                ('is_original', 'Do you possess the original raw file (e.g., from a camera/phone)? (y/n)'),
                ('has_landmarks', 'Are there visible physical landmarks or unique text in the background? (y/n)')
            ],
            '2': [
                ('is_generic', 'Is the username a common dictionary word or generic name (e.g., \'john_smith\')? (y/n)'),
                ('cross_platform', 'Has this handle been observed on more than one platform already? (y/n)'),
                ('has_numbers', 'Does the username contain numbers? (y/n)'),
            ],
            '3': [
                ('is_corporate', 'Is this a corporate/business email address? (y/n)'),
                ('is_leaked', 'Does the email appear in known breach compilations? (y/n)'),
            ],
            '4': [
                ('has_website', 'Does the domain resolve to an active website? (y/n)'),
                ('whois_privacy', 'Is WHOIS privacy protection enabled? (y/n)'),
            ],
            '5': [
                ('has_target_name', 'Do you at least have a real name or location? (y/n)')
            ]
        },
        'rule_impacts': {
            # Photo rules
            'photo_social_low': 'EXIF/Metadata extraction (Likely stripped by platform compression)',
            'photo_social_risk': 'Artifacts from compression may mimic manipulation',
            'photo_social_approach': 'Pivot to visual content analysis rather than file forensics.',
            'photo_original_high1': 'Run \'exiftool\' for GPS/Device Serial',
            'photo_original_high2': 'Analyze creation timestamps',
            'photo_original_approach': 'Forensic Metadata Acquisition is the primary vector.',
            'photo_landmarks_high1': 'Geospatial triangulation',
            'photo_landmarks_high2': 'Reverse Image Search (Yandex/Google Lens)',
            'photo_landmarks_high3': 'Shadow analysis for time-of-day',
            
            # Username rules
            'username_generic_low': 'Blind search on global platforms',
            'username_generic_risk1': 'High False Positive rate expected due to name collisions',
            'username_generic_risk2': 'Low Signal-to-Noise ratio',
            'username_generic_approach': 'Combine handle with secondary selectors (location, hobbies) to reduce noise.',
            'username_unique_high1': 'Cross-platform enumeration (Sherlock/Maigret)',
            'username_unique_high2': 'URL modification checking',
            'username_unique_approach': 'Direct Handle Enumeration across niche databases.',
            'username_has_numbers_high': 'Check for gamer-style or automated username patterns',
            'username_has_numbers_risk': 'Higher false-positive probability due to common numeric suffixes',
            'username_has_numbers_approach': 'Pattern-based username analysis',
            'username_no_numbers_high': 'Manual cross-platform correlation is more viable',
            
            # Email rules
            'email_corporate_high1': 'Domain scraping for organizational hierarchy',
            'email_corporate_high2': 'LinkedIn cross-reference',
            'email_corporate_low': 'Personal social media recovery (often segregated)',
            'email_corporate_approach': 'Corporate Infrastructure Mapping.',
            'email_personal_high1': 'Breach data correlation (HaveIBeenPwned)',
            'email_personal_high2': 'Gravatar lookup',
            'email_personal_high3': 'Skype scraping',
            'email_personal_approach': 'Digital Footprint Aggregation via breach data and recovery emails.',
            
            # Domain rules
            'domain_whois_low': 'Registrant email lookup',
            'domain_whois_high1': 'Historical WHOIS (Whoxy/ViewDNS)',
            'domain_whois_high2': 'DNS TXT record analysis',
            'domain_whois_approach': 'Historical Infrastructure Analysis (bypass privacy guards).',
            'domain_website_high1': 'Source code analysis (Google Analytics IDs, AdSense)',
            'domain_website_high2': 'Wayback Machine scraping',
            
            # Nothing rules
            'nothing_high1': 'Google Dorks (site:LinkedIn.com, etc.)',
            'nothing_high2': 'People Search Engines',
            'nothing_risk': 'Analysis paralysis due to lack of focal point',
            'nothing_approach': 'Broad Spectrum keyword association.',
        }
    },
    'tr': {
        'menu_options': {
            '1': 'Fotoğraf / Görüntü',
            '2': 'Kullanıcı Adı / Takma Ad',
            '3': 'E-posta Adresi',
            '4': 'Alan Adı / URL',
            '5': 'Hiçbir Şey / Bilinmeyen'
        },
        'context_questions': {
            '1': [
                ('source_social', 'Bu görüntü büyük bir sosyal medya platformundan (FB, Insta, X) alındı mı? (e/h)'),
                ('is_original', 'Orijinal ham dosyaya sahip misiniz (örn. kamera/telefondan)? (e/h)'),
                ('has_landmarks', 'Arka planda görünür fiziksel işaretler veya benzersiz metin var mı? (e/h)')
            ],
            '2': [
                ('is_generic', 'Kullanıcı adı yaygın bir sözlük kelimesi veya genel bir isim mi (örn. \'john_smith\')? (e/h)'),
                ('cross_platform', 'Bu takma ad daha önce birden fazla platformda gözlemlendi mi? (e/h)'),
                ('has_numbers', 'Kullanıcı adı sayı içeriyor mu? (e/h)'),
            ],
            '3': [
                ('is_corporate', 'Bu kurumsal/iş e-posta adresi mi? (e/h)'),
                ('is_leaked', 'E-posta bilinen veri ihlali derlemelerinde görünüyor mu? (e/h)'),
            ],
            '4': [
                ('has_website', 'Alan adı aktif bir web sitesine çözümleniyor mu? (e/h)'),
                ('whois_privacy', 'WHOIS gizlilik koruması etkin mi? (e/h)'),
            ],
            '5': [
                ('has_target_name', 'En azından gerçek bir isim veya konum var mı? (e/h)')
            ]
        },
        'rule_impacts': {
            # Photo rules
            'photo_social_low': 'EXIF/Metadata çıkarma (Platform sıkıştırması tarafından muhtemelen kaldırılmış)',
            'photo_social_risk': 'Sıkıştırma eserleri manipülasyonu taklit edebilir',
            'photo_social_approach': 'Dosya adli tıp yerine görsel içerik analizine geçin.',
            'photo_original_high1': 'GPS/Cihaz Seri Numarası için \'exiftool\' çalıştırın',
            'photo_original_high2': 'Oluşturma zaman damgalarını analiz edin',
            'photo_original_approach': 'Adli Metadata Edinimi birincil vektördür.',
            'photo_landmarks_high1': 'Coğrafi üçgenleme',
            'photo_landmarks_high2': 'Ters Görüntü Arama (Yandex/Google Lens)',
            'photo_landmarks_high3': 'Günün saatine göre gölge analizi',
            
            # Username rules
            'username_generic_low': 'Küresel platformlarda kör arama',
            'username_generic_risk1': 'İsim çakışmaları nedeniyle yüksek Yanlış Pozitif oranı bekleniyor',
            'username_generic_risk2': 'Düşük Sinyal-Gürültü oranı',
            'username_generic_approach': 'Gürültüyü azaltmak için takma adı ikincil seçicilerle (konum, hobiler) birleştirin.',
            'username_unique_high1': 'Platformlar arası numaralandırma (Sherlock/Maigret)',
            'username_unique_high2': 'URL değişiklik kontrolü',
            'username_unique_approach': 'Niş veritabanlarında doğrudan Takma Ad Numaralandırması.',
            'username_has_numbers_high': 'Oyuncu tarzı veya otomatik kullanıcı adı kalıplarını kontrol edin',
            'username_has_numbers_risk': 'Yaygın sayısal sonekler nedeniyle daha yüksek yanlış pozitif olasılığı',
            'username_has_numbers_approach': 'Kalıp tabanlı kullanıcı adı analizi',
            'username_no_numbers_high': 'Manuel platformlar arası korelasyon daha uygulanabilir',
            
            # Email rules
            'email_corporate_high1': 'Organizasyonel hiyerarşi için alan adı tarama',
            'email_corporate_high2': 'LinkedIn çapraz referans',
            'email_corporate_low': 'Kişisel sosyal medya kurtarma (genellikle ayrılmış)',
            'email_corporate_approach': 'Kurumsal Altyapı Haritalama.',
            'email_personal_high1': 'Veri ihlali korelasyonu (HaveIBeenPwned)',
            'email_personal_high2': 'Gravatar araması',
            'email_personal_high3': 'Skype tarama',
            'email_personal_approach': 'Veri ihlali ve kurtarma e-postaları aracılığıyla Dijital Ayak İzi Toplama.',
            
            # Domain rules
            'domain_whois_low': 'Kayıt sahibi e-posta araması',
            'domain_whois_high1': 'Geçmiş WHOIS (Whoxy/ViewDNS)',
            'domain_whois_high2': 'DNS TXT kayıt analizi',
            'domain_whois_approach': 'Geçmiş Altyapı Analizi (gizlilik korumalarını bypass et).',
            'domain_website_high1': 'Kaynak kodu analizi (Google Analytics ID\'leri, AdSense)',
            'domain_website_high2': 'Wayback Machine tarama',
            
            # Nothing rules
            'nothing_high1': 'Google Dork\'lar (site:LinkedIn.com, vb.)',
            'nothing_high2': 'İnsan Arama Motorları',
            'nothing_risk': 'Odak noktası eksikliği nedeniyle analiz felci',
            'nothing_approach': 'Geniş Spektrum anahtar kelime ilişkilendirme.',
        }
    }
}


def set_language(language: str):
    """
    Set the global language.
    
    Args:
        language: Language code ('en' or 'tr').
    """
    global _current_language
    if language in SUPPORTED_LANGUAGES:
        _current_language = language
    else:
        _current_language = DEFAULT_LANGUAGE


def get_language() -> str:
    """Get the current language."""
    return _current_language


def t(key: str) -> str:
    """
    Get translation for a key based on current language.
    Simple global function for easy access.
    
    Args:
        key: Translation key.
        
    Returns:
        Translated string, or key if not found.
    """
    translations = TRANSLATIONS.get(_current_language, TRANSLATIONS[DEFAULT_LANGUAGE])
    return translations.get(key, key)


def get_menu_options() -> Dict[str, str]:
    """Get translated menu options for current language."""
    rule_translations = RULE_TRANSLATIONS.get(_current_language, RULE_TRANSLATIONS[DEFAULT_LANGUAGE])
    return rule_translations.get('menu_options', {})


def get_context_questions(category_id: str) -> list:
    """Get translated context questions for a category."""
    rule_translations = RULE_TRANSLATIONS.get(_current_language, RULE_TRANSLATIONS[DEFAULT_LANGUAGE])
    questions = rule_translations.get('context_questions', {}).get(category_id, [])
    return questions


def get_rule_translation(key: str) -> str:
    """Get translation for a rule impact key."""
    rule_translations = RULE_TRANSLATIONS.get(_current_language, RULE_TRANSLATIONS[DEFAULT_LANGUAGE])
    return rule_translations.get('rule_impacts', {}).get(key, key)
