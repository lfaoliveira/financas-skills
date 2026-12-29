import sys, unittest
from datetime import date
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills/financas-carteira/scripts"))
from carteira import plano
from mensal import calcular_xirr, retorno_mes
def P(*p): return plano({"data_base": "2026-12-28", "posicoes": list(p)})
class T(unittest.TestCase):
    def test_classes(self):
        r = P({"classe":"cripto","ticker":"BTC","custodiante":"Corretora X","moeda":"BRL","saldo_atual":"300.00"},
              {"classe":"fundo","id_titulo":"A","produto":"Fundo RF","emissor":"Gestora X","moeda":"BRL","saldo_atual":"450.00"},
              {"classe":"etf_br","ticker":"BOVA11","bolsa":"B3","moeda":"BRL","quantidade":2})
        self.assertEqual((len(r["ativos"]), r["avisos"]), (3, []))
    def test_aviso_final_11(self):
        self.assertEqual(len(P({"classe":"acao_br","ticker":"BOVA11","bolsa":"B3","moeda":"BRL"})["avisos"]), 1)
    def test_cripto_exige_custodiante(self):
        with self.assertRaises(ValueError): P({"classe":"cripto","ticker":"BTC","moeda":"BRL"})
    def test_xirr_curto(self):
        self.assertIsNone(calcular_xirr([(date(2026,12,1),-1000),(date(2026,12,31),1600)]))
    def test_retorno_mes(self):
        f = date(2026,12,31)
        self.assertEqual(retorno_mes(D(1000), D(1600), [], f), D(60))
        m = [(date(2026,12,31),"aporte","",D(0),D(400))]
        self.assertEqual(retorno_mes(D(1000), D(1410), m, f), D(1))
        self.assertIsNone(retorno_mes(D(0), D(0), [], f))
if __name__ == "__main__": unittest.main()
