import unittest
import json
from laboratorio import analisar, ROOT

class TestLaboratorio(unittest.TestCase):
    def test_vazio(self):
        self.assertEqual(analisar([])['falhas'], 0)
    def test_cenarios(self):
        r = analisar(json.loads((ROOT/'dados/eventos.json').read_text()))
        self.assertEqual(r['eventos'],13)
        self.assertEqual(r['falhas'],12)
        self.assertEqual({x['servico'] for x in r['repeticao']},{'FTP','DVWA'})
        self.assertEqual(r['dispersao'][0]['servico'],'SMB')
        self.assertEqual(r['dispersao'][0]['contas'],4)
        self.assertEqual(r['sucessos_sinteticos'],1)
    def test_limiar(self):
        e=dict(servico='FTP',usuario='demo',origem='local',resultado='falha')
        self.assertEqual(analisar([e]*2)['repeticao'],[])
        self.assertEqual(len(analisar([e]*3)['repeticao']),1)
    def test_sucesso_nao_conta_como_falha(self):
        e=dict(servico='FTP',usuario='demo',origem='local',resultado='sucesso')
        self.assertEqual(analisar([e]*4)['repeticao'],[])

if __name__ == '__main__': unittest.main()
