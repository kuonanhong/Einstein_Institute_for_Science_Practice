"""Editorial CPU check of an isolated author function, NOT a paper-result reproduction."""
import ast
import hashlib
import json
from pathlib import Path
import torch

base = Path(__file__).resolve().parent
source = base / 'scoring.py'
f = next(n for n in ast.parse(source.read_text()).body
         if isinstance(n, ast.FunctionDef) and n.name == 'logits_to_logprobs')
namespace = {'torch': torch}
exec(compile(ast.Module(body=[f], type_ignores=[]), 'author-function', 'exec'), namespace)
logits = torch.tensor([[[0., 1., 2., 3.], [2., 0., -1., 1.], [0., 0., 0., 0.]]], dtype=torch.float64)
tokens = torch.tensor([[3, 2, 0]])
actual = namespace['logits_to_logprobs'](logits, tokens)
expected = torch.stack([logits[0, 0, 2]-torch.logsumexp(logits[0, 0], 0),
                        logits[0, 1, 0]-torch.logsumexp(logits[0, 1], 0)])
error = float(torch.max(torch.abs(actual[0]-expected)))
report = dict(kind='author-function-unit-check', paperResultReproduced=False,
              method='AST-isolated unmodified logits_to_logprobs on artificial logits; no DNA, model weights or biological outcome.',
              torch=torch.__version__, observed=actual.tolist(), maxAbsError=error,
              checks={'bos_shift_and_logsoftmax': error < 1e-12},
              sourceSha256=hashlib.sha256(source.read_bytes()).hexdigest())
assert all(report['checks'].values())
(base/'function-check.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(report, ensure_ascii=False))
