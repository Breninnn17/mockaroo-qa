import unittest
from validar import validar
class TestMassa(unittest.TestCase):
    def test_regras(self):
        base=dict(id='1',nome='Ana',email='ana@example.test',idade='18',status='ativo')
        for campo,valor in [('nome',''),('email','x'),('idade','17'),('idade','121'),('status','x')]:
            with self.subTest(campo=campo,valor=valor):
                self.assertIn((2,campo),validar([dict(base,**{campo:valor})]))
        self.assertEqual(validar([base]),[])
        self.assertEqual(validar([dict(base,idade='120')]),[])
        self.assertIn((3,'id'),validar([base,base]))
