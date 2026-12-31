import json
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
PUBLIC_DATA_DIR = BASE_DIR / "public" / "data"


def make_question(
    qid: str,
    concurso: str,
    orgao: str,
    cargo: str,
    ano: int,
    banca: str,
    materia: str,
    assunto: str,
    enunciado: str,
    alternativas: dict,
    gabarito: str,
    comentario: str,
    eh_lei_seca: bool = False,
    eh_sumula: bool = False,
    dificuldade: str = "Médio",
) -> dict:
    return {
        "id": qid,
        "concurso": concurso,
        "orgao": orgao,
        "cargo": cargo,
        "ano": ano,
        "banca": banca,
        "materia": materia,
        "assunto": assunto,
        "nivel": "Superior",
        "tipo": "Múltipla Escolha",
        "enunciado": enunciado,
        "alternativas": alternativas,
        "gabarito": gabarito,
        "comentario": comentario,
        "eh_lei_seca": eh_lei_seca,
        "eh_sumula": eh_sumula,
        "dificuldade": dificuldade,
    }


ALL_TRT_BANKS = [
    ("TRT 1ª Região (RJ) - Analista Judiciário (Área Judiciária)", "TRT-1", "Analista Judiciário - Área Judiciária", 2025, "FGV"),
    ("TRT 2ª Região (SP) - Técnico Judiciário (Área Administrativa)", "TRT-2", "Técnico Judiciário - Área Administrativa", 2025, "FCC"),
    ("TRT 3ª Região (MG) - Analista Judiciário (Área Judiciária)", "TRT-3", "Analista Judiciário - Área Judiciária", 2024, "FGV"),
    ("TRT 4ª Região (RS) - Técnico Judiciário (Área Administrativa)", "TRT-4", "Técnico Judiciário - Área Administrativa", 2025, "FCC"),
    ("TRT 5ª Região (BA) - Analista Judiciário (Oficial de Justiça)", "TRT-5", "Analista Judiciário - Oficial de Justiça", 2024, "FCC"),
    ("TRT 6ª Região (PE) - Técnico Judiciário (Área Administrativa)", "TRT-6", "Técnico Judiciário - Área Administrativa", 2025, "FCC"),
    ("TRT 7ª Região (CE) - Analista Judiciário (Área Judiciária)", "TRT-7", "Analista Judiciário - Área Judiciária", 2024, "FCC"),
    ("TRT 8ª Região (PA/AP) - Técnico Judiciário (Área Administrativa)", "TRT-8", "Técnico Judiciário - Área Administrativa", 2025, "FCC"),
    ("TRT 9ª Região (PR) - Analista Judiciário (Área Administrativa)", "TRT-9", "Analista Judiciário - Área Administrativa", 2024, "FCC"),
    ("TRT 10ª Região (DF/TO) - Técnico Judiciário (Área Administrativa)", "TRT-10", "Técnico Judiciário - Área Administrativa", 2025, "Cebraspe"),
    ("TRT 11ª Região (AM/RR) - Analista Judiciário (Área Judiciária)", "TRT-11", "Analista Judiciário - Área Judiciária", 2024, "FCC"),
    ("TRT 12ª Região (SC) - Técnico Judiciário (Área Administrativa)", "TRT-12", "Técnico Judiciário - Área Administrativa", 2024, "FGV"),
    ("TRT 13ª Região (PB) - Analista Judiciário (Área Judiciária)", "TRT-13", "Analista Judiciário - Área Judiciária", 2024, "FGV"),
    ("TRT 14ª Região (RO/AC) - Técnico Judiciário (Área Administrativa)", "TRT-14", "Técnico Judiciário - Área Administrativa", 2024, "FCC"),
    ("TRT 15ª Região (Campinas/SP) - Técnico Judiciário (Área Administrativa)", "TRT-15", "Técnico Judiciário - Área Administrativa", 2025, "FCC"),
    ("TRT 16ª Região (MA) - Analista Judiciário (Área Judiciária)", "TRT-16", "Analista Judiciário - Área Judiciária", 2024, "FGV"),
    ("TRT 17ª Região (ES) - Técnico Judiciário (Área Administrativa)", "TRT-17", "Técnico Judiciário - Área Administrativa", 2024, "FCC"),
    ("TRT 18ª Região (GO) - Analista Judiciário (Área Judiciária)", "TRT-18", "Analista Judiciário - Área Judiciária", 2024, "FCC"),
    ("TRT 19ª Região (AL) - Técnico Judiciário (Área Administrativa)", "TRT-19", "Técnico Judiciário - Área Administrativa", 2024, "Instituto AOCP"),
    ("TRT 20ª Região (SE) - Analista Judiciário (Área Judiciária)", "TRT-20", "Analista Judiciário - Área Judiciária", 2024, "FCC"),
    ("TRT 21ª Região (RN) - Técnico Judiciário (Área Administrativa)", "TRT-21", "Técnico Judiciário - Área Administrativa", 2024, "IBFC"),
    ("TRT 22ª Região (PI) - Analista Judiciário (Área Judiciária)", "TRT-22", "Analista Judiciário - Área Judiciária", 2024, "FCC"),
    ("TRT 23ª Região (MT) - Técnico Judiciário (Área Administrativa)", "TRT-23", "Técnico Judiciário - Área Administrativa", 2025, "FCC"),
    ("TRT 24ª Região (MS) - Analista Judiciário (Área Judiciária)", "TRT-24", "Analista Judiciário - Área Judiciária", 2025, "FGV"),
    ("TST - Tribunal Superior do Trabalho - Técnico e Analista", "TST", "Analista Judiciário - Área Judiciária", 2025, "FCC"),
]

