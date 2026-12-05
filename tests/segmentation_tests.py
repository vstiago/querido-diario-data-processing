from datetime import date, datetime
from unittest import TestCase

import segmentation.factory as segmentation_factory
import tasks.utils.territories as territories_utils
from segmentation import get_segmenter
from segmentation.segmenters import (
    ALAssociacaoMunicipiosSegmenter,
    CEAssociacaoMunicipiosSegmenter,
    GOAssociacaoMunicipiosAGMSegmenter,
    GOFederacaoMunicipiosFGMSegmenter,
    PAFederacaoMunicipiosSegmenter,
    PBFederacaoMunicipiosSegmenter,
    PEAssociacaoMunicipiosSegmenter,
    RNFederacaoMunicipiosSegmenter,
    ROAssociacaoMunicipiosSegmenter,
    RRAssociacaoMunicipiosSegmenter,
)
from tasks.utils.text import get_checksum


def _make_territories():
    return [
        # AL
        {
            "id": "2704302",
            "territory_name": "Maceió",
            "state_code": "AL",
            "state": "Alagoas",
        },
        # RO
        {
            "id": "1100015",
            "territory_name": "Alta Floresta D'Oeste",
            "state_code": "RO",
            "state": "Rondônia",
        },
        {
            "id": "1100379",
            "territory_name": "Alto Alegre dos Parecis",
            "state_code": "RO",
            "state": "Rondônia",
        },
        {
            "id": "1100346",
            "territory_name": "Alvorada D'Oeste",
            "state_code": "RO",
            "state": "Rondônia",
        },
        {
            "id": "1100700",
            "territory_name": "Campo Novo de Rondônia",
            "state_code": "RO",
            "state": "Rondônia",
        },
        {
            "id": "1101104",
            "territory_name": "Itapuã do Oeste",
            "state_code": "RO",
            "state": "Rondônia",
        },
        {
            "id": "1100205",
            "territory_name": "Porto Velho",
            "state_code": "RO",
            "state": "Rondônia",
        },
        # RR
        {
            "id": "1400050",
            "territory_name": "Alto Alegre",
            "state_code": "RR",
            "state": "Roraima",
        },
        {
            "id": "1400027",
            "territory_name": "Amajari",
            "state_code": "RR",
            "state": "Roraima",
        },
        {
            "id": "1400175",
            "territory_name": "Cantá",
            "state_code": "RR",
            "state": "Roraima",
        },
        {
            "id": "1400506",
            "territory_name": "São João da Baliza",
            "state_code": "RR",
            "state": "Roraima",
        },
        {
            "id": "1400605",
            "territory_name": "São Luiz",
            "state_code": "RR",
            "state": "Roraima",
        },
        {
            "id": "1400704",
            "territory_name": "Uiramutã",
            "state_code": "RR",
            "state": "Roraima",
        },
        # PA
        {
            "id": "1502152",
            "territory_name": "Canaã dos Carajás",
            "state_code": "PA",
            "state": "Pará",
        },
        {
            "id": "1504208",
            "territory_name": "Marabá",
            "state_code": "PA",
            "state": "Pará",
        },
        {
            "id": "1505502",
            "territory_name": "Paragominas",
            "state_code": "PA",
            "state": "Pará",
        },
        {
            "id": "1505551",
            "territory_name": "Pau d'Arco",
            "state_code": "PA",
            "state": "Pará",
        },
        {
            "id": "1506187",
            "territory_name": "Rondon do Pará",
            "state_code": "PA",
            "state": "Pará",
        },
        {
            "id": "1507300",
            "territory_name": "São Félix do Xingu",
            "state_code": "PA",
            "state": "Pará",
        },
        # CE
        {
            "id": "2300606",
            "territory_name": "Altaneira",
            "state_code": "CE",
            "state": "Ceará",
        },
        {
            "id": "2301901",
            "territory_name": "Barbalha",
            "state_code": "CE",
            "state": "Ceará",
        },
        {
            "id": "2307403",
            "territory_name": "Jucás",
            "state_code": "CE",
            "state": "Ceará",
        },
        {
            "id": "2311355",
            "territory_name": "Quixelô",
            "state_code": "CE",
            "state": "Ceará",
        },
        {
            "id": "2312403",
            "territory_name": "São Gonçalo do Amarante",
            "state_code": "CE",
            "state": "Ceará",
        },
        # RN
        {
            "id": "2400208",
            "territory_name": "Açu",
            "state_code": "RN",
            "state": "Rio Grande do Norte",
        },
        {
            "id": "2401206",
            "territory_name": "Arês",
            "state_code": "RN",
            "state": "Rio Grande do Norte",
        },
        {
            "id": "2401305",
            "territory_name": "Augusto Severo",
            "state_code": "RN",
            "state": "Rio Grande do Norte",
        },
        {
            "id": "2402006",
            "territory_name": "Caicó",
            "state_code": "RN",
            "state": "Rio Grande do Norte",
        },
        {
            "id": "2405306",
            "territory_name": "Januário Cicco",
            "state_code": "RN",
            "state": "Rio Grande do Norte",
        },
        {
            "id": "2408409",
            "territory_name": "Olho-d'Água do Borges",
            "state_code": "RN",
            "state": "Rio Grande do Norte",
        },
        {
            "id": "2412500",
            "territory_name": "São Miguel",
            "state_code": "RN",
            "state": "Rio Grande do Norte",
        },
        {
            "id": "2412559",
            "territory_name": "São Miguel do Gostoso",
            "state_code": "RN",
            "state": "Rio Grande do Norte",
        },
        # PB
        {
            "id": "2501609",
            "territory_name": "Barra de Santa Rosa",
            "state_code": "PB",
            "state": "Paraíba",
        },
        {
            "id": "2510402",
            "territory_name": "Olho d'Água",
            "state_code": "PB",
            "state": "Paraíba",
        },
        {
            "id": "2510600",
            "territory_name": "Ouro Velho",
            "state_code": "PB",
            "state": "Paraíba",
        },
        {
            "id": "2514206",
            "territory_name": "São José da Lagoa Tapada",
            "state_code": "PB",
            "state": "Paraíba",
        },
        {
            "id": "2515302",
            "territory_name": "Sapé",
            "state_code": "PB",
            "state": "Paraíba",
        },
        # PE
        {
            "id": "2601607",
            "territory_name": "Belém do São Francisco",
            "state_code": "PE",
            "state": "Pernambuco",
        },
        {
            "id": "2604155",
            "territory_name": "Casinhas",
            "state_code": "PE",
            "state": "Pernambuco",
        },
        {
            "id": "2611606",
            "territory_name": "Recife",
            "state_code": "PE",
            "state": "Pernambuco",
        },
        {
            "id": "2613107",
            "territory_name": "São Caitano",
            "state_code": "PE",
            "state": "Pernambuco",
        },
        {
            "id": "2614600",
            "territory_name": "Tabira",
            "state_code": "PE",
            "state": "Pernambuco",
        },
        # GO
        {
            "id": "5200050",
            "territory_name": "Abadia de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5200100",
            "territory_name": "Abadiânia",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5204607",
            "territory_name": "Campestre de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5204706",
            "territory_name": "Campinorte",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5208301",
            "territory_name": "Divinópolis de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5208004",
            "territory_name": "Formosa",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5208152",
            "territory_name": "Gameleira de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5209408",
            "territory_name": "Guarani de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5211800",
            "territory_name": "Jaraguá",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5212253",
            "territory_name": "Lagoa Santa",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5213707",
            "territory_name": "Montes Claros de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5214879",
            "territory_name": "Nova Iguaçu de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5214903",
            "territory_name": "Nova Roma",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5215702",
            "territory_name": "Palmeiras de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5218508",
            "territory_name": "Quirinópolis",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5219308",
            "territory_name": "Santa Helena de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5219902",
            "territory_name": "São Francisco de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5221080",
            "territory_name": "Teresina de Goiás",
            "state_code": "GO",
            "state": "Goiás",
        },
        {
            "id": "5221700",
            "territory_name": "Uruana",
            "state_code": "GO",
            "state": "Goiás",
        },
    ]


