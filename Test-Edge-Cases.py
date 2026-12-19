from pathlib import Path
import subprocess,sys,tempfile,json,ast,hashlib
root=Path(r"D:\Python Programming")
python=sys.executable
checks=[
("014_Circle_Area.py","-2\n","Radius cannot be negative",0),
("075_Palindrome_Number.py","-121\n","Enter a non-negative integer",0),
("075_Palindrome_Number.py","121\n","Palindrome",0),
("076_Strong_Number.py","-1\n","Enter a non-negative integer",0),
("076_Strong_Number.py","145\n","Strong number",0),
("097_Alphabet_Triangle.py","27\n","Enter rows from 1 to 26",0),
("097_Alphabet_Triangle.py","3\n","A B C",0),
("101_Palindromic_Number_Pyramid.py","10\n","Enter rows from 1 to 9",0),
("116_Matrix_List.py","2\n1 2\n3\n","same number of columns",0),
("116_Matrix_List.py","0\n","must be positive",0),
("193_Recursive_Sum.py","-4\n","Enter a non-negative integer",0),
("193_Recursive_Sum.py","5\n","Sum: 15",0),
("195_Zip_Example.py","Aman Riya\n90\n","same number of names and marks",0),
("197_Regular_Expression.py","abc\n[\n","Invalid regular expression",0),
("049_Simple_Calculator.py","10\n/\n0\n","Invalid operator or division by zero",0),
("050_Discount_Calculator.py","-100\n","Invalid amount",0),
("072_Prime_Check.py","-7\n","Not prime",0),
("110_Second_Largest.py","5 5 5\n","At least two distinct values",0),
("140_Recursive_Fibonacci.py","31\n","Enter a value from 0 to 30",0),
]
results=[]
for name,input_text,expected,returncode in checks:
    matches=list(root.glob(f"*/{name}"))
    if len(matches)!=1:
        results.append({"file":name,"ok":False,"error":"file missing or ambiguous"})
        continue
    with tempfile.TemporaryDirectory(prefix="python_edge_") as work:
        p=subprocess.run([python,str(matches[0])],input=input_text,text=True,capture_output=True,cwd=work,timeout=5)
    ok=p.returncode==returncode and expected.lower() in (p.stdout+p.stderr).lower()
    results.append({"file":name,"expected":expected,"returncode":p.returncode,"ok":ok,"output":(p.stdout+p.stderr)[-180:]})
# Whole-library structural checks
files=sorted(root.glob("*/*.py"))
ids=[int(p.name[:3]) for p in files if p.name[:3].isdigit()]
structure={
"files":len(files),"numbering_complete":sorted(ids)==list(range(1,201)),
"syntax_pass":0,"empty_files":[],"filename_comment_mismatch":[],"decode_errors":[]}
for p in files:
    try:
        source=p.read_text(encoding="utf-8")
        if not source.strip(): structure["empty_files"].append(p.name)
        ast.parse(source,filename=str(p))
        structure["syntax_pass"]+=1
        first=source.splitlines()[0].strip() if source.splitlines() else ""
        if first.startswith("# ") and p.stem[4:] not in first:
            structure["filename_comment_mismatch"].append(p.name)
    except Exception as e:
        structure["decode_errors"].append({"file":p.name,"error":str(e)})
report={"structure":structure,"edge_checks":results,"edge_pass":sum(x["ok"] for x in results),"edge_total":len(results)}
(root/"PHASE_2_DEEP_AUDIT.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print(json.dumps(report,indent=2))