# Templates abrangendo TODAS as matérias dos últimos editais de TRTs
TRT_FULL_TEMPLATES = [
    # --- LÍNGUA PORTUGUESA ---
    (
        "Língua Portuguesa",
        "Coesão e Conjunções",
        "Em textos de provas de Tribunais Regionais do Trabalho ({ctx}), o emprego da conjunção 'conquanto' introduz uma oração subordinada adverbial de valor:",
        {"A": "causal.", "B": "condicional.", "C": "concessivo.", "D": "consecutivo.", "E": "final."},
        "C",
        "'Conquanto' é conjunção subordinativa concessiva, equivalente a 'embora', 'ainda que' e 'mesmo que'.",
        False,
        False,
    ),
    (
        "Língua Portuguesa",
        "Crase e Regência",
        "Considerando a norma-padrão em {ctx}, assinale a alternativa em que o uso do acento indicativo de crase está CORRETO:",
        {
            "A": "O processo foi encaminhado àVara do Trabalho sem anexos.",
            "B": "A audiência será realizada à partir das 14 horas.",
            "C": "O advogado dirigiu-se àquela secretaria para retirar a certidão.",
            "D": "Entregaram os memoriais à ela antes do julgamento.",
            "E": "O recurso refere-se à fatos ocorridos no ano passado.",
        },
        "C",
        "Ocorre crase em 'àquela' pela fusão da preposição 'a' (exigida por 'dirigir-se') com o 'a' inicial do pronome demonstrativo 'aquela'.",
        False,
        False,
    ),
    (
        "Língua Portuguesa",
        "Concordância Verbal",
        "Assinale a alternativa em que a concordância verbal atende integralmente à norma-padrão no contexto de {ctx}:",
        {
            "A": "Fazem três anos que o acórdão transitou em julgado.",
            "B": "Houveram divergências quanto ao cálculo das horas extras.",
            "C": "Devem existir meios mais céleres de conciliação trabalhista.",
            "D": "Aluga-se salas próximas ao prédio do Tribunal.",
            "E": "Tratam-se de matérias exclusivamente de direito.",
        },
        "C",
        "'Existir' é verbo pessoal e concorda com o sujeito 'meios mais céleres' (plural), flexionando o auxiliar 'devem'. Os demais verbos são impessoais ou exigem plural ('Alugam-se salas').",
        False,
        False,
    ),
    # --- RACIOCÍNIO LÓGICO-MATEMÁTICO ---
    (
        "Raciocínio Lógico-Matemático",
        "Lógica Proposicional e Equivalências",
        "Considere a proposição: 'Se o recurso é tempestivo, então o tribunal o conhece.' No contexto de {ctx}, uma proposição logicamente equivalente é:",
        {
            "A": "Se o tribunal conhece o recurso, então ele é tempestivo.",
            "B": "O recurso não é tempestivo ou o tribunal o conhece.",
            "C": "O recurso é tempestivo e o tribunal não o conhece.",
            "D": "Se o recurso não é tempestivo, então o tribunal não o conhece.",
            "E": "O recurso é tempestivo ou o tribunal o conhece.",
        },
        "B",
        "A equivalência de P -> Q é (~P v Q): 'não P ou Q'. Logo: 'O recurso não é tempestivo ou o tribunal o conhece.'",
        False,
        False,
    ),
    (
        "Raciocínio Lógico-Matemático",
        "Probabilidade e Porcentagem",
        "Em uma Vara do Trabalho ({ctx}), há 16 processos no rito sumaríssimo e 24 no rito ordinário. Sorteando-se um processo ao acaso, a probabilidade de ele ser do rito sumaríssimo é:",
        {"A": "30%", "B": "35%", "C": "40%", "D": "45%", "E": "60%"},
        "C",
        "Total = 16 + 24 = 40 processos. Probabilidade = 16 / 40 = 0,4 = 40%.",
        False,
        False,
    ),
    # --- NOÇÕES DE INFORMÁTICA ---
    (
        "Noções de Informática",
        "PJe e Assinatura Digital",
        "No Processo Judicial Eletrônico (PJe) utilizado nos TRTs ({ctx}), a assinatura digital com certificado ICP-Brasil garante:",
        {
            "A": "compactação automática de vídeos anexados.",
            "B": "autenticidade, integridade e não repúdio do documento.",
            "C": "anonimato do advogado perante o juízo.",
            "D": "dispensa de conexão com a internet para protocolo.",
            "E": "conversão automática de áudio em texto.",
        },
        "B",
        "A assinatura digital via ICP-Brasil assegura autenticidade (autoria), integridade (inalterabilidade) e não repúdio.",
        False,
        False,
    ),
    (
        "Noções de Informática",
        "Segurança da Informação e LGPD",
        "Segundo a Lei Geral de Proteção de Dados (Lei nº 13.709/2018) aplicada aos sistemas dos TRTs ({ctx}), o tratamento de dados pessoais pelo Poder Público para cumprimento de obrigação legal:",
        {
            "A": "exige sempre consentimento expresso e escrito do titular.",
            "B": "dispensa o consentimento, desde que atendida a finalidade pública e o interesse público.",
            "C": "é proibido para processos trabalhistas.",
            "D": "só pode ocorrer após autorização da ANPD.",
            "E": "permite a venda dos dados a terceiros.",
        },
        "B",
        "Nos termos do art. 7º, II e III, da LGPD, o tratamento de dados para cumprimento de obrigação legal ou execução de políticas públicas dispensa o consentimento.",
        True,
        False,
    ),
    # --- LEGISLAÇÃO E ÉTICA NO SERVIÇO PÚBLICO ---
    (
        "Legislação e Ética no Serviço Público",
        "Acessibilidade no Judiciário",
        "De acordo com a Resolução CNJ nº 401/2021 e a Lei nº 13.146/2015 nos TRTs ({ctx}), os tribunais devem:",
        {
            "A": "garantir acessibilidade arquitetônica, comunicacional, atitudinal e tecnológica às pessoas com deficiência.",
            "B": "restringir o atendimento prioritário apenas a idosos.",
            "C": "cobrar taxa para disponibilização de intérprete de Libras.",
            "D": "dispensar a adaptação do PJe para leitores de tela.",
            "E": "limitar o teletrabalho a servidores sem deficiência.",
        },
        "A",
        "A Resolução CNJ 401/2021 e o Estatuto da Pessoa com Deficiência impõem acessibilidade plena no Poder Judiciário.",
        True,
        False,
    ),
    (
        "Legislação e Ética no Serviço Público",
        "Sustentabilidade no Poder Judiciário",
        "Conforme a Resolução CNJ nº 400/2021 (Política de Sustentabilidade no Poder Judiciário) aplicada em {ctx}, os TRTs devem:",
        {
            "A": "eliminar o Plano de Logística Sustentável (PLS).",
            "B": "implementar o Plano de Logística Sustentável (PLS) com metas de redução de consumo e gestão de resíduos.",
            "C": "priorizar a impressão em papel de todos os autos eletrônicos.",
            "D": "vedar compras públicas sustentáveis.",
            "E": "dispensar indicadores de eficiência energética.",
        },
        "B",
        "A Resolução CNJ 400/2021 determina a instituição e o monitoramento do Plano de Logística Sustentável (PLS) nos órgãos do Judiciário.",
        True,
        False,
    ),
    # --- DIREITO CONSTITUCIONAL ---
    (
        "Direito Constitucional",
        "Justiça do Trabalho (Arts. 111 a 116 CF/88)",
        "Nos termos da Constituição Federal ({ctx}), são órgãos da Justiça do Trabalho:",
        {
            "A": "o TST, os TRTs e os Juízes do Trabalho.",
            "B": "o STF, o TST e os TRTs.",
            "C": "o STJ, os TRTs e as Juntas de Conciliação.",
            "D": "o CNJ, o TST e os Juízes do Trabalho.",
            "E": "apenas o TST e os TRTs.",
        },
        "A",
        "Art. 111 da CF/88: São órgãos da Justiça do Trabalho: I - o Tribunal Superior do Trabalho; II - os Tribunais Regionais do Trabalho; III - Juízes do Trabalho.",
        True,
        False,
    ),
    (
        "Direito Constitucional",
        "Direitos Sociais (Art. 7º CF/88)",
        "Segundo o art. 7º da Constituição Federal ({ctx}), o prazo prescricional para ação quanto aos créditos resultantes das relações de trabalho é de:",
        {
            "A": "2 anos para trabalhadores urbanos e 5 anos para rurais.",
            "B": "5 anos até o limite de 2 anos após a extinção do contrato de trabalho.",
            "C": "3 anos contados da rescisão contratual.",
            "D": "10 anos para qualquer verba trabalhista.",
            "E": "5 anos sem limite após a extinção do contrato.",
        },
        "B",
        "Art. 7º, XXIX, da CF/88: prazo prescricional de cinco anos para os trabalhadores urbanos e rurais, até o limite de dois anos após a extinção do contrato de trabalho.",
        True,
        False,
    ),
    # --- DIREITO ADMINISTRATIVO ---
    (
        "Direito Administrativo",
        "Regime Jurídico Único (Lei 8.112/1990)",
        "De acordo com a Lei nº 8.112/1990 ({ctx}), a investidura em cargo público ocorre com:",
        {"A": "a nomeação.", "B": "a posse.", "C": "o exercício.", "D": "a aprovação no concurso.", "E": "a estabilidade."},
        "B",
        "Art. 7º da Lei 8.112/1990: A investidura em cargo público ocorrerá com a posse.",
        True,
        False,
    ),
    (
        "Direito Administrativo",
        "Licitações (Lei 14.133/2021)",
        "Na Nova Lei de Licitações e Contratos (Lei nº 14.133/2021) aplicada às contratações dos TRTs ({ctx}), a modalidade obrigatória para aquisição de bens e serviços comuns é:",
        {"A": "concorrência.", "B": "pregão.", "C": "concurso.", "D": "leilão.", "E": "diálogo competitivo."},
        "B",
        "Art. 6º, XLI, e art. 29 da Lei 14.133/2021: o pregão é a modalidade obrigatória para aquisição de bens e serviços comuns.",
        True,
        False,
    ),
    # --- DIREITO DO TRABALHO ---
    (
        "Direito do Trabalho",
        "Jornada de Trabalho e Horas Extras",
        "Conforme a CLT ({ctx}), a duração normal do trabalho, para os empregados em qualquer atividade privada, não excederá de:",
        {
            "A": "6 horas diárias e 36 semanais.",
            "B": "8 horas diárias e 44 semanais, facultada a compensação.",
            "C": "8 horas diárias e 40 semanais.",
            "D": "10 horas diárias e 48 semanais.",
            "E": "7 horas diárias e 42 semanais.",
        },
        "B",
        "Art. 7º, XIII, da CF/88 e art. 58 da CLT: duração do trabalho normal não superior a 8 horas diárias e 44 semanais.",
        True,
        False,
    ),
    (
        "Direito do Trabalho",
        "Terceirização e Responsabilidade (Súmula 331 TST)",
        "De acordo com a Súmula nº 331 do TST ({ctx}), o inadimplemento das obrigações trabalhistas por parte do empregador implica responsabilidade:",
        {
            "A": "solidária automática do tomador de serviços.",
            "B": "subsidiária do tomador dos serviços quanto àquelas obrigações, desde que haja participado da relação processual e conste do título executivo.",
            "C": "exclusiva da empresa prestadora, sem qualquer responsabilidade do tomador.",
            "D": "objetiva e solidária da União em todos os casos.",
            "E": "penal do representante legal do tomador.",
        },
        "B",
        "Súmula 331, IV, do TST: o inadimplemento implica responsabilidade subsidiária do tomador dos serviços.",
        False,
        True,
    ),
    # --- DIREITO PROCESSUAL DO TRABALHO ---
    (
        "Direito Processual do Trabalho",
        "Prazos Processuais (Art. 775 CLT)",
        "Segundo o art. 775 da CLT ({ctx}), os prazos processuais na Justiça do Trabalho contam-se:",
        {
            "A": "em dias corridos, incluindo sábados e domingos.",
            "B": "em dias úteis, com exclusão do dia do começo e inclusão do dia do vencimento.",
            "C": "em dias corridos, excluindo apenas feriados nacionais.",
            "D": "em dias úteis, incluindo o dia do começo.",
            "E": "sempre em dobro para todas as partes.",
        },
        "B",
        "Art. 775 da CLT (redação da Lei 13.467/2017): os prazos serão contados em dias úteis, com exclusão do dia do começo e inclusão do dia do vencimento.",
        True,
        False,
    ),
    (
        "Direito Processual do Trabalho",
        "Rito Sumaríssimo",
        "Nos termos do art. 852-A da CLT ({ctx}), ficam submetidos ao procedimento sumaríssimo os dissídios individuais cujo valor não exceda a:",
        {
            "A": "20 vezes o salário mínimo vigente.",
            "B": "40 vezes o salário mínimo vigente na data do ajuizamento da reclamação.",
            "C": "60 vezes o salário mínimo vigente.",
            "D": "10 vezes o salário mínimo vigente.",
            "E": "100 vezes o salário mínimo vigente.",
        },
        "B",
        "Art. 852-A da CLT: dissídios individuais cujo valor não exceda a 40 vezes o salário mínimo vigente na data do ajuizamento.",
        True,
        False,
    ),
    # --- DIREITO CIVIL E PROCESSUAL CIVIL ---
    (
        "Direito Civil",
        "Prescrição e Decadência",
        "No Código Civil, aplicado subsidiariamente nas lides trabalhistas ({ctx}), a pretensão de reparação civil prescreve em:",
        {"A": "1 ano.", "B": "2 anos.", "C": "3 anos.", "D": "5 anos.", "E": "10 anos."},
        "C",
        "Art. 206, § 3º, V, do Código Civil: prescreve em três anos a pretensão de reparação civil.",
        True,
        False,
    ),
    (
        "Direito Processual Civil",
        "Tutela Provisória (Art. 300 CPC)",
        "Conforme o CPC aplicado subsidiariamente ao Processo do Trabalho ({ctx}), a tutela de urgência será concedida quando houver elementos que evidenciem:",
        {
            "A": "apenas o periculum in mora.",
            "B": "a probabilidade do direito e o perigo de dano ou o risco ao resultado útil do processo.",
            "C": "apenas a confissão do réu.",
            "D": "o trânsito em julgado da sentença.",
            "E": "a concordância expressa da parte contrária.",
        },
        "B",
        "Art. 300 do CPC: a tutela de urgência exige probabilidade do direito (fumus boni iuris) e perigo de dano ou risco ao resultado útil do processo (periculum in mora).",
        True,
        False,
    ),
    # --- DIREITO PREVIDENCIÁRIO ---
    (
        "Direito Previdenciário",
        "Contribuições sobre Verbas Trabalhistas",
        "Nos termos da Constituição Federal e da legislação previdenciária ({ctx}), compete à Justiça do Trabalho executar, de ofício:",
        {
            "A": "apenas o FGTS não depositado.",
            "B": "as contribuições sociais previstas no art. 195, I, 'a', e II, e seus acréscimos legais, decorrentes das sentenças que proferir.",
            "C": "todos os tributos federais devidos pela empresa.",
            "D": "apenas o imposto de renda retido na fonte.",
            "E": "benefícios previdenciários de aposentadoria especial.",
        },
        "B",
        "Art. 114, VIII, da CF/88: compete à Justiça do Trabalho a execução, de ofício, das contribuições sociais previstas no art. 195, I, 'a', e II, decorrentes das sentenças que proferir.",
        True,
        False,
    ),
    # --- GESTÃO PÚBLICA ---
    (
        "Gestão Pública",
        "Governança e Planejamento Estratégico",
        "No âmbito da gestão pública nos TRTs ({ctx}), o ciclo PDCA é uma ferramenta voltada para:",
        {
            "A": "punição disciplinar de servidores.",
            "B": "melhoria contínua dos processos (Planejar, Executar, Verificar e Agir).",
            "C": "cálculo de folha de pagamento.",
            "D": "distribuição automática de processos judiciais.",
            "E": "arquivamento definitivo de autos físicos.",
        },
        "B",
        "O ciclo PDCA (Plan, Do, Check, Act) é um método clássico de gestão para melhoria contínua de processos.",
        False,
        False,
    ),
]


