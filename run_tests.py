"""Execute the six assignment-mandated tests and assert their outcomes."""
from pathlib import Path
import subprocess, sys
ROOT=Path(__file__).resolve().parent
CASES=[
 ('01','Valid variable declaration','valid_declaration.talk','PARSING SUCCESS',0),
 ('02','Unknown keyword','unknown_keyword.talk','LEXICAL ERROR',1),
 ('03','Missing assignment operand','missing_operand.talk','SYNTAX ERROR',2),
 ('04','Invalid conditional structure','invalid_conditional.talk','SYNTAX ERROR',2),
 ('05','Nested conditional statement','nested_conditional.talk','PARSING SUCCESS',0),
 ('06','Valid loop structure','valid_loop.talk','PARSING SUCCESS',0),
]
all_ok=True
for number,name,filename,status,code in CASES:
    p=subprocess.run([sys.executable,str(ROOT/'source'/'main.py'),str(ROOT/'tests'/filename)],capture_output=True,text=True)
    actual_status=next((x for x in ('LEXICAL ERROR','SYNTAX ERROR','PARSING SUCCESS') if f'PARSING RESULT: {x}' in p.stdout), 'NO STATUS')
    ok=(p.returncode==code and actual_status==status)
    all_ok &= ok
    (ROOT/'outputs'/f'{filename[:-5]}_actual.txt').write_text(p.stdout+f'\n[EXIT CODE: {p.returncode}]\n',encoding='utf-8')
    print(f"{number}. {name}: expected={status}/{code}, actual={actual_status}/{p.returncode} => {'PASS' if ok else 'FAIL'}")
if not all_ok: sys.exit(1)
print('RESULT: 6/6 mandatory tests passed.')
