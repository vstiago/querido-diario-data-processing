from segmentation.base import SigpubAssociationSegmenter


class RRAssociacaoMunicipiosSegmenter(SigpubAssociationSegmenter):
    STATE_CODE = "RR"
    STATE_HEADER = "ESTADO DE RORAIMA"
    TERRITORY_NAME_FIXES = {
        "SÃO LUIZ DO ANAUÁ": "SÃO LUIZ",
        "SAO LUIZ DO ANAUA": "SÃO LUIZ",
    }
