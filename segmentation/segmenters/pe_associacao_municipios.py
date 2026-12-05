from segmentation.base import SigpubAssociationSegmenter


class PEAssociacaoMunicipiosSegmenter(SigpubAssociationSegmenter):
    STATE_CODE = "PE"
    STATE_HEADER = "ESTADO DE PERNAMBUCO"
    TERRITORY_NAME_FIXES = {
        "SÃO CAETANO": "SÃO CAITANO",
        "SAO CAETANO": "SÃO CAITANO",
    }
