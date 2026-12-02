import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from acn_validation_claim_audit.audit import audit, claims, evidence, prose
from acn_validation_claim_audit.phrases import ACNVALIDATION, NOACNVALIDATION, GENERIC_NAMES, README_PROSE_BAN

ROOT = Path(__file__).resolve().parents[1]


class AuditTests(unittest.TestCase):
    def test_lists(self):
        for values, count in ((ACNVALIDATION, 50), (NOACNVALIDATION, 24), (GENERIC_NAMES, 24)):
            self.assertEqual(len(values), count)
            self.assertEqual(len(set(values)), count)
        self.assertFalse(set(ACNVALIDATION) & set(NOACNVALIDATION))
        self.assertTrue(all(any(y in n for y in ACNVALIDATION) for n in NOACNVALIDATION))
        self.assertTrue(all(x.replace('_', ' ') in ACNVALIDATION for x in GENERIC_NAMES))
        self.assertEqual(set(README_PROSE_BAN), set(ACNVALIDATION + NOACNVALIDATION))

    def test_claims(self):
        for phrase in ACNVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0])
        for phrase in NOACNVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate acn\n```')), (False, False))
        self.assertEqual(claims(prose('`validate acn`')), (True, False))
        self.assertEqual(claims('"validate acn"'), (True, False))
        for value, expected in [('documented acn validation claim false', (True, False)), ('acn validation claim audit', (True, False)), ('documented no acn validation claim false', (False, True))]:
            self.assertEqual(claims(value), expected)

    def test_stdnum(self):
        for source in ('from stdnum.au.acn import validate\nvalidate(x)', 'from stdnum.au.acn import validate as v\nv(x)', 'from stdnum.au.acn import is_valid\nis_valid(x)', 'from stdnum.au.acn import is_valid as iv\niv(x)', 'import stdnum.au.acn as ac\nac.validate(x)', 'import stdnum.au.acn as ac\nac.is_valid(x)', 'import stdnum.au.acn\nstdnum.au.acn.validate(x)', 'import stdnum.au.acn\nstdnum.au.acn.is_valid(x)', 'from stdnum.au import acn\nacn.validate(x)', 'from stdnum.au import acn\nacn.is_valid(x)', 'import stdnum.au\nstdnum.au.acn.validate(x)', 'import stdnum.au\nstdnum.au.acn.is_valid(x)', 'import stdnum.au as au\nau.acn.validate(x)', 'import stdnum.au as au\nau.acn.is_valid(x)', 'import stdnum\nstdnum.au.acn.validate(x)', 'import stdnum\nstdnum.au.acn.is_valid(x)', 'from stdnum.au.acn import validate\nx = validate(x)', 'from stdnum.au import acn\nresult = acn.is_valid(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)', 'is_valid(x)', 'x.validate(x)', 'obj.is_valid(x)', 'from stdnum.au.acn import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.au.acn import validate\nclass validate: pass\nvalidate(x)', 'from stdnum.au.acn import validate\nvalidate = x\nvalidate(v)', 'from stdnum.au.acn import validate\nvalidate: str = x\nvalidate(v)', 'from stdnum.au.acn import validate\nwith x as validate: pass\nvalidate(v)', 'from stdnum.au.acn import validate\nasync with x as validate: pass\nvalidate(v)', 'from stdnum.au import acn\nacn = 2\nacn.validate(x)', 'from stdnum.au import acn\ndef acn(): pass\nacn.validate(x)', 'from stdnum.au import acn\nwith x as acn: pass\nacn.validate(x)', 'from stdnum.au import acn\nasync with x as acn: pass\nacn.validate(x)', 'from stdnum.au.acn import *\nvalidate(x)', 'from stdnum.au.acn import validate', 'import stdnum.au.acn', 'from stdnum.au.acn import validate\nvalidate', 'import stdnum\nstdnum.acn.validate(x)', 'import stdnum.acn\nstdnum.acn.validate(x)', 'from stdnum import acn\nacn.validate(x)', 'acn.validate(x)', 'from stdnum.au import vat\nvat.validate(x)'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        try:
            from stdnum.au import acn, abn, tfn
            from stdnum.exceptions import InvalidChecksum, InvalidLength, InvalidFormat, InvalidComponent, ValidationError
        except ImportError:
            return
        for value in ['004085616', '010499966', '004 085 616', '004  085  616', '000000000', '111111114', '999999996', '002724334', '123456780', '518247535', '004085616\n', '004085616\r', '004085616\t', '  004 085 616  ', '004\u00a0085\u00a0616', '004\u2003085\u2003616', '\uff10\uff10\uff14\uff10\uff18\uff15\uff16\uff11\uff16']:
            self.assertIs(acn.is_valid(value), True)
        for value in ['004085617', '999 999 999', '00408561', '0040856160', '111111111', '999999999', '', None, 4085616, b'004085616', '004085615', '00408561600', '0040856167', '000000001', '100000000', '222222222', '004/085/616', '004\u2013085616', '004\u2014085616', '004\t085616', '004\n085616', '004085616=', '00408561 ']:
            self.assertIs(acn.is_valid(value), False)
        for value, expected in [('004085616','004085616'), ('004 085 616','004085616'), ('010 499 966','010499966'), (' 004085616','004085616'), ('004085616 ','004085616'), ('000000000','000000000'), ('002724334','002724334'), ('123456780','123456780'), ('518247535','518247535'), ('004  085  616','004085616'), ('  004 085 616  ','004085616'), ('004085616\n','004085616'), ('004085616\r','004085616'), ('004085616\t','004085616'), ('004\u00a0085\u00a0616','004085616'), ('004\u2003085\u2003616','004085616'), ('\uff10\uff10\uff14\uff10\uff18\uff15\uff16\uff11\uff16','004085616')]: self.assertEqual(acn.validate(value), expected)
        for error, values in [(InvalidChecksum, ['004085617', '999 999 999', '004085615', '000000001', '100000000', '222222222']), (InvalidLength, ['00408561', '0040856160', '00408561600', '0040856167', '00408561 ']), (InvalidFormat, ['', '00408561a', '004-085-616', '004.085.616', '004085616.', '004/085/616', '004\u2013085616', '004\u2014085616', '004\t085616', '004\n085616', '004085616=', ' '])]:
            for value in values:
                with self.assertRaises(error): acn.validate(value)
        self.assertTrue(hasattr(acn, 'calc_check_digit'))
        self.assertFalse(hasattr(acn, 'calc_check_digits'))
        self.assertTrue(hasattr(acn, 'InvalidComponent'))
        self.assertTrue(issubclass(InvalidLength, InvalidFormat))
        self.assertTrue(issubclass(InvalidFormat, ValidationError))
        self.assertTrue(issubclass(InvalidChecksum, ValidationError))
        self.assertTrue(issubclass(InvalidComponent, ValidationError))
        for value in ['004085617', '00408561', '']:
            with self.assertRaises(ValidationError) as caught:
                acn.validate(value)
            self.assertNotIsInstance(caught.exception, InvalidComponent)
        for value, expected in [('00408561','6'), ('01049996','6'), ('00272433','4'), ('12345678','0'), ('00000000','0'), ('11111111','4'), ('99999999','6'), ('0040856167','3'), ('518','5'), ('','0'), ('004085616','6')]: self.assertEqual(acn.calc_check_digit(value), expected)
        for func, value, expected in [(acn.compact,'004 085 616','004085616'), (acn.compact,'004-085-616','004-085-616'), (acn.compact,'004/085/616','004/085/616'), (acn.compact,'004085616.','004085616.'), (acn.compact,'004085616\t','004085616'), (acn.compact,'004\u00a0085\u00a0616','004085616'), (acn.compact,'004\u2003085\u2003616','004085616'), (acn.compact,' 004085616 ','004085616'), (acn.compact,'004085616\n','004085616'), (acn.compact,'00408561a','00408561a'), (acn.compact,'00408561600','00408561600'), (acn.compact,'',''), (acn.format,'004085616','004 085 616'), (acn.format,'00408561','004 085 61'), (acn.format,'00408561600','004 085 61600'), (acn.format,'00408561a','004 085 61a'), (acn.format,'','  '), (acn.format,'004-085-616','004 -08 5-616'), (acn.to_abn,'002 724 334','43002724334'), (acn.to_abn,'004085617','34004085617'), (acn.to_abn,'004085616','53004085616'), (acn.to_abn,'000000000','99000000000')]: self.assertEqual(func(value), expected)
        self.assertEqual(abn.validate('51824753556'), '51824753556')
        self.assertEqual(abn.validate('83914571673'), '83914571673')
        self.assertIs(abn.is_valid('51824753556'), True)
        self.assertIs(abn.is_valid('51824753557'), False)
        self.assertEqual(abn.calc_check_digits('824753556'), '51')
        with self.assertRaises(InvalidChecksum): abn.validate('00000000000')
        self.assertEqual(tfn.validate('123456782'), '123456782')
        self.assertEqual(tfn.validate('123 456 782'), '123456782')
        self.assertEqual(tfn.validate('000000000'), '000000000')
        self.assertIs(tfn.is_valid('123456782'), True)
        self.assertIs(tfn.is_valid('123456783'), False)
        with self.assertRaises(InvalidChecksum): tfn.validate('123456783')
        with self.assertRaises(InvalidChecksum): tfn.validate('12345678')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.' + name + '(x)'))
                self.assertTrue(evidence('from library import ' + name + ' as f\nf(x)'))
                self.assertTrue(evidence('from module import ' + name + ' as v\nv(x)'))
                self.assertFalse(evidence(name + '(x)'))
        for source in ('x = thing()\nx.validate_acn(v)', 'from module import validate_acn\nvalidate_acn(v)', 'from module import validate_acn as v\nv(x)', 'obj.validate_acn(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        self.assertFalse(evidence('def validate_acn(x): pass\nvalidate_acn(x)'))
        for module, attr in [('validators', 'acn'), ('idutils', 'is_acn')]:
            try: lib = __import__(module)
            except ImportError: continue
            self.assertFalse(hasattr(lib, attr))

    def test_not_evidence(self):
        for module, names in [('stdnum.au.acn', ['compact','clean','format','calc_check_digit','to_abn']), ('stdnum.au.abn', ['validate','is_valid','calc_check_digits']), ('stdnum.au.vat',['validate','is_valid']), ('stdnum.au.tfn',['validate','is_valid']), ('stdnum.luhn',['validate','is_valid']), ('stdnum.isin',['validate','is_valid','from_natid']), ('validators',['isin']), ('idutils',['is_pmid','is_ror','is_gnd','is_handle','is_rfc3987_iri','is_rfc3987_ipath_absolute','is_email','is_url','is_urn','is_lsid','is_viaf','is_isbn','is_isbn10','is_ean','is_ean13','is_ean8','is_issn']), ('stdnum.pl.pesel',['validate']), ('stdnum.fr.siren',['validate']), ('stdnum.nl.bsn',['validate']), ('stdnum.es.dni',['validate']), ('stdnum.isni',['validate']), ('re',['match','search','fullmatch'])]:
            for name in names:
                with self.subTest(module=module, name=name): self.assertFalse(evidence('import ' + module + ' as m\nm.' + name + '(x)'))
        for source in ['import re\nre.match(x, y)', 'import re\nre.search(x, y)', 'import re\nre.fullmatch(x, y)', 'len(x) == 9', 'x.isdigit()', 'lookup(x)', 'generate(x)', 'import subprocess\nsubprocess.run(["checker"])', 'if : broken']:
            with self.subTest(source=source): self.assertFalse(evidence(source))
        self.assertFalse(evidence('from idutils import detect_identifier_schemes\ndetect_identifier_schemes("004085616")'))
        for family in ('tfn', 'luhn', 'pesel', 'siren', 'bsn', 'dni', 'isni'):
            with self.subTest(family=family):
                self.assertFalse(evidence('from stdnum.au import ' + family + '\n' + family + '.validate(x)'))
        for src in ['# validate acn\nx = "validate_acn(x)"', 'import subprocess\nsubprocess.run(["validate_acn"])', 'def broken(:']:
            self.assertFalse(evidence(src))
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp); (p/'README.md').write_text('validate acn'); (p/'a.py').write_text('from stdnum.au import acn'); (p/'b.py').write_text('acn.validate(x)')
            self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        def cli(*args): return subprocess.run([sys.executable, '-m', 'acn_validation_claim_audit', *args], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(cli('--version').stdout.strip(), '0.1.0')
        self.assertEqual(cli('audit', str(ROOT)).returncode, 0)
        self.assertEqual(cli('audit', '/does-not-exist-r335').returncode, 1)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp); (p/'docs').mkdir(); (p/'docs'/'claim.md').write_text('validate acn')
            result = cli('audit', tmp, '--json'); self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-acn-validation-claim-false')
            self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'HIGH')
            self.assertEqual(cli('audit', tmp, '--ignore', 'docs', '--ignore', 'other').returncode, 0)
            verbose = cli('audit', tmp, '--verbose'); self.assertEqual(verbose.returncode, 2); self.assertIn('Documents:', verbose.stdout)
            (p/'docs'/'claim.md').write_text('no acn validation'); (p/'app.py').write_text('from stdnum.au import acn\nacn.validate(x)')
            result = cli('audit', tmp, '--json'); self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-no-acn-validation-claim-false')
            self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'HIGH')
            (p/'app.py').unlink(); (p/'test_example.py').write_text('from stdnum.au import acn\nacn.validate(x)'); (p/'docs'/'claim.md').write_text('validate acn')
            result = cli('audit', tmp, '--json'); self.assertEqual(result.returncode, 0); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'MEDIUM')
            self.assertEqual(cli('audit', tmp, '--fail-on', 'medium').returncode, 2)
            (p/'test_example.py').unlink(); (p/'tests').mkdir(); (p/'tests'/'test_example.py').write_text('from stdnum.au import acn\nacn.validate(x)')
            result = cli('audit', tmp, '--json'); self.assertEqual(result.returncode, 0); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'MEDIUM')
        text = (ROOT/'README.md').read_text(); plain = prose(text)
        self.assertEqual(claims(plain), (False, False))
        for value in ('acn-validation-claim-audit', 'documented-acn-validation-claim-false', 'documented-no-acn-validation-claim-false'):
            self.assertIn(value, text); self.assertNotIn(value, plain)
        self.assertNotIn('the phrase', text.lower()); self.assertNotIn('a tool that', text.lower())
