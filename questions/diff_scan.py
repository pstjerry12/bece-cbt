import glob, io, sys, contextlib, types

src = open(r'C:\Users\pstjerry\BECE_CBT\questions\scan_answer_key.py', encoding='utf-8').read()
mod = types.ModuleType('scan')
mod.__dict__['__name__'] = 'scan'
src2 = src.replace("if __name__ == '__main__':", 'if False:')
exec(src2, mod.__dict__)

def run(dirn):
    out = io.StringIO()
    sys.argv = ['scan'] + sorted(glob.glob(dirn + '/BECE_*_1000.csv'))
    try:
        with contextlib.redirect_stdout(out):
            mod.main()
    except SystemExit:
        pass
    import os
    return {os.path.basename(ln.split(' | ', 1)[0]) for ln in out.getvalue().splitlines() if ' | ' in ln}

before = run(r'C:\Users\pstjerry\BECE_CBT\questions\before_scan')
after = run(r'C:\Users\pstjerry\BECE_CBT\questions')
new_flags = sorted(after - before)
gone = sorted(before - after)
print('before flags:', len(before))
print('after flags:', len(after))
print('NEW flags:', len(new_flags))
for f in new_flags:
    print('  NEW:', f)
print('gone (fixed):', len(gone))
