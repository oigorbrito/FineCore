import json, os, pathlib, subprocess, sys, time
root = pathlib.Path('D:/projetos/finecore-reconcile-node')
root.mkdir(exist_ok=False)
env = os.environ.copy()
for key in ('HOME', 'USERPROFILE', 'XDG_CONFIG_HOME', 'CODEX_HOME', 'ORCA_CONFIG_DIR'):
    env[key] = str(root / key.lower())
    pathlib.Path(env[key]).mkdir()
env['ORCA_THEME'] = 'definitely-invalid'
cli = 'D:/projetos/finecore-codex-browser/target/debug/orcacode.exe'
results=[]
def run(label, args, cwd, timeout=180):
    start=time.monotonic()
    try:
        p=subprocess.run(args,cwd=cwd,env=env,capture_output=True,text=True,timeout=timeout,encoding='utf-8',errors='replace')
        (root/(label+'.log')).write_text(p.stdout+'\n'+p.stderr,encoding='utf-8')
        item={'check':label,'exit':p.returncode,'seconds':round(time.monotonic()-start,2)}
    except subprocess.TimeoutExpired:
        item={'check':label,'exit':'TIMEOUT'}
    results.append(item); print(json.dumps(item),flush=True)
    (root/'results.json').write_text(json.dumps(results,indent=2))
    return item['exit']==0
if not run('init',[cli,'plugin','init','reconcile-plugin','--ts'],root):sys.exit(1)
plugin=root/'reconcile-plugin'
run('validate',[cli,'plugin','validate',str(plugin)],root)
if run('npm-ci',['npm.cmd','ci','--engine-strict','--ignore-scripts'],plugin):
    # The scaffold uses esbuild's verified package-local install hook.
    run('npm-rebuild',['npm.cmd','rebuild','esbuild'],plugin)
    run('npm-test',['npm.cmd','test'],plugin)
    run('npm-build',['npm.cmd','run','build'],plugin)
    run('plugin-test',[cli,'plugin','test',str(plugin)],root)
    run('audit-all',['npm.cmd','audit','--audit-level=moderate','--json'],plugin)
    run('audit-production',['npm.cmd','audit','--omit=dev','--audit-level=moderate','--json'],plugin)
