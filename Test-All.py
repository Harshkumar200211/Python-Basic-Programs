from pathlib import Path
import ast,hashlib,json,subprocess,sys,tempfile
root=Path(__file__).resolve().parent
files=sorted(root.glob("*/*.py"))
cases={
2:"Harsh\n",9:"Harsh\nKanpur\n",11:"20\n1.75\n",12:"10\n20\n",13:"1000\n5\n2\n",14:"5\n",15:"25\n",16:"77\n",17:"25\n",19:"Aman\n101\nBCA\n",20:"100\n2\n18\n",21:"100\n50\n",22:"20\n",23:"Aman\n85\n",
24:"10\n2\n",25:"2\n3\n",26:"10\n5\n",27:"20\nyes\n",28:"6\n3\n",29:"6\n3\n",30:"6\n3\n",31:"hello world\nworld\n",33:"2\n3\n4\n",34:"10\n3\n",35:"10\n3\n",36:"25\n",
37:"8\n",38:"-2\n",39:"5\n8\n",40:"5\n8\n3\n",41:"2024\n",42:"20\n",43:"85\n",44:"55\n",45:"3\n4\n5\n",46:"3\n3\n3\n",47:"a\n",48:"@\n",49:"10\n+\n5\n",50:"1000\n",51:"20\n",
55:"5\n",56:"5\n",57:"12345\n",58:"123\n",59:"5\n",60:"2\n3\n",61:"6\n",64:"5\n",65:"3\n",66:"10\n",67:"10\n",68:"12\n18\n",69:"12\n18\n",70:"1\n2\n0\n",71:"1\n2\n3\n0\n",
72:"7\n",73:"1\n10\n",74:"153\n",75:"121\n",76:"145\n",77:"6\n",78:"25\n",79:"12\n",80:"8\n",81:"987\n",82:"123\n",83:"234\n",84:"12\n",85:"8\n15\n",86:"101\n",
87:"3\n",88:"3\n",89:"3\n",90:"3\n",91:"3\n",92:"3\n",93:"3\n",94:"3\n",95:"3\n",96:"3\n",97:"3\n",98:"3\n",99:"3\n",100:"3\n",101:"3\n",
102:"a b c\n",103:"1 2 3\n",104:"1 5 3\n",105:"1 5 3\n",106:"a b c\nb\n",107:"1 2 3 4\n",108:"a b a c\n",109:"3 1 2\n",110:"1 5 3\n",111:"a b c d\n",112:"5\n",113:"a b\nc d\n",114:"a b c\n",116:"2\n1 2\n3 4\n",
117:"hello\n",118:"hello\n",119:"madam\n",120:"education\n",121:"hello world again\n",122:"banana\na\n",123:"hello world\n",124:"Hello World\n",125:"hello world\nworld\n",126:"hello world\nworld\nearth\n",127:"cab\n",128:"hello, world!\n",129:"listen\nsilent\n",130:"hello world\n",131:"hello world\n",
132:"Aman\n",133:"2\n3\n",134:"4\n",135:"5\n",136:"Aman\n\n",138:"7\n",139:"5\n",140:"7\n",141:"4\n",142:"1 2 3\n",143:"1 2 3 4\n",145:"5\n2\n",
150:"one two one\n",152:"a b\nb c\n",153:"a b a\n",154:"a b\na b c\n",156:"5\n",158:"a b\nb c\n",161:"Aman\n101\n",162:"100\n",169:"3\n4\n",
170:"hello file\n",172:"append line\n",173:"notes.txt\n",174:"notes.txt\n",175:"",176:"missing.txt\n",177:"missing.txt\n",178:"",179:"missing.txt\nrenamed.txt\n",
180:"10\n0\n",181:"abc\n",182:"5\n",183:"20\n",184:"20\n",185:"9\n",186:"1\n5\n",188:"1 2 3\n",189:"5\n",191:"5\n",193:"5\n",194:"Aman Riya\n",195:"Aman Riya\n80 90\n",196:"Aman Riya\n",197:"hello hello\nhello\n",198:"Aman\nBCA\n",200:"10\n+\n5\n"
}
cases.update({10:'123\n',53:'10\n',54:'10\n'})
failures=[]
syntax=0
runtime=0
for path in files:
    n=int(path.name[:3])
    try:
        source=path.read_text(encoding="utf-8")
        ast.parse(source,filename=str(path))
        syntax+=1
        with tempfile.TemporaryDirectory(prefix="python_library_test_") as work:
            if n==199:
                cmd=[sys.executable,str(path),"alpha","beta"]
                result=subprocess.run(cmd,text=True,capture_output=True,cwd=work,timeout=4)
            else:
                result=subprocess.run([sys.executable,str(path)],input=cases.get(n,""),text=True,capture_output=True,cwd=work,timeout=4)
        if result.returncode==0:
            runtime+=1
        else:
            failures.append({"file":str(path.relative_to(root)),"returncode":result.returncode,"stderr":result.stderr[-250:]})
    except Exception as error:
        failures.append({"file":str(path.relative_to(root)),"error":repr(error)})
hashes={}
for path in files:
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    hashes.setdefault(digest,[]).append(str(path.relative_to(root)))
duplicates=[group for group in hashes.values() if len(group)>1]
report={"source_files":len(files),"topic_folders":len([p for p in root.iterdir() if p.is_dir() and p.name[:2].isdigit()]),"syntax_pass":syntax,"runtime_tested":len(files),"runtime_pass":runtime,"failures":failures,"exact_duplicate_groups":duplicates,"test_scope":"Topic-aware smoke inputs with isolated temporary working directories; not exhaustive output assertions or all edge cases."}
(root/"PHASE_2_TEST_REPORT.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
(root/"PHASE_2_AUDIT_REPORT.md").write_text("# Phase 2 â€” Python Programming Library\n\n## Rebuild\n- 200 standalone Python programs across 16 topic folders.\n- Numbering 001â€“200 retained.\n- Original library backed up before rebuilding.\n\n## Verification\n- Syntax checks: "+str(syntax)+"/"+str(len(files))+".\n- Topic-aware runtime smoke tests: "+str(runtime)+"/"+str(len(files))+".\n- Exact duplicate source groups: "+str(len(duplicates))+".\n\n## Limitations\nSmoke tests confirm that selected representative inputs execute without an unhandled exception. They do not prove all expected outputs, invalid inputs, boundary cases, or all file-system side effects. Review the test report before classroom use.\n",encoding="utf-8")
print(json.dumps(report,indent=2))

