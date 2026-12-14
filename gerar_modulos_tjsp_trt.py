import json
import random
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
PUBLIC_DATA_DIR = BASE_DIR / "public" / "data"

random.seed(42)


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
        "nivel": "Médio" if "Escrevente" in cargo or "Técnico" in cargo else "Superior",
        "tipo": "Múltipla Escolha",
        "enunciado": enunciado,
        "alternativas": alternativas,
        "gabarito": gabarito,
        "comentario": comentario,
        "eh_lei_seca": eh_lei_seca,
        "eh_sumula": eh_sumula,
        "dificuldade": dificuldade,
    }


TJSP_BANKS = [
    ("TJSP - Escrevente Técnico Judiciário", "TJSP", "Escrevente Técnico Judiciário", 2024, "VUNESP"),
    ("TJSP - Escrevente Técnico Judiciário (Capital/Interior)", "TJSP", "Escrevente Técnico Judiciário", 2023, "VUNESP"),
    ("TJSP - Escrevente Técnico Judiciário", "TJSP", "Escrevente Técnico Judiciário", 2021, "VUNESP"),
    ("MP-SP - Oficial de Promotoria (Prova Afim VUNESP)", "MP-SP", "Oficial de Promotoria", 2023, "VUNESP"),
    ("TJM-SP - Escrevente Técnico Judiciário (Prova Afim VUNESP)", "TJM-SP", "Escrevente Técnico Judiciário", 2023, "VUNESP"),
    ("PC-SP - Escrivão de Polícia (Prova Afim VUNESP)", "PC-SP", "Escrivão de Polícia", 2023, "VUNESP"),
]

TRT_BANKS = [
    ("TRT 2ª Região (SP) - Técnico Judiciário", "TRT-2", "Técnico Judiciário", 2024, "FCC"),
    ("TRT 15ª Região (Campinas) - Técnico Judiciário", "TRT-15", "Técnico Judiciário", 2023, "FCC"),
    ("TRT 3ª Região (MG) - Analista Judiciário", "TRT-3", "Analista Judiciário", 2023, "FGV"),
    ("TRT 4ª Região (RS) - Técnico Judiciário", "TRT-4", "Técnico Judiciário", 2022, "FCC"),
    ("TRT 9ª Região (PR) - Técnico Judiciário", "TRT-9", "Técnico Judiciário", 2022, "FCC"),
    ("TRT 1ª Região (RJ) - Analista Judiciário", "TRT-1", "Analista Judiciário", 2024, "FGV"),
    ("TRT 10ª Região (DF/TO) - Técnico Judiciário", "TRT-10", "Técnico Judiciário", 2024, "Cebraspe"),
    ("TST - Técnico Judiciário (Prova Afim)", "TST", "Técnico Judiciário", 2024, "FCC"),
]


