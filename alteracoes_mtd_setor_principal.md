
## 1. Nova célula — Atribuicao do `cd_setor_anterior` (inserir após o Join)
```python
window_setor = Window.partitionBy('cd_cliente').orderBy(col('nr_referencia_anomes').cast('int'))
lag_setor = f.lag('cd_setor_principal').over(window_setor)

df_historico = df_historico.withColumn(
    'cd_setor_anterior',
    f.when(
        lag_setor == f.col('cd_setor_principal'),
        f.lit(None)
    ).otherwise(lag_setor)
)
```
> Import `Window`  `from pyspark.sql.window import Window`

---
## 2. Célula 1.2 — `df_atual_hist`: incluir `cd_setor_anterior` no select
```python
#  PRODUCAO
df_atual_hist = df_atual_hist.select(
    col('cd_mandante'),
    col('nr_referencia_anomes'),
    col('cd_setor_principal'),
    col('cd_equipe_principal'),
    col('cd_gerencia_principal'),
    col('nm_vendedor_principal'),
    col('nm_supervisor_principal'),
    col('nm_gerente_principal'),
    col('cd_cliente'),
    col('cd_grupo_planner'),
    col('ds_grupo_planner'),
    col('fg_hibrido'),
    lit("HISTORICO").alias('fg_tipo_visao')
)

# ✅ Novo 
df_atual_hist = df_atual_hist.select(
    col('cd_mandante'),
    col('nr_referencia_anomes'),
    col('cd_setor_principal'),
    col('cd_equipe_principal'),
    col('cd_gerencia_principal'),
    col('nm_vendedor_principal'),
    col('nm_supervisor_principal'),
    col('nm_gerente_principal'),
    col('cd_cliente'),
    col('cd_grupo_planner'),
    col('ds_grupo_planner'),
    col('fg_hibrido'),
    col('cd_setor_anterior'),          # <-- incluir
    lit("HISTORICO").alias('fg_tipo_visao')
)
```
---
## 3. Célula 1.3 — `df_add_atual`: incluir `cd_setor_anterior` no select

```python
# PRODUCAO
df_add_atual = df_historico.alias('hist') \
    .join(df_atual.alias('atual'), (f.col('hist.cd_cliente') == f.col('atual.cd_cliente')), how='left') \
    .select(
        col('hist.cd_mandante'),
        col('hist.nr_referencia_anomes'),
        col('hist.cd_setor_principal'),
        col('atual.cd_equipe_principal'),
        col('atual.cd_gerencia_principal'),
        col('atual.nm_vendedor_principal'),
        col('atual.nm_supervisor_principal'),
        col('atual.nm_gerente_principal'),
        col('atual.cd_cliente'),
        col('atual.cd_grupo_planner'),
        col('atual.ds_grupo_planner'),
        col('atual.fg_hibrido'),
        col('atual.fg_tipo_visao')
    ).filter(...)

# ✅ Novo, adicionar cd_setor_anterior antes do fg_tipo_visao
df_add_atual = df_historico.alias('hist') \
    .join(df_atual.alias('atual'), (f.col('hist.cd_cliente') == f.col('atual.cd_cliente')), how='left') \
    .select(
        col('hist.cd_mandante'),
        col('hist.nr_referencia_anomes'),
        col('hist.cd_setor_principal'),
        col('atual.cd_equipe_principal'),
        col('atual.cd_gerencia_principal'),
        col('atual.nm_vendedor_principal'),
        col('atual.nm_supervisor_principal'),
        col('atual.nm_gerente_principal'),
        col('atual.cd_cliente'),
        col('atual.cd_grupo_planner'),
        col('atual.ds_grupo_planner'),
        col('atual.fg_hibrido'),
        col('hist.cd_setor_anterior'),          # <-- novo
        col('atual.fg_tipo_visao')
    ).filter(...)
```
