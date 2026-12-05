from __future__ import annotations

try:
    from adc_2_caminho            import Adcionar_Caminhos
except ModuleNotFoundError:
    from .adc_2_caminho           import Adcionar_Caminhos

Adcionar_Caminhos()

# PROCURA ORIGINAL

try:
    from proc_simples   import procura_simples
except ModuleNotFoundError:
    from .proc_simples   import procura_simples

# DLC PROCURA

try:
    from proc_dlc       import preencher_galho
except ModuleNotFoundError:
    from .proc_dlc       import preencher_galho

# MODEL_ARVORE

from logica_exterior import Cartão_fruto as CF , Galho_conector as GC, Planta_Identificada as PI

# INFRA_BASIC

from logica_exterior import Verificar_Entidade
    

'=== CÓDIGO REAL ==='


def procurar_entidade( nome : str ) -> GC:
    proc = procura_simples()
    next(proc)

    galho = preencher_galho(
                GC( nome = nome ),
                proc                )

    for fru in galho.frutos:
        fru : CF

        fru.conteúdo = Verificar_Entidade(fru.nome)[1]

    for gal in galho.galhos:
        gal : GC

        preencher_galho(gal , proc)            
                
    for pla in galho.plantas:
        pla : PI

        if pla.nome in [nn.nome for nn in galho.galhos + galho.frutos]:
            galho.afiliados.remover(pla)

    return galho


'=== TESTES ==='


if __name__ == "__main__":
    proc = procura_simples()
    next(proc)

    A = procurar_entidade( "testes" )
    print(A)
    