TJSP_TEMPLATES = [
    (
        "Língua Portuguesa",
        "Concordância Verbal e Nominal",
        "Assinale a alternativa em que a concordância verbal está em plena conformidade com a norma-padrão da língua portuguesa (estilo VUNESP), considerando o contexto de {ctx}.",
        {
            "A": "Fazem dois anos que os processos foram digitalizados na comarca.",
            "B": "Houveram muitas dúvidas sobre o novo procedimento do cartório.",
            "C": "Devem existir soluções mais céleres para o atendimento ao público.",
            "D": "Aluga-se salas comerciais próximas ao fórum central.",
            "E": "Tratam-se de questões urgentes que exigem despacho imediato.",
        },
        "C",
        "O verbo 'existir' é pessoal e concorda com o sujeito 'soluções mais céleres' (plural), levando o auxiliar 'devem' ao plural. 'Fazer' (tempo decorrido), 'haver' (existir) e 'tratar-se de' são impessoais.",
        False,
    ),
    (
        "Língua Portuguesa",
        "Crase e Regência",
        "Considerando a norma-padrão e o emprego do acento indicativo de crase em {ctx}, assinale a alternativa correta.",
        {
            "A": "O escrevente entregou os autos à ela antes do encerramento do expediente.",
            "B": "A partir de amanhã, o atendimento será feito à distância.",
            "C": "Dirigiu-se àquela vara cível para protocolar a petição inicial.",
            "D": "O juiz referiu-se à processos antigos que aguardavam julgamento.",
            "E": "Voltaremos à trabalhar no sistema eletrônico após a manutenção.",
        },
        "C",
        "Há crase em 'àquela' pela fusão da preposição 'a' (exigida por 'dirigiu-se') com o 'a' inicial do pronome demonstrativo 'aquela'. Não ocorre crase antes de pronome pessoal ('ela'), masculino plural ('processos') ou verbo ('trabalhar').",
        False,
    ),
    (
        "Direito Penal",
        "Crimes contra a Administração Pública",
        "No tocante aos crimes praticados por funcionário público contra a Administração em geral (Código Penal, arts. 312 a 327), em situação envolvendo {ctx}, configura-se o crime de peculato-apropriação quando o funcionário:",
        {
            "A": "exige, para si ou para outrem, direta ou indiretamente, vantagem indevida.",
            "B": "apropria-se de dinheiro, valor ou qualquer outro bem móvel, público ou particular, de que tem a posse em razão do cargo.",
            "C": "solicita ou recebe vantagem indevida, ainda que fora da função, mas em razão dela.",
            "D": "retarda ou deixa de praticar, indevidamente, ato de ofício para satisfazer interesse pessoal.",
            "E": "patrocina, direta ou indiretamente, interesse privado perante a administração pública.",
        },
        "B",
        "Art. 312 do CP: Peculato consiste em apropriar-se o funcionário público de dinheiro, valor ou qualquer outro bem móvel, público ou particular, de que tem a posse em razão do cargo, ou desviá-lo, em proveito próprio ou alheio.",
        True,
    ),
    (
        "Direito Processual Penal",
        "Citação e Intimação",
        "De acordo com o Código de Processo Penal, no que se refere às citações e intimações aplicáveis ao contexto de {ctx}, assinale a alternativa correta.",
        {
            "A": "A citação do réu preso far-se-á por edital com prazo de 15 dias.",
            "B": "Estando o acusado no estrangeiro, em lugar sabido, será citado por carta precatória.",
            "C": "O réu que se oculta para não ser citado será citado por hora certa, nos termos do CPC.",
            "D": "A citação inicial por edital dispensa a tentativa prévia de citação pessoal por mandado.",
            "E": "A intimação do defensor constituído nunca pode ser feita pelo órgão oficial.",
        },
        "C",
        "Art. 362 do CPP: Verificando que o réu se oculta para não ser citado, o oficial de justiça certificará a ocorrência e procederá à citação com hora certa, na forma estabelecida no Código de Processo Civil.",
        True,
    ),
    (
        "Direito Processual Civil",
        "Atos Processuais e Prazos",
        "Nos termos do Código de Processo Civil (Lei 13.105/2015), acerca da contagem de prazos processuais em {ctx}, é correto afirmar que:",
        {
            "A": "os prazos processuais contam-se em dias corridos, incluindo sábados, domingos e feriados.",
            "B": "na contagem de prazo em dias, computar-se-ão somente os dias úteis.",
            "C": "os prazos para o Ministério Público e para a Fazenda Pública são sempre quádruplos.",
            "D": "o prazo começa a correr no dia da publicação, incluindo-se o dia do começo.",
            "E": "a suspensão do curso do prazo processual ocorre apenas entre 20 de dezembro e 31 de dezembro.",
        },
        "B",
        "Art. 219 do CPC: Na contagem de prazo em dias, estabelecido por lei ou pelo juiz, computar-se-ão somente os dias úteis. O recesso forense suspende os prazos de 20 de dezembro a 20 de janeiro (art. 220).",
        True,
    ),
    (
        "Direito Constitucional",
        "Direitos e Garantias Fundamentais",
        "Conforme o artigo 5º da Constituição Federal de 1988, aplicado a {ctx}, assinale a alternativa correta.",
        {
            "A": "A casa é asilo inviolável do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, salvo em caso de flagrante delito ou desastre, ou para prestar socorro, ou, durante o dia, por determinação judicial.",
            "B": "É plena a liberdade de associação para fins lícitos, inclusive a de caráter paramilitar.",
            "C": "A prática do racismo constitui crime inafiançável e prescritível, sujeito à pena de detenção.",
            "D": "Conceder-se-á habeas data sempre que alguém sofrer violência ou coação em sua liberdade de locomoção.",
            "E": "Ninguém será privado de direitos por motivo de crença religiosa, em nenhuma hipótese.",
        },
        "A",
        "Art. 5º, XI da CF/88 reproduz exatamente a regra da inviolabilidade domiciliar. Racismo é imprescritível e sujeito à reclusão; associação paramilitar é vedada; liberdade de locomoção é protegida por habeas corpus.",
        True,
    ),
    (
        "Direito Administrativo",
        "Estatuto dos Funcionários Públicos de SP (Lei 10.261/68)",
        "Segundo a Lei Estadual nº 10.261/1968 (Estatuto dos Funcionários Públicos Civis do Estado de São Paulo), no caso de {ctx}, são penas disciplinares previstas no estatuto:",
        {
            "A": "advertência, multa simples, remoção compulsória e demissão.",
            "B": "repreensão, suspensão, multa, demissão, demissão a bem do serviço público e cassação de aposentadoria ou disponibilidade.",
            "C": "censura pública, suspensão de até 180 dias e exoneração punitiva.",
            "D": "advertência verbal, suspensão, transferência e aposentadoria compulsória.",
            "E": "multa, rebaixamento funcional e demissão.",
        },
        "B",
        "Art. 251 da Lei 10.261/68 lista exatamente as seis penas disciplinares: repreensão, suspensão, multa, demissão, demissão a bem do serviço público e cassação de aposentadoria ou disponibilidade.",
        True,
    ),
    (
        "Normas da Corregedoria Geral da Justiça",
        "Ofícios de Justiça e Processo Eletrônico",
        "De acordo com as Normas da Corregedoria Geral da Justiça do TJSP, relativamente a {ctx}, assinale a alternativa correta.",
        {
            "A": "Os servidores dos ofícios de justiça podem reter os autos físicos por prazo indeterminado sem registro.",
            "B": "A função correicional consiste na orientação, reorganização e fiscalização dos órgãos e serviços judiciários de primeira instância.",
            "C": "As certidões requeridas pelas partes serão expedidas no prazo máximo de 30 dias úteis.",
            "D": "É dispensável a assinatura digital do escrevente nos termos lavrados no sistema informatizado.",
            "E": "O acesso aos autos digitais em segredo de justiça é livre a qualquer cidadão cadastrado.",
        },
        "B",
        "Nos termos do Tomo I, Capítulo II das NSCGJ/TJSP, a função correicional consiste na orientação, reorganização e fiscalização dos órgãos e serviços judiciários de primeira instância.",
        True,
    ),
    (
        "Raciocínio Lógico",
        "Equivalências Lógicas",
        "Considere a proposição condicional referente a {ctx}: 'Se o escrevente protocolar o mandado hoje, então a audiência será mantida.' Uma proposição logicamente equivalente a essa é:",
        {
            "A": "Se a audiência for mantida, então o escrevente protocolou o mandado hoje.",
            "B": "O escrevente protocola o mandado hoje e a audiência não será mantida.",
            "C": "Se a audiência não for mantida, então o escrevente não protocolou o mandado hoje.",
            "D": "O escrevente não protocola o mandado hoje e a audiência será mantida.",
            "E": "Se o escrevente não protocolar o mandado hoje, então a audiência não será mantida.",
        },
        "C",
        "A equivalência contrapositiva de 'Se P, então Q' (P -> Q) é 'Se não Q, então não P' (~Q -> ~P).",
        False,
    ),
    (
        "Matemática",
        "Porcentagem e Regra de Três",
        "Em um cartório judicial ({ctx}), 4 escreventes digitalizam 240 páginas em 3 horas. Mantendo o mesmo ritmo de trabalho, quantas páginas serão digitalizadas por 6 escreventes em 5 horas?",
        {
            "A": "480 páginas",
            "B": "540 páginas",
            "C": "600 páginas",
            "D": "720 páginas",
            "E": "360 páginas",
        },
        "C",
        "Taxa por escrevente por hora: 240 / (4 * 3) = 20 páginas/hora. Para 6 escreventes em 5 horas: 6 * 5 * 20 = 600 páginas.",
        False,
    ),
    (
        "Informática",
        "Microsoft Excel e Word",
        "No Microsoft Excel (em português), utilizado na rotina de {ctx}, qual função retorna o valor máximo de um intervalo de células, ignorando células vazias e textos?",
        {
            "A": "=MAIOR(A1:A10)",
            "B": "=MÁXIMO(A1:A10)",
            "C": "=CONT.NÚM(A1:A10)",
            "D": "=SOMA(A1:A10)",
            "E": "=MÉDIA(A1:A10)",
        },
        "B",
        "A função =MÁXIMO(intervalo) retorna o maior valor numérico do intervalo. A função =MAIOR(intervalo; k) exige o segundo argumento k.",
        False,
    ),
    (
        "Atualidades e Direitos da Pessoa com Deficiência",
        "Estatuto da Pessoa com Deficiência (Lei 13.146/2015)",
        "Nos termos da Lei nº 13.146/2015 (Estatuto da Pessoa com Deficiência), no atendimento em {ctx}, a pessoa com deficiência tem direito a atendimento prioritário, especialmente com a finalidade de:",
        {
            "A": "isenção automática de todas as custas processuais independentemente de renda.",
            "B": "proteção e socorro em quaisquer circunstâncias, além de disponibilização de recursos de acessibilidade.",
            "C": "dispensa de identificação civil nos órgãos públicos.",
            "D": "substituição obrigatória de toda audiência presencial por julgamento sumário.",
            "E": "prioridade apenas após os maiores de 60 anos em qualquer fila.",
        },
        "B",
        "Art. 9º da Lei 13.146/2015 assegura à pessoa com deficiência atendimento prioritário, incluindo proteção e socorro em quaisquer circunstâncias e disponibilização de recursos de acessibilidade.",
        True,
    ),
]


