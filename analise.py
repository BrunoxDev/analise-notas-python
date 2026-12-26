import csv, statistics
from collections import defaultdict
turmas = defaultdict(list)
with open("notas.csv", newline="", encoding="utf-8") as f:
    for linha in csv.DictReader(f):
        turmas[linha["turma"]].append(float(linha["nota"]))
for turma, notas in sorted(turmas.items()):
    aprovados = sum(1 for n in notas if n >= 6) / len(notas) * 100
    print(f"{turma}: média {statistics.mean(notas):.2f} | mediana {statistics.median(notas):.2f} "
          f"| desvio {statistics.pstdev(notas):.2f} | aprovados {aprovados:.0f}%")
