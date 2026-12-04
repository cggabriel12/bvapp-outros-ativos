SERIE_PRINCIPAL = "CT01-REDE-001"
USUARIO = "carlos.teste"
PRINCIPAL = {
    "serie": SERIE_PRINCIPAL,
    "nome": "Roteador principal",
    "categoria": "Equipamento de rede",
    "usina": "Usina Norte",
    "situacao": "Em manutenção",
}
COMPLEMENTOS = ("fabricante", "modelo", "data_aquisicao", "vida_util", "observacoes")
CAMERA = {
    **PRINCIPAL,
    "id": "camera-controle",
    "serie": "CT01-CAM-002",
    "nome": "Câmera do portão",
    "categoria": "Câmera",
    "usina": "Usina Sul",
    "situacao": "Ativo",
    "observacoes": "Monitoramento do portão principal.",
}
SWITCH = {
    **PRINCIPAL,
    "id": "switch-controle",
    "serie": "CT01-REDE-003",
    "nome": "Switch de apoio",
    "situacao": "Ativo",
    "observacoes": "Instalado no armário de rede.",
}
ATIVO_EXISTENTE = {
    **dict.fromkeys(COMPLEMENTOS, ""),
    **PRINCIPAL,
    "id": "roteador-teste",
}
FILTROS = (
    ({"serie": SERIE_PRINCIPAL}, {SERIE_PRINCIPAL}),
    ({"categoria": "Equipamento de rede"}, {SERIE_PRINCIPAL, SWITCH["serie"]}),
    ({"usina": "Usina Norte"}, {SERIE_PRINCIPAL, SWITCH["serie"]}),
    ({"situacao": "Ativo"}, {CAMERA["serie"], SWITCH["serie"]}),
    ({"usina": "Usina Norte", "situacao": "Em manutenção"}, {SERIE_PRINCIPAL}),
    ({"usina": "Usina Sul", "situacao": "Em manutenção"}, set()),
)