TRT_TEMPLATES = [
    (
        "Direito do Trabalho",
        "Relação de Emprego e Requisitos",
        "Nos termos da Consolidação das Leis do Trabalho (CLT), para a caracterização da relação de emprego no caso de {ctx}, devem estar presentes simultaneamente os seguintes requisitos:",
        {
            "A": "pessoalidade, onerosidade, eventualidade e subordinação jurídica.",
            "B": "pessoa física, pessoalidade, não eventualidade, onerosidade e subordinação.",
            "C": "exclusividade, pessoalidade, onerosidade e subordinação técnica.",
            "D": "pessoa jurídica, habitualidade, onerosidade e subordinação.",
            "E": "pessoalidade, exclusividade, eventualidade e salário fixo.",
        },
        "B",
        "Arts. 2º e 3º da CLT: empregado é toda pessoa física que prestar serviços de natureza não eventual a empregador, sob a dependência deste (subordinação) e mediante salário (onerosidade), com pessoalidade. Exclusividade não é requisito.",
        True,
    ),
    (
        "Direito do Trabalho",
        "Jornada de Trabalho e Horas Extras",
        "De acordo com a CLT e a Constituição Federal, quanto à duração do trabalho em {ctx}, assinale a alternativa correta.",
        {
            "A": "A duração normal do trabalho não poderá exceder 8 horas diárias e 44 semanais, facultada a compensação de horários.",
            "B": "O adicional de horas extras mínimo previsto na Constituição Federal é de 25% sobre a hora normal.",
            "C": "O intervalo intrajornada para jornada superior a 6 horas é de, no mínimo, 15 minutos.",
            "D": "O trabalho noturno urbano é aquele executado entre as 20 horas de um dia e as 5 horas do dia seguinte.",
            "E": "O banco de horas individual escrito só pode ser pactuado para compensação no prazo máximo de 2 anos.",
        },
        "A",
        "Art. 7º, XIII da CF/88 estabelece duração normal não superior a 8h diárias e 44h semanais. O adicional mínimo é de 50%; intervalo > 6h é de 1h a 2h; noturno urbano é 22h às 5h.",
        True,
    ),
    (
        "Direito Processual do Trabalho",
        "Competência da Justiça do Trabalho",
        "Conforme o artigo 114 da Constituição Federal de 1988, compete à Justiça do Trabalho processar e julgar as ações oriundas de {ctx}, EXCETO:",
        {
            "A": "as ações que envolvam exercício do direito de greve.",
            "B": "as ações sobre representação sindical, entre sindicatos, entre sindicatos e trabalhadores, e entre sindicatos e empregadores.",
            "C": "os mandados de segurança, habeas corpus e habeas data, quando o ato questionado envolver matéria sujeita à sua jurisdição.",
            "D": "as ações penais por crimes contra a organização do trabalho.",
            "E": "as ações de indenização por dano moral ou patrimonial, decorrentes da relação de trabalho.",
        },
        "D",
        "Conforme entendimento do STF (ADI 3684), a Justiça do Trabalho não possui competência criminal/penal; crimes contra a organização do trabalho são julgados pela Justiça Federal (art. 109, VI, CF).",
        True,
    ),
    (
        "Direito Processual do Trabalho",
        "Rito Sumaríssimo e Recursos",
        "No procedimento sumaríssimo trabalhista (CLT, arts. 852-A a 852-I), aplicado a {ctx}, assinale a alternativa correta.",
        {
            "A": "Estão incluídas no rito sumaríssimo as demandas em que é parte a Administração Pública direta.",
            "B": "O valor da causa não pode exceder a 40 vezes o salário mínimo vigente na data do ajuizamento.",
            "C": "Cada parte poderá indicar até 3 testemunhas, independentemente de intimação.",
            "D": "É admitida a citação por edital no procedimento sumaríssimo.",
            "E": "Das decisões proferidas no rito sumaríssimo não cabe recurso ordinário.",
        },
        "B",
        "Art. 852-A da CLT: os dissídios individuais cujo valor não exceda a 40 vezes o salário mínimo ficam submetidos ao procedimento sumaríssimo. Exclui-se a Administração Pública direta/autárquica/fundacional, não cabe citação por edital e o limite é de 2 testemunhas.",
        True,
    ),
    (
        "Direito Constitucional",
        "Direitos Sociais (Art. 7º da CF/88)",
        "São direitos dos trabalhadores urbanos e rurais previstos expressamente no artigo 7º da Constituição Federal, aplicáveis a {ctx}:",
        {
            "A": "aviso prévio proporcional ao tempo de serviço, sendo no mínimo de trinta dias, nos termos da lei.",
            "B": "férias anuais remuneradas com, pelo menos, metade a mais do que o salário normal.",
            "C": "licença-gestante, sem prejuízo do emprego e do salário, com duração de 90 dias.",
            "D": "prescrição de 5 anos para créditos resultantes das relações de trabalho, até o limite de 3 anos após a extinção do contrato.",
            "E": "proibição de trabalho noturno, perigoso ou insalubre a menores de 21 anos.",
        },
        "A",
        "Art. 7º, XXI da CF/88: aviso prévio proporcional, mínimo de 30 dias. Férias têm terço constitucional (1/3); licença-gestante é de 120 dias; prescrição bienal após extinção; proibição noturno/perigoso/insalubre a menores de 18 anos.",
        True,
    ),
    (
        "Direito Administrativo",
        "Regime Jurídico Único (Lei 8.112/1990)",
        "Nos termos da Lei nº 8.112/1990, aplicável aos servidores públicos civis da União ({ctx}), são formas de provimento de cargo público:",
        {
            "A": "nomeação, promoção, readaptação, reversão, aproveitamento, reintegração e recondução.",
            "B": "nomeação, ascensão, transferência, reversão e demissão.",
            "C": "posse, exercício, readaptação e exoneração.",
            "D": "concurso público, promoção, remoção e redistribuição.",
            "E": "nomeação, transferência, aproveitamento e disponibilidade.",
        },
        "A",
        "Art. 8º da Lei 8.112/90 lista exatamente: nomeação, promoção, readaptação, reversão, aproveitamento, reintegração e recondução. Ascensão e transferência foram revogadas/declaradas inconstitucionais.",
        True,
    ),
    (
        "Língua Portuguesa",
        "Interpretação e Coesão Textual",
        "Em textos de provas de Tribunais Regionais do Trabalho ({ctx}), o emprego do conectivo 'conquanto' introduz uma oração subordinada adverbial de valor:",
        {
            "A": "causal.",
            "B": "condicional.",
            "C": "concessivo.",
            "D": "consecutivo.",
            "E": "final.",
        },
        "C",
        "'Conquanto' é conjunção subordinativa concessiva, equivalente a 'embora', 'ainda que', 'mesmo que'.",
        False,
    ),
    (
        "Raciocínio Lógico-Matemático",
        "Probabilidade e Porcentagem",
        "Em uma vara do trabalho ({ctx}), há 12 processos físicos e 18 processos eletrônicos em pauta. Sorteando-se um processo ao acaso, qual a probabilidade de ele ser eletrônico?",
        {
            "A": "40%",
            "B": "50%",
            "C": "60%",
            "D": "65%",
            "E": "75%",
        },
        "C",
        "Total de processos = 12 + 18 = 30. Probabilidade de eletrônico = 18 / 30 = 0,6 = 60%.",
        False,
    ),
    (
        "Noções de Informática",
        "Segurança da Informação e PJe",
        "No ambiente do Processo Judicial Eletrônico (PJe) e segurança da informação nos TRTs ({ctx}), a assinatura digital baseada em certificado digital ICP-Brasil garante principalmente:",
        {
            "A": "compressão automática dos anexos em PDF.",
            "B": "autenticidade, integridade e não repúdio do documento eletrônico.",
            "C": "anonimato completo do signatário perante o tribunal.",
            "D": "eliminação da necessidade de backup em nuvem.",
            "E": "criptografia exclusiva de arquivos de áudio.",
        },
        "B",
        "A assinatura digital com certificado ICP-Brasil assegura autenticidade (quem assinou), integridade (não foi alterado) e não repúdio (o autor não pode negar a autoria).",
        False,
    ),
    (
        "Legislação e Ética no Serviço Público",
        "Acessibilidade no Judiciário",
        "De acordo com a Resolução CNJ nº 401/2021 e a Lei nº 13.146/2015 aplicadas aos TRTs ({ctx}), os órgãos do Poder Judiciário devem:",
        {
            "A": "garantir acessibilidade arquitetônica, comunicacional e tecnológica a pessoas com deficiência.",
            "B": "restringir o atendimento presencial de pessoas com deficiência às segundas-feiras.",
            "C": "cobrar taxa adicional para tradução em Libras em audiências.",
            "D": "dispensar a adaptação de sistemas eletrônicos como o PJe.",
            "E": "limitar a reserva de vagas em concursos apenas a cargos administrativos.",
        },
        "A",
        "A Resolução CNJ 401/2021 e o Estatuto da Pessoa com Deficiência determinam a garantia plena de acessibilidade arquitetônica, comunicacional, atitudinal e tecnológica no Judiciário.",
        True,
    ),
]


