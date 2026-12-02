"""Caption labels follow the article language; Word "Insert Caption" captions are recognised."""
import io
import unittest

from docx import Document
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from PIL import Image

from app import validate_form
from formatter import extract_form_data_from_docx, generate_latex_from_form
from test_formatter_templates import sample_article


def _run(text, tag='w:t'):
    run = OxmlElement('w:r'); node = OxmlElement(tag)
    node.set(qn('xml:space'), 'preserve'); node.text = text; run.append(node)
    return run


def _fld(kind):
    run = OxmlElement('w:r'); node = OxmlElement('w:fldChar'); node.set(qn('w:fldCharType'), kind); run.append(node)
    return run


def insert_caption(document, label, number, title, simple=False):
    """The structure Word writes for References → Insert Caption."""
    paragraph = document.add_paragraph(style='Caption')
    paragraph._p.append(_run(label + ' '))
    if simple:
        paragraph._p.append(parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr=" SEQ {label} \\* ARABIC ">'
                                      f'<w:r><w:t>{number}</w:t></w:r></w:fldSimple>'))
    else:
        for node in (_fld('begin'), _run(f' SEQ {label} \\* ARABIC ', 'w:instrText'), _fld('separate'), _run(number), _fld('end')):
            paragraph._p.append(node)
    paragraph._p.append(_run(': ' + title))


def table(document):
    grid = document.add_table(rows=2, cols=2)
    for row, values in enumerate((('Cinsiyet', 'n'), ('Kadın', '12'))):
        for col, value in enumerate(values):
            grid.cell(row, col).text = value


class CaptionLabelTests(unittest.TestCase):
    def test_turkish_articles_use_tablo_and_sekil_in_pdf(self):
        tex = generate_latex_from_form(sample_article(), {}, {})
        self.assertIn('\\renewcommand{\\tablename}{Tablo}', tex)
        self.assertIn('\\renewcommand{\\figurename}{Şekil}', tex)

    def test_english_only_articles_keep_table_and_figure(self):
        tex = generate_latex_from_form(sample_article(), {}, {'english_only': True})
        self.assertNotIn('\\tablename', tex)
        self.assertNotIn('\\figurename', tex)


class InsertCaptionImportTests(unittest.TestCase):
    def setUp(self):
        document = Document()
        document.add_paragraph('Kırsal Turizmde Dijital Tanıtım', style='Title')
        document.add_paragraph('Öz')
        document.add_paragraph('Bu çalışma örnek bir özet içermektedir ve test içindir.')
        document.add_heading('Bulgular', level=1)
        document.add_paragraph('Katılımcıların özellikleri aşağıda verilmiştir.')
        insert_caption(document, 'Tablo', '1', 'Demografik Bulgular')
        table(document)
        document.add_paragraph('Ziyaretçi sayıları aşağıdadır.')
        image = io.BytesIO(); Image.new('RGB', (200, 100), 'teal').save(image, 'PNG'); image.seek(0)
        document.add_picture(image)
        insert_caption(document, 'Şekil', '1', 'Ziyaretçi Sayıları', simple=True)
        document.add_paragraph('Bölüm numaralı başlık izler.')
        insert_caption(document, 'Tablo', '2.1', 'Bölüm Numaralı Tablo')
        table(document)
        insert_caption(document, 'Çizelge', '3', 'Çizelge Etiketli')
        table(document)
        stream = io.BytesIO(); document.save(stream)
        self.data = extract_form_data_from_docx(stream.getvalue())[0]

    def test_captions_numbers_and_placement(self):
        items = [(ft['type'], ft['number'], ft['tr_cap']) for ft in self.data['figtables']]
        self.assertEqual(items, [('table', '1', 'Demografik Bulgular'), ('figure', '1', 'Ziyaretçi Sayıları'),
                                 ('table', '2.1', 'Bölüm Numaralı Tablo'), ('table', '3', 'Çizelge Etiketli')])
        self.assertTrue(self.data['figtables'][0]['after_para'].startswith('Katılımcıların'))
        body = self.data['sections'][0]['content']
        self.assertNotIn('Çizelge 3', body)
        self.assertNotIn('Demografik Bulgular', body)

    def test_chapter_numbers_pass_validation(self):
        data = sample_article(); data['figtables'][0]['number'] = '2.1'
        validate_form(data)
        data['figtables'][0]['number'] = '2 1'
        with self.assertRaises(ValueError):
            validate_form(data)


if __name__ == '__main__':
    unittest.main()
