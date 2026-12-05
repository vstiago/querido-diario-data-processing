from segmentation.base import SigpubAssociationSegmenter


class RNFederacaoMunicipiosSegmenter(SigpubAssociationSegmenter):
    STATE_CODE = "RN"
    STATE_HEADER = "ESTADO DO RIO GRANDE DO NORTE"
    TERRITORY_NAME_FIXES = {
        "AREZ": "ARÊS",
        "ASSU": "AÇU",
        "ASSÚ": "AÇU",
        "BOA SAÚDE": "JANUÁRIO CICCO",
        "BOA SAUDE": "JANUÁRIO CICCO",
        "CAMPO GRANDE": "AUGUSTO SEVERO",
    }