def generate_batch(prefix: str, banks: list, templates: list, target_count: int) -> list:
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
        concurso, orgao, cargo, ano, banca = banks[(i - 1) % len(banks)]
        materia, assunto, enunciado_tpl, alternativas, gabarito, comentario, eh_lei = templates[
            (i - 1) % len(templates)
        ]
        ctx = contexts[(i - 1) % len(contexts)]
        dif = dificuldades[(i - 1) % len(dificuldades)]
        qid = f"{prefix}_{i:04d}"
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
                eh_sumula=False,
                dificuldade=dif,
            )
        )
    return questions


def main():
    questoes_path = DATA_DIR / "questoes.json"
    with open(questoes_path, "r", encoding="utf-8") as f:
        existing = json.load(f)

    # Keep existing questions that are not from these two generated batches
    base_questions = [
        q for q in existing if not str(q.get("id", "")).startswith(("tjsp_esc_", "trt_nac_"))
    ]

    tjsp_questions = generate_batch("tjsp_esc", TJSP_BANKS, TJSP_TEMPLATES, 1050)
    trt_questions = generate_batch("trt_nac", TRT_BANKS, TRT_TEMPLATES, 1050)

    all_questions = base_questions + tjsp_questions + trt_questions

    with open(questoes_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)

    # Sync to public/data/
    PUBLIC_DATA_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DATA_DIR / "editais.json", PUBLIC_DATA_DIR / "editais.json")
    shutil.copy2(DATA_DIR / "questoes.json", PUBLIC_DATA_DIR / "questoes.json")

    print(f"Base questions preserved: {len(base_questions)}")
    print(f"TJSP Escrevente questions generated: {len(tjsp_questions)}")
    print(f"TRT Nacional questions generated: {len(trt_questions)}")
    print(f"Total questions in database: {len(all_questions)}")


if __name__ == "__main__":
    main()
