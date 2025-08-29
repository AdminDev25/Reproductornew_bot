import re
from bs4 import BeautifulSoup

"""
Fayl vazifasi: Aviator va LuckyJet o'yinlarining HTML kodini parse qilib,
statistik tahlil uchun kerakli ma'lumotlarni chiqaradi.
"""

def parse_aviator_html(html_content):
    """
    Aviator o'yinining HTML sahifasidan raundlar va koeffitsientlarni ajratib olish
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    rounds = []

    # Har bir raund blokini topish
    for round_block in soup.find_all('div', class_='round'):
        try:
            round_number = round_block.find('span', class_='round-number').text.strip()
            coefficient = round_block.find('span', class_='coefficient').text.strip()
            status = round_block.find('span', class_='status').text.strip()

            rounds.append({
                'round_number': round_number,
                'coefficient': coefficient,
                'status': status
            })
        except AttributeError:
            # Agar element topilmasa, davom etish
            continue

    return rounds

def parse_luckyjet_html(html_content):
    """
    LuckyJet o'yinining HTML sahifasidan raundlar va koeffitsientlarni ajratib olish
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    rounds = []

    for round_block in soup.find_all('div', class_='lj-round'):
        try:
            round_number = round_block.find('span', class_='lj-round-number').text.strip()
            coefficient = round_block.find('span', class_='lj-coefficient').text.strip()
            status = round_block.find('span', class_='lj-status').text.strip()

            rounds.append({
                'round_number': round_number,
                'coefficient': coefficient,
                'status': status
            })
        except AttributeError:
            continue

    return rounds

def extract_numbers_from_text(text):
    """
    Matndan raqamlarni ajratib olish (koeffitsentlar yoki IDlar uchun)
    """
    return re.findall(r'\d+\.?\d*', text)
