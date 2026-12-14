import csv, re, sys

def validar(linhas):
    erros=[]; ids=set()
    for i,r in enumerate(linhas,2):
        def erro(c): erros.append((i,c))
        ident=r.get('id','')
        if not ident.isdigit() or int(ident)<=0 or ident in ids: erro('id')
        ids.add(ident)
        if not r.get('nome','').strip(): erro('nome')
        if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',r.get('email','')): erro('email')
        try:
            if not 18<=int(r.get('idade',''))<=120: erro('idade')
        except ValueError: erro('idade')
        if r.get('status') not in ('ativo','inativo'): erro('status')
    return erros

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if not {'id','nome','email','idade','status'}.issubset(reader.fieldnames or []): sys.exit('Cabeçalho inválido')
        erros=validar(reader)
    print(erros)
    sys.exit(bool(erros))
