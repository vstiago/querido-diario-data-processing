from segmentation.base import SigpubAssociationSegmenter


class GOFederacaoMunicipiosFGMSegmenter(SigpubAssociationSegmenter):
    STATE_CODE = "GO"
    STATE_HEADER = "ESTADO DE GOIÁS"
    TERRITORY_NAME_FIXES = {
        "TERESINA": "TERESINA DE GOIÁS",
    }
