"""Laboratório defensivo offline: eventos sintéticos, sem autenticação ou rede."""
import json
from pathlib import Path
from collections import Counter
ROOT = Path(__file__).resolve().parent

def analisar(eventos):
    falhas = [e for e in eventos if e['resultado'] == 'falha']
    contas = Counter((e['servico'], e['usuario']) for e in falhas)
    origens = {}
    for e in falhas:
        origens.setdefault((e['servico'], e['origem']), set()).add(e['usuario'])
    return {'eventos': len(eventos), 'falhas': len(falhas),
            'repeticao': [{'servico': s, 'usuario': u, 'falhas': n} for (s,u),n in sorted(contas.items()) if n >= 3],
            'dispersao': [{'servico': s, 'origem': o, 'contas': len(us)} for (s,o),us in sorted(origens.items()) if len(us) >= 3],
            'sucessos_sinteticos': sum(e['resultado']=='sucesso' for e in eventos)}

def main():
    eventos = json.loads((ROOT/'dados/eventos.json').read_text(encoding='utf-8'))
    print(json.dumps(analisar(eventos), ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
