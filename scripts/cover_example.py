"""Fictional bilingual-panel cover used in the README, the user guide and announcements.

    python scripts/cover_example.py docx cover.docx        # Word output (open in Word, export PDF)
    python scripts/cover_example.py tex  folder/           # LaTeX project (compile with XeLaTeX)
    python scripts/cover_example.py image cover.pdf docs/images/kilavuz/21-iki-dilli-kapak-ornegi.png

All names, identifiers and texts are invented; the logo is drawn here.
"""
import copy
from pathlib import Path
import shutil
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT)]

from docx_export import generate_docx_from_form  # noqa: E402
from formatter import generate_latex_from_form  # noqa: E402
from journal_templates import TEMPLATES  # noqa: E402

ACCENT = '#1F6F78'


def font(size):
    for name in ['/System/Library/Fonts/Supplemental/Georgia Bold.ttf', 'DejaVuSans-Bold.ttf']:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def logo(path):
    image = Image.new('RGB', (360, 360), 'white'); draw = ImageDraw.Draw(image)
    draw.ellipse((20, 20, 340, 340), outline=ACCENT, width=14)
    draw.text((180, 182), 'ÖSA', anchor='mm', fill=ACCENT, font=font(110))
    image.save(path)


def article():
    return {
        'cover': {
            'language': 'tr', 'article_type': 'Araştırma Makalesi -- Research Article',
            'tr_title': 'Dijital Göçebelerin Destinasyon Seçiminde Sosyal Medyanın Rolü',
            'en_title': "The Role of Social Media in Digital Nomads' Destination Choice",
            'short_title': 'Dijital Göçebeler ve Sosyal Medya',
            'year': '2026', 'volume': '3', 'issue': '2', 'start_page': '45', 'end_page': '58',
            'doi': '10.1234/osad.2026.012', 'author_short': 'Örnek & Smith',
            'received': '12.03.2026', 'revisions': '20.05.2026', 'accepted': '04.07.2026', 'published': '30.09.2026',
            'first_page_fit': 'auto',
        },
        'authors': [
            {'title': 'Doç. Dr.', 'name': 'Deniz Örnek', 'affiliation': 'Örnek Üniversitesi, Turizm Fakültesi',
             'email': 'deniz@example.org', 'corresponding': True},
            {'title': 'Dr.', 'name': 'Alex Smith', 'affiliation': 'Example University, School of Tourism',
             'email': 'alex@example.org'},
        ],
        'abstract': {
            'tr_abs': ('Bu çalışma, uzaktan çalışan dijital göçebelerin yaşayacakları destinasyonu seçerken sosyal medyadan '
                       'nasıl yararlandığını incelemektedir. Farklı ülkelerden 24 katılımcıyla yarı yapılandırılmış görüşmeler '
                       'yapılmıştır. Bulgular, topluluk gruplarındaki önerilerin ve gerçek kullanıcı paylaşımlarının resmî '
                       'tanıtım içeriklerinden daha belirleyici olduğunu göstermektedir.'),
            'tr_kw': 'dijital göçebe; sosyal medya; destinasyon seçimi',
            'en_abs': ('This study examines how remote-working digital nomads use social media when choosing a destination '
                       'to live in. Semi-structured interviews were held with 24 participants from different countries. '
                       'The findings show that recommendations in community groups and posts by real users matter more '
                       'than official promotional content.'),
            'en_kw': 'digital nomad; social media; destination choice',
        },
        'sections': [{'id': 'intro', 'name': 'Giriş', 'level': '1',
                      'content': 'Uzaktan çalışma, turizm hareketliliğinin yeni bir biçimini ortaya çıkarmıştır.'}],
        'figtables': [], 'extra': {},
        'references': 'Örnek, D. (2025). Uzaktan çalışma ve turizm. Örnek Yayınları.',
    }


def settings():
    return {**next(item['settings'] for item in TEMPLATES if item['id'] == 'bilingual_panel'),
            'journal_name_tr': 'Örnek Sosyal Araştırmalar Dergisi', 'journal_name_en': 'Journal of Sample Social Research',
            'issn_online': '1234-5678', 'journal_url': 'https://example.org/osad', 'accent_color': ACCENT,
            'footer_text': 'Bu makale CC BY 4.0 lisansı ile yayımlanmaktadır.', 'footer_text_align': 'right',
            'citation_position': 'below_authors', 'corresponding_detail': 'name_email', 'doi_position': 'top'}


def write_docx(target):
    folder = Path(target).parent
    logo(folder / 'ornek_logo.png')
    assets = {'logo': ('ornek_logo.png', (folder / 'ornek_logo.png').read_bytes()),
              'license': ('ccby.png', (ROOT / 'ccby.png').read_bytes())}
    Path(target).write_bytes(generate_docx_from_form(article(), {}, settings(), assets))


def write_tex(folder):
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True)
    logo(folder / 'journal_logo.png')
    shutil.copy(ROOT / 'ccby.png', folder / 'license_logo.png')
    (folder / 'main.tex').write_text(generate_latex_from_form(copy.deepcopy(article()), {}, settings()), encoding='utf-8')


def present(pdf, target, width=1400):
    """First page on a soft background with a shadow, for the guide and announcements."""
    import pypdfium2
    document = pypdfium2.PdfDocument(str(pdf)); page = document[0]
    sheet = page.render(scale=2.4).to_pil().convert('RGB'); page.close(); document.close()
    sheet.thumbnail((width - 280, 10_000), Image.LANCZOS)
    margin = 140
    canvas = Image.new('RGB', (sheet.width + 2 * margin, sheet.height + 2 * margin), '#EAF1F0')
    shadow = Image.new('L', canvas.size, 0)
    ImageDraw.Draw(shadow).rectangle((margin + 10, margin + 22, margin + sheet.width + 10, margin + sheet.height + 22), fill=90)
    canvas.paste(Image.new('RGB', canvas.size, '#5B7472'), mask=shadow.filter(ImageFilter.GaussianBlur(26)))
    canvas.paste(sheet, (margin, margin))
    canvas.save(target, optimize=True)


if __name__ == '__main__':
    command, *paths = sys.argv[1:]
    {'docx': write_docx, 'tex': write_tex, 'image': present}[command](*paths)
