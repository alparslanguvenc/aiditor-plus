"""2.4.5: formulas keep scripts, Word covers honour density, article language picks the main title."""
import io
import unittest

from docx import Document
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from app import validate_form
from docx_export import generate_docx_from_form
from formatter import escape, extract_form_data_from_docx, generate_latex_from_form
from journal_templates import TEMPLATES
from test_formatter_templates import sample_article

PANEL = next(item['settings'] for item in TEMPLATES if item['id'] == 'bilingual_panel')
MATH = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'


def manuscript(body_language='tr'):
    document = Document()
    document.add_paragraph('Finansal Getiri Analizi', style='Title')
    document.add_paragraph('Öz')
    document.add_paragraph('Bu çalışma örnek bir özet içermektedir ve test içindir.')
    document.add_heading('Yöntem' if body_language == 'tr' else 'Method', level=1)
    p = document.add_paragraph('Varyans σ' if body_language == 'tr' else 'The variance σ')
    p.add_run('2').font.superscript = True
    p.add_run(' ve getiri R' if body_language == 'tr' else ' and the return of the R')
    p.add_run('t').font.subscript = True
    p.add_run(' ile hesaplanır.' if body_language == 'tr' else ' series are used in the model for the analysis of the data.')
    p = document.add_paragraph('Model: ')
    p._p.append(parse_xml(
        f'<m:oMath {nsdecls("w")} {MATH}><m:sSub><m:e><m:r><m:t>R</m:t></m:r></m:e><m:sub><m:r><m:t>t</m:t></m:r></m:sub></m:sSub>'
        '<m:r><m:t>=α+β</m:t></m:r><m:sSup><m:e><m:r><m:t>x</m:t></m:r></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup>'
        '<m:r><m:t>+</m:t></m:r><m:f><m:num><m:r><m:t>a</m:t></m:r></m:num><m:den><m:r><m:t>b+c</m:t></m:r></m:den></m:f>'
        '<m:nary><m:naryPr><m:chr m:val="∑"/></m:naryPr><m:sub><m:r><m:t>i=1</m:t></m:r></m:sub><m:sup><m:r><m:t>n</m:t></m:r></m:sup>'
        '<m:e><m:r><m:t>w</m:t></m:r></m:e></m:nary><m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e><m:r><m:t>h</m:t></m:r></m:e></m:rad></m:oMath>'))
    document.add_heading('Kaynakça', level=1)
    document.add_paragraph('Yılmaz, A. (2020). Başlık. Yayınevi.')
    stream = io.BytesIO(); document.save(stream)
    return extract_form_data_from_docx(stream.getvalue())[0]


class FormulaImportTests(unittest.TestCase):
    def test_scripts_and_word_equations_survive_import(self):
        text = manuscript()['sections'][0]['content']
        self.assertIn('σ<sup>2</sup>', text)
        self.assertIn('R<sub>t</sub> ile', text)
        self.assertIn('Model: R<sub>t</sub>=α+βx<sup>2</sup>+a/(b+c)∑<sub>i=1</sub><sup>n</sup>w√h', text)

    def test_latex_renders_scripts_and_math_glyphs(self):
        self.assertEqual(escape('σ<sup>2</sup> R<sub>t</sub> 5%'),
                         r'\ensuremath{σ}\textsuperscript{2} R\textsubscript{t} 5\%')
        self.assertEqual(escape('x<sup>a<sub>b</sub></sup>'), r'x\textsuperscript{a\textsubscript{b}}')
        # A stray closing tag stays literal text; an unclosed one is closed at the end.
        self.assertEqual(escape('a</sup> <sup>b'), r'a</sup> \textsuperscript{b}')
        self.assertNotIn('<sup>', escape('<sup>open'))

    def test_word_output_uses_real_superscript_and_subscript(self):
        data = sample_article()
        data['sections'][0]['content'] = 'Varyans σ<sup>2</sup> ve R<sub>t</sub> serisi.'
        doc = Document(io.BytesIO(generate_docx_from_form(data, {}, {})))
        paragraph = next(p for p in doc.paragraphs if p.text.startswith('Varyans'))
        self.assertEqual(paragraph.text, 'Varyans σ2 ve Rt serisi.')
        scripts = {run.text: (run.font.superscript, run.font.subscript) for run in paragraph.runs if run.text in {'2', 't'}}
        self.assertEqual(scripts, {'2': (True, False), 't': (False, True)})


class WordCoverDensityTests(unittest.TestCase):
    def abstract_size(self, fit):
        data = sample_article(); data['cover']['first_page_fit'] = fit
        doc = Document(io.BytesIO(generate_docx_from_form(data, {}, PANEL)))
        summary = doc.tables[1].cell(0, 1).paragraphs
        return next(p for p in summary if data['abstract']['tr_abs'][:20] in p.text).runs[0].font.size.pt

    def test_compact_and_dense_shrink_the_bilingual_panel_cover(self):
        self.assertEqual(self.abstract_size('auto'), 9)
        self.assertEqual(self.abstract_size('compact'), 8)
        self.assertEqual(self.abstract_size('dense'), 7)


class ArticleLanguageTests(unittest.TestCase):
    def test_english_article_puts_english_title_first(self):
        data = sample_article(); data['cover']['language'] = 'en'
        tex = generate_latex_from_form(data, {}, PANEL)
        self.assertIn(r'\newcommand{\JGTTRturkishtitle}{Open and Reproducible Workflows in Academic Publishing}', tex)
        doc = Document(io.BytesIO(generate_docx_from_form(data, {}, PANEL)))
        titles = [p.text for p in doc.paragraphs if p.style.name in ('Title', 'Subtitle')]
        self.assertEqual(titles[0].rstrip(' *'), 'Open and Reproducible Workflows in Academic Publishing')
        self.assertEqual(titles[1], data['cover']['tr_title'])

    def test_turkish_article_and_english_only_journals_unchanged(self):
        data = sample_article()
        self.assertIn(r'\newcommand{\JGTTRturkishtitle}{Akademik', generate_latex_from_form(data, {}, PANEL))
        data['cover']['language'] = 'en'
        tex = generate_latex_from_form(data, {}, {'english_only': True})
        self.assertIn(r'\newcommand{\JGTTRenglishtitle}{Open and Reproducible', tex)

    def test_import_detects_article_language_and_validation(self):
        self.assertEqual(manuscript('tr')['cover']['language'], 'tr')
        self.assertEqual(manuscript('en')['cover']['language'], 'en')
        data = sample_article(); data['cover']['language'] = 'de'
        with self.assertRaises(ValueError):
            validate_form(data)


if __name__ == '__main__':
    unittest.main()
