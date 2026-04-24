import pandas as pd

PATH_CALCULADO = "data/validacao_setor_anterior/part-00000-f9ba132c-09af-4051-8466-b160264aa4e5-c000.csv"
PATH_BANCO     = "CONFERES TQV BANCO.csv"

df_calc = pd.read_csv(PATH_CALCULADO, sep=";", dtype=str, usecols=["CLIENTE", "REFERENCIA", "SETOR_ANTERIOR"])
df_tqv  = pd.read_csv(PATH_BANCO,     sep=";", dtype=str, usecols=["CLIENTE", "REFERENCIA", "SETOR_ANTERIOR"], engine='python', on_bad_lines='skip')

df_calc = df_calc.rename(columns={"SETOR_ANTERIOR": "SETOR_ANTERIOR_CALCULADO"})
df_tqv  = df_tqv.rename(columns={"SETOR_ANTERIOR": "SETOR_ANTERIOR_TQV"})

df = df_calc.merge(df_tqv, on=["CLIENTE", "REFERENCIA"], how="inner")

def normaliza(serie):
    return serie.fillna("").str.lstrip("0").replace("", None).fillna("")

df["BATE"] = normaliza(df["SETOR_ANTERIOR_CALCULADO"]) == normaliza(df["SETOR_ANTERIOR_TQV"])

total     = len(df)
batem     = df["BATE"].sum()
nao_batem = total - batem

print(f"Total comparados : {total:>10,}")
print(f"Batem            : {batem:>10,}  ({batem/total*100:.2f}%)")
print(f"Não batem        : {nao_batem:>10,}  ({nao_batem/total*100:.2f}%)")

divergencias = df[~df["BATE"]].drop(columns="BATE")

if not divergencias.empty:
    divergencias.to_csv("data/divergencias_setor_anterior.csv", sep=";", index=False)
    print(f"\nDivergências exportadas em: data/divergencias_setor_anterior.csv")
    print(divergencias.head(20).to_string(index=False))
else:
    print("\nNenhuma divergência encontrada!")