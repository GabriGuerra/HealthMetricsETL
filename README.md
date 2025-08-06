# HealthMetricsETL  
_Author / Autor: Gabriel Guerra Samorano Pires_

## Overview / Visão Geral  
**EN:**

Python pipeline to transform Apple Health export data (XML) into interactive dashboards. It performs conversion to Parquet, data cleaning, filtering, outlier treatment, and statistical aggregations.
The default metrics from the Apple Watch don’t account for important contextual variables (sleep, nutrition, effort transitions), which compromises accuracy. This project proposes temporal analysis methods and preprocessing techniques to improve estimate quality.  

**PT:**

Pipeline em Python para transformar dados exportados do Apple Health (XML) em dashboards interativos. Realiza conversão para Parquet, limpeza, filtragem, tratamento de outliers e agregações estatísticas.
As métricas padrão do Apple Watch não consideram variáveis contextuais importantes (sono, nutrição, transições de esforço), o que compromete a precisão. Este projeto propõe métodos de análise temporal e pré-processamento para melhorar a qualidade das estimativas.

---

## Execution / Execução  
```bash
git clone https://github.com/GabriGuerra/apple_health_data_analyzer
cd apple_health_data_analyzer
conda env create -f environment.yml
conda activate apple_health
python scripts/build_parquet.py
python scripts/gen_report.py
```
- **EN:** Parquet files will be in data/processed/ and dashboards in outputs/.
- **PT:** Parquet gerado em data/processed/ e dashboards em outputs/.

## Exporting Apple Health Data / Como Exportar Dados do Apple Health
EN:
- Open the Health app on your iPhone
- Tap your profile icon (top right)
- Scroll down and select Export Health Data
- Send the .zip file to your computer
- Extract and copy export.xml and/or export_cda.xml into the data/ directory

PT:
- Abra o app Saúde no iPhone
- Toque no ícone do perfil (canto superior direito)
- Role até o final e selecione Exportar Dados de Saúde
- Envie o arquivo .zip para o computador
- Extraia e copie export.xml e/ou export_cda.xml para o diretório data/ do projeto

## Technologies / Tecnologias
- Python 3.10, Conda
- pandas, pyarrow, Plotly
- JupyterLab, Parquet
- v0.2: Docker, Airflow, Prefect
- v0.3: dbt, testing, CI/CD
- v1.0: REST API (FastAPI), React interface, MLflow


