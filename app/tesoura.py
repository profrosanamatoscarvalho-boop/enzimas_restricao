class TesouraMolecular:
    """
    Simulador de clivagem enzimatica e mapeamento de coordenadas
    de sitios de restricao em genomas ou plasmideos.
    """

    TABELA_ENZIMAS = {
        'ECORI': 'G|AATTC',
        'BAMHI': 'G|GATCC',
        'HINDIII': 'A|AGCTT'
    }

    def __init__(self, nome_enzima: str):
        self.nome = nome_enzima.strip().upper()
        if self.nome not in self.TABELA_ENZIMAS:
            raise ValueError(f"A enzima {nome_enzima} nao esta no banco de dados.")
        
        self.modelo_corte = self.TABELA_ENZIMAS[self.nome]
        self.sitio_limpo = self.modelo_corte.replace('|', '')

    def executar_corte(self, fita_dna: str) -> list:
        alvo = fita_dna.strip().upper()
        if self.sitio_limpo not in alvo:
            return [alvo]

        fita_marcada = alvo.replace(self.sitio_limpo, self.modelo_corte)
        return fita_marcada.split('|')

    def encontrar_posicoes_dos_sitios(self, fita_dna: str) -> list:
        """Mapeia os indices de inicio de todos os sitios encontrados."""
        alvo = fita_dna.strip().upper()
        posicoes = []
        indice = alvo.find(self.sitio_limpo)
        
        while indice != -1:
            posicoes.append(indice)
            # Continua a busca apos o sitio atual para achar repeticoes
            indice = alvo.find(self.sitio_limpo, indice + 1)
            
        return posicoes