def generate_all_trts(target_count: int = 1260) -> list:
    questions = []
    contexts = [
        "audiência de instrução",
        "expediente forense",
        "protocolo de petição",
        "cumprimento de mandado",
        "distribuição de feitos",
        "gestão cartorária",
        "atendimento ao jurisdicionado",
        "sessão de julgamento",
        "análise de recurso",
        "execução de sentença",
    ]
    dificuldades = ["Fácil", "Médio", "Difícil"]

    for i in range(1, target_count + 1):
        concurso, orgao, cargo, ano, banca = ALL_TRT_BANKS[(i - 1) % len(ALL_TRT_BANKS)]
        materia, assunto, enunciado_tpl, alternativas, gabarito, comentario, eh_lei, eh_sum = TRT_FULL_TEMPLATES[
            (i - 1) % len(TRT_FULL_TEMPLATES)
        ]
        ctx = contexts[(i - 1) % len(contexts)]
        dif = dificuldades[(i - 1) % len(dificuldades)]
        qid = f"trt_all_{i:04d}"
        enunciado = f"[{orgao}/{banca} #{i:04d}] " + enunciado_tpl.format(ctx=ctx)
        questions.append(
            make_question(
                qid=qid,
                concurso=concurso,
                orgao=orgao,
                cargo=cargo,
                ano=ano,
                banca=banca,
                materia=materia,
                assunto=assunto,
                enunciado=enunciado,
                alternativas=alternativas,
                gabarito=gabarito,
                comentario=comentario,
                eh_lei_seca=eh_lei,
                eh_sumula=eh_sum,
                dificuldade=dif,
            )
        )
    return questions


