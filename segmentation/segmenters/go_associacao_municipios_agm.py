import re

from segmentation.base import SigpubAssociationSegmenter


class GOAssociacaoMunicipiosAGMSegmenter(SigpubAssociationSegmenter):
    STATE_CODE = "GO"
    STATE_HEADER = "ESTADO DE GOIÁS"
    RE_MUNICIPALITY_HEADER_PREFIX = re.compile(
        r"^(?:"
        r"PREFEITURA\s+(?:MUNICIPAL|MUNIIPAL)\s+(?:D[EAO]\s+)?"
        r"|PREFEITURA\s+DO\s+MUNIC[ÍI]PIO\s+D[EAO]\s+"
        r"|PREFEITURA\s+D[EAO]\s+"
        r"|MUN[ÍI]C[ÍI]PIO\s+(?:D[EAO]\s+)?"
        r"|GOVERNO\s+MUNICIPAL\s+(?:D[EAO]\s+)?"
        r"|MUNICIPAL\s+D[EAO]\s+"
        r")",
        re.IGNORECASE,
    )
    TERRITORY_NAME_FIXES = {
        "ABADIA": "ABADIA DE GOIÁS",
        "CAMPESTRE": "CAMPESTRE DE GOIÁS",
        "CORUMBÁ": "CORUMBÁ DE GOIÁS",
        "CORUMBA": "CORUMBÁ DE GOIÁS",
        "DIVINÓPOLIS": "DIVINÓPOLIS DE GOIÁS",
        "DIVINOPOLIS": "DIVINÓPOLIS DE GOIÁS",
        "GAMELEIRA": "GAMELEIRA DE GOIÁS",
        "GUARANI": "GUARANI DE GOIÁS",
        "IPIRANGA": "IPIRANGA DE GOIÁS",
        "MONTES CLAROS": "MONTES CLAROS DE GOIÁS",
        "NOVA IGUAÇU": "NOVA IGUAÇU DE GOIÁS",
        "NOVA IGUACU": "NOVA IGUAÇU DE GOIÁS",
        "PALMEIRAS": "PALMEIRAS DE GOIÁS",
        "PETROLINA": "PETROLINA DE GOIÁS",
        "PILAR": "PILAR DE GOIÁS",
        "SÃO FRANCISCO": "SÃO FRANCISCO DE GOIÁS",
        "SAO FRANCISCO": "SÃO FRANCISCO DE GOIÁS",
    }
