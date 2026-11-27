"""
=== A31: PROTOCOLO DE INVERSIÓN ===

Contexto: Una trama didáctica llega con el orden de bits invertido.

Tu misión (requerimientos técnicos):
Invierte los ocho bits y verifica que repetir la operación restaura el valor.
"""

def invertir_bits(dato):
    resultado = 0
    for i in range(8):
        resultado |= ((dato >> i) & 1) << (7-i)
    return resultado

original = 0x96
invertido = invertir_bits(original)
print(f"{original:08b} -> {invertido:08b}")
assert invertir_bits(invertido) == original