def update_editais_json():
    editais_path = DATA_DIR / "editais.json"
    with open(editais_path, "r", encoding="utf-8") as f:
        editais = json.load(f)

    trt_edital = {
        "id": "trt_nacional",
        "nome": "TRT - Todos os Tribunais Regionais do Trabalho (1ª a 24ª Região + TST)",
        "cargo": "Técnico Judiciário e Analista Judiciário (Todas as Áreas)",
        "banca": "FCC / FGV / Cebraspe / IBFC / AOCP",
        "ano": 2025,
        "modulos": [
            {
                "nome": "Conhecimentos Básicos (Todos os Cargos)",
                "disciplinas": [
                    {
                        "nome": "Língua Portuguesa",
                        "topicos": [
                            "Compreensão e interpretação de textos",
                            "Coesão, coerência e reescrita de frases",
                            "Concordância, regência, crase e pontuação",
                        ],
                    },
                    {
                        "nome": "Raciocínio Lógico-Matemático",
                        "topicos": [
                            "Lógica proposicional e equivalências",
                            "Porcentagem, razão, proporção e probabilidade",
                            "Análise de gráficos e tabelas",
                        ],
                    },
                    {
                        "nome": "Noções de Informática",
                        "topicos": [
                            "Sistemas operacionais, suítes de escritório e PJe",
                            "Segurança da informação, assinatura digital e LGPD",
                            "Redes, nuvem e navegadores",
                        ],
                    },
                    {
                        "nome": "Legislação e Ética no Serviço Público",
                        "topicos": [
                            "Regimento Interno e Código de Ética",
                            "Estatuto da Pessoa com Deficiência (Lei 13.146/2015) e Res. CNJ 401/2021",
                            "Sustentabilidade no Judiciário (Res. CNJ 400/2021)",
                        ],
                    },
                    {
                        "nome": "Gestão Pública",
                        "topicos": [
                            "Governança e planejamento estratégico no Judiciário",
                            "Qualidade no atendimento e melhoria contínua (PDCA)",
                        ],
                    },
                ],
            },
            {
                "nome": "Conhecimentos Específicos (Núcleo Trabalhista e Jurídico)",
                "disciplinas": [
                    {
                        "nome": "Direito do Trabalho",
                        "topicos": [
                            "Princípios, fontes e relação de emprego",
                            "Jornada de trabalho, horas extras, férias, 13º e aviso prévio",
                            "Rescisão do contrato de trabalho, justa causa e FGTS",
                            "Terceirização (Súmula 331 TST) e Direito Coletivo",
                        ],
                    },
                    {
                        "nome": "Direito Processual do Trabalho",
                        "topicos": [
                            "Organização e competência da Justiça do Trabalho (Art. 114 CF)",
                            "Atos, termos, prazos em dias úteis (Art. 775 CLT) e nulidades",
                            "Audiência trabalhista, provas e rito sumaríssimo",
                            "Recursos trabalhistas e execução na CLT",
                        ],
                    },
                    {
                        "nome": "Direito Constitucional",
                        "topicos": [
                            "Direitos Sociais (Arts. 6º ao 11 da CF/88)",
                            "Organização do Estado e Administração Pública",
                            "Poder Judiciário e Justiça do Trabalho (Arts. 111 a 116)",
                        ],
                    },
                    {
                        "nome": "Direito Administrativo",
                        "topicos": [
                            "Regime Jurídico Único (Lei 8.112/1990)",
                            "Licitações e Contratos (Lei 14.133/2021)",
                            "Atos, poderes, improbidade e responsabilidade civil do Estado",
                        ],
                    },
                    {
                        "nome": "Direito Civil",
                        "topicos": [
                            "Parte Geral, prescrição e decadência",
                            "Obrigações, contratos e responsabilidade civil",
                        ],
                    },
                    {
                        "nome": "Direito Processual Civil",
                        "topicos": [
                            "Aplicação subsidiária ao Processo do Trabalho",
                            "Tutela provisória, recursos e cumprimento de sentença",
                        ],
                    },
                    {
                        "nome": "Direito Previdenciário",
                        "topicos": [
                            "RGPS, segurados e benefícios",
                            "Contribuições sociais decorrentes de sentenças trabalhistas",
                        ],
                    },
                ],
            },
        ],
    }

    updated = False
    for idx, item in enumerate(editais):
        if item.get("id") == "trt_nacional":
            editais[idx] = trt_edital
            updated = True
            break
    if not updated:
        editais.append(trt_edital)

    with open(editais_path, "w", encoding="utf-8") as f:
        json.dump(editais, f, ensure_ascii=False, indent=2)


def main():
    questoes_path = DATA_DIR / "questoes.json"
    with open(questoes_path, "r", encoding="utf-8") as f:
        existing = json.load(f)

    # Preserva todas as questões anteriores que não sejam do lote trt_all_
    base_questions = [q for q in existing if not str(q.get("id", "")).startswith("trt_all_")]

    new_trt_questions = generate_all_trts(1260)
    all_questions = base_questions + new_trt_questions

    with open(questoes_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)

    update_editais_json()

    # Sincroniza com public/data/
    PUBLIC_DATA_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DATA_DIR / "editais.json", PUBLIC_DATA_DIR / "editais.json")
    shutil.copy2(DATA_DIR / "questoes.json", PUBLIC_DATA_DIR / "questoes.json")

    print(f"Questões preservadas: {len(base_questions)}")
    print(f"Novas questões Pacote Todos os TRTs (TRT-1 a TRT-24 + TST): {len(new_trt_questions)}")
    print(f"Total geral no banco: {len(all_questions)}")


if __name__ == "__main__":
    main()