def _make_gazette(territory_id: str, state_code: str, source_text: str):
    return {
        "id": "gazette-1",
        "territory_name": f"Associação {state_code}",
        "source_text": source_text,
        "date": date(2026, 12, 4),
        "edition_number": "4263",
        "is_extra_edition": False,
        "power": "executive_legislative",
        "file_checksum": "original-checksum",
        "scraped_at": datetime(2026, 12, 4, 8, 0, 0),
        "created_at": datetime(2026, 12, 4, 8, 5, 0),
        "processed": False,
        "file_path": f"{state_code.lower()}_associacao/2026-12-04/edicao.pdf",
        "file_url": f"https://example.com/{state_code.lower()}/edicao.pdf",
        "state_code": state_code,
        "territory_id": territory_id,
        "file_raw_txt": f"https://example.com/{state_code.lower()}/edicao.txt",
        "url": f"https://example.com/{state_code.lower()}/edicao.pdf",
    }


class SigpubSegmentationTests(TestCase):
    def setUp(self):
        segmentation_factory._segmenter_instances.clear()
        territories_utils._territory_slug_to_data_map = {}
        self.territories = _make_territories()

    def tearDown(self):
        segmentation_factory._segmenter_instances.clear()
        territories_utils._territory_slug_to_data_map = {}

    def test_factory_returns_expected_segmenters(self):
        expected = {
            "1100000": ROAssociacaoMunicipiosSegmenter,
            "1400000": RRAssociacaoMunicipiosSegmenter,
            "1500000": PAFederacaoMunicipiosSegmenter,
            "2300000": CEAssociacaoMunicipiosSegmenter,
            "2400000": RNFederacaoMunicipiosSegmenter,
            "2500000": PBFederacaoMunicipiosSegmenter,
            "2600000": PEAssociacaoMunicipiosSegmenter,
            "2700000": ALAssociacaoMunicipiosSegmenter,
            "5200000": GOAssociacaoMunicipiosAGMSegmenter,
            "5200001": GOFederacaoMunicipiosFGMSegmenter,
        }
        for territory_id, segmenter_cls in expected.items():
            segmenter = get_segmenter(territory_id, self.territories)
            self.assertIsInstance(segmenter, segmenter_cls)
            self.assertIs(get_segmenter(territory_id, self.territories), segmenter)

    def test_factory_raises_for_unknown_territory_id(self):
        with self.assertRaises(KeyError):
            get_segmenter("9999999", self.territories)

    def test_pe_amupe_segmentation_fixes_multiline_and_ignored_entities(self):
        banner = (
            "Pernambuco, 4 de Dezembro de 2026 • "
            "Diário Oficial dos Municípios do Estado de Pernambuco • ANO XVIII | Nº 4237"
        )
        source_text = f"""
{banner}

Expediente:
AMUPE

ESTADO DE PERNAMBUCO
CONSÓRCIO DE MUNICÍPIOS DO AGRESTE E MATA SUL

- COMAGSUL
LICITAÇÃO E CONTRATOS

Publicado por:
Pessoa Consórcio

Código Identificador:1111AAAA

ESTADO DE PERNAMBUCO
MUNICÍPIO DE BELÉM DO SÃO FRANCISCO

PREFEITURA MUNICIPAL DE BELÉM DO SÃO
FRANCISCO - COMISSÃO PERMANENTE DE LICITAÇÃO

Publicado por:
Pessoa Belém

Código Identificador:2222BBBB

{banner}

www.diariomunicipal.com.br/amupe 12

ESTADO DE PERNAMBUCO
MUNICÍPIO DE CASINHAS PODER LEGISLATIVO

MESA DIRETORA
ATO Nº 01/2026

Publicado por:
Pessoa Câmara

Código Identificador:3333CCCC

ESTADO DE PERNAMBUCO
MUNICÍPIO DE SÃO CAETANO

LICITAÇÃO
AVISO DE SUSPENSÃO DE PROCESSO LICITATÓRIO Nº 081/2026

Publicado por:
Pessoa São Caitano

Código Identificador:4444DDDD

ESTADO DE PERNAMBUCO
FUNDO MUNICIPAL DE SAÚDE DE TABIRA

ADJUDICAÇÃO E HOMOLOGAÇÃO

Publicado por:
Pessoa Fundo

Código Identificador:5555EEEE

ESTADO DE PERNAMBUCO
PREFEITURA MUNICIPAL DE TABIRA

GABINETE DO PREFEITO
PORTARIA Nº 10/2026

Publicado por:
Pessoa Tabira

Código Identificador:6666FFFF

{banner}

www.diariomunicipal.com.br/amupe 764

\t\t2026-12-03T18:18:29-0300
\tVox Tecnologia
"""
        gazette = _make_gazette("2600000", "PE", source_text)
        segments = get_segmenter("2600000", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(set(by_id.keys()), {"2601607", "2613107", "2614600"})
        sao_caitano = by_id["2613107"]
        self.assertEqual(sao_caitano["territory_name"], "São Caitano")
        self.assertIn("AVISO DE SUSPENSÃO", sao_caitano["source_text"])
        self.assertTrue(sao_caitano["processed"])
        self.assertEqual(
            sao_caitano["file_checksum"], get_checksum(sao_caitano["source_text"])
        )
        self.assertTrue(sao_caitano["source_text"].startswith(banner))

        for seg in segments:
            self.assertNotIn("COMAGSUL", seg["source_text"])
            self.assertNotIn("PODER LEGISLATIVO", seg["source_text"])
            self.assertNotIn("FUNDO MUNICIPAL DE SAÚDE", seg["source_text"])
            self.assertNotIn("www.diariomunicipal.com.br/amupe", seg["source_text"])
            self.assertNotIn("Vox Tecnologia", seg["source_text"])

    def test_pb_famup_segmentation_page_break_and_unaccented_state_header(self):
        banner = (
            "Paraíba, 4 de Dezembro de 2026 • "
            "Diário Oficial dos Municípios do Estado da Paraíba • ANO XVIII | Nº 4263"
        )
        source_text = f"""
{banner}

Expediente:
Federação das Associações de Municípios da Paraíba - FAMUP

ESTADO DA PARAÍBA

{banner}

www.diariomunicipal.com.br/famup 70

PREFEITURA MUNICIPAL DE BARRA DE SANTA ROSA

GABINETE DO PREFEITO
DECRETO Nº 12/2026

Publicado por:
Servidor Barra

Código Identificador:PB111111

ESTADO DA PARAÍBA
PREFEITURA MUNICIPAL DE SÃO JOSE DA LAGOA

TAPADA

SECRETARIA DE ADMINISTRAÇÃO
COMUNICADO

Publicado por:
Servidor Lagoa

Código Identificador:PB222222

ESTADO DA PARAIBA
PREFEITURA MUNICIPAL DE SAPÉ

CPL
EXTRATO DE ADITIVO

ESTADO DA PARAIBA
PREFEITURA MUNICIPAL DE SAPÉ
EXTRATO DE ADITIVO Nº 09/2025

Publicado por:
Servidor Sapé

Código Identificador:PB333333

ESTADO DA PARAÍBA
PREFEITURA MUNICIPAL DE OLHO D'ÁGUA

SECRETARIA DE SAÚDE
PORTARIA Nº 04/2026

Publicado por:
Servidor Olho

Código Identificador:PB444444
"""
        gazette = _make_gazette("2500000", "PB", source_text)
        segments = get_segmenter("2500000", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(
            set(by_id.keys()), {"2501609", "2514206", "2515302", "2510402"}
        )
        self.assertIn("EXTRATO DE ADITIVO Nº 09/2025", by_id["2515302"]["source_text"])
        self.assertEqual(by_id["2514206"]["territory_name"], "São José da Lagoa Tapada")

    def test_rn_femurn_segmentation_aliases_and_ignored_entities(self):
        banner = (
            "Rio Grande do Norte, 4 de Dezembro de 2026 • "
            "Diário Oficial dos Municípios do Estado do Rio Grande do Norte • ANO XVIII | Nº 3932"
        )
        source_text = f"""
{banner}

Expediente:
FEDERAÇÃO DOS MUNICÍPIOS DO ESTADO DO RIO GRANDE DO NORTE (FEMURN)

ESTADO DO RIO GRANDE DO NORTE
CONSORCIO INTERMUNICIPAL MULTIFINALITARIO

POTIGUAR

AVISO DE DISPENSA

Publicado por:
Consórcio Teste

Código Identificador:RN111111

ESTADO DO RIO GRANDE DO NORTE
CÂMARA MUNICIPAL DE SANTANA DO MATOS

PRESIDÊNCIA
ATO Nº 02/2026

Publicado por:
Câmara Teste

Código Identificador:RN222222

ESTADO DO RIO GRANDE DO NORTE
PREFEITURA MUNICIPAL DE BOA SAÚDE

AVISO DE CONTRATAÇÃO – DISPENSA DE LICITAÇÃO

Publicado por:
Servidor Boa Saúde

Código Identificador:RN333333

ESTADO DO RIO GRANDE DO NORTE
PREFEITURA MUNICIPAL DE ASSÚ

GABINETE DO PREFEITO
DECRETO Nº 15/2026

Publicado por:
Servidor Assú

Código Identificador:RN444444

ESTADO DO RIO GRANDE DO NORTE
PREFEITURA MUNICIPAL DE AREZ

SECRETARIA MUNICIPAL DE FINANÇAS
PORTARIA Nº 08/2026

Publicado por:
Servidor Arez

Código Identificador:RN555555

ESTADO DO RIO GRANDE DO NORTE
PREFEITURA MUNICIPAL DE OLHO D'ÁGUA DO

BORGES

GABINETE DO PREFEITO
DECRETO Nº 20/2026

Publicado por:
Servidor Borges

Código Identificador:RN666666
"""
        gazette = _make_gazette("2400000", "RN", source_text)
        segments = get_segmenter("2400000", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(
            set(by_id.keys()), {"2405306", "2400208", "2401206", "2408409"}
        )
        self.assertEqual(by_id["2405306"]["territory_name"], "Januário Cicco")
        self.assertEqual(by_id["2400208"]["territory_name"], "Açu")
        self.assertEqual(by_id["2401206"]["territory_name"], "Arês")
        self.assertEqual(by_id["2408409"]["territory_name"], "Olho-d'Água do Borges")

        for seg in segments:
            self.assertNotIn("CIM", seg["source_text"])
            self.assertNotIn("CONSORCIO", seg["source_text"])
            self.assertNotIn("CÂMARA MUNICIPAL DE SANTANA DO MATOS", seg["source_text"])

    def test_rn_femurn_supports_ibge_named_territories_fallback(self):
        ibge_rn = [
            {
                "id": "2400208",
                "territory_name": "Assú",
                "state_code": "RN",
                "state": "Rio Grande do Norte",
            }
        ]
        source_text = """
ESTADO DO RIO GRANDE DO NORTE
PREFEITURA MUNICIPAL DE ASSÚ

DECRETO Nº 1/2026

Código Identificador:RN777777
"""
        segments = RNFederacaoMunicipiosSegmenter(ibge_rn).get_gazette_segments(
            _make_gazette("2400000", "RN", source_text)
        )
        self.assertEqual(len(segments), 1)
        self.assertEqual(segments[0]["territory_id"], "2400208")
        self.assertEqual(segments[0]["territory_name"], "Assú")

    def test_ce_aprece_segmentation_merges_acts_and_multiline_header(self):
        banner = (
            "Ceará, 4 de Dezembro de 2026 • "
            "Diário Oficial dos Municípios do Estado do Ceará • ANO XVII | Nº 4107"
        )
        source_text = f"""
{banner}

Expediente:
Aprece – Associação dos Municípios do Estado do Ceará

ESTADO DO CEARÁ
PREFEITURA MUNICIPAL DE ALTANEIRA

COMISSÃO PERMANENTE DE LICITAÇÃO
AVISO DE REABERTURA DE PRAZO

COMISSÃO PERMANENTE DE LICITAÇÃO
EXTRATO DO CONTRATO Nº 2026.11.30-0001

Publicado por:
Servidor Altaneira

Código Identificador:CE111111

ESTADO DO CEARÁ
PREFEITURA MUNICIPAL DE SÃO GONÇALO DO

AMARANTE

GABINETE DO PREFEITO
DECRETO Nº 10/2026

Publicado por:
Servidor SGA

Código Identificador:CE222222

ESTADO DO CEARÁ
PREFEITURA MUNICIPAL DE ALTANEIRA

SECRETARIA DE SAÚDE
PORTARIA Nº 05/2026

Publicado por:
Servidor Altaneira 2

Código Identificador:CE333333
"""
        gazette = _make_gazette("2300000", "CE", source_text)
        segments = get_segmenter("2300000", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(set(by_id.keys()), {"2300606", "2312403"})
        altaneira = by_id["2300606"]
        self.assertIn("AVISO DE REABERTURA DE PRAZO", altaneira["source_text"])
        self.assertIn("EXTRATO DO CONTRATO", altaneira["source_text"])
        self.assertIn("PORTARIA Nº 05/2026", altaneira["source_text"])

    def test_go_agm_segmentation_real_pdf_variants(self):
        banner = (
            "Goiás, 4 de Dezembro de 2026 • "
            "Diario Municipal de Goiás • ANO XVI | Nº 3758"
        )
        source_text = f"""
{banner}

Expediente: Associação Goiana de Municípios-AGM

ESTADO DE GOIÁS
MUNICIPAL DE SÃO FRANCISCO

PREFEITURA
AVISO DE RETOMADA DE SESSÃO PÚBLICA

Publicado por:
Servidor SF

Código Identificador:GO111111

ESTADO DE GOIÁS
MUNICÍPIO DE ABADIA

PREFEITURA MUNICIPAL DE ABADIA DE GOIAS
DECISÃO DE ARQUIVAMENTO

Publicado por:
Servidor Abadia

Código Identificador:GO222222

ESTADO De GOIÁS
MUNICÍPIO DE CAMPINORTE - GO

SECRETARIA MUNICIPAL DE ADMINISTRAÇÃO
AVISO DE LICITAÇÃO

Publicado por:
Servidor Campinorte

Código Identificador:GO333333

ESTADO DE GOIÁS
GOVERNO MUNICIPAL DE LAGOA SANTA

AVISO DE LICITAÇÃO
PROCESSO LICITATÓRIO N° 713/2026

Publicado por:
Servidor Lagoa Santa

Código Identificador:GO444444

ESTADO DE GOIÁS
MUNICIPIO NOVA IGUAÇU

SECRETÁRIA MUNICIPAL DE ADMINISTRAÇÃO
AVISO EDITAL PP 029-2026

Publicado por:
Servidor Nova Iguaçu

Código Identificador:GO555555

ESTADO DE GOIÁS
MUNICIPIO NOVA ROMA

CAMARA DE NOVA ROMA
AVISO DE DISPENSA ELETRÔNICA

Publicado por:
Servidor Nova Roma

Código Identificador:GO666666

ESTADO DE GOIÁS
MUNICÍPIO URUANA

FUNDO MUNICIPAL DE SAUDE
ESTADO DE GOIÁS

Estado de Goiás – Prefeitura Municipal de Uruana
AVISO DE LICITAÇÃO – PREGÃO ELETRÔNICO N.º 016/2026

Publicado por:
Servidor Uruana

Código Identificador:GO777777

ESTADO DE GOIÁS
MUNÍCIPIO DE FORMOSA

LICITAÇÃO
EXTRATO DE CONTRATO

Publicado por:
Servidor Formosa

Código Identificador:GO888888

ESTADO DE GOIÁS
AMAMPA ASSOCIAÇÃO DE MUNICÍPIOS DO ALTO MEIA PONTE

RESOLUÇÃO Nº 01/2026

Publicado por:
Associação Teste

Código Identificador:GO999999
"""
        gazette = _make_gazette("5200000", "GO", source_text)
        segments = get_segmenter("5200000", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(
            set(by_id.keys()),
            {
                "5219902",  # São Francisco de Goiás
                "5200050",  # Abadia de Goiás
                "5204706",  # Campinorte
                "5212253",  # Lagoa Santa
                "5214879",  # Nova Iguaçu de Goiás
                "5214903",  # Nova Roma
                "5221700",  # Uruana
                "5208004",  # Formosa
            },
        )
        for seg in segments:
            self.assertNotIn("AMAMPA", seg["source_text"])

    def test_go_fgm_segmentation_ignores_camaras_and_resolves_teresina(self):
        banner = (
            "Goiás, 4 de Dezembro de 2026 • "
            "Diário Oficial dos Municípios do Estado de Goiás • ANO XVII | Nº 3964"
        )
        source_text = f"""
{banner}

Expediente:
FEDERAÇÃO GOIANA DE MUNICIPIOS - FGM

ESTADO DE GOIÁS
CÂMARA MUNICIPAL DE JARAGUÁ

SECRETARIA GERAL DA CÂMARA
EXTRATO DO 4º TERMO ADITIVO

Publicado por:
Servidor Câmara 1

Código Identificador:FGM11111

ESTADO DE GOIÁS
CAMARA MUNICIPAL DE QUIRINOPOLIS

GABINETE DO PRESIDENTE
PORTARIA Nº 02/2026

Publicado por:
Servidor Câmara 2

Código Identificador:FGM22222

ESTADO DE GOIÁS
PREFEITURA MUNICIPAL DE ABADIANIA

COMISSÃO PERMANENTE DE LICITAÇÃO
AVISO DE JULGAMENTO

Publicado por:
Servidor Abadiânia

Código Identificador:FGM33333

ESTADO DE GOIÁS
PREFEITURA MUNICIPAL DE TERESINA

GABINETE DO PREFEITO
DECRETO Nº 15/2026

Publicado por:
Servidor Teresina

Código Identificador:FGM44444

ESTADO DE GOIÁS
MUNICÍPIO DE SANTA HELENA DE GOIAS

EXTRATO DE TERMO DE FOMENTO

Publicado por:
Servidor Santa Helena

Código Identificador:FGM55555
"""
        gazette = _make_gazette("5200001", "GO", source_text)
        segments = get_segmenter("5200001", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(set(by_id.keys()), {"5200100", "5221080", "5219308"})
        self.assertEqual(by_id["5221080"]["territory_name"], "Teresina de Goiás")
        for seg in segments:
            self.assertNotIn("CÂMARA MUNICIPAL DE JARAGUÁ", seg["source_text"])
            self.assertNotIn("CAMARA MUNICIPAL DE QUIRINOPOLIS", seg["source_text"])

    def test_ro_arom_segmentation_apostrophes_multiline_and_index_trim(self):
        banner = (
            "Rondônia, 27 de Novembro de 2026 • "
            "Diário Oficial dos Municípios do Estado de Rondônia • ANO XVIII | Nº 4369"
        )
        source_text = f"""
{banner}

Expediente:
Associação Rondoniense de Municípios - AROM

ESTADO DE RONDÔNIA
PREFEITURA MUNICIPAL DE ALVORADA D’OESTE

PROCURADORIA GERAL DO MUNICÍPIO
DECRETO 295/GAB/2026

Publicado por:
Servidor Alvorada

Código Identificador:RO111111

ESTADO DE RONDÔNIA
PREFEITURA MUNICIPAL DE CAMPO NOVO DE

RONDÔNIA

DEP DE COMPRAS
AVISO DE LICITAÇÃO

Publicado por:
Servidor Campo Novo

Código Identificador:RO222222

ESTADO DE RONDÔNIA
PREFEITURA DO MUNICÍPIO DE ITAPUÃ DO OESTE

PLANEJAMENTO E ORÇAMENTO
DECRETO Nº 3.480/2026

Publicado por:
Servidor Itapuã

Código Identificador:RO333333

www.diariomunicipal.com.br/arom 12

\tEstado de RondôniaPrefeitura Municipal de Porto Velho
\tSECRETARIA MUNICIPAL
"""
        gazette = _make_gazette("1100000", "RO", source_text)
        segments = get_segmenter("1100000", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(set(by_id.keys()), {"1100346", "1100700", "1101104"})
        self.assertEqual(by_id["1100346"]["territory_name"], "Alvorada D'Oeste")
        self.assertNotIn(
            "Estado de RondôniaPrefeitura Municipal de Porto Velho",
            by_id["1101104"]["source_text"],
        )

    def test_pa_famep_segmentation_page_break_suffix_and_ignored_entities(self):
        banner = (
            "Pará, 4 de Dezembro de 2026 • "
            "Diário Oficial dos Municípios do Estado do Pará • ANO XVIII | Nº 4145"
        )
        source_text = f"""
{banner}

Expediente:
Federação das Associações de Municípios do Pará - FAMEP

ESTADO DO PARÁ
CÂMARA MUNICIPAL DE BELTERRA

LICITAÇÕES
AVISO DE INTENÇÃO

Publicado por:
Servidor Câmara

Código Identificador:PA111111

ESTADO DO PARÁ
INSTITUTO DE PREVIDÊNCIA DO MUNICÍPIO DE

BREVES

GABINETE DO PRESIDENTE
PORTARIA Nº 05/2026

Publicado por:
Servidor IPMC

Código Identificador:PA222222

ESTADO DO PARÁ

{banner}

www.diariomunicipal.com.br/famep 211

MUNICÍPIO DE RONDON DO PARA

SECRETARIA MUNICIPAL DE ADMINISTRAÇÃO
PORTARIA Nº 12/2026

Publicado por:
Servidor Rondon

Código Identificador:PA333333

ESTADO DO PARÁ
PREFEITURA MUNICIPAL DE SÃO FELIX DO XINGU - PA

COMISSÃO DE LICITAÇÃO
AVISO DE RESULTADO

Publicado por:
Servidor SFX

Código Identificador:PA444444

ESTADO DO PARÁ
PREFEITURA MUNICIPAL DE PAU D'ARCO

GABINETE DO PREFEITO
DECRETO Nº 03/2026

Publicado por:
Servidor Pau d'Arco

Código Identificador:PA555555
"""
        gazette = _make_gazette("1500000", "PA", source_text)
        segments = get_segmenter("1500000", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(set(by_id.keys()), {"1506187", "1507300", "1505551"})
        for seg in segments:
            self.assertNotIn("CÂMARA MUNICIPAL DE BELTERRA", seg["source_text"])
            self.assertNotIn("INSTITUTO DE PREVIDÊNCIA", seg["source_text"])
            self.assertNotIn("www.diariomunicipal.com.br/famep", seg["source_text"])

    def test_rr_amr_segmentation_variants_and_index_trim(self):
        banner = (
            "Roraima, 4 de Dezembro de 2026 • "
            "Diário Oficial dos Municípios do Estado de Roraima • ANO XII | Nº 2789"
        )
        source_text = f"""
{banner}

Expediente:
Associação dos Municípios de Roraima - AMR

ESTADO DE RORAIMA
CÂMARA MUNICIPAL DE CANTÁ

GABINETE DA PRESIDÊNCIA
RESOLUÇÃO Nº 045/2026

Publicado por:
Servidor Câmara

Código Identificador:RR111111

ESTADO DE RORAIMA
PREFEITURA MUNICIPAL DO CANTÁ

GABINETE DO PREFEITO
DECRETO Nº 20/2026

Publicado por:
Servidor Cantá

Código Identificador:RR222222

ESTADO DE RORAIMA
PREFEITURA MUNICIPAL DE UIRAMUTA

AUTORIZAÇÃO DE DESLOCAMENTO DE SERVIDOR

Publicado por:
Servidor Uiramutã

Código Identificador:RR333333

ESTADO DE RORAIMA
PREFEITURA MUNICIPAL DE SÃO LUIZ DO ANAUÁ

GABINETE DO PREFEITO
PORTARIA Nº 07/2026

Publicado por:
Servidor São Luiz

Código Identificador:RR444444

http://www.diariomunicipal.com.br/amr 26

\tEstado de RoraimaPREFEITURA DE UIRAMUTA
\tEstado de RoraimaCÂMARA MUNICIPAL DE CANTÁ
"""
        gazette = _make_gazette("1400000", "RR", source_text)
        segments = get_segmenter("1400000", self.territories).get_gazette_segments(
            gazette
        )
        by_id = {s["territory_id"]: s for s in segments}

        self.assertEqual(set(by_id.keys()), {"1400175", "1400704", "1400605"})
        self.assertEqual(by_id["1400605"]["territory_name"], "São Luiz")
        for seg in segments:
            self.assertNotIn("CÂMARA MUNICIPAL DE CANTÁ", seg["source_text"])
            self.assertNotIn(
                "http://www.diariomunicipal.com.br/amr", seg["source_text"]
            )
            self.assertNotIn("Estado de RoraimaPREFEITURA", seg["source_text"])

    def test_empty_and_ignored_only_gazettes_return_empty_list(self):
        segmenter = get_segmenter("2600000", self.territories)
        self.assertEqual(
            segmenter.get_gazette_segments(_make_gazette("2600000", "PE", "")),
            [],
        )

        ignored_only = """
Pernambuco, 4 de Dezembro de 2026 • Diário Oficial

ESTADO DE PERNAMBUCO
CONSÓRCIO PÚBLICO INTERMUNICIPAL DO AGRESTE

RESOLUÇÃO Nº 10/2026

Código Identificador:PE000000
"""
        self.assertEqual(
            segmenter.get_gazette_segments(
                _make_gazette("2600000", "PE", ignored_only)
            ),
            [],
        )

    def test_minimal_text_without_banner_or_codigo_identificador(self):
        minimal = """
ESTADO DO CEARÁ
PREFEITURA MUNICIPAL DE JUCÁS

GABINETE DO PREFEITO
PORTARIA Nº 01/2026
"""
        segments = get_segmenter("2300000", self.territories).get_gazette_segments(
            _make_gazette("2300000", "CE", minimal)
        )
        self.assertEqual(len(segments), 1)
        self.assertEqual(segments[0]["territory_id"], "2307403")
        self.assertTrue(segments[0]["source_text"].startswith("ESTADO DO CEARÁ"))

    def test_unknown_municipality_raises_key_error_without_prefix_misattribution(
        self,
    ):
        subset = [
            t
            for t in self.territories
            if t["state_code"] == "RN" and t["id"] == "2412500"
        ]
        source_text = """
ESTADO DO RIO GRANDE DO NORTE
PREFEITURA MUNICIPAL DE SÃO MIGUEL DO

GOSTOSO

GABINETE DO PREFEITO
PORTARIA Nº 01/2026

Código Identificador:12345678
"""
        segmenter = get_segmenter("2400000", subset)
        with self.assertRaises(KeyError):
            segmenter.get_gazette_segments(_make_gazette("2400000", "RN", source_text))